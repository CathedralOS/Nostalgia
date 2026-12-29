// C ABI for the optional PPUSim pin probe. Omega supplies all stimuli.
#include "pch.h"
using BaseLogic::TriState;
using namespace PPUSim;

static PPU *chip;
static bool mask_probe;
extern "C" void ppu_open(unsigned mode) {
    auto revision = (mode & 1) ? Revision::RP2C07_0 : Revision::RP2C02G;
    if (mode & 4) revision = Revision::RP2C04_0003;
    chip = new PPU(revision);
    chip->SetRAWOutput(true);
    mask_probe = (mode & 2) != 0;
    if (!mask_probe) chip->Dbg_RenderAlwaysEnabled(true);
}

extern "C" void ppu_seed(const uint8_t *palette, const uint8_t *oam) {
    chip->SetOamDecayBehavior(OAMDecayBehavior::Keep);
    // $10/$14/$18/$1c alias the backdrop cells. GameCom stores each once.
    for (size_t i = 0; i < 32; ++i)
        if ((i & 0x13) != 0x10) chip->Dbg_CRAMWriteByte(i, palette[i]);
    for (size_t i = 0; i < 256; ++i) chip->Dbg_OAMWriteByte(i, oam[i]);
}

extern "C" void ppu_secondary(const uint8_t *bytes) {
    for (size_t i = 0; i < 32; ++i) chip->Dbg_TempOAMWriteByte(i, bytes[i]);
}

extern "C" void ppu_oam(uint8_t *primary, uint8_t *secondary) {
    for (size_t i = 0; i < 256; ++i) primary[i] = chip->Dbg_OAMReadByte(i);
    for (size_t i = 0; i < 32; ++i) secondary[i] = chip->Dbg_TempOAMReadByte(i);
}

extern "C" uint64_t ppu_half(unsigned pins, unsigned memory) {
    TriState in[(int)InputPad::Max]{}, out[(int)OutputPad::Max]{};
    for (int i = 0; i < (int)InputPad::Max; ++i)
        in[i] = TriState((pins >> i) & 1);
    uint8_t ext = 0, data = pins >> 8, ad = memory, hi = 0;
    VideoOutSignal v{};
    chip->sim(in, out, &ext, &data, &ad, &hi, v);
    PPU_Interconnects w{};
    if (chip->GetHCounter() >= 310 || mask_probe) chip->GetDebugInfo_Wires(w);
    // H=338 is reserved by the prefetch test for the internal latch.
    // Elsewhere report the byte seen on the CPU pins.
    uint64_t rb = chip->GetHCounter() == 338
        ? chip->Dbg_ReadRegister(offsetof(PPU_Registers, ReadBuffer)) : data;
    uint64_t bg = (w.BGC[0] & 1) | ((w.BGC[1] & 1) << 1)
        | ((w.BGC[2] & 1) << 2) | ((w.BGC[3] & 1) << 3);
    return (uint64_t(w.RC & 1) << 52) | (uint64_t(w.BGE & 1) << 53)
        | (uint64_t(v.RAW.raw & 511) << 55)
        | (uint64_t(out[3] == TriState::Zero) << 54)
        | (bg << 48) | (rb << 40) | (uint64_t(w.TSTEP & 1) << 34) | (uint64_t(w.PCLK & 1) << 35)
        | (uint64_t((w.FVO[0]&1) | (w.FVO[1]&1)*2 | (w.FVO[2]&1)*4) << 36)
        | ad | (hi << 8) | ((out[1] == TriState::One) << 14)
        | ((out[2] == TriState::Zero) << 15)
        | (uint64_t(chip->GetHCounter()) << 16)
        | (uint64_t(chip->GetVCounter()) << 25);
}

extern "C" unsigned ppu_rgb(unsigned code) {
    VideoOutSignal src{}, dst{};
    src.RAW.raw = code;
    chip->ConvertRAWToRGB(src, dst);
    return (unsigned(dst.RGB.RED) << 16) | (unsigned(dst.RGB.GREEN) << 8)
        | unsigned(dst.RGB.BLUE);
}

extern "C" void ppu_latches(unsigned main, unsigned temp, unsigned ob, unsigned rb) {
    chip->Dbg_WriteRegister(offsetof(PPU_Registers, MainOAMCounter), main);
    chip->Dbg_WriteRegister(offsetof(PPU_Registers, TempOAMCounter), temp);
    chip->Dbg_WriteRegister(offsetof(PPU_Registers, OAMBuffer), ob);
    chip->Dbg_WriteRegister(offsetof(PPU_Registers, ReadBuffer), rb);
}

extern "C" unsigned ppu_oam_state() {
    PPU_Interconnects w{};
    chip->GetDebugInfo_Wires(w);
    return (chip->Dbg_ReadRegister(offsetof(PPU_Registers, MainOAMCounter)) & 255)
        | ((w.OAM8 & 1) << 8) | ((w.OFETCH & 1) << 9)
        | ((chip->Dbg_ReadRegister(offsetof(PPU_Registers, TempOAMCounter)) & 31) << 10)
        | ((w.OAMCTR2 & 1) << 15) | ((w.n_WE & 1) << 16);
}

extern "C" unsigned ppu_video_gates() {
    PPU_Interconnects w{};
    PPU_FSMStates f{};
    chip->GetDebugInfo_Wires(w);
    chip->GetDebugInfo_FSMStates(f);
    return (f.n_PICTURE & 1) | ((w.RC & 1) << 1)
        | ((f.BPORCH & 1) << 2) | ((f.SYNC & 1) << 3);
}

extern "C" unsigned ppu_gates() {
    PPU_Interconnects w{};
    PPU_FSMStates f{};
    chip->GetDebugInfo_Wires(w);
    chip->GetDebugInfo_FSMStates(f);
    return (f.n_VIS & 1) | ((w.n_CLPB & 1) << 1) | ((w.CLPO & 1) << 2)
        | ((w.n_SPR0_EV & 1) << 3) | ((f.S_EV & 1) << 4)
        | ((f.OBJ_READ & 1) << 5);
}

extern "C" void ppu_close() {
    delete chip;
    chip = nullptr;
}
