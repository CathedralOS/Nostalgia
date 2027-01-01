# Menu-selected LoROM boards

[driver.omg](driver.omg) routes cartridge reads and writes. [layout.omg](layout.omg) identifies the menu at load time. [Physical decoding](../../../hardware/multicart.omg) uses the address and strobes from the cartridge edge. These rules are inferred from the [six tested images](../../../../../tests/snes/multicart/README.md). No board trace has verified the latch pins or alternate register addresses.

## Selection

Reset enters a menu that enables automatic controller reads. The title field at $00:FFC0 begins with a separate jump into a game. After selection the menu copies a routine to work RAM. The routine writes to $FF:FF80–FFFF, sets the data bank and jumps to the entry at $FFC0. Running the store from work RAM lets the CPU change out the ROM under that entry. Some menus also write to bank $6F first. The separate effect of this write is unknown.

The low address byte of the store selects the page. The menus with indexed stores address 256 KiB pages starting at $80 or $C0. For example, Super 6-in-1 uses $80, $86, $88, $8A, $8C and $8E. Its second entry reads the jump at file offset $187FC0. The current decoder ORs the selected page lines with the LoROM address. Reads beyond a selected program’s own size may have other mirrors on real boards.

Super 7-in-1 uses separate long stores with the menu index on the data bus. The loader takes the lowest selector followed by the jump to $80:FFC0 as the start of this dump. Here $D0 maps to the first byte and $D6 maps to $180000. The 512 KiB at that offset matches the Top Gear data at $300000 in Super 6-in-1 exactly (SHA-256 prefix `7c19487b0a334e44`). The two paths produce the same picture after selection. Other dump orders remain unverified.

The cartridge leaves reads outside the file undriven. If a selected page begins outside the image, the hosts stop at the field boundary and the catalog emits row `a`. This reports a limitation of the image and current mapping. The emulator never substitutes a game from another file.

## Battery and reset

The loader checks aligned game headers with entry jumps for battery-backed RAM. It allocates the largest indicated capacity and enables it only on pages with a battery header. In Super 6-in-1, Super Mario World uses 2 KiB. Puzzle Bobble writes $00 and $55 to $70:0000 and compares each value. Exposing writable RAM there sent the game to a system compatibility warning. With the page select applied, both games run with their original code. Multiple independent save chips have not been tested.

Power clears the selector and preserves the battery. Checkpoints also preserve the selector, which [replay](../../../lab/replay.omg) compares each field. See the [pin tests](../../../hardware/tests.omg), [bus tests](tests.omg) and [power-cycle tape](../../../../../tests/snes/multicart/switch.sgc).
