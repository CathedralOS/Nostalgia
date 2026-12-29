// Bind the simulator's internal pin and node names. Program bytes,
// pin stimulus and expected bus observations live in the Omega probe.
#include <stdint.h>
#include <string.h>
#include "perfect6502.c"

static void *chip;

void cpu_open(uint64_t bytes) {
    memcpy(memory, (const void *)(uintptr_t)bytes, sizeof memory);
    chip = initAndResetChip();
}

uint64_t cpu_cycle(uint32_t control) {
    setNode(chip, nmi, !(control & 1));
    setNode(chip, irq, !(control & 2));
    setNode(chip, res, !(control & 4));
    setNode(chip, rdy, !(control & 8));
    recalcNodeList(chip);
    step(chip);
    step(chip);
    return readAddressBus(chip) | ((uint64_t)readRW(chip) << 16) |
           ((uint64_t)isNodeHigh(chip, 539) << 17) | // SYNC
           ((uint64_t)readX(chip) << 24) | ((uint64_t)readPC(chip) << 32);
}

void cpu_close(void) {
    destroyChip(chip);
}
