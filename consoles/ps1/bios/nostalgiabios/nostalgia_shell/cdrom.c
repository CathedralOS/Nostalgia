/*
 * Clean-room NostalgiaBIOS System Shell — CD-ROM Hardware Probing & CD-DA Player
 * License: MIT (CathedralOS/Nostalgia)
 */
#include "hw.h"

void cd_reset_irqs(void) {
    CD_REG0 = 1;
    CD_REG3 = 0x1f;
    CD_REG0 = 1;
    CD_REG3 = 0x40; /* clear parameter FIFO */
    busy_wait(40);
}

static uint8_t bcd_to_bin(uint8_t b) {
    return (uint8_t)(((b >> 4) * 10u) + (b & 0x0fu));
}

static uint8_t bin_to_bcd(uint8_t v) {
    return (uint8_t)(((v / 10u) << 4) | (v % 10u));
}

/* Wait for one CD-ROM interrupt (returns 1..5 or 0 on timeout) and read response bytes. */
static int cd_wait_irq(uint8_t *resp, int max_resp, int *out_len) {
    for (unsigned t = 0; t < 250000; t++) {
        CD_REG0 = 1;
        uint8_t flags = CD_REG3 & 0x07;
        if (flags != 0) {
            int n = 0;
            while ((CD_REG0 & 0x20) != 0) {
                uint8_t b = CD_REG1;
                if (resp && n < max_resp) resp[n] = b;
                n++;
            }
            if (out_len) *out_len = n;
            CD_REG0 = 1;
            CD_REG3 = 0x07; /* ack INT1..5 */
            busy_wait(20);
            return (int)flags;
        }
    }
    if (out_len) *out_len = 0;
    return 0;
}

static int cd_send(uint8_t cmd, const uint8_t *params, int nparams, uint8_t *r1, int max_r1, int *len1) {
    /* Wait not busy */
    for (unsigned t = 0; t < 100000; t++) {
        if ((CD_REG0 & 0x80) == 0) break;
    }
    /* Clear pending IRQs & param FIFO */
    CD_REG0 = 1;
    CD_REG3 = 0x1f;
    CD_REG0 = 1;
    CD_REG3 = 0x40;
    /* Disable IRQ2 delivery to CPU while polling directly */
    CD_REG0 = 1;
    CD_REG2 = 0x1f;

    CD_REG0 = 0;
    for (int i = 0; i < nparams; i++) {
        CD_REG2 = params[i];
    }
    CD_REG1 = cmd;
    return cd_wait_irq(r1, max_r1, len1);
}

void cd_probe_disc(struct DiscInfo *out) {
    out->kind = DISC_NONE;
    out->region = 'A';
    out->first_track = 1;
    out->last_track = 1;
    out->license[0] = 'N';
    out->license[1] = 'O';
    out->license[2] = 'N';
    out->license[3] = 'E';
    out->license[4] = '\0';

    /* Honor host-provided region byte if already set ('A'/'E'/'J'). */
    char rom_reg = *(volatile const char *)0xbfc7ff52;
    if (rom_reg == 'A' || rom_reg == 'E' || rom_reg == 'J') {
        out->region = rom_reg;
    }

    uint8_t resp[16];
    int rlen = 0;

    /* Clear initial lid-open latch with up to two Getstat (0x01) polls. */
    uint8_t stat = 0;
    for (int attempt = 0; attempt < 2; attempt++) {
        int irq = cd_send(0x01, 0, 0, resp, 16, &rlen);
        if (irq == 3 && rlen >= 1) {
            stat = resp[0];
            if ((stat & 0x10) == 0) break;
        }
        busy_wait(1000);
    }
    if (stat & 0x10) {
        out->kind = DISC_LID_OPEN;
        return;
    }

    /* Issue GetID (0x1A): INT3 (ack) followed by INT2 (licensed) or INT5 (error/audio/no disc). */
    int irq1 = cd_send(0x1a, 0, 0, resp, 16, &rlen);
    if (irq1 != 3) {
        out->kind = DISC_NONE;
        return;
    }
    int irq2 = cd_wait_irq(resp, 16, &rlen);
    if (irq2 == 2 && rlen >= 8) {
        /* Valid licensed PlayStation disc */
        out->license[0] = (char)resp[4];
        out->license[1] = (char)resp[5];
        out->license[2] = (char)resp[6];
        out->license[3] = (char)resp[7];
        out->license[4] = '\0';
        if (resp[4] == 'S' && resp[5] == 'C' && resp[6] == 'E') {
            if (resp[7] == 'E') out->region = 'E';
            else if (resp[7] == 'I') out->region = 'J';
            else out->region = 'A';
        }
        if (resp[2] == 0x20) {
            out->kind = DISC_GAME;
        } else {
            out->kind = DISC_AUDIO;
            cd_read_toc_info(out);
        }
        return;
    }

    if (irq2 == 5 && rlen >= 2) {
        uint8_t id_stat = resp[0];
        uint8_t id_flag = resp[1];
        if (id_stat & 0x10) {
            out->kind = DISC_LID_OPEN;
        } else if (id_flag == 0x90) {
            out->kind = DISC_AUDIO;
            out->license[0] = 'C';
            out->license[1] = 'D';
            out->license[2] = 'D';
            out->license[3] = 'A';
            cd_read_toc_info(out);
        } else if (id_flag == 0x40 || (id_stat & 0x08)) {
            out->kind = DISC_NONE;
        } else {
            out->kind = DISC_UNREADABLE;
        }
        return;
    }

    out->kind = DISC_NONE;
}

