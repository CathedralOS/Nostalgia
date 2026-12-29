// Native boundary to VisualNes. The probe supplies CPU pin levels,
// so leave the 2A03 disconnected. Retain all PPU transistors, including
// the two storage nodes of each physical OAM bit.
#include "datadefs.h"
#include "wires.h"
#include "chipsim.h"
#include "macros.h"
#include "ramedit.h"

extern "C" unsigned die_open() {
    loadDataDefinitions();
    transdefs.erase(std::remove_if(transdefs.begin(), transdefs.end(),
        [](const transdef &t) { return t.name.rfind("cpu_", 0) == 0; }),
        transdefs.end());
    if (transdefs.size() < 16000 || sprite_nodes.size() != 288 ||
        !nodenames.count("io_ce") || !nodenames.count("cpu_irq")) return 0;
    for (const char *pin : {"rd", "db0", "pixel_color0", "bg_pixel_opaque",
                            "++in_clip_area_and_clipping_bg", "+in_visible_frame", "in_visible_frame"})
        if (!nodenames.count(pin)) return 0;
    initDataStructures();
    initChip("", false);
    setLow("io_rw");
    return transdefs.size();
}

extern "C" void die_bus(unsigned value) {
    if (value & 0x8000) {
        writeBits("io_ab", 3, (value >> 8) & 7);
        writeBits("io_db", 8, value & 255);
        setLow("io_ce");
    } else {
        setHigh("io_ce");
        floatBits("io_db", 8);
    }
}

extern "C" uint64_t die_clock(unsigned count) {
    bool high = readBit("clk0");
    while (count--) {
        high = !high;
        if (high) setHigh("clk0"); else setLow("clk0");
    }
    return uint64_t(readBits("hpos", 9)) | (uint64_t(readBits("vpos", 9)) << 9)
        | (uint64_t(readBit("not_rendering")) << 18)
        | (uint64_t(readBits("spr_addr", 8)) << 19) | (uint64_t(readBits("spr_ptr", 5)) << 27)
        | (uint64_t(unsigned(readBits("spr_row", 32))) << 32);
}

// Constant external memory. Drive every /RD with opaque pattern and
// attribute bits, then release the multiplexed bus on the rising edge.
extern "C" unsigned die_video(unsigned count) {
    bool high = readBit("clk0");
    bool rd = readBit("rd");
    while (count--) {
        high = !high;
        if (high) setHigh("clk0"); else setLow("clk0");
        bool next = readBit("rd");
        if (rd && !next) writeBits("db", 8, 255);
        if (!rd && next) floatBits("db", 8);
        rd = next;
    }
    return unsigned(readBits("pixel_color", 4))
        | (readBit("bg_pixel_opaque") << 4)
        | (readBit("++in_clip_area_and_clipping_bg") << 5)
        | (readBit("+in_visible_frame") << 6)
        | (readBit("in_visible_frame") << 7)
        | (readBits("hpos", 9) << 8) | (readBits("vpos", 9) << 17);
}

extern "C" unsigned die_oam(unsigned index, unsigned value) {
    if (index >= sprite_nodes.size()) return 256;
    if (value < 256) sprite_write(index, value);
    return sprite_read(index);
}
