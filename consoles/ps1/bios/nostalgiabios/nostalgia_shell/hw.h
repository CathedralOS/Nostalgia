/*
 * Clean-room NostalgiaBIOS System Shell — PlayStation 1 hardware definitions
 * Based solely on public PSX-SPX hardware documentation.
 * License: MIT (CathedralOS/Nostalgia)
 */
#ifndef NOSTALGIA_SHELL_HW_H
#define NOSTALGIA_SHELL_HW_H

#include <stdint.h>

#define REG32(addr) (*(volatile uint32_t *)(addr))
#define REG16(addr) (*(volatile uint16_t *)(addr))
#define REG8(addr)  (*(volatile uint8_t  *)(addr))

/* Interrupt controller */
#define I_STAT REG32(0x1f801070)
#define I_MASK REG32(0x1f801074)
#define IRQ_VBLANK (1u << 0)
#define IRQ_CDROM  (1u << 2)
#define IRQ_SIO0   (1u << 7)

/* DMA */
#define DMA_DPCR REG32(0x1f8010f0)
#define DMA_DICR REG32(0x1f8010f4)
#define DMA_CHCR(ch) REG32(0x1f801088 + (ch) * 0x10)

/* GPU */
#define GPU_GP0 REG32(0x1f801810)
#define GPU_GP1 REG32(0x1f801814)

/* CD-ROM */
#define CD_REG0 REG8(0x1f801800)
#define CD_REG1 REG8(0x1f801801)
#define CD_REG2 REG8(0x1f801802)
#define CD_REG3 REG8(0x1f801803)

/* SIO0 (Controllers & Memory Cards) */
#define SIO0_DATA REG8(0x1f801040)
#define SIO0_STAT REG16(0x1f801044)
#define SIO0_MODE REG16(0x1f801048)
#define SIO0_CTRL REG16(0x1f80104a)
#define SIO0_BAUD REG16(0x1f80104e)

/* SPU */
#define SPU_MAIN_VOL_L REG16(0x1f801d80)
#define SPU_MAIN_VOL_R REG16(0x1f801d82)
#define SPU_CNT        REG16(0x1f801daa)
#define SPU_CD_VOL_L   REG16(0x1f801db0)
#define SPU_CD_VOL_R   REG16(0x1f801db2)

/* Pad button masks (active-high after inverting PS1 active-low bits) */
#define PAD_SELECT   (1u << 0)
#define PAD_START    (1u << 3)
#define PAD_UP       (1u << 4)
#define PAD_RIGHT    (1u << 5)
#define PAD_DOWN     (1u << 6)
#define PAD_LEFT     (1u << 7)
#define PAD_L2       (1u << 8)
#define PAD_R2       (1u << 9)
#define PAD_L1       (1u << 10)
#define PAD_R1       (1u << 11)
#define PAD_TRIANGLE (1u << 12)
#define PAD_CIRCLE   (1u << 13)
#define PAD_CROSS    (1u << 14)
#define PAD_SQUARE   (1u << 15)

/* Disc probe result */
enum DiscKind {
    DISC_NONE = 0,
    DISC_LID_OPEN = 1,
    DISC_AUDIO = 2,
    DISC_GAME = 3,
    DISC_UNREADABLE = 4
};

struct DiscInfo {
    int kind;
    char region; /* 'A' = NTSC-U, 'E' = PAL, 'J' = NTSC-J */
    uint8_t first_track;
    uint8_t last_track;
    char license[5];
};

struct McSlotInfo {
    int present;
    int formatted;
    int used_blocks;
    uint8_t state[15];      /* 0=free, 1=head, 2=link */
    char title[15][22];     /* ASCII product/title preview */
    uint8_t block_size[15]; /* 1..15 */
};

/* CD-ROM helpers (cdrom.c) */
void cd_probe_disc(struct DiscInfo *out);
void cd_read_toc_info(struct DiscInfo *info);
int  cd_get_track_msf(uint8_t track, uint8_t *m, uint8_t *s);
void cd_play_track(uint8_t track);
void cd_pause(void);
void cd_stop(void);
int  cd_getlocp(uint8_t *track, uint8_t *mm, uint8_t *ss);
void cd_reset_irqs(void);

/* SIO0 helpers (sio0.c) */
void     sio0_init(void);
uint16_t pad_read(int port);
int      mc_scan_slot(int port, struct McSlotInfo *out);
int      mc_format_slot(int port);
int      mc_delete_slot(int port, int block_idx);

/* Small busy delay */
static inline void busy_wait(unsigned loops) {
    for (volatile unsigned i = 0; i < loops; i++) {
        __asm__ volatile("");
    }
}

#endif
