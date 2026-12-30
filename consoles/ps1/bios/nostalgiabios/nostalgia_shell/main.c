/*
 * Clean-room NostalgiaBIOS System Shell
 *
 * Features:
 *   1. Universal Region-Adaptive Fast-Boot (~5-8 frames when a valid game disc is seated):
 *      probes CD-ROM Getstat + GetID, configures PAL 50 Hz vs NTSC 60 Hz GPU video mode
 *      and display ranges directly from the disc's license region (SCEA/SCEE/SCEI),
 *      restores clean post-shell hardware state, and returns immediately to BIOS boot().
 *   2. Trademark-Free Interactive System Shell (when no disc, lid open, Audio CD, or
 *      SELECT held at boot):
 *      - Main Hub with live Region, Disc Status, and hot-insert auto-boot
 *      - Memory Card Manager (Slot 1 & Slot 2 hardware SIO0 browser, Delete, Format)
 *      - CD-DA Audio Player (TOC browser, Play/Pause/Prev/Next, live GetlocP timecode,
 *        real SPU CD-DA playback + animated spectrum bars)
 *
 * License: MIT (CathedralOS/Nostalgia) — 100% original code, zero Sony trademarks.
 */
#include "hw.h"
#include "font8x8.h"

#define SCR_W 320
#define SCR_H 240

/* Font uploaded to VRAM (640, 0) as 16 cols x 6 rows of 8x8 15-bit direct glyphs */
#define FONT_VRAM_X 640
#define FONT_VRAM_Y 0

static uint32_t gpu_rgb(uint8_t r, uint8_t g, uint8_t b) {
    return (uint32_t)r | ((uint32_t)g << 8) | ((uint32_t)b << 16);
}

static uint16_t pack_bgr555(uint8_t r, uint8_t g, uint8_t b) {
    return (uint16_t)(((r >> 3) & 31u) | (((g >> 3) & 31u) << 5) | (((b >> 3) & 31u) << 10));
}

static void gpu_wait_cmd(void) {
    for (unsigned i = 0; i < 200000; i++) {
        if (GPU_GP1 & 0x04000000u) break;
    }
}

static void gpu_configure_region(char region) {
    int is_pal = (region == 'E');
    GPU_GP1 = 0x00000000u; /* Reset GPU */
    GPU_GP1 = 0x03000001u; /* Display off during setup */
    GPU_GP1 = 0x04000000u; /* DMA off */
    GPU_GP1 = 0x05000000u; /* Display start (0, 0) */
    GPU_GP1 = 0x06000000u | (0x260u) | (0xc60u << 12); /* Horizontal range */
    if (is_pal) {
        GPU_GP1 = 0x07000000u | (0x020u) | (0x120u << 10); /* PAL vertical range */
        GPU_GP1 = 0x08000009u; /* 320x240, 15-bit, PAL 50 Hz */
    } else {
        GPU_GP1 = 0x07000000u | (0x010u) | (0x100u << 10); /* NTSC vertical range */
        GPU_GP1 = 0x08000001u; /* 320x240, 15-bit, NTSC 60 Hz */
    }
    /* Clear screen to black & set drawing area */
    gpu_wait_cmd();
    GPU_GP0 = 0xe100040au; /* Texpage: 16-bit direct at (640,0) = page X=10, bit 8..7 = 2 (15-bit) */
    GPU_GP0 = 0xe2000000u;
    GPU_GP0 = 0xe3000000u; /* Draw top-left (0,0) */
    GPU_GP0 = 0xe4000000u | ((SCR_H - 1u) << 10) | (SCR_W - 1u);
    GPU_GP0 = 0xe5000000u; /* Draw offset (0,0) */
    GPU_GP0 = 0xe6000000u; /* Mask bits off */
}

