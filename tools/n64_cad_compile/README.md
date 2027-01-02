# N64 mechanical compiler

Use the [runtime hardware map](../../consoles/n64/hardware/README.md) to assemble a device. Use this directory to change the solids. All distances are millimetres, with Y up and Z toward the player. Each product has its own local origin.

| Task | Entry point |
| --- | --- |
| Choose a target and reserve scratch space | [main.omg](main.omg), [build.omg](build.omg) |
| Change the case, fasteners and board seats | [console_compile.omg](console_compile.omg), [assembly datums](../../consoles/n64/hardware/enclosure/console/README.md), [fastener stack](console/fastener_stack.omg) |
| Check the front shelves on either a solid or an exported STL | [Wall and slope measurements](console/apron/README.md#front-pedestals), [section survey](console/apron/survey.omg) |
| Build a seated identification plate or a print transfer | [Front identification plate](console/apron/README.md) |
| Change the power and reset mechanism | [caps, guides and lettering](console/controls/README.md), [assembly instructions](../../consoles/n64/hardware/enclosure/console/README.md) |
| Change the rear connectors and power bay | [Housing and insertion checks](console/rear/README.md), [sill and ribs](console/rear.omg), [unpowered fit gauge](console/brick.omg) |
| Change the RF shields and heat spreader | [shields.omg](console/shields.omg), [assembly](../../consoles/n64/hardware/enclosure/console/thermal.omg) |
| Check side intake spacing and bent air passages | [louvers.omg](console/louvers.omg), [reference sections and limits](../../consoles/n64/hardware/enclosure/console/README.md#side-intake-pattern) |
| Change the intake banks or EXT pocket | [underbody.omg](console/underbody.omg), [ext_bay.omg](console/ext_bay.omg), [base parts](../../consoles/n64/hardware/enclosure/console/base.omg) |
| Change controller sockets or solder terminals | [Joybus compiler](joybus/README.md), [assembly and provenance](../../consoles/n64/hardware/enclosure/peripherals/joybus.md) |
| Change the Controller Pak or J1 interface | [Carrier, card gauge, service cap and fit](pak/README.md) |
| Export the stationary controller lead and P1 plug | [Jacket, boot and plug](joybus/README.md#export-the-controller-lead) |
| Change the Game Pak housing | [Cartridge compiler, fit and evidence](cartridge/README.md) |
| Change the Game Pak guide or dust doors | [cartridge_guide.omg](console/cartridge_guide.omg), [door extrusion](../../consoles/n64/hardware/enclosure/peripherals/nus01_door.omg) |
| Change the trident housing | [controller_compile.omg](controller_compile.omg), [shape, mating and gauges](controller/README.md) |
| Measure the clear projection through console openings | [Exported STL](review/README.md#inspect-the-console-grille-on-an-exported-stl), [observations](console/grille_reference.omg), [cutters and gauges](console/grille.omg) |
| Test a finished STL for premature deck termination | [Regression procedure](review/README.md), [build](trace_build.omg), [measurements](qualification/shape/deck_trace.omg) |
| Qualify a controller build or submit physical readings | [Inspection procedure](qualification/README.md), [driver](qualification/run.omg) |
| Probe a cross-section | [axial.omg](axial.omg), [mechanical regression tests](../n64_mechanics/README.md) |
| Export installed assets and PCB gauges | [CLI](../../apps/workbench/nus001/export_cli.omg), [manifest](../../consoles/n64/hardware/manufacturing/parts.omg), [controller outline](../../consoles/n64/hardware/board/controller_reference.md) |

## Surface budget

The four housing halves use Fabrica’s `lean_mm` finish at 0.001 mm. Flat stock between cuts can accumulate redundant subdivisions. To evaluate a change, also compile with `finish_mm` at the same limit into a separate directory. Run `fabrica_headless_cli ref-diff a.stl b.stl --fail-p95 0.001 --fail-iou 0.999` in both directions, repeat the physical checks, inspect the paired renders, and check packed vertex and index use in the workbench. Sampling can miss a small lost feature. The controller profile test also needs its archived negative controls.

## Toolchain

Use sibling CathedralOS checkouts as in the cloud workspace. Native validation used Linux x86-64 and Omega revision `1b28fc30fa50a30b9b752e21bd0f390475aaca51`. Omega `a6d1df415e0` rejected the page-backed native build at `system/virtual_memory/virtual_memory.omg`. Keep the compiler and standard library from the same revision. In the configured workspace run `source /workspace/.toolchains/omega-1b28/activate` in Bash.

To reproduce from a parent directory containing Omega, Fabrica, Silicon and Nostalgia with Cargo and Rust available, run the following. The archive command leaves the working checkout untouched.

```sh
pin=1b28fc30fa50a30b9b752e21bd0f390475aaca51
tool="$PWD/.toolchains/omega-1b28"
mkdir -p "$tool"
git -C Omega archive "$pin" | tar -x -C "$tool"
(cd "$tool" && cargo build --release --locked -p omega -j4)
export OMEGA_LIBRARY_ROOT="$tool/source/library"
export PATH="$tool/target/release:$PATH"
cd Nostalgia
```

## Regenerate and inspect

Run from the Nostalgia root. Use a clean output directory for each comparison. The compiler writes under `build/` in its working directory. A failed command can leave partial outputs.

```sh
set -eu
omega build --offline --build-dir build/n64-compiler tools/n64_cad_compile/build.omg
compiler="$PWD/build/n64-compiler/n64_cad_compile"
trial=$(mktemp -d)
mkdir "$trial/build"
(cd "$trial" && "$compiler" all)
installed=consoles/n64/hardware/enclosure/assets
(cd ../Fabrica && omega build --offline --build-dir build/verify-files source/platform/headless/report/files/build.omg)
../Fabrica/build/verify-files/verify_files "$installed" "$trial/build" n64_ _asset.omg
printf 'Inspected parts in %s/build\n' "$trial"
```

`console` rebuilds the seated front plate, its print transfer, both RF shields, the spreader, [rear ports and power fit gauge](console/rear/README.md), the case, both pairs of Joybus sockets and their terminals, the underside EXT cover, the [expansion cover, rocker, cradle and torsion pin](console/expansion/README.md), both caps and links, the Game Pak guide and one common dust leaf. Use two copies of the leaf in the assembly. `cartridge` rebuilds the two Game Pak case halves. `pak` rebuilds the [Controller Pak](pak/assembly.omg) body, cap and card. `controller` also rebuilds the Pak alongside the handset shells, [pivoting shoulders](controller/shoulder/README.md) and remaining fitted controls. `stick` isolates the [input joint](controller/controls/README.md). `controls` isolates the switch components. `harness` exports the laid-out cable and plug. Run it after installing the new FCAD assets so the seating checks use the delivered parts. The compiler exports binary STL and STEP. The dust leaf uses analytic cylinders in STEP. Other solids use faceted boundaries. Most parts also supply a runtime FCAD module. The four heat slugs, clamp post and unloaded J1 contact retain the packed geometry check and both physical files. Their workbench counterparts already use the common stock or the loaded spring model, so the compiler writes no duplicate Omega module for them. Each Joybus terminal bank groups six solids into one FCAD module and STL while retaining separate STEP files per terminal. FCAD and STL use identical triangle positions at float32 precision. The STEP file retains the master's shared topology. Editable geometry lives in Omega. No scan cache, external CAD application or browser is needed for regeneration.

### Check an analytic extrusion

For [the dust leaf](../../consoles/n64/hardware/enclosure/console/README.md#from-a-section-to-a-moving-part),
compare `SECTION_STEP` with `SOLID_EXPORT` from `console`. One
[section](https://github.com/CathedralOS/Fabrica/tree/9ea1b1a/source/geometry/solid_kernel/sections)
supplies the analytic boundary and the 136 triangles used for STL and FCAD.
Open `n64_dust_leaf.step` independently. Require one valid closed solid,
five planar faces and four cylindrical faces. With the front axis parallel
to X through Y = 47.20, Z = −25.96, each pair of cylinders has radius
0.275 or 0.650 mm. Check volume against the section integral in mm³

`115.10 × (π(0.65² − 0.275²) − 0.65² acos(0.60 / 0.65) + 0.60 × 0.25 + 0.50 × (9.295 − 0.60))`

FreeCAD read back 623.892725 mm³, 21 edges and 14 vertices.
At X = −57.45, 0 and +57.45, sample every 7° from 0° through 357°.
For each polar direction around the common axis, points 0.0001 mm
inside the bore must be empty. Points 0.0001 mm beyond the bore
and 0.0001 mm inside the barrel must be solid. All 468 tests passed.
The inscribed STL displaces 621.172 mm³. The analytic STEP is 8,414
bytes against 45,743 bytes for the earlier faceted STEP.

### Compare generated assets

The [Fabrica file verifier](https://github.com/CathedralOS/Fabrica/tree/main/source/platform/headless/report/files) compares unique basenames across the installed subdirectories and flat generated directory. It rejects missing, extra, duplicate, changed and aliased files. Use an independent clean generation even when no dimensions have changed. For a deliberate geometry change, inspect the new files first. Require `N64_CAD_COMPILE_OK`, positive volumes, section checks, no unintended contacts, independent solid readback and the assembly views. Promote only the reviewed asset files into [enclosure/assets](../../consoles/n64/hardware/enclosure/assets/), then rebuild the viewer and exporter. A failed probe requires a change to the design or a documented correction to the probe datum. Inspect changed controls at rest and through travel.

For a rejected [accessory receiver](controller/pak_bay.omg), read the
first `CONTROLLER_FAILED` reason and the preceding `PakSocket` result.
The compiler only cuts the cord passage and shoulder openings after
verifying the receiver blank, marking and union. If the controller
fails, `CONTROLLER_DEPENDENTS_SKIPPED stick pak` records which scheduled
outputs were withheld. Standalone `stick` and `pak` remain available.
A failed invocation never removes earlier files.

To reproduce an invalid blank in an isolated source copy, reduce only
the sleeve corner radii at Y = 9 and 2 mm from 7.62 and 7.65 to 6.61
and 6.80 mm. Rebuild and run `n64_cad_compile qualify` in a clean
working directory with an empty `build/` and the project `consoles/`.
The −0.064 mm setback must reject the draft. Expect `[PakSocket] ok=0`,
`CONTROLLER_FAILED receiver stock or draft`, no rear marking or shared
cut, no files in `build/` and exit code 2. Restore both radii and
repeat the full qualification before promoting assets.

## Export for a fit trial

```sh
omega build --offline --build-dir build/mechanical-export apps/workbench/nus001/export_build.omg
build/mechanical-export/nus001_export build/prototype
```

Use a fresh directory. Read `parts.json` only after exit code 0. The STL names correspond to the compiler files below. The two [front shoes](../../consoles/n64/hardware/enclosure/console/README.md#front-foot-and-lower-band) share one local solid. Add each XYZ vector from `translations_um` (divided by 1000 for mm) to install it on the bench in assembly coordinates. The print mask `nus001_jewel.svg` shares its origin with the [front plate](console/apron/README.md). The console-only 3MF rotates to Z up and lays the halves out as separate objects. Inspect the build plate size in the slicer and move the objects to separate beds when needed.

| Manifest stem | Compiler STEP stem | Compiler STL stem |
| --- | --- | --- |
| nus001_lower, nus001_upper | n64_console_bottom, n64_console_top | n64_cad_bot, n64_cad_top |
| nus005_lower, nus005_upper | n64_ctrl_lower, n64_ctrl_upper | n64_ctrl_lower, n64_ctrl_upper |
| nus001_rf_tray, nus001_rf_cap, nus001_spreader | n64_rf_tray, n64_rf_cap, n64_spreader | n64_rf_tray, n64_rf_cap, n64_spreader |
| nus002_gauge_tray, nus002_gauge_closure | n64_brick, n64_brick_lid | n64_brick, n64_brick_lid |
| nus001_av_jack, nus001_av_plug | n64_av_jack, n64_av_plug | n64_av_jack, n64_av_plug |
| nus001_psu_jack, nus002_gauge_collar | n64_psu_jack, n64_psu_plug | n64_psu_jack, n64_psu_plug |
| nus001_ext_cover | n64_ext_cover | n64_ext_cover |
| nus001_shoe | n64_shoe | n64_shoe |
| nus001_ports_{12,34} | n64_ports_{12,34} | n64_ports_{12,34} |
| nus001_pins_{12,34} | n64_p{1…4}_{1…3} | n64_pins_{12,34} |
| nus001_guide, nus001_dust_leaf | n64_guide, n64_dust_leaf | n64_guide, n64_dust_leaf |
| nus01_front, nus01_rear | n64_cart_front, n64_cart_rear | n64_cart_front, n64_cart_rear |
| nus001_expansion | n64_expansion | n64_expansion |
| nus001_lid_release | n64_lid_release | n64_lid_release |
| nus001_lid_cradle | n64_lid_cradle | n64_lid_cradle |
| nus001_lid_axle | n64_lid_axle | n64_lid_axle |
| nus001_jewel | n64_jewel | n64_jewel |
| nus004_body, nus004_cap, nus004_card | n64_pak_body, n64_pak_cap, n64_pak_card | n64_pak_body, n64_pak_cap, n64_pak_card |
| nus005_grommet | n64_grommet | n64_grommet |
| nus005_paddle | n64_paddle | n64_paddle |
| nus005_z_board | n64_z_board | n64_z_board |
| nus005_dpad | n64_ctrl_dpad | n64_ctrl_dpad |
| nus005_key_{start,b,a,cu,cd,cl,cr} | n64_key_{start,b,a,cu,cd,cl,cr} | n64_key_{start,b,a,cu,cd,cl,cr} |
| nus005_stick, nus005_pivot | n64_stick, n64_pivot | n64_stick, n64_pivot |
| nus005_gate, nus005_socket | n64_gate, n64_socket | n64_gate, n64_socket |
| nus005_left_shoulder, nus005_right_shoulder | n64_ctrl_left_shoulder, n64_ctrl_right_shoulder | n64_ctrl_left_shoulder, n64_ctrl_right_shoulder |
| nus001_power, nus001_reset | n64_power, n64_reset | n64_power, n64_reset |
| nus001_power_link, nus001_reset_link | n64_power_link, n64_reset_link | n64_power_link, n64_reset_link |

The CLI also writes two copper-free KiCad gauges using the modeled board outlines and mechanical drills. The motherboard uses the same 12 perimeter stations as the rendered board. The cartridge follows the [18-edge board profile](../../consoles/n64/hardware/board/layout/cartridge.omg) with its 64.50 mm tongue and 1.00 mm tip chamfers. Specify unclad FR-4 at the finished thickness. The separate [controller gauge](../../consoles/n64/hardware/board/reference/) preserves the reference arcs and carries its own license. A passing gauge DRC establishes neither a working circuit nor a tolerance relative to a physical donor.

### KiCad 9.0.2 verification

From the export directory, the following produces each gauge's profile, nonplated holes and lower-left-origin STEP. The empty plated drill file should have no coordinates. Keep each gauge's Gerber and drill origin together. The STEP Y direction follows the local board coordinate system.

```sh
for part in nus001 nus01
do
    height=145
    if [ "$part" = nus01 ]; then height=56; fi
    pcb="${part}_fit_gauge.kicad_pcb"
    mkdir -p "$part"
    kicad-cli pcb drc --all-track-errors --exit-code-violations --format json -o "$part/gauge-drc.json" "$pcb" || exit 1
    kicad-cli pcb export gerbers --layers Edge.Cuts --no-protel-ext -o "$part/" "$pcb"
    kicad-cli pcb export drill --format excellon --excellon-separate-th --excellon-units mm --excellon-zeros-format decimal -o "$part/" "$pcb"
    kicad-cli pcb export step --board-only --user-origin "0x${height}mm" -o "$part/gauge.step" "$pcb"
done
```

Expect 218 × 137 × 1.60 with 14 nonplated holes on the motherboard and 96 × 56 × 1.20 with two on the cartridge. The [workbench](../../apps/workbench/nus001/README.md) uses reduced electrical designs. Do not order its simulated circuits.

## Qualification still required

Measure a single identified donor and its controls, connectors, full populated stack, cable and retention hardware. Register those measurements to the mounting faces and drill axes. Establish a worst-case tolerance stack with the supplier. Verify the printed prototype, actuator travel, cable clearance, torque and assembly sequence. Review wall sections, draft, undercuts, ribs, sink, shrinkage and tool access before considering molds. The current design is a mechanical prototype. See [qualification](qualification/README.md) for automatic checks, open issues and the physical trial protocol.
