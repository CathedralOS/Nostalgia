# Joybus socket pairs and cable

[Console datums](../console/nus001_datums.omg) · [Board interface](joybus_board.omg) · [CAD and verification](../../../../../tools/n64_cad_compile/joybus/README.md) · [Installed assets](../assets/joybus/)

Use millimetres and the assembled NUS-001 frame. Local +Z points out along a port's cable. The four port axes at Y = 29.67 follow the footprint centres at X = −64, −36, 36 and 64. Their yaws are −5°, −2.8°, +2.8° and +5° from left to right. The case cutters, sockets, plug tests and P1 cable use these same axes.

## Evidence and limits

- The [loopj aftermarket STEP](https://github.com/loopj/n64-controller-port/tree/5251c52c45d809484b07b7851a892f735144e4fc/N64_ControllerPort.3dshapes) has three Ø2.00 pins at X = −4, 0 and +4, recessed 3.45 behind the front face. The contact wells are Ø3.52. In `N64_ControllerPort_Female.step`, the rim centres #921 and #933 are at Z18.43. The well mouths #901, #892 and #910 lie at Z17.00. The pin centres #958, #966 and #950 lie at Z14.98. These give a 1.43 carrier setback and 2.02 of insulation ahead of each pin. These are nominal dimensions from another design. No tolerance to a Nintendo donor has been established.
- The [console interior](https://github.com/borti4938/n64adv2_pcb/blob/fbdcbedef0db11190e296cecda44dcd484c24a69/doc/img/Screws_inside.jpg) shows paired housings with a common bridge and a flange near the case. The [board underside](https://github.com/TharathielCB/BR4N64/blob/47c54bb45c867b08b4c454006a9392df9af588cf/doc/img/Flex-PCB_installation_full.jpg) shows through-hole terminations. The [aftermarket footprint](https://github.com/loopj/n64-controller-port/tree/5251c52c45d809484b07b7851a892f735144e4fc/N64_ControllerPort.pretty) also uses plated holes, Ø2.20 on 4.00 pitch. These references do not establish a common variant.
- The current [console board](../../board/nus_fabrica_pcb.omg) instead has three rectangular top lands per port. The proposed hardware uses those lands. An OEM or loopj part would require a different board. The copper-free gauge has no connector lands. The assembly still needs electrical qualification.

- The [1600 pixel loaded photograph](https://github.com/miguel-grz/press-start/blob/main/public/assets/nintendo-64/console-1600.webp) shows a flat hand pad with a rounded thumb cut and a short turned boot. In [the registered camera](../../../../../tools/n64_mechanics/landmarks.omg), projection of the P1 axis advances about 31 px per 10 mm at the rim. The visible bezel-to-jacket span is roughly 100 px in the photograph. The former 34 mm grip, 11.20 mm relief and 1.65 mm gap projected to about 149 px. The proposed dimensions below project to about 102 px. The photograph is uncalibrated, with a 9.37 px global registration RMS. The comparison distinguishes a long tail from a short one. It cannot specify tolerances.
- The vacant P2–P4 windows show small index recesses. At a green-channel threshold of 120 on the 8-bit rendition, individual P3 and P4 marks cover 5–9 pixels. The P4 marks are roughly 7–8 pixels apart horizontally, compared with about 14 pixels between Ø3.52 wells on 4.00 centres. This supports a pitch close to 2.25. The photograph alone cannot establish pocket shape or depth. Brightness depends on illumination and surface finish.

## Mouth, carrier and identification marks

Measure Y from the pin axis. In the loopj STEP, circle #155 has R8.555 with centre #921 at (0, +0.035). Its end points #837 and #839 form a chord at Y = −4.40 and X = ±7.316. The carrier circle #139 has R6.415 with the same XY centre #834. Its chord ends #831 and #833 are at Y = −2.26 and X = ±5.990. The [shared mating section](n64_plug_solid.omg) offsets both the circle and its chord for the plug sleeve and stop. The former elliptical mouth was centred at Y = +1.00 and reached −5.00. It passed the nesting check despite the wrong section. The previous −2.86 carrier flat also placed too much material below the wells.

The 0.15 × 45° carrier bevel leaves a nominal 0.35 land below each Ø3.52 bore on the face, increasing to 0.50 behind it. Verify that thin edge with the chosen process. The carrier and plug floor follow the STEP depth stack with 1.00 axial clearance in the seated pair. The earlier 3.05 carrier setback left only 0.40 of insulation ahead of the pins.

The aftermarket R9.825 exterior (#157) ends at Y = −5.67, above the identification marks on our paired housings. For the four [paired case openings](../../../../../tools/n64_cad_compile/joybus/README.md#register-a-split-opening), use a Ø21.60 bezel with three stations on the 0.60 rim break. Concentric Ø22.60 cuts through both shells give 0.50 radial play. The mating D and the round outside are different features. The former R7.50 sides and R19 base raised the lower edge by 2.20 mm. Each circular identification pocket is 1.12 across and 0.48 deep. Its centre lies at Y = −7.50. The bezel, relief and pockets remain proposals pending physical measurements.

## Proposed assembly

Install P1/P2 and P3/P4 as separate units. The [formed leads](joybus_board.omg) join a turned pin at the back of each stepped through bore. The Ø2.50 shoulder seats against the rear stop. A Ø2.12 guide admits the Ø2.00 shaft. This is a slip fit. The housing has one continuous guard over six conductors. Seat the U-shaped supports on the board at Y = 16.80, align each 0.64 × 0.70 foot over its 1.00 × 1.20 land and solder the tails. Verify pin numbers and nets before assembly. The order by increasing X is 3.3 V, port data and ground.

The proposed 0.30-thick strips bend through opposite quarter circles of centreline radii 1.10 and 0.50. The CAD represents each pin and strip as one continuous conductive volume. The join requires a fabrication process and retention design. Keep the shoulders seated while fixturing. Assemble the case around the four noses with their retaining flanges inside the apron. Each flange is 1.50 mm thick. It projects 2.50 mm past the crown and 2.60 mm past each side, leaving 2.00 and 2.10 mm nominal overlap respectively behind the 0.50 mm assembly clearance. The bridges and flanges alone have no verified pull or push rating.

| Interface | Nominal seated relation |
| --- | --- |
| Grip and bezel | D stop from Z = 2.85 to the grip face at 3.45 |
| Hollow shroud | Tip at −7.25, socket floor at −9.50 |
| Raised carrier and plug floor | Carrier plane at +1.42, plug floor at +2.42 |
| Sleeve and well | Ø2.80 spring in Ø3.52 bore, 0.36 radial clearance |
| Pin and spring | 4.95 straight bearing length after the lead-ins |

Bond a separate 0.60 mm elastomer stop to the handpiece around the shroud. The profile follows the D contour with 0.62 mm nominal bearing width. It registers the loaded axial distance at the bezel. This is a proposed design. Its unloaded thickness, compression, bonding process and service life require qualification. The lower index recesses have a nominal Ø1.12 opening, Ø1.00 floor and 0.48 depth. Centre one to four marks at Y = −6.84 on 2.25 pitch.

The [receiving sleeve](joybus_contacts.omg) represents a split spring under load. The [plug, relief and cable](n64_plug_solid.omg) are assembly models. The socket exports stop at the PCB lands. Release requires physical checks of the 0.48 webs between wells, 0.06 radial pin clearance, housing process and shrinkage, plated contact fit, retention, insertion load, spring preload, bend and solder reliability, board mounting, insulation and strain relief.

## Laid-out controller lead

The [studio](../n64_mesh.omg) uses the fitted controller pitch and P1 axis to place a [stationary cable](../controller/harness.omg). The nominal prototype has 1,800 mm of free Ø4.20 jacket between boot tips, 15.30 mm in the [controller sleeve](../controller/cord_exit.omg), and 4.25 mm in the [plug boot](n64_plug_solid.omg). The grip is 27.50 mm long, with a Ø11.90 boot and a flared exit. The P1 boot has a nominal 0.04 mm radial bond line on its straight bore. Its cable end seats against the back plane of the grip. The grip is a solid overmould envelope. The split contact sleeves terminate at the shroud floor. Conductors inside the grip, conductor terminations and internal controller wiring are unresolved.

The left-side coil consumes the service length in 1¾ turns on the Y = −1 tabletop. Radius is solved twice before checking the resulting length interval. The jacket must clear itself by 0.50 mm between nonlocal runs, fit on the desk, respect console, grip and controller keep-out boxes, and maintain at least 21 mm centreline bend radius. This minimum of five diameters is a design assumption. Verify cable stiffness, bond and bend life against a real sample. This routing model does not solve elastic equilibrium or simulate unplugging.

The assembled view builds one fixed tube at startup. Its 32-sided stations use the same transported orientation as the solid sweep. Both tips keep all measured sections for the first half-span. The centreline length lost to chords must be under 1.00 mm. The workbench prints `NUS005_CORD` with free arc bounds and minimum bend. A bad path prevents scene completion. The controller-only view shows the same captured jacket through the first coil tangent, recentered with the housing. It ends at that section cut. The plug, jacket and controller boot share `PART_CTRL_CABLE` in the studio.