static void gpu_fill_rect(int x, int y, int w, int h, uint32_t col) {
    if (w <= 0 || h <= 0) return;
    gpu_wait_cmd();
    GPU_GP0 = 0x60000000u | (col & 0x00ffffffu);
    GPU_GP0 = ((uint32_t)(uint16_t)y << 16) | (uint32_t)(uint16_t)x;
    GPU_GP0 = ((uint32_t)(uint16_t)h << 16) | (uint32_t)(uint16_t)w;
}

static void gpu_frame_rect(int x, int y, int w, int h, uint32_t col) {
    gpu_fill_rect(x, y, w, 1, col);
    gpu_fill_rect(x, y + h - 1, w, 1, col);
    gpu_fill_rect(x, y, 1, h, col);
    gpu_fill_rect(x + w - 1, y, 1, h, col);
}

/* Upload 8x8 white-on-black 15-bit font texture atlas (128x48 pixels) to VRAM (640,0). */
static void gpu_upload_font(void) {
    static uint16_t atlas[48 * 128];
    uint16_t fg = pack_bgr555(255, 255, 255);
    for (int i = 0; i < 48 * 128; i++) atlas[i] = 0; /* 0x0000 = transparent in PS1 textured sprite */
    for (int ch = 0; ch < 95; ch++) {
        int gx = (ch & 15) * 8;
        int gy = (ch >> 4) * 8;
        for (int row = 0; row < 8; row++) {
            uint8_t bits = k_font8x8[ch][row];
            for (int col = 0; col < 8; col++) {
                if (bits & (0x80u >> col)) {
                    atlas[(gy + row) * 128 + (gx + col)] = fg;
                }
            }
        }
    }
    gpu_wait_cmd();
    GPU_GP0 = 0xa0000000u;
    GPU_GP0 = ((uint32_t)FONT_VRAM_Y << 16) | (uint32_t)FONT_VRAM_X;
    GPU_GP0 = (48u << 16) | 128u;
    const uint32_t *words = (const uint32_t *)atlas;
    for (int i = 0; i < (48 * 128) / 2; i++) {
        GPU_GP0 = words[i];
    }
    GPU_GP0 = 0x01000000u; /* Flush texture cache */
    /* Select 15-bit direct texture page at X=640 (page 10), Y=0: bits 3..0 = 10, bits 8..7 = 2 -> 0x10a */
    GPU_GP0 = 0xe100010au;
}

static void gpu_draw_char(int x, int y, char c, uint32_t tint) {
    if (c < 0x20 || c > 0x7e) c = ' ';
    int idx = (int)c - 0x20;
    uint8_t u = (uint8_t)((idx & 15) * 8);
    uint8_t v = (uint8_t)((idx >> 4) * 8);
    /* GP0(74h): modulated 8x8 textured sprite (0x808080 = full brightness, tint scales color) */
    uint8_t r = (uint8_t)(((tint & 0xffu) + 1u) >> 1);
    uint8_t g = (uint8_t)((((tint >> 8) & 0xffu) + 1u) >> 1);
    uint8_t b = (uint8_t)((((tint >> 16) & 0xffu) + 1u) >> 1);
    gpu_wait_cmd();
    GPU_GP0 = 0x74000000u | gpu_rgb(r, g, b);
    GPU_GP0 = ((uint32_t)(uint16_t)y << 16) | (uint32_t)(uint16_t)x;
    GPU_GP0 = ((uint32_t)v << 8) | (uint32_t)u;
}

static void gpu_draw_text(int x, int y, const char *s, uint32_t tint) {
    while (*s) {
        gpu_draw_char(x, y, *s++, tint);
        x += 8;
    }
}

static void gpu_draw_uint2(int x, int y, unsigned v, uint32_t tint) {
    char buf[3];
    buf[0] = (char)('0' + ((v / 10u) % 10u));
    buf[1] = (char)('0' + (v % 10u));
    buf[2] = '\0';
    gpu_draw_text(x, y, buf, tint);
}

static void wait_vblank(void) {
    I_STAT = ~IRQ_VBLANK;
    for (unsigned t = 0; t < 300000; t++) {
        if (I_STAT & IRQ_VBLANK) {
            I_STAT = ~IRQ_VBLANK;
            return;
        }
    }
}

