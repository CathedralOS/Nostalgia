# NUS-005 shoulder keys

Run the [CAD compiler](../../README.md) with `controller`. [Shared dimensions](../../../../consoles/n64/hardware/enclosure/controller/shoulder/layout.omg) use millimetres. The lever drawing plane is X,D with rear depth D = −Z. Its normal is +Y. [Motion](../../../../consoles/n64/hardware/enclosure/controller/shoulder/motion.omg) rotates the exported key in this frame before placing it at the solved desk pitch.

## Evidence and design choices

The [controller teardown](https://github.com/SaifSabban/N64-WirelessControllerMod/blob/a16913c54285d93179c4f2024222964697c1a0a0/Extra/Images/9.jpg) shows inboard hinges and upright contact boards. The [open housing](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/4.jpg) and [rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) also show the supports, labels and taper. These modified units provide qualitative evidence only. J3 and J4 on the [reference board](../../../../consoles/n64/hardware/board/controller_reference.md) locate lead terminations. A switch centre cannot be inferred from the hole pair alone.

The pivot locations, angles and dimensions are a proposed mechanism. Each pin turns about Y. The left and right keys rotate +0.032 and −0.032 rad respectively. Fit both pins to the lower shell before closing the upper half. Each key stays in both journals through the nominal stroke. The finger surface has a 0.90 mm edge round and [recessed legend](legend.omg). The rear return rises above the board top while the separate arm sits inboard of the return. The tapered underside follows the grip. [Both tools](solid.omg) use the same swinging profile. A relief below the PCB opens the actuator side of the key toward the switch. Omitting that relief left a thin film across the slot.

## Shell around the slot

At X = 40 mm the previous lower skin ended at D = 60.18 mm while the key started at D = 62.14 mm. The 1.96 mm gap in plan exposed the underside of the PCB. Compare sections 0.025 mm below the nominal tapered sill and 0.01 mm above the key bottom. [Four cage rows](../shoulders.omg) now carry the lower skin to D = 64.09 mm at that station. The nominal 0.32 mm axial gap remains. Moving only the lower tangent row folded the offset surface.

The [pocket](solid.omg) opens the actuator window through Y = 21.50 mm, then returns to the normal key envelope by Y = 22.05 mm. The [return](return.omg) reserves stock from Y = 22.15 mm across the opening and down beside each lever tip. The [donor outline](../../../../consoles/n64/hardware/board/controller_profile.omg) locates the inside wall. These are proposed fit dimensions. Check the pad, guides, board and both keys together.

The pocket removes the ordinary parting lip. The return follows the donor bevel at 1.20 mm setback along D at board height. The revised lower course adds 1.00 mm of material in the centre of the return and tapers back to the original bevel between Y = 21.10 and 21.92 mm. The lowest position of the board clearance gauge is 22.15 mm. Increasing stock through the whole height failed the board check. The 31.30 mm blade keeps the original curvature, switch station and pivot. Recheck erosion of either wall whenever the swept tip moves.

## Check the joint

Run `n64_inspect joints` and `n64_inspect trace-joints` in separate directories using [the assembled inspector](../../../n64_mechanics/README.md). Check both shoulder recesses at rest and pressed. The older 34.25 mm blade let both side cameras see through the split. A 32.10 mm blade and overlap starting at |X| = 66.18 mm passed those views and the original two stations. The mirrored oblique camera still saw 9 pixels of the board at rest, 8 pressed, at the left end wall. The first sightline ran through the 0.18 mm parting gap near X = −64.17, D = 47.56 mm.

Start the step at |X| = 62.15 mm. [Finished measurements](return.omg) retain X = ±66.4, D = 47.4 and 48.7 mm, and add 39 stations on each return parallel to the actual board bevel at 0.10 mm pitch. Each of the 80 pairs must meet both clearance targets within 0.005 mm and give at least 0.35 mm positive vertical overlap. Restoring the old start and 32.10 mm blade to this build fails `SHOULDER_RETURN_FAILED`. The geometry checks and the camera views are independent. They sample the joint and do not establish closure from every possible angle.

### Check the lateral path as well

The extended lip cleared the rear camera but created an open path along the joint. At rest the left and right views then showed 5 and 13 board pixels. A short perpendicular turn in the return left the side path open. A diagonal turn thinned the tongue below the 1 mm stock limit after allowance.

[Both halves](../../controller_compile.omg) now split on a shared ramp under the actuator. [Its height field](return.omg) falls by 2.08 mm at |X| = 59.375, at depths 45.00 through 56.25. It returns to the previous surface at the adjacent grid stations, 11.875 mm away along X and 11.25 along D. The nominal joint gap and lever stroke stay unchanged.

The [Fabrica fan](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/parting.omg) tests 17 outside stations per side from D = 48.92 to 50.92 at |X| = 68.35. Each looks inwards 2.70 mm with five offsets up to ±0.432 along the depth axis. Allow a vertical slope of ±0.01 along each sightline. Require at least 0.10 mm remaining overlap and both 0.18 mm axial gaps within ±0.005. This is a geometric reserve. Assess shrink, warpage and registration separately.

To reproduce the previous failure, keep the extended lip and set the ramp height to zero. The first paths have signed reserves of −0.181 and −0.204 mm. A 1.28 mm fall cleared the original cameras with only 0.029 mm on the right. At 1.76 mm that reserve rose to 0.139. At 2.08 mm the left and right minima are 0.292 and 0.211. Read both indexed minima on the `SHOULDER_FAN` line.

### Inspect the hinge end

A four-sample inspection caught a path missed by all the earlier views. One sample in each left paddle pose crossed the 0.18 mm split near |X| = 30.5, D = 62.87 and Y = 18.27. The ray continued to the main board. The distal ramp and rear overlap tests both passed.

The [saddle](solid.omg) now carries 1.18 mm more stock on the inboard side. It narrows between Y = 20.25 and 21.30, clearing the registered PCB. The [joint](return.omg) turns along |X| = 30.20 from D = 59.30. Keeping the extra stock at full height would violate 5171. Earlier straight roots with small or zero extensions left only 0.84 and 0.42 mm of local lower wall respectively after allowance.

Read `HINGE_FAN` after `SHOULDER_FAN`. Each end has 17 outer stations spanning D = 62.50–66.50, with five yaw choices travelling 1.10 mm inward, advancing 1.925 ± 0.40 mm toward the board. Bound both signs of pitch up to a tangent of 0.115 and require at least 0.100 mm nominal reserve. The opposite-side rays measure the actual upper leaf and lower floor. Two rays from above would hit a disconnected skin about 8 mm higher.

The tapered build measured 0.109 and 0.112 mm. Retaining the new saddle but removing only the hinge step gives −0.584 and −0.588 mm at the first paths and fails `SHOULDER_RETURN_FAILED`. Restoring the earlier straight saddle as well misses the inner leaf entirely. This samples nominal geometry. Check assembled warp, drift and fit before release.

## Checks

[Finished geometry](fit.omg) supplies all limiting faces. Compile output reports the lower then upper full-stroke clearance bounds and a point on each limiting moving region in its rest pose. The nominal shell minimum is 0.05 mm. For the PCB, split the stroke into eight equal intervals. Rotate the key to each midpoint, clip against [all profile edges](../../qualification/joints/perimeter.omg) over the extended height band and subtract the registration allowance and the longest remaining arc of any key vertex in that interval. Require 0.10 mm residual. Seventeen axial sections check the pin, blind ends and both shoulder lands. These tests address rigid parts on the intended axes.

[Workbench checks](../../../../apps/workbench/nus001/view_review.omg) compare the resolved pivot and tip to the CAD orbit under L alone, R alone, both together and release. Inspect both sloping board edges from the rear and the underside of the board from two oblique directions at rest, half stroke and full stroke. See [GATE_15_UNDERSIDE](../../../../apps/workbench/nus001/README.md) for sampling and accepted parts. The original r5 assembly exposed 210 of the 224 sampled targets at rest. Occlusion is a sampled check.

## Bearing and wear allowances

The proposed pivot is at X = ±35.50, D = 59.65 mm. An early trial at D = 59.80 left only 0.92 mm nominal radial wall in the lower shell. A later trial at D = 59.55 gave 0.066 mm clearance against the registered PCB at the upper bearing. The intermediate position with Ø1.72 molded pins, Ø2.00 blind journals and a shared saddle extending 2.20 mm toward the board from each pivot retains material while leaving the bare-board edge accessible. Check each new shell against both constraints.

[Measurements](bearing.omg) and [qualification checks](../../qualification/joints/shoulder.omg) use these limits.

- Codes 4210–4211 use the signed angular sweep of all final triangles. The first face is the moving key and its neighbor belongs to the indicated shell. The witness is on the limiting region at rest. Code 4212 pairs a midpoint key face with the stock edge index. The witness is on that edge. The maximum arc remainder covers continuous travel.
- Code 4213 casts 32 radial rays on three planes in each engaged journal. Two planes straddle the engaged length 0.025 mm inside each end and a third lies at its midpoint. Apply the PA12 profile to the narrowest observed wall. The witness and its two faces belong to the limiting shell. These sparse rays cannot bound every surface between them.
- Codes 4214–4216 assume finished bore and pin radii each held within 0.02 mm, relative axis error up to 0.04 mm, total axial stack error up to 0.10 mm and a 0.03 mm wear allowance. Inspect and finish bores and pins before assembly. Check the smallest bore against the largest pin. Compare the largest worn play to the radial opening allowance. At one blind end the other journal can lose both axial gaps. The 1.55 mm projection leaves 0.78 mm engagement after 2 × 0.32 mm gaps, axial error and wear.
- Code 4217 screens a 5 N radial reaction on one bearing at minimum projected area against the project's 5 MPa pressure limit. Reaction is a load case. Determine actual reactions from finger, pad and stop force measurements. Code 4220 subtracts the full worn parallel-axis play from the bare-board sweep bound. Verify tilt, flexure, axial play and combined errors separately.

The fit budgets and load are unverified engineering assumptions. Screen the as-built assembly at both travel limits and after cycling. Measure tip motion, pad return, stop force, pin bending, ovality and wear under load. Codes 4218–4219 remain unresolved.

## Upright switch and wire clearance

Run `qualify` for the [guide](socket.omg), [insertion and contact tests](interface.omg) and `build/shoulder-gauge.step`. This analytic STEP is a **12 × 5 × 1 mm unpowered plate** for both guides. It does not contain a contact pattern. Fit the loose plate from above before the main board. Wire the intended assembly separately.

The local origin is 21.40 mm along the released key centreline. T follows the arc, N points rearward from its centreline and Y points up. Centre the plate on T = 0. Its bottom is Y = 16.75 mm and its back bears on N = −5.95 mm. The 12.40 × 1.30 mm channel supports the bottom 3.50 mm. Opposed lips leave a 9.60 mm opening for the actuator. The upper 1.50 mm remains accessible. In a first trial the 4.70 mm guide entered the proposed solder allowance by up to 0.77 mm.

- Code 4221 sweeps a 12.20 × 5.10 × 1.10 mm prism along Y, centered in the slot. The upper closure uses reversed motion. Stop 0.01 mm short and check 15 seating sections on the nominal backed footprint. This checks centred insertion and nominal seating. The lips have no latch. The full assembly, lead routing, vibration and retention still require a trial.
- Codes 4222–4223 measure the key at both stroke endpoints on the proposed pad axis. The assumed pad radius is 2.10 mm and free height is 3.10 mm. The released gap of about 3.00 mm gives 0.10 mm initial compression, followed by about 0.56 mm of travel. Verify the actual force curve, height, wipe and switch point.
- Codes 4224–4226 check J3/J4 lead and stock clearances. The [pinned KiCad source](../../../../consoles/n64/hardware/board/controller_reference.md) has paired pads at X = −43.868 and +44.448 mm, each at D = 50.50 and 53.00 mm. Envelope each pair using a capsule around the 2.286 × 1.524 mm pad corners plus registration allowance. Assume solder extends 1.50 mm below the lowest registered board. The coupon-to-stock height margin includes 0.10 mm extra coupon height. Code 4227 leaves wiring and electrical closure unverified.
- Codes 4228–4229 cast inward sections on both shells through every triangle centroid in the shoulder region. The search extends 4 mm. The first crossing contributes only when its outward normal lies within 30° of the ray. Check both measured sections and attempted rays. This catches thin films in the cut where the global area sample can miss them. The common cradle and flat web pocket keep the bearings connected to the shell. These samples do not bound every point.

Physical switch return, stop contact, journal wear, wiring and assembly stack-up require verification before release. Compare nominal lever travel with the 0.50 mm actuation target in the [trial](../../qualification/trial.omg). Neither a screen capture nor a mesh separation test establishes electrical closure.
