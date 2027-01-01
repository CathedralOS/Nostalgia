# N64 cartridge diagnostics

[The CLI](../sweep.omg) selects [the N64 runner](../n64_sweep.omg)
with `--console n64`. The runner owns the console and page allocations
through the end of either mode. See [options](options.omg) for the settings.

| Mode | Follow |
| --- | --- |
| `--rom game.z64 --frames 300 --capture frame.ppm` | [Single cartridge](single.omg) selects frame capture or the audio stress test and prints the final hardware registers. |
| `--dir games --frames 300 --limit 10 --contact-sheet sheet.ppm` | [Directory sweep](directory.omg) counts outcomes and places the selected frames into a contact sheet. [File access](files.omg) filters names and opens each image. |

For a blank or unexpected frame, follow [boot and execution](cartridge.omg)
through [frame selection and image output](frames.omg) to the
[per-ROM report](report.omg). A complete pixel contributes one RGB value
to the hash. The lit pixel count uses a threshold of six on any channel.
Compare the image and controller settings, frame count, final PC and hash
when checking a regression. Host fps varies with load.

[Buffer helpers](buffers.omg) bound operations by the slices supplied.
[Tests](tests.omg) cover filename handling, frame scoring and sheet capacity.
Run `omega build --offline --compare-tests tools/rom_sweep/build.omg`
from the repository root.