static void shell_cleanup_for_game(void) {
    /* Ensure GPU idle, DMA off, SIO0 reset, CD-ROM cleanly initialized & IRQs masked before game boot */
    gpu_wait_cmd();
    for (int c = 0; c < 7; c++) {
        for (unsigned t = 0; t < 100000; t++) {
            if ((DMA_CHCR(c) & 0x01000000u) == 0) break;
        }
    }
    GPU_GP1 = 0x04000000u; /* GPU DMA off */
    GPU_GP1 = 0x03000000u; /* Display on */
    DMA_DICR = DMA_DICR & 0x00bf0000u;
    SIO0_CTRL = 0x0040;    /* Reset SIO0 */
    cd_reset_irqs();
    /* Issue CD-ROM Init (0x0A) and drain INT3 + INT2 so drive mode/state matches cold boot,
       then mask CD-ROM IRQ enables (CD_REG2 = 0) and restore index register bank 0 (CD_REG0 = 0). */
    CD_REG0 = 0;
    CD_REG1 = 0x0a;
    for (int phase = 0; phase < 2; phase++) {
        for (unsigned t = 0; t < 250000; t++) {
            CD_REG0 = 1;
            if (CD_REG3 & 0x07) {
                while (CD_REG0 & 0x20) (void)CD_REG1;
                CD_REG0 = 1;
                CD_REG3 = 0x07;
                busy_wait(40);
                break;
            }
        }
    }
    CD_REG0 = 1;
    CD_REG2 = 0x00;
    CD_REG0 = 0;
    I_STAT = 0;
}

enum ShellScreen {
    SCR_HUB = 0,
    SCR_MEMCARD = 1,
    SCR_CDPLAYER = 2
};

