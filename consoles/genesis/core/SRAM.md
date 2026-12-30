# Cartridge backup SRAM

[The device](sram.omg) models an always-selected low byte lane on a linear
cartridge. The [Sega Genesis Software Development Manual, v2.0, p. 26](https://gendev.spritesmind.net/files/md/tech/Genesis%20Software%20Development%20Manual%20%5BVersion%202.0%5D%20%5B1991-07-09%5D.pdf#page=26)
describes 8 KiB and 32 KiB of backup RAM on odd addresses in the
$200000–$203FFF and $200000–$20FFFF windows, respectively.
[Header fields](https://www.plutiedev.com/rom-header) describe the
device type and range. [Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/md_cart.c#L400-L412)
also enables separate SRAM at power-on.

## Selection at power

* Require a [recognized Genesis header](../../../media/cartridges/genesis_header.omg)
  with bytes `52 41 F8 20` at $1B0. Read the inclusive big-endian addresses
  at $1B4 and $1B8. Both must be odd, strictly increasing and below $400000.
  The supported device holds 2 through 32,768 bytes.
* The declared ROM starts at zero and includes the header. The entire first
  SRAM word must follow both the supplied image and the declared ROM end.
  A mismatch in ROM lengths never supplies additional readable bytes.
* Missing or invalid declarations leave the device disabled. No title
  overrides, header relocation, mirroring, bank switching, EEPROM, high-lane
  or 16-bit devices are inferred. Header metadata alone cannot establish
  which board a particular game used.

## Transfers and state

An odd-address byte selects one stored byte. An aligned word write keeps
only its low byte. Word reads repeat that byte in both lanes, including
reads via the shared DMA path. This choice follows the
[ares linear board read](https://github.com/ares-emulator/ares/blob/master/ares/md/cartridge/board/linear.cpp#L30-L40)
and [write](https://github.com/ares-emulator/ares/blob/master/ares/md/cartridge/board/linear.cpp#L70-L72)
model. We have no hardware trace for the undriven upper lane. Standalone
even-byte transfers, instruction fetches and out-of-range accesses stop.

The [console](../console.omg) owns 32 KiB of storage per instance. Every
`power` seeds active bytes with $FF, a deterministic blank-state convention
also used by [Genesis Plus GX](https://github.com/ekeeke/Genesis-Plus-GX/blob/master/core/cart_hw/sram.c#L70-L79).
An actual battery-backed cartridge can contain arbitrary initial values.
CPU `reset` preserves SRAM. A checkpoint copy includes the bytes and mapping.

After power, query `sram_size(@g)`. Zero means no supported device. Call
`import_sram(@mutable g, @input[..])` before running or
`export_sram(@g, @mutable output[..])` to save. Byte zero corresponds to
the first odd address and each next byte advances two bus addresses.
Both operations require the exact nonzero size and return false without
copying on failure. The caller associates data with the correct image,
records initial contents for replay and handles files outside the board.
[Tests](../tests/sram.omg) use synthetic headers, instructions and payloads.
