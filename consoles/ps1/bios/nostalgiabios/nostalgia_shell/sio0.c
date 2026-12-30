/*
 * Clean-room NostalgiaBIOS System Shell — SIO0 Controller & Memory Card Driver
 * Implements documented PS1 SIO0 serial protocol for Pad 1/2 and Slot 1/2 Memory Cards.
 * License: MIT (CathedralOS/Nostalgia)
 */
#include "hw.h"

void sio0_init(void) {
    SIO0_CTRL = 0x0040; /* reset */
    busy_wait(40);
    SIO0_MODE = 0x000d; /* 8-bit, no parity, 1 stop, MUL1 */
    SIO0_BAUD = 0x0088; /* 250 kHz */
    SIO0_CTRL = 0x0000;
}

static int sio0_xfer(uint8_t tx, uint8_t *rx, int wait_ack) {
    /* Clear stale RX bytes */
    while (SIO0_STAT & 0x0002) {
        (void)SIO0_DATA;
    }
    /* Wait TX ready */
    for (unsigned t = 0; t < 4000; t++) {
        if (SIO0_STAT & 0x0001) break;
    }
    SIO0_CTRL |= 0x0010; /* ack IRQ */
    SIO0_DATA = tx;
    /* Wait RX not empty */
    int got = 0;
    for (unsigned t = 0; t < 8000; t++) {
        if (SIO0_STAT & 0x0002) {
            *rx = SIO0_DATA;
            got = 1;
            break;
        }
    }
    if (!got) {
        *rx = 0xff;
        return 0;
    }
    if (!wait_ack) return 1;
    /* Wait /ACK pulse (STAT bit 7) or IRQ flag (STAT bit 9) */
    for (unsigned t = 0; t < 6000; t++) {
        uint16_t st = SIO0_STAT;
        if (st & 0x0280) {
            busy_wait(12);
            return 1;
        }
    }
    return 0;
}

static void sio0_select(int port) {
    uint16_t sel = port ? 0x2000 : 0x0000;
    SIO0_CTRL = (uint16_t)(sel | 0x1003); /* TXEN | DTR | RXEN | IRQ10 */
    busy_wait(60);
}

static void sio0_deselect(void) {
    SIO0_CTRL = 0x0000;
    busy_wait(60);
}

uint16_t pad_read(int port) {
    uint8_t b0 = 0xff, id = 0xff, z = 0xff, lo = 0xff, hi = 0xff;
    sio0_select(port);
    if (!sio0_xfer(0x01, &b0, 1)) { sio0_deselect(); return 0; }
    if (!sio0_xfer(0x42, &id, 1)) { sio0_deselect(); return 0; }
    if (!sio0_xfer(0x00, &z,  1)) { sio0_deselect(); return 0; }
    if (!sio0_xfer(0x00, &lo, 1)) { sio0_deselect(); return 0; }
    (void)sio0_xfer(0x00, &hi, 0);
    sio0_deselect();
    if (z != 0x5a) return 0;
    uint16_t raw = (uint16_t)((uint16_t)lo | ((uint16_t)hi << 8));
    return (uint16_t)(~raw);
}

static int mc_read_sector(int port, uint16_t sector, uint8_t buf[128]) {
    uint8_t rx = 0xff;
    uint8_t msb = (uint8_t)(sector >> 8);
    uint8_t lsb = (uint8_t)(sector & 0xff);
    sio0_select(port);
    if (!sio0_xfer(0x81, &rx, 1)) goto fail;
    if (!sio0_xfer(0x52, &rx, 1)) goto fail; /* Read command */
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ID1 0x5A */
    if (rx != 0x5a) goto fail;
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ID2 0x5D */
    if (rx != 0x5d) goto fail;
    if (!sio0_xfer(msb,  &rx, 1)) goto fail;
    if (!sio0_xfer(lsb,  &rx, 1)) goto fail;
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ACK1 0x5C */
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ACK2 0x5D */
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* confirmed MSB */
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* confirmed LSB */

    uint8_t xsum = (uint8_t)(msb ^ lsb);
    for (int i = 0; i < 128; i++) {
        if (!sio0_xfer(0x00, &buf[i], 1)) goto fail;
        xsum ^= buf[i];
    }
    uint8_t card_xsum = 0, end_byte = 0;
    if (!sio0_xfer(0x00, &card_xsum, 1)) goto fail;
    (void)sio0_xfer(0x00, &end_byte, 0);
    sio0_deselect();
    return (end_byte == 0x47 && card_xsum == xsum) ? 1 : 0;
fail:
    sio0_deselect();
    return 0;
}