int shell_main(void) {
    sio0_init();

    /* 1. Fast-Boot Probe: check Pad 1 SELECT and CD-ROM GetID. */
    uint16_t init_pad = pad_read(0);
    int force_menu = (init_pad & PAD_SELECT) != 0;

    struct DiscInfo disc;
    cd_probe_disc(&disc);
    gpu_configure_region(disc.region);

    /* Fast-boot directly into game when a valid game disc is seated and SELECT is not held! */
    if (!force_menu && disc.kind == DISC_GAME) {
        shell_cleanup_for_game();
        return 0;
    }

    /* 2. Interactive Clean-Room Nostalgia System Shell (No Disc / Lid Open / Audio CD / SELECT) */
    gpu_upload_font();
    GPU_GP1 = 0x03000000u; /* Display ON */

    int screen = (disc.kind == DISC_AUDIO) ? SCR_CDPLAYER : SCR_HUB;
    int hub_sel = 0; /* 0 = MemCard, 1 = CD Player, 2 = Boot Disc */
    int mc_port = 0;
    int mc_sel = 0;
    int mc_confirm = 0; /* 1 = delete, 2 = format */
    struct McSlotInfo mc_info;
    mc_scan_slot(mc_port, &mc_info);

    uint8_t cd_track = disc.first_track ? disc.first_track : 1;
    int cd_playing = 0;
    uint8_t loc_tr = 1, loc_mm = 0, loc_ss = 0;

    uint16_t prev_pad = init_pad;
    unsigned frame = 0;
    int draw_buf = 0;

    const uint32_t col_bg     = gpu_rgb(10, 18, 30);
    const uint32_t col_panel  = gpu_rgb(18, 32, 52);
    const uint32_t col_hi     = gpu_rgb(28, 66, 98);
    const uint32_t col_border = gpu_rgb(56, 152, 200);
    const uint32_t col_cyan   = gpu_rgb(112, 232, 255);
    const uint32_t col_white  = gpu_rgb(248, 252, 255);
    const uint32_t col_dim    = gpu_rgb(148, 176, 198);
    const uint32_t col_amber  = gpu_rgb(255, 200, 96);
    const uint32_t col_green  = gpu_rgb(112, 240, 152);
    const uint32_t col_red    = gpu_rgb(255, 112, 112);

    while (1) {
        wait_vblank();
        frame++;

        /* Double-buffer swap: display the finished buffer, draw into the hidden one */
        int disp_y = draw_buf ? 240 : 0;
        int draw_y = draw_buf ? 0 : 240;
        GPU_GP1 = 0x05000000u | ((uint32_t)disp_y << 10);
        gpu_wait_cmd();
        GPU_GP0 = 0xe3000000u | ((uint32_t)draw_y << 10);
        GPU_GP0 = 0xe4000000u | ((uint32_t)(draw_y + SCR_H - 1) << 10) | (SCR_W - 1u);
        GPU_GP0 = 0xe5000000u | ((uint32_t)draw_y << 11);
        GPU_GP0 = 0xe100010au; /* Restore font texture page */

        uint16_t pad = pad_read(0);
        uint16_t pressed = (uint16_t)(pad & ~prev_pad);
        prev_pad = pad;

        /* Periodically re-probe CD-ROM when on Hub (every ~30 frames) for hot-insert boot */
        if (screen == SCR_HUB && (frame % 30u) == 0) {
            int prev_kind = disc.kind;
            cd_probe_disc(&disc);
            if (disc.kind == DISC_GAME && prev_kind != DISC_GAME && !force_menu) {
                gpu_configure_region(disc.region);
                shell_cleanup_for_game();
                return 0;
            }
        }
        if (screen == SCR_CDPLAYER && cd_playing && (frame % 15u) == 0) {
            (void)cd_getlocp(&loc_tr, &loc_mm, &loc_ss);
        }

        /* Background + header bar */
        gpu_fill_rect(0, 0, SCR_W, SCR_H, col_bg);
        gpu_fill_rect(0, 0, SCR_W, 28, col_panel);
        gpu_fill_rect(0, 28, SCR_W, 2, col_border);
        gpu_draw_text(12, 10, "NOSTALGIA SYSTEM BIOS 3.0", col_cyan);

        const char *reg_str = (disc.region == 'E') ? "PAL 50" : ((disc.region == 'J') ? "NTSC-J" : "NTSC-U");
        gpu_draw_text(256, 10, reg_str, col_amber);

        if (screen == SCR_HUB) {
            if (pressed & PAD_UP)   hub_sel = (hub_sel + 2) % 3;
            if (pressed & PAD_DOWN) hub_sel = (hub_sel + 1) % 3;
            if (pressed & (PAD_CROSS | PAD_START)) {
                if (hub_sel == 0) {
                    mc_scan_slot(mc_port, &mc_info);
                    mc_confirm = 0;
                    screen = SCR_MEMCARD;
                } else if (hub_sel == 1) {
                    cd_read_toc_info(&disc);
                    cd_track = disc.first_track ? disc.first_track : 1;
                    screen = SCR_CDPLAYER;
                } else if (hub_sel == 2) {
                    cd_probe_disc(&disc);
                    if (disc.kind == DISC_GAME) {
                        gpu_configure_region(disc.region);
                        shell_cleanup_for_game();
                        return 0;
                    }
                }
            }

            /* Status banner */
            gpu_fill_rect(16, 40, 288, 36, col_panel);
            gpu_frame_rect(16, 40, 288, 36, col_border);
            gpu_draw_text(26, 48, "DISC:", col_dim);
            const char *st_text = "NO DISC INSERTED";
            uint32_t st_col = col_amber;
            if (disc.kind == DISC_LID_OPEN)       { st_text = "CD LID OPEN"; st_col = col_amber; }
            else if (disc.kind == DISC_AUDIO)     { st_text = "AUDIO CD READY"; st_col = col_green; }
            else if (disc.kind == DISC_GAME)      { st_text = "GAME DISC READY"; st_col = col_green; }
            else if (disc.kind == DISC_UNREADABLE){ st_text = "UNREADABLE DISC"; st_col = col_red; }
            gpu_draw_text(74, 48, st_text, st_col);
            gpu_draw_text(26, 60, "LICENSE:", col_dim);
            gpu_draw_text(98, 60, disc.license, col_white);

            /* Menu cards */
            const char *items[3] = {
                "MEMORY CARD MANAGER",
                "CD-DA AUDIO PLAYER",
                "BOOT OPTICAL DISC"
            };
            const char *descs[3] = {
                "INSPECT, DELETE & FORMAT CARDS",
                "PLAY REDBOOK AUDIO VIA SPU",
                "FAST-BOOT SEATED GAME DISC"
            };
            for (int i = 0; i < 3; i++) {
                int y = 88 + i * 42;
                int sel = (hub_sel == i);
                gpu_fill_rect(16, y, 288, 34, sel ? col_hi : col_panel);
                gpu_frame_rect(16, y, 288, 34, sel ? col_cyan : col_border);
                gpu_draw_text(28, y + 6, sel ? ">" : " ", col_cyan);
                gpu_draw_text(40, y + 6, items[i], sel ? col_white : col_dim);
                gpu_draw_text(40, y + 19, descs[i], col_dim);
            }

            gpu_draw_text(16, 222, "UP/DN:SELECT  X:OPEN  CLEAN-ROOM MIT", col_dim);
        } else if (screen == SCR_MEMCARD) {
            if (pressed & PAD_CIRCLE) {
                if (mc_confirm) mc_confirm = 0;
                else screen = SCR_HUB;
            } else if (pressed & (PAD_L1 | PAD_R1 | PAD_LEFT | PAD_RIGHT)) {
                mc_port ^= 1;
                mc_sel = 0;
                mc_confirm = 0;
                mc_scan_slot(mc_port, &mc_info);
            } else if (pressed & PAD_UP) {
                mc_sel = (mc_sel + 14) % 15;
                mc_confirm = 0;
            } else if (pressed & PAD_DOWN) {
                mc_sel = (mc_sel + 1) % 15;
                mc_confirm = 0;
            } else if (pressed & PAD_TRIANGLE) {
                if (mc_info.present && mc_info.formatted && mc_info.state[mc_sel] == 1) {
                    mc_confirm = 1;
                }
            } else if (pressed & PAD_SQUARE) {
                if (mc_info.present) mc_confirm = 2;
            } else if (pressed & PAD_CROSS) {
                if (mc_confirm == 1) {
                    (void)mc_delete_slot(mc_port, mc_sel);
                    mc_scan_slot(mc_port, &mc_info);
                    mc_confirm = 0;
                } else if (mc_confirm == 2) {
                    (void)mc_format_slot(mc_port);
                    mc_scan_slot(mc_port, &mc_info);
                    mc_confirm = 0;
                }
            }

            gpu_draw_text(16, 36, mc_port ? "MEMORY CARD SLOT 2" : "MEMORY CARD SLOT 1", col_white);
            gpu_draw_text(204, 36, "L1/R1:SWITCH", col_dim);

            gpu_fill_rect(16, 48, 288, 152, col_panel);
            gpu_frame_rect(16, 48, 288, 152, col_border);

            if (!mc_info.present) {
                gpu_draw_text(88, 114, "NO MEMORY CARD", col_amber);
            } else if (!mc_info.formatted) {
                gpu_draw_text(64, 108, "UNFORMATTED MEMORY CARD", col_amber);
                gpu_draw_text(68, 124, "PRESS SQUARE TO FORMAT", col_cyan);
            } else {
                /* Show 15 blocks in a 10-row scrolling viewport */
                int top = mc_sel - 4;
                if (top < 0) top = 0;
                if (top > 5) top = 5;
                for (int row = 0; row < 10; row++) {
                    int b = top + row;
                    int ry = 54 + row * 14;
                    if (b == mc_sel) {
                        gpu_fill_rect(20, ry - 1, 280, 12, col_hi);
                    }
                    gpu_draw_uint2(24, ry + 1, (unsigned)(b + 1), (b == mc_sel) ? col_cyan : col_dim);
                    gpu_draw_text(44, ry + 1, ":", col_dim);
                    if (mc_info.state[b] == 0) {
                        gpu_draw_text(56, ry + 1, "FREE BLOCK", col_dim);
                    } else if (mc_info.state[b] == 1) {
                        gpu_draw_text(56, ry + 1, mc_info.title[b][0] ? mc_info.title[b] : "SAVE DATA", col_white);
                        gpu_draw_uint2(268, ry + 1, mc_info.block_size[b], col_green);
                        gpu_draw_text(286, ry + 1, "B", col_dim);
                    } else {
                        gpu_draw_text(56, ry + 1, "<LINKED BLOCK>", col_dim);
                    }
                }
            }

            if (mc_confirm == 1) {
                gpu_fill_rect(36, 204, 248, 14, col_red);
                gpu_draw_text(44, 207, "DELETE BLOCK? X:YES  O:CANCEL", col_white);
            } else if (mc_confirm == 2) {
                gpu_fill_rect(36, 204, 248, 14, col_red);
                gpu_draw_text(44, 207, "FORMAT CARD?  X:YES  O:CANCEL", col_white);
            } else {
                gpu_draw_text(16, 206, "USED:", col_dim);
                gpu_draw_uint2(60, 206, (unsigned)mc_info.used_blocks, col_cyan);
                gpu_draw_text(78, 206, "/15  TRI:DEL SQ:FMT O:BACK", col_dim);
            }
        } else {
            /* SCR_CDPLAYER */
            if (pressed & PAD_CIRCLE) {
                if (cd_playing) { cd_stop(); cd_playing = 0; }
                screen = SCR_HUB;
            } else if (pressed & (PAD_LEFT | PAD_L1)) {
                if (cd_track > disc.first_track) cd_track--;
                if (cd_playing) cd_play_track(cd_track);
            } else if (pressed & (PAD_RIGHT | PAD_R1)) {
                if (cd_track < disc.last_track) cd_track++;
                if (cd_playing) cd_play_track(cd_track);
            } else if (pressed & (PAD_CROSS | PAD_START)) {
                if (!cd_playing) {
                    cd_play_track(cd_track);
                    cd_playing = 1;
                } else {
                    cd_pause();
                    cd_playing = 0;
                }
            } else if (pressed & PAD_SQUARE) {
                cd_stop();
                cd_playing = 0;
                loc_mm = 0;
                loc_ss = 0;
            }

            gpu_fill_rect(16, 44, 288, 146, col_panel);
            gpu_frame_rect(16, 44, 288, 146, col_border);
            gpu_draw_text(28, 56, "CD-DA AUDIO PLAYER", col_white);
            gpu_draw_text(28, 76, "TRACK:", col_dim);
            gpu_draw_uint2(84, 76, cd_track, col_cyan);
            gpu_draw_text(104, 76, "/", col_dim);
            gpu_draw_uint2(116, 76, disc.last_track, col_white);

            gpu_draw_text(28, 94, "STATE:", col_dim);
            gpu_draw_text(84, 94, cd_playing ? "PLAYING" : "STOPPED", cd_playing ? col_green : col_amber);

            gpu_draw_text(28, 112, "TIME :", col_dim);
            gpu_draw_uint2(84, 112, loc_mm, col_white);
            gpu_draw_text(100, 112, ":", col_white);
            gpu_draw_uint2(108, 112, loc_ss, col_white);

            /* Animated audio level bars */
            for (int b = 0; b < 16; b++) {
                int h = cd_playing ? (8 + (((frame * 5 + (unsigned)b * 13u) ^ ((unsigned)b * 7u)) % 36)) : 4;
                int bx = 28 + b * 16;
                gpu_fill_rect(bx, 178 - h, 11, h, cd_playing ? col_cyan : col_hi);
            }

            gpu_draw_text(16, 206, "L/R:TRACK  X:PLAY/PAUSE  SQ:STOP O:BACK", col_dim);
        }

        draw_buf ^= 1;
    }
    return 0;
}
