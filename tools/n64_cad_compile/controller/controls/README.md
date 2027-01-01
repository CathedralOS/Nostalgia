# Controller inputs

## Seven captive keys

The [button stack](../../../../consoles/n64/hardware/enclosure/controller/button_stack.omg) selects electrical switch centres and the radial fits shared with the shell cutters. The [key compiler](buttons.omg) invokes [Fabrica's plunger solver](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/README.md#captive-plungers) on the finished upper shell in `controller` mode. Install all seven assets in `enclosure/assets/buttons/` together with that shell. Review `KEY_SW` entries against the PCB table each time the deck changes. The workbench and individual STL exporter consume those same parts.

Every height starts at the uncompressed membrane surface. The centre post presses the pad while a bell around it allows 1.00 mm stroke. The nominal 0.12 mm flange endplay and 0.18 mm radial running allowance are design inputs. The rounded edge, 1.65 mm roof and 1.05 mm retaining lip are prototype dimensions. The stroke model assumes axial motion on a registered pad. Independent button-to-button clearance, compressed silicone displacement, rotation restraint, flexure and release qualification are open.

## Stick joint

Use [stick.omg](stick.omg) for the radial profiles and [stick_mount.omg](../../../../consoles/n64/hardware/enclosure/controller/stick_mount.omg) for the pin, bearing, housing and motion datums. Build the [mechanical compiler](../../README.md) and run `build/n64-compiler/n64_cad_compile stick`. The [export driver](compile.omg) emits four FCAD assets, binary STLs and faceted STEPs from the paired solids. The assets go under the hardware package's `enclosure/assets/controls/` directory after review. Use [matched and low views](../../../n64_mechanics/README.md) to compare the assembly.

## Proposed fit in millimetres

The bench model uses a split spherical bearing. The cap cannot pass through the upper race. Offer the pickup ball from below and insert the cap spindle from above. The shaft shoulder lands on the upper face of the ball, with a 3.30 mm spigot in a blind bore and 0.20 mm axial relief. The two parts move together. Close the lower race around the pickup pin. The compiler clips the finished triangles to the insertion spans. It compares the narrowest fixed radius with the widest engaged pin. The faceted spigot joint leaves 0.083 mm minimum radial clearance for the proposed bond. The outer flange bears at Y = 34.8 and leaves 0.30 radial clearance to the upper shell. A hollow lower housing preserves a pickup volume above the nominal base plate.

The two axial tilts in the workbench compose to a shaft deviation bounded by the length of the tilt pair. For components a,b in this range, cos(a) cos(b) ≥ cos(√(a²+b²)). The [Fabrica sweep](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/sweeps.omg) checks every orientation within 0.45 rad. It uses the actual triangular faces including those on the octagonal stop. A 0.10 mm **nominal** separation is required for each housing. The prior lower exit failed at 0.080 mm. The revised minimum bounds are 0.135 at the ball, 0.203 at the upper pin, 0.202 at the lower pin and 2.704 under the cap. Use `JOINT_MM` in the build log to check the current revision.

These are design targets for a mechanical prototype. The internal mechanism has no verified optical encoders, return spring, shaft bond, socket retention, contact force or wear model. The base plate and attachment locations are envelopes. The switch board, Z contact, travel, manufacturing allowances and assembly access still need independent checks. Use a measured sample to set clearances and validate operation before manufacture.