void cd_read_toc_info(struct DiscInfo *info) {
    uint8_t resp[8];
    int rlen = 0;
    if (cd_send(0x13, 0, 0, resp, 8, &rlen) == 3 && rlen >= 3) {
        info->first_track = bcd_to_bin(resp[1]);
        info->last_track = bcd_to_bin(resp[2]);
        if (info->first_track < 1) info->first_track = 1;
        if (info->last_track < info->first_track) info->last_track = info->first_track;
        if (info->last_track > 99) info->last_track = 99;
    }
}

int cd_get_track_msf(uint8_t track, uint8_t *m, uint8_t *s) {
    uint8_t p = bin_to_bcd(track);
    uint8_t resp[8];
    int rlen = 0;
    if (cd_send(0x14, &p, 1, resp, 8, &rlen) == 3 && rlen >= 3) {
        *m = bcd_to_bin(resp[1]);
        *s = bcd_to_bin(resp[2]);
        return 1;
    }
    return 0;
}

void cd_play_track(uint8_t track) {
    uint8_t resp[8];
    int rlen = 0;
    /* Enable CD-DA audio output + SPU CD mix */
    SPU_MAIN_VOL_L = 0x3fff;
    SPU_MAIN_VOL_R = 0x3fff;
    SPU_CD_VOL_L = 0x7fff;
    SPU_CD_VOL_R = 0x7fff;
    SPU_CNT = 0xc001; /* SPU enable + unmute + CD audio enable */

    /* Setmode: 1x speed, CD-DA auto-pause off */
    uint8_t mode = 0x01;
    cd_send(0x0e, &mode, 1, resp, 8, &rlen);

    /* Demute */
    cd_send(0x0c, 0, 0, resp, 8, &rlen);

    /* Seek to track start via GetTD + Setloc, then Play */
    uint8_t mm = 0, ss = 2;
    if (cd_get_track_msf(track, &mm, &ss)) {
        uint8_t loc[3] = { bin_to_bcd(mm), bin_to_bcd(ss), 0x00 };
        cd_send(0x02, loc, 3, resp, 8, &rlen);
    }
    uint8_t p = bin_to_bcd(track);
    cd_send(0x03, &p, 1, resp, 8, &rlen);
}

void cd_pause(void) {
    uint8_t resp[8];
    int rlen = 0;
    if (cd_send(0x09, 0, 0, resp, 8, &rlen) == 3) {
        cd_wait_irq(resp, 8, &rlen);
    }
}

void cd_stop(void) {
    uint8_t resp[8];
    int rlen = 0;
    if (cd_send(0x08, 0, 0, resp, 8, &rlen) == 3) {
        cd_wait_irq(resp, 8, &rlen);
    }
}

int cd_getlocp(uint8_t *track, uint8_t *mm, uint8_t *ss) {
    uint8_t resp[10];
    int rlen = 0;
    if (cd_send(0x11, 0, 0, resp, 10, &rlen) == 3 && rlen >= 8) {
        *track = bcd_to_bin(resp[0]);
        *mm = bcd_to_bin(resp[2]);
        *ss = bcd_to_bin(resp[3]);
        return 1;
    }
    return 0;
}
