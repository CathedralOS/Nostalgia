# Front identification plate

| Goal | Start here |
|---|---|
| Change the adhesive space, rim or slope | [badge.omg](badge.omg) defines the plate and cutter in one millimetre frame. |
| Change ink paths, layer order or substrate size | [jewel.omg](../../../../consoles/n64/hardware/manufacturing/jewel.omg) owns the print and film outlines. |
| Review stock or make separations | [transfer.omg](transfer.omg) finishes each connected stroke at 0.001 mm and tests all layers together for unresolved face pairs. |
| Locate the installed parts | [n64_console_details.omg](../../../../consoles/n64/hardware/enclosure/console/n64_console_details.omg) uses the compiled solids in their assembly coordinates. |

Run [the compiler](../../README.md) in `console` mode for the shell and the print stock. The compiler checks the uncut stock and the finished rebate at its centre and 48 outline stations. The test uses the original shell coordinates along Z and requires more than 1.20 mm of sampled wall. An independent surface separation checks the proposed 0.150 mm bond allowance on the final meshes. The proposed plate stock is 1.10 mm, with 0.25 mm nominal clearance around the outside and a rolled outer edge.

Use `transfer` to regenerate the five film meshes and `build/nus001_jewel.svg` alone. Each path in the SVG represents one colour with even-odd fill for the counters. Preserve the 44 × 22 mm canvas at 1:1. Align the sheet centre with the centre datum of the plate, viewed from the front. Transfer the artwork onto the flat face. The SVG is the print deliverable in the fit export. Only the plate is an STL. The film solids use 0.08 mm dry thickness, an estimate pending measurement. Validate registration, minimum printable details, bond preparation, shrinkage and cure on stock before assembly.

The tests cover nominal geometry. They cannot select an adhesive or prove environmental durability.
