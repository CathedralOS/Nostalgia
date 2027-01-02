# Controller inputs

## Seven captive keys

The [button stack](../../../../consoles/n64/hardware/enclosure/controller/button_stack.omg) selects electrical switch centres and the radial fits shared with the shell cutters. The [key compiler](buttons.omg) invokes [Fabrica's plunger solver](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/README.md#captive-plungers) on the finished upper shell in `controller` mode. Install all seven assets in `enclosure/assets/buttons/` together with that shell. Review `KEY_SW` entries against the PCB table each time the deck changes. The workbench and individual STL exporter consume those same parts.

Every height starts at the uncompressed membrane surface. The centre post presses the pad while a bell around it allows 1.00 mm stroke. The 0.18 mm built endplay includes a 0.06 mm reserve above the 0.12 mm axial clearance required by the tab sweep. This clears the full flat land at rest. The radial running allowance is 0.18 mm. The rounded edge, 1.65 mm roof and 1.05 mm retaining lip are prototype dimensions. The stroke model assumes axial motion on a registered pad. The [guide layout](key_guides.omg) checks the projected clearance of each pair of stations, including rails and retaining tabs. Its minimum requirement is the sum of both running allowances.

Every station uses a continuous fixed sleeve and two antirotation rails. The cavity scan sets all three lengths together. Retain at least 1.16 mm of radial stock between the inscribed sleeve polygon and the drilled outside radius. The through bores, cap diameters and switch centres remain fixed. The C guides keep a 6.21 mm outside radius at the 4.90 mm bore. Increasing the C retaining flange to 6.12 mm uses part of the previous radial gap to close oblique paths around pressed keys.

| Keys | Retaining radius beyond bore | Extension below original sleeve floor | Gap to rail | Rail reach |
| --- | ---: | ---: | ---: | ---: |
| START, B, A | 1.16 | 1.00 | 0.28 | 1.60 |
| C up, down, left | 1.22 | 1.00 | 0.27 | 1.24 |
| C right | 1.22 | 0.852 | 0.27 | 1.24 |

All dimensions are mm. These are results for the measured assembly.
[Fabrica's guide planner](https://github.com/CathedralOS/Fabrica/pull/389)
aims for one stroke, requires the radial running gap as the minimum
extension and reserves the endplay above the board keepout. The old
C-up exception left its tab blocked and a −0.425 mm shroud margin.
Requesting a full stroke everywhere then overran the C-right limit
by 0.028 mm before allowing for endplay. Read `KEY_SLEEVE` for the
available extension after the reserve and the selected reach.

A's tab turns 14 degrees toward the grip to clear B's fixed sleeve.

Each flange carries a 2.00 mm wide tab. Its two stops have 0.21 mm side clearance to the tab. The tab reaches to the far end of each pair. The [layout](key_guides.omg) turns the rails to clear the neighbouring sleeves independently of the markings. The cavity sets their length. Their free ends must leave at least 1.20 mm above the PCB contacts.

Review seven `KEY_SHROUD` records. [Direct path screening](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/README.md#direct-paths-through-a-sleeve) checks continuous material on the finished housing, shaft and retaining lip. A positive margin bounds all nominal straight paths through that annular clearance from rest to full press. It is a geometric bound for the centred key. Check assembled views and `n64_inspect keyholes` on installed assets too.

Check seven `KEY_GUIDE` records after each build. [Fabrica](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/README.md#guided-plungers) sweeps an enlarged tab over the whole stroke on the finished housing. It verifies material on the engraved key and both rotation stops. Each stop must block rotation by 0.060 rad (3.44°) with a 0.85 mm axial witness anywhere along the stroke. These are centred, nominal constraints. Side play, tolerances, compressed silicone displacement, flexure, draft and release qualification are open.

The [C engraving](legends.omg) sits in the upper deck between four 9.80 mm bores. Its 4.00 mm character preserves the center and 0.29 mm cut depth. The 3.30 mm trial left a 1.041 mm nominal bridge inside the letter. The [first-exit screen](../../qualification/process.omg) put its PA12 and ABS floors below 1 mm. Drafting the 3.80 mm trial along the mold pull reduced the PA12 floor to 0.997 mm. The revised character leaves about 1.21 mm nominally. The height is a design choice. Confirm process resolution on a coupon.

The front recess, raised word and engraved C use the common +Y pull on their separate inclined lands. [Fabrica's oblique die](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/engrave.omg) adjusts travel to preserve normal depth. In the 3.80 mm trial drawn along local normals, the three markings had 36, 95 and 33 blocked faces in +Y and −Y. Check 5207 counts both obstructions and insufficient draft for each marking after all cuts and cleanup.

[Checks 5208–5209](../../qualification/README.md) also test every tagged triangle along one proposed die direction. In the R44 exports, 1,285 front faces clear +Y and 1,666 rear faces clear −Z with one degree of signed draft. The same rear marks can still trap the Y pull. A separate rear slide would need its own stock, motion and shutoff checks.

The labels are cuts into the body. A and B use closed counters and each arrow follows its switch direction. The Start tooling cuts 0.19 mm into the roof, the other keys 0.27 mm. The shoulder pair uses the same [drafted tooling](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/README.md#drafted-markings) at 0.30 mm. Each cut must reduce material and preserve topology. Use the three `face` views to review the edge transitions. Small engravings need a separate process resolution check.

## Stick joint

Use [stick.omg](stick.omg) for the radial profiles and [stick_mount.omg](../../../../consoles/n64/hardware/enclosure/controller/stick_mount.omg) for the pin, bearing, housing and motion datums. Build the [mechanical compiler](../../README.md) and run `build/n64-compiler/n64_cad_compile stick`. The [export driver](compile.omg) emits five FCAD assets, binary STLs and faceted STEPs from the paired solids. The assets go under the hardware package's `enclosure/assets/controls/` directory after review. Use [matched and low views](../../../n64_mechanics/README.md) to compare the assembly.

## Proposed fit in millimetres

The bench model uses a split spherical bearing. The cap cannot pass through the upper race. Offer the pickup ball from below and insert the cap spindle from above. The shaft shoulder lands on the upper face of the ball, with a 3.30 mm spigot in a blind bore and 0.20 mm axial relief. The two parts move together. Close the lower race around the pickup pin. The compiler clips the finished triangles to the insertion spans. It compares the narrowest fixed radius with the widest engaged pin. The faceted spigot joint leaves 0.083 mm minimum radial clearance for the proposed bond. The outer flange bears at Y = 30.8 and leaves 0.30 radial clearance to the upper shell. The lower race also captures the shell ledge.

[Retention](retention.omg) checks the full annular material at radii 13.76–15.32 mm in the collar, ledge and keeper. The upper tool leaves a 1.40 mm web. The keeper reaches Y = 29.275, with 0.125 mm nominal axial endplay. Seat the gate from above before fitting the pickup. Offer the keeper from below, register on the 6.20 mm pilot, and fixture the halves at their equator. Check the sleeve bond outside the race over Y = 27.34–29.09. Keep adhesive out of the bearing. Size and verify the bond on test coupons before applying a load. The first keeper entrance chamfer crossed the pilot by 0.100 mm near the stop. The revised sleeve leaves 0.100 mm at report precision across 48 overlapping axial bands. The equator contact plane is excluded by 0.000001 mm. See [Fabrica bore and engagement](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/README.md).

### Locate the module on the upper shell

The gate flange bears on the upper ledge. The keeper below it stops
the gate lifting free. Both of these shoulders are circular. Their
contact alone lets the keeper turn, moving the Z switch off its plunger
and loading the leads. A central rib from the lower half would leave
that rotation free. There is no supporting foot on the spindle.
The lower pin moves through this space.

The prototype proposal adds a separate bond between the keeper and the
underside of the shell. Use the mechanical frame and register the keeper
slide on the Z switch axis before joining the two races. Locate a 1 mm
wide annulus at radii 14.04 to 15.04 about (X, Z) = (0.55, 6.00), between
the rim at Y = 29.275 and the ledge at 29.40. Keep the outer and inner
edges on the flat lands. This joint would make the module permanent
on the upper shell. Check disassembly access to the Z and J6 leads
first.

[The seat check](retention.omg) reserves 0.28 mm of additional radial
room either side of this track. It checks complete annuli on the two
solids separately. Require continuous stock from 0.002 to 0.20 mm
behind each proposed face and empty space across the gap up to 0.002 mm
from each face. Together those checks bracket the nominal 0.125 mm gap
between 0.121 and 0.129 mm in the model. A fixture with a recessed or
intruding face, or a narrow flat between otherwise adequate vertices,
fails [the assembly tests](../../qualification/joints/position_test.omg).
Keep the full 0.13 mm lost motion in the switch calculation.

These numbers bound the CAD geometry. Adhesive selection, surface
preparation, positioning, spread, curing, strength under off-axis load,
creep and service life remain unqualified. No adhesive is included in
the solids. Gauge both actual lands and the pressed switch on a
fixture. Test coupons and loaded assemblies before relying on the joint.

Read `SWITCH_SOCKET` for the bare bearing and [the rear switch checks](rear/README.md) for the finished slide. On a +Y path to 22.40 the leading face of the Z board would meet the retired skirt 2.400 mm before seating. [The negative fixture](../../qualification/joints/position_test.omg) reproduces the full 32-sided lower band. The revised bare race leaves 5.126 mm of free space on this path. The integral shoes on the finished keeper deliberately block it. Insert along +Z before installing the keeper.

[The annular boss](seat.omg) holds the bearing flat under a sloped shell. Sample both skins at 64 azimuths on radii 13.50, 16.15 and 17.50 mm after registration. At radius 16.15 the exterior spans Y = 32.022–35.499. The seat stock ends 1 mm below the proposed surface plane Y = 33.76 − 0.108(Z − 6). Check the finished upper on both sides of the ring after changing the exterior.

Use the board frame. The pivot is at (0.55, 27.00, 6.00) and the lower ball centre is 9.40 mm below it at rest. In the [archived upper](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_ctrl_upper_asset.omg) a 48-ray search from the opening centre in the X,Z plane gives mean radius 16.13 mm with extremes 15.81 and 16.27 mm. Search outward to the first projected face, starting at (0, 6), and correct the centre using the cosine and sine first harmonics of the radius twice. The resulting centre (0.42, 5.51) is offset from the board frame. Treat this as a scale check on a historical mesh. The nominal seat radius is 16.15 mm on 56 sides around the assembly axis, the flange is 15.85 mm and the minimum polygon inradius less the flange radius is 0.274 mm. Verify the proposed flange roll and skirt against a sample before tooling.

## Thumb face, travel and stop

The [grey and blue reference cameras](../../../n64_mechanics/README.md#check-features-outside-the-control-fit)
and the [opened controller after reassembly](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/6.jpg)
show three concentric grooves outside a central pit. In the oblique view
the stem widens towards the head. The old cap had four grooves and a
straight shank. The [independent viewer model](https://github.com/Valkirie/HandheldCompanion/tree/f5bb8b1e9ee8d92b4504fbf2fadd9ee3d66c537e/HandheldCompanion/3DModels/N64)
also flares the stem. That approximation puts the C centres on an 18 mm
horizontal pitch across the cluster. The two donor switches are 19.144 mm
apart in X. Keep the board registration and check all of these nominal
dimensions against a physical sample.

- The pin radius grows 0.045 mm per axial mm from 2.15 mm at Y = 30.70
  to 2.765 mm at the neck. The pilot, stop and crown move with the bearing.
  The rounded octagonal entrance rolls from circumradius 10.03 mm at
  Y = 39.08 to 9.31 mm at Y = 38.40. The prior 9.46 mm trial at
  Y = 40.80 restricted the tapered shaft. Keep the return clear all
  the way to the seat.
- The [turned section](https://github.com/CathedralOS/Fabrica/tree/main/source/geometry/solid_kernel#turn-a-shaft-or-an-annular-guide)
  uses a 1.70 mm radial pitch, 0.39 mm groove depth and a quadratic
  crown. Eight spans per period bound the axial interpolation error below
  0.016 mm along each generating meridian. Forty angular spans give
  0.023 mm maximum radial chord loss at the 7.24 mm rim.
- Run `n64_inspect optics` to sample the [installed head](../../../n64_mechanics/view/optics.omg)
  independently in 16 directions at 0.05 mm pitch. Measure widths
  0.20 mm below the crowned envelope. Each direction has three complete
  runs of air, widths bracketed by 0.80 and 0.90 mm and centre error
  bounded by 0.025 mm. Reinstall the stick FCAD from `0a8964d4` and
  rebuild the inspector. It finds four runs and ten samples outside
  the height allowance in direction zero. The [camera holdouts](../../../n64_mechanics/README.md#check-features-outside-the-control-fit)
  are unchanged. A matched outline alone cannot detect these errors.

### Measure the fixed stick surround

The bearing and tilt stops constrain the two edges of this part. The
centreline of the skirt edge is Y = 33.94 at radius 15.85 mm. Its plane
falls by 0.108 per mm toward the centre grip. The entry corners of the
octagon sit on a level ring at radius 10.03 and Y = 39.08. The earlier
quarter ellipse was vertical at the skirt and horizontal at the octagon.
In the grey oblique photograph the outer lip is distinct and the surface
continues rising towards the opening. The [reassembled
controller](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/6.jpg)
shows the same broad band meeting the eight flats. Inspect the low side
and both registered views with the controls at rest.

Use [Fabrica's annular crown](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/solid_kernel/README.md#turn-a-shaft-or-an-annular-guide)
to connect these constraints. With no inclination the meridian has radius
19.92975 and centre height 21.85809 mm. The tilt diminishes in proportion
to the remaining rise. These are proposed design dimensions. The photos
constrain appearance and neither determines this radius. The grey projected
centre of the fixed skirt still lies about 11 px low with measured control
heights. The same view places the moving cap centre about 2 px low.

Run `n64_inspect optics` on the installed geometry. At 56 directions
halfway between tessellation rays, sample seven radii from 10.80 to
15.30 mm. Undo the inclination and test radial distance against the
design circle within 0.05 mm. This omits the final transition to the
polygon and the skirt roll. The old [elliptic
profile](https://github.com/CathedralOS/Nostalgia/blob/32fc1aeb/tools/n64_cad_compile/controller/controls/stick.omg)
misses by 1.181 mm. The new part misses by at most 0.022 mm on those
392 rays. Recheck the actual moving stack separately. At 0.450 rad
the minimum reported upper clearance is 0.172 mm and the head clears by
2.264 mm. The overtravel check reaches the stop by 0.512 rad.

### Keep the lower pin clear until the upper stop

The workbench limits the length of the two axial tilts to 0.45 rad.
For components a,b in this range, cos(a) cos(b) ≥ cos(√(a²+b²)).
The [Fabrica sweep](https://github.com/CathedralOS/Fabrica/tree/main/source/design/assembly#ball-joints)
checks all orientations inside that cone on the actual triangular faces,
including the octagonal stop. The separation requirement is 0.10 mm
nominal. Read `JOINT_MM` with its fixed triangle indices.

The [overtravel check](retention.omg) bounds first interference without
assuming contact occurs at a corner. In the plane containing the tilt
direction and the resting shaft, take the point at radius 9.34 mm and
Y = 38.40 on the stationary housing. At 0.512 rad its coordinates in
the untilted shaft frame are radius 2.557 mm and Y = 41.514 mm.
Both points lie inside verified annular stock bands with 0.01 mm
allowance on either side in radius and height. The annuli span every
azimuth, including arbitrary shaft twist. A continuous rigid tilt from
rest must therefore reach the upper housing before 0.512 rad.

Check the lower exit all the way to that angle. The previous exit from
`0a8964d4` returns a lower bound of −0.200 mm. Opening the exit from
4.69 to 5.14 mm radius and reworking the three approach stations
brings it to +0.178 mm. The limiting ball allowance is 0.135 mm.
The upper pin has 0.172 mm and the head 2.264 mm at the operating
limit. These bounds assume a fixed centre. They do not identify which
upper face takes first contact or establish the effect of bearing play,
lateral load or wear.

These are design targets for a mechanical prototype. The internal mechanism has no verified optical encoders, return spring, shaft bond, socket retention, contact force or wear model. The unsupported plate and three ear placeholders were removed. No sensor or pickup board is installed. The switch board, Z contact, travel, manufacturing allowances and assembly access still need independent checks. Use a measured sample to set clearances and validate operation before manufacture.

## Rear paddle

In the registered [archived lower](https://github.com/CathedralOS/Nostalgia/blob/ee3d767e/consoles/n64/hardware/enclosure/assets/n64_ctrl_lower_asset.omg), scan axial rays from X = −11 to +11 every 0.25 mm and Z = −24 to −7 every 0.50 mm. The open region spans roughly X = −6 to +6.75 and Z = −22.5 to −8.5. Use these as bounds from a historical tessellation. The trial window is centred at (0.40, −15.50) in XZ, with a nominal face at Y = 4.10 − 0.96(Z + 15.50). The hollow paddle has a 1.40 mm floor measured normal to that face and a separate plunger axis at (0, −13.50) for the Z switch. Check angle and projection against a physical sample.

[The paddle](paddle.omg) uses the same corner centres for the exposed face, barrel, opening, retaining flange and matching interior seat. The core receives the seat before hollowing. The trim cutter passes through the lower case. The 1.05 mm flange overhangs the opening by a nominal 1.20 mm. Inspect every profile station across the 0.36 mm nominal running gap and bearing area. Assembly is from inside the lower shell before the switch plate descends.

The two surfaces intentionally touch at rest. The motion check starts 0.001 mm off the seat. It advances by a fraction of the remaining separation towards the 0.75 mm pressed position. Reverse the direction from 0.25 mm compressed to verify the shoulder blocks withdrawal within 0.001 mm of rest. The workbench also checks the Z matrix with both shoulder keys pressed and released. Emitted files are `n64_paddle.stl` and `n64_paddle.step`.

The [switch carrier](rear/README.md) checks the pressed position against the keeper and the laminate. The switch study includes an undeformed web and a conductive insert. Sliding friction, side load, switch wiring, return force and tactile response require a physical sample.

## Controller cord capture

[grommet.omg](grommet.omg) seats a proposed moulded strain relief in the Ø7.60 mm split bore. [cord_exit.omg](../../../../consoles/n64/hardware/enclosure/controller/cord_exit.omg) sets the axis, depth stops and Ø4.20 mm jacket. Depth D increases towards the console along −Z. Drop the sleeved cable into the lower half before closing the upper shell. The neck has opposing flats for assembly past the stepped joint. Two lateral ears clear the accessory bay sill. A full washer would change the lower contact path and needs a separate insertion check.

### Register the rear bore

The [cord arch](../deck/README.md#cord-arch) is a drawing profile.
Place the bore and shoulders in the [assembly frame](../deck/registration.md#inspect-a-mechanically-registered-part).
Before the change the cord ran at Y = 17.50 mm. With the shell pitched
about 7° that height left both retaining ears below the seam. The upper
could not capture the sleeve and the lower intersected it. Merely shifting
both radii or adding clearance cannot restore the missing upper stop.

Map the old bore midpoint (0, 17.50, −75.45) to (0, 22.591, −76.960).
Keep the jacket parallel to assembly −Z at Y = 22.56. Check the two
stops independently. Before boring, sections through the registered rear
wall at X = 4.20 reached D = 78.16 outside near Y = 23. The stepped
parting lip crossed this column near Y = 24. At X = 5.80, Y = 25.0
the inner face reached D = 75.12. The proposed ear and collar stops
are D = 74.65 and 78.58. Their travel depends on the local slope and
which half the stop contacts. The boot runs from D = 68.70 to 84.00.

Check the flats at the midpoint between stops and the outer flange
0.58 mm beyond the second stop. Rebuild both halves and the retainer
together. On the revised pair the measured seated gap is 0.287 mm.
Upper and lower pull travel are 0.490 and 0.680 mm, push travel
0.517 and 0.389 mm respectively. The ears now lie above the service
opening. Their old slot in the receiver would cut an unrelated pocket.
With the new FCAD installed, run the [harness inspection](../../joybus/README.md)
to verify the loaded pose, free length, bend and shell clearance.

The controller build checks two opposed 8 mm assembly paths at 0.05 mm required separation, seated clearance of at least 0.18 mm, and axial contact within 0.90 mm in each direction on both halves. A missing contact witness fails the check. Review the two `GROMMET` records and check the finished sections across the flats, outer flange, ear depths and through bore. Install the reviewed `build/n64_grommet_asset.omg` under hardware `enclosure/assets/controls/`. Exchange solids are `build/n64_grommet.stl` and `build/n64_grommet.step`.

The proposed flexible boot assumes a bonded jacket in a nominal line fit. The rigid geometry check cannot set the material, bond specification, side-load pull rating, fatigue life or tolerance stack. Establish those on a physical assembly. No original cable dimensions have been verified on a specimen.

## Rear identification

The [rear tool](rear_legend.omg) cuts the bowed wall of the [accessory receiver](../pak_bay.omg)
and fuses raised characters to its floor. The lettering and deeper end pockets are part
of the lower housing in the runtime asset, STEP and STL. Both housing assets use the
same local exposure query at export.

The [rear photograph](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg)
shows the placement between finger scoop and cable bore and the longer recessed band.
Its proportions inform the nominal 49 × 7.1 mm field. The product uses its own single
line of lettering. Dimensions, draft and finish are design choices pending a tool trial.

The registered end pockets near |X| = 23 span approximately Y = 8–14 mm.
The field centre moves from Y = 1.10 to 10.70 mm to match this placement.
Above the bore floor the uncut blank is solid. Before cutting the pocket,
take the back of the full section there. On the finished lower, cast from
outside along +Z and require a complete inward and outward crossing for
the first wall at every witness.

Twenty-five measured sections carry the field across the crown, with 0.33 mm nominal
depth in the middle and 0.68 mm at the two ends. The letters use the same −Z draw
and follow local secant slopes. [Fabrica's positive dies](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/README.md#drafted-markings)
extend 0.18 mm into the seat and project 0.22 mm above it. The sixteen bodies and
five open counters must give Euler characteristic 22 before the union.

Run `controller` and inspect `REAR_MARK`. On the finished part each sampled stroke must
rise 0.15–0.30 mm. Another five probes check field and pocket depths against the uncut skin.
All 21 rays require at least 3.0 mm between the exterior and the inner face of the receiver.
With a 0.10 mm relief the glyph union still succeeds but the finished rise reads only
0.097–0.112 mm and the export stops. These are local section checks. They do not
establish global minimum wall, tool access or mold release. Confirm the engraving in both the rear and quarter [Pak views](../../../n64_mechanics/README.md).