static int mc_write_sector(int port, uint16_t sector, const uint8_t buf[128]) {
    uint8_t rx = 0xff;
    uint8_t msb = (uint8_t)(sector >> 8);
    uint8_t lsb = (uint8_t)(sector & 0xff);
    sio0_select(port);
    if (!sio0_xfer(0x81, &rx, 1)) goto fail;
    if (!sio0_xfer(0x57, &rx, 1)) goto fail; /* Write command */
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ID1 0x5A */
    if (rx != 0x5a) goto fail;
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ID2 0x5D */
    if (rx != 0x5d) goto fail;
    if (!sio0_xfer(msb,  &rx, 1)) goto fail;
    if (!sio0_xfer(lsb,  &rx, 1)) goto fail;

    uint8_t xsum = (uint8_t)(msb ^ lsb);
    for (int i = 0; i < 128; i++) {
        if (!sio0_xfer(buf[i], &rx, 1)) goto fail;
        xsum ^= buf[i];
    }
    if (!sio0_xfer(xsum, &rx, 1)) goto fail;
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ACK1 0x5C */
    if (!sio0_xfer(0x00, &rx, 1)) goto fail; /* ACK2 0x5D */
    uint8_t end_byte = 0;
    (void)sio0_xfer(0x00, &end_byte, 0);
    sio0_deselect();
    return (end_byte == 0x47) ? 1 : 0;
fail:
    sio0_deselect();
    return 0;
}

static void xor_finalize(uint8_t frame[128]) {
    uint8_t x = 0;
    for (int i = 0; i < 127; i++) x ^= frame[i];
    frame[127] = x;
}

int mc_scan_slot(int port, struct McSlotInfo *out) {
    uint8_t hdr[128];
    out->present = 0;
    out->formatted = 0;
    out->used_blocks = 0;
    for (int i = 0; i < 15; i++) {
        out->state[i] = 0;
        out->block_size[i] = 0;
        out->title[i][0] = '\0';
    }

    if (!mc_read_sector(port, 0, hdr)) return 0;
    out->present = 1;
    if (hdr[0] != 'M' || hdr[1] != 'C') return 1;
    out->formatted = 1;

    uint8_t dir[128];
    for (int i = 0; i < 15; i++) {
        if (!mc_read_sector(port, (uint16_t)(i + 1), dir)) continue;
        uint8_t st = dir[0];
        if (st == 0x51) {
            out->state[i] = 1;
            out->used_blocks++;
            uint32_t sz = (uint32_t)dir[4] | ((uint32_t)dir[5] << 8) | ((uint32_t)dir[6] << 16) | ((uint32_t)dir[7] << 24);
            uint8_t blks = (uint8_t)((sz + 8191u) / 8192u);
            if (blks < 1) blks = 1;
            if (blks > 15) blks = 15;
            out->block_size[i] = blks;
            /* Copy printable product filename from dir[0x0A..0x1D] */
            int k = 0;
            for (int c = 0; c < 20 && dir[0x0a + c] != 0; c++) {
                uint8_t ch = dir[0x0a + c];
                out->title[i][k++] = (ch >= 0x20 && ch <= 0x7e) ? (char)ch : '.';
            }
            out->title[i][k] = '\0';
        } else if (st == 0x52 || st == 0x53) {
            out->state[i] = 2;
            out->used_blocks++;
            out->title[i][0] = '<'; out->title[i][1] = 'L'; out->title[i][2] = 'I';
            out->title[i][3] = 'N'; out->title[i][4] = 'K'; out->title[i][5] = '>';
            out->title[i][6] = '\0';
        }
    }
    return 1;
}

int mc_format_slot(int port) {
    uint8_t frame[128];
    for (int i = 0; i < 128; i++) frame[i] = 0;
    frame[0] = 'M';
    frame[1] = 'C';
    xor_finalize(frame);
    if (!mc_write_sector(port, 0, frame)) return 0;

    /* Clear directory frames 1..15 as unallocated (0xA0) */
    for (int i = 0; i < 128; i++) frame[i] = 0;
    frame[0] = 0xa0;
    frame[8] = 0xff;
    frame[9] = 0xff;
    xor_finalize(frame);
    for (uint16_t s = 1; s <= 15; s++) {
        if (!mc_write_sector(port, s, frame)) return 0;
    }

    /* Broken sector list frames 16..35: 0xFFFFFFFF */
    for (int i = 0; i < 128; i++) frame[i] = 0;
    frame[0] = 0xff; frame[1] = 0xff; frame[2] = 0xff; frame[3] = 0xff;
    frame[8] = 0xff; frame[9] = 0xff;
    xor_finalize(frame);
    for (uint16_t s = 16; s <= 35; s++) {
        (void)mc_write_sector(port, s, frame);
    }
    return 1;
}

int mc_delete_slot(int port, int block_idx) {
    if (block_idx < 0 || block_idx >= 15) return 0;
    uint8_t dir[128];
    int cur = block_idx;
    for (int guard = 0; guard < 15 && cur >= 0 && cur < 15; guard++) {
        if (!mc_read_sector(port, (uint16_t)(cur + 1), dir)) break;
        if (dir[0] != 0x51 && dir[0] != 0x52 && dir[0] != 0x53) break;
        uint16_t next = (uint16_t)dir[8] | ((uint16_t)dir[9] << 8);
        dir[0] = (dir[0] == 0x51) ? 0xa1 : (dir[0] == 0x52 ? 0xa2 : 0xa3);
        xor_finalize(dir);
        if (!mc_write_sector(port, (uint16_t)(cur + 1), dir)) return 0;
        if (next == 0xffff || next >= 15) break;
        cur = (int)next;
    }
    return 1;
}
