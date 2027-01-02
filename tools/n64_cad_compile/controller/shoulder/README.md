# NUS-005 shoulder keys

Run the [CAD compiler](../../README.md) with `controller`. [Shared dimensions](../../../../consoles/n64/hardware/enclosure/controller/shoulder/layout.omg) use millimetres. The lever drawing plane is X,D with rear depth D = −Z. Its normal is +Y. [Motion](../../../../consoles/n64/hardware/enclosure/controller/shoulder/motion.omg) rotates the exported key in this frame before placing it at the solved desk pitch.

## Evidence and design choices

The [controller teardown](https://github.com/SaifSabban/N64-WirelessControllerMod/blob/a16913c54285d93179c4f2024222964697c1a0a0/Extra/Images/9.jpg) shows inboard hinges and upright contact boards. The [open housing](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/4.jpg) and [rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) also show the supports, labels and taper. These modified units provide qualitative evidence only. J3 and J4 on the [reference board](../../../../consoles/n64/hardware/board/controller_reference.md) locate lead terminations. A switch centre cannot be inferred from the hole pair alone.

The pivot locations, angles and dimensions are a proposed mechanism. Each pin turns about Y. The left and right keys rotate +0.032 and −0.032 rad respectively. Fit both pins to the lower shell before closing the upper half. Each key stays in both journals through the nominal stroke. The finger surface has a 0.90 mm edge round and [recessed legend](legend.omg). The rear return rises above the board top while the separate arm sits inboard of the return. The tapered underside follows the grip. [The slot and the key](solid.omg) share the hinge and actuator datums. A relief below the PCB opens the actuator side of the key toward the switch. Omitting that relief left a thin film across the slot.

## Finger face and free-end travel

At rest the original 3.90 mm bar sat about 2 mm proud of the bare
upper between |X| = 39 and 43, but fell behind it near the free end.
It passed the hinge and PCB clearances. Check whether a finger can
still reach the moving surface at the end of the stroke.

[The layout](../../../../consoles/n64/hardware/enclosure/controller/shoulder/layout.omg)
retains the pivot, switch station and contact arc. The
[Fabrica facing](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/mechanics/enclosure/swing_cap.omg)
changes thickness from 2.85 mm inboard to 5.20 mm at the tip. The
transition follows cubic easing along the finger face. Use its normal
for the bevel rings and the engraving die. The opposite rail retains
the switch contact. The 3.35 mm web finishes under the finger surface.

The free-end radius and centre shift each add 0.65 mm towards the
finger. A 31.30 mm lever caused interference at |X| = 65.86 below
and 64.97 above. The 30.20 mm lever restores the original 64.98 mm
lateral reach. The former slot still assumed a uniform 31.30 mm bar.
It overcut the lower web at the narrower root when the joint moved.
Use Fabrica's `faced_pocket` with the **same lever and facing** as
the moving part. It accounts for both shifted end centres and the
change in thickness along the slot. Check the final laminate and
both shells throughout the stroke. The revised assembly has nominal
bounds of 0.100 mm below and 0.101 mm above on each side. PCB
reserves are 0.527 and 0.560 mm on L and R.

Read `SHOULDER_PROJECTION` during `controller`. The [probe](interface.omg)
compares rearward reach against the upper wall at Y = 25.00 mm. Cast
from behind into the key at Y = 23.30 mm, above the engraving. Sample
|X| = 40…60 at 0.50 mm pitch at rest and fully pressed. Transform the
ray into the rest frame for the pressed measurement. At each station
the finger face must project beyond the wall. An independent ray 1.50 mm
along the arc must find the bridge covered within 0.05 mm of the nominal
face. These samples do not establish comfort, or a continuous bound on
access to the tip.

| Minimum projection, mm | Rest | Pressed |
| --- | ---: | ---: |
| Straight thickness, 31.30 mm | −0.244 | −1.069 |
| Taper, 30.20 mm | 1.080 | 0.285 |

For the negative control set both additions to zero, set `ARC_MM` to
31.30 and restore the 4.75 mm arm. The left shell clearance bounds
still pass. The projection screen rejects the key at |X| = 60.

Use the same [held-out camera columns](../deck/README.md#plan-turn-above-l-and-r)
with the revised shells in both runs. Compare the shell and both
released paddles together. The blue cord occludes much of the right
cheek. These pixel errors are photograph comparisons only.

| Camera and columns | Prior RMS, px | Revised RMS, px |
| --- | ---: | ---: |
| Grey 230…390 | 4.36 | 3.94 |
| Grey 570…690 | 6.20 | 5.21 |
| Blue 125…288 | 8.50 | 7.73 |
| Blue 640…675 | 12.08 | 8.62 |

### Shoulder height in the mechanical frame

The current height still disagrees with the [archive](../README.md#face-and-grip-reference).
Apply the −2.616 mm lower registration along raw Y first, then the
[mechanical transform](../deck/registration.md#establish-two-frames)
to both halves. Section each half of `ee3d767e` at fixed X.
Keep section endpoints within 0.9 mm of that half's greatest D.
Subtract the highest lower Y from the lowest upper Y. Compare this
estimate of the open height with the nominal cut between Y = 24.82
and Y = 14.78 + 0.064 × (|X| − 35.50) mm.

| Absolute X, mm | Archive L, mm | Archive R, mm | Nominal cut, mm |
| ---: | ---: | ---: | ---: |
| 35 | 13.24 | 13.54 | 10.07 |
| 40 | 12.30 | 12.63 | 9.75 |
| 50 | 10.45 | 10.78 | 9.11 |
| 60 | 8.60 | 9.00 | 8.47 |

From 35 to 60 mm the archive's sill rises by 4.70 mm on L and
4.60 mm on R. The upper edge stays near Y = 29 mm. The current
sill rises by only 1.60 mm. Absolute Y registration and the
uncalibrated meshes are uncertain. A common Y translation cannot
change these heights. Review the lever, shell joint, switch guides
and board together before adopting the steeper sill.

## Shell around the slot

At X = 40 mm the previous lower skin ended at D = 60.18 mm while the key started at D = 62.14 mm. The 1.96 mm gap in plan exposed the underside of the PCB. Compare sections 0.025 mm below the nominal tapered sill and 0.01 mm above the key bottom. [Four cage rows](../shoulders.omg) now carry the lower skin to D = 64.09 mm at that station. The nominal 0.32 mm axial gap remains. Moving only the lower tangent row folded the offset surface.

The [pocket](solid.omg) opens the actuator window through Y = 21.50 mm, then returns to the normal key envelope by Y = 22.05 mm. The [return](return.omg) reserves stock from Y = 22.15 mm across the opening and down beside each lever tip. The [donor outline](../../../../consoles/n64/hardware/board/controller_profile.omg) locates the inside wall. These are proposed fit dimensions. Check the pad, guides, board and both keys together.

The pocket removes the ordinary parting lip. The former return gained
1.00 mm of stock below the board by moving its inboard wall toward
the board until Y = 21.10 mm and tapering it back by Y = 21.92 mm.
This left a reverse draft. Keep the return straight in Y along the
donor bevel. The lowest position of the board gauge is 22.15 mm.
Its profile and the two locator bounds are asymmetric. Set back
1.15 mm along D on L and 1.01 mm on R. These dimensions place the
steps clear of both fans. Using 1.01 mm on both sides left 0.016 mm
of reserve at the left bevel after registration allowance. A symmetric
1.07 mm setback merging into the old 1.20 mm setback by |X| = 66.60
failed the first right lateral sightline.

### Check both ends of the pocket

A cutter extended across the root tangent cleared the web above the journal.
It grazed the upper shell beside the free end. On the revised brow, 4228
found raw local sections of 0.016 and 0.002 mm near |X| = 65.0, Y = 24.0,
D = 55.3. Motion tests alone passed. Extend the cutter out to free air
where it crosses either the root at rest or the tip at mid-stroke.
Both opening passes use the same offset rule. Recheck 4228 on both halves
and the complete stroke when changing the arc or the shell shoulder.

### Support under the journal

Inspect material continuity before checking axial clearance. An early
deeper shell with the former flat reservation to Y = 8.00 mm gave two
intervals at X = 35.50, D = 59.65. The skin reached Y = 5.647…7.485 and
the journal Y = 8.000…14.430 mm. Both outermost stops were correct. The
pin sweep and end clearance missed the 0.515 mm air space between them.
The [axial section](../../axial.omg) now compares the first oriented
entry and exit to both extents within 0.005 mm at each of the original
17 stations per journal. A split material span fails the build.

[Reserve the support](solid.omg) through the cavity bounds. Expand the
foot 0.02 mm per mm toward the skin and allow 0.88 mm extra stock
towards the board until 0.35 mm above the pocket floor. Ease back over
1.65 mm before the split. Without that stock the right web near X = 40,
D = 58 measured 0.542 mm after the PA12 allowance. Carrying it through
the joint instead left a detached chip at Y = 18.71 mm. Check both
the local wall survey and single-component finish. The finished journal
has a continuous 5.641…14.430 mm span on axis. Assess the thicker root
for distortion and possible coring independently of the pin clearance.

### Brace the inboard guide

The inboard lip of each [switch guide](socket.omg) now continues along
the lower shell towards the journal. The 7.50 mm brace is 1.60 mm thick
along N. Its inboard end steps back 0.60 mm towards the card along N to
follow the working stroke. Keep the card lip at its original normal
coordinate and use the same floor anchorage for all corners. Carrying
the slope through the lip reduced the local section to 0.947 mm.
Omitting the setback reduced the swept clearance bound to 0.013 mm.

Check with `n64_inspect pak` and `n64_inspect four-pak` in separate
directories. The gap below the old key and guide let the rear view see
the main board in 83 pixels. A 6 mm extension left 7 pixels, or 49
four-sample rays. Extending the journal *above* the joint instead
interfered with shell closure at 2.479 mm. The 0.32 mm play, seating
and board position stay unchanged. The open mouth intentionally
exposes internals. Pair the installed view with the section and motion
tests before assessing tolerance, assembly and cable routing on a prototype.

## Check the joint

Run `n64_inspect joints` and `n64_inspect trace-joints` in separate directories using [the assembled inspector](../../../n64_mechanics/README.md). Check both shoulder recesses at rest and pressed. The older 34.25 mm blade let both side cameras see through the split. A 32.10 mm blade and overlap starting at |X| = 66.18 mm passed those views and the original two stations. The mirrored oblique camera still saw 9 pixels of the board at rest, 8 pressed, at the left end wall. The first sightline ran through the 0.18 mm parting gap near X = −64.17, D = 47.56 mm.

Start the step at |X| = 62.15 mm. [Finished measurements](return.omg) retain X = ±66.4, D = 47.4 and 48.7 mm, and add 39 stations on each return parallel to the actual board bevel at 0.10 mm pitch. Each of the 80 pairs must meet both clearance targets within 0.005 mm and give at least 0.35 mm positive vertical overlap. Restoring the old start and 32.10 mm blade to the first stepped build failed `SHOULDER_RETURN_FAILED`. The geometry checks and the camera views are independent. They sample the joint and do not establish closure from every possible angle.

### Check the lateral path as well

The extended lip cleared the rear camera but created an open path along the joint. At rest the left and right views then showed 5 and 13 board pixels. A short perpendicular turn in the return left the side path open. A diagonal turn thinned the tongue below the 1 mm stock limit after allowance.

[Both halves](../../controller_compile.omg) now split on a shared ramp under the actuator. [Its height field](return.omg) falls by 2.08 mm at |X| = 59.375, at depths 45.00 through 56.25. It returns to the previous surface at the adjacent grid stations, 11.875 mm away along X and 11.25 along D. The nominal joint gap and lever stroke stay unchanged.

The [Fabrica fan](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/parting.omg) tests 17 outside stations per side from D = 48.92 to 50.92 at |X| = 68.35. Each looks inwards 2.70 mm with five offsets up to ±0.432 along the depth axis. Allow a vertical slope of ±0.01 along each sightline. Require at least 0.10 mm remaining overlap and both 0.18 mm axial gaps within ±0.005. This is a geometric reserve. Assess shrink, warpage and registration separately.

To reproduce the previous failure, keep the extended lip and set the ramp height to zero. The first paths have signed reserves of −0.181 and −0.204 mm. A 1.28 mm fall cleared the original cameras with only 0.029 mm on the right. At 1.76 mm that reserve rose to 0.139. At 2.08 mm the revised left and right minima are 0.291 and 0.185. Read both indexed minima on the `SHOULDER_FAN` line.

### Inspect the hinge end

A four-sample inspection caught a path missed by all the earlier views. One sample in each left paddle pose crossed the 0.18 mm split near |X| = 30.5, D = 62.87 and Y = 18.27. The ray continued to the main board. The distal ramp and rear overlap tests both passed.

The [saddle](solid.omg) used to widen 1.18 mm inboard and narrow again
from Y = 20.25 to 21.30 mm. At X = 29.375, D = 60.125 the upper half
then had stock at Y = 18.400…20.922 and 27.104…30.178 mm. Both the
motion and sightline tests passed across the 6.182 mm void.

Keep the lower foot's 1.18 mm extension beside the Pak housing, then reduce the
extension to 0.49 mm through the joint. Widen toward the upper
roof by 0.02 mm per mm from Y = 18.40 mm. Move the
[joint](return.omg) to |X| = 30.63 from D = 59.95. An earlier
30.54 mm step with the long uniform slot kept the board clear
but left 0.779 mm of lower wall after finishing allowance.

Check `SHOULDER_RETURN_OK stations=80 filled_columns=112`. On each
side measure the upper at |X| = 29.375 and D = 60.125…65.375 in
0.25 mm steps. For the outer end measure at |X| = 62.60…65.90 in
0.10 mm steps at 1.175 mm rearward of the bevel of the finished
board. At each station compare the first material span from below
to both extrema within 0.005 mm. Require entry between Y = 18.00
and 20.00 and a roof at or above 25.50 mm. Repeating this with the
upper STL at `43189045` found split sections on all 112 columns. The revised
STL fills all 112. At the first right hinge section the interval is
continuous at Y = 18.400…30.178 mm.

Read `HINGE_FAN` after `SHOULDER_FAN`. Each end has 17 outer stations spanning D = 62.50–66.50, with five yaw choices travelling 1.10 mm inward, advancing 1.925 ± 0.40 mm toward the board. Bound both signs of pitch up to a tangent of 0.115 and require at least 0.100 mm nominal reserve. The opposite-side rays measure the actual upper leaf and lower floor. Two rays from above would hit a disconnected skin about 8 mm higher.

The straight return with drafted hinge measured 0.155 and 0.151 mm. In the former tapered build the minima were 0.109 and 0.112 mm. Removing only the hinge step in that build gave −0.584 and −0.588 mm at the first paths and failed `SHOULDER_RETURN_FAILED`. Restoring the earlier straight saddle as well misses the inner leaf entirely. This samples nominal geometry. Check assembled warp, drift and fit before release.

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
- Code 4232 checks the entire upright coupon channel against the 106-sided board, including all four plan edges and containment. Pass the full 12.40 × 1.30 mm footprint and the 5.10 mm height envelope to Fabrica's [profile prism check](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/profile_prism.omg). Bound planar drift at every board vertex and use the largest result. The current assembly leaves 0.300 mm on each side to reporting precision. Keep 4226 as the independent height requirement. This test assumes an upright card. Verify lean and retention separately.
- Codes 4228–4229 cast inward sections on both shells through every triangle centroid in the shoulder region. The search extends 4 mm. The first crossing contributes only when its outward normal lies within 30° of the ray. Check both measured sections and attempted rays. This catches thin films in the cut where the global area sample can miss them. The common cradle and flat web pocket keep the bearings connected to the shell. These samples do not bound every point.

Physical switch return, stop contact, journal wear, wiring and assembly stack-up require verification before release. Compare nominal lever travel with the 0.50 mm actuation target in the [trial](../../qualification/trial.omg). Neither a screen capture nor a mesh separation test establishes electrical closure.
