# NUS-005 shoulder keys

Run the [CAD compiler](../../README.md) with `controller`. [Shared dimensions](../../../../consoles/n64/hardware/enclosure/controller/shoulder/layout.omg) use millimetres. The lever drawing plane is X,D with rear depth D = −Z. Its normal is +Y. [Motion](../../../../consoles/n64/hardware/enclosure/controller/shoulder/motion.omg) rotates the exported key in this frame before placing it at the solved desk pitch.

## Evidence and design choices

The [controller teardown](https://github.com/SaifSabban/N64-WirelessControllerMod/blob/a16913c54285d93179c4f2024222964697c1a0a0/Extra/Images/9.jpg) shows inboard hinges and upright contact boards. The [open housing](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/4.jpg) and [rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) also show the supports, labels and taper. These modified units provide qualitative evidence only. J3 and J4 on the [reference board](../../../../consoles/n64/hardware/board/controller_reference.md) locate lead terminations. A switch centre cannot be inferred from the hole pair alone.

The pivot locations, angles and dimensions are a proposed mechanism. Each pin turns about Y. The left and right keys rotate +0.035 and −0.035 rad respectively. Fit both pins to the lower shell before closing the upper half. Each key stays in both journals through the nominal stroke. The finger surface has a 0.90 mm edge round and [recessed legend](legend.omg). The rear return rises above the board top while the separate arm sits inboard of the return. The tapered underside follows the grip. [The slot and the key](solid.omg) share the hinge and actuator datums. A relief below the PCB opens the actuator side of the key toward the switch. Omitting that relief left a thin film across the slot.

## Finger face and free-end travel

At rest the original 3.90 mm bar sat about 2 mm proud of the bare
upper between |X| = 39 and 43, but fell behind it near the free end.
It passed the hinge and PCB clearances. Check whether a finger can
still reach the moving surface at the end of the stroke.

[The layout](../../../../consoles/n64/hardware/enclosure/controller/shoulder/layout.omg)
specifies the pivot, switch station and contact arc. The
[Fabrica facing](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/mechanics/enclosure/swing_cap.omg)
changes thickness from 2.85 mm inboard to 5.20 mm at the tip. The
transition follows cubic easing along the finger face. Use its normal
for the bevel rings and the engraving die. The opposite rail retains
the switch contact. The 4.80 mm arm finishes under the finger surface.

The free-end radius and centre shift each add 0.65 mm towards the
finger. In the earlier horizontal assembly a 31.30 mm lever caused
interference at |X| = 65.86 below and 64.97 above. A 30.20 mm lever
restored the original 64.98 mm lateral reach. The former slot still assumed a uniform 31.30 mm bar.
It overcut the lower web at the narrower root when the joint moved.
Use Fabrica's `faced_pocket` with the **same lever and facing** as
the moving part. It accounts for both shifted end centres and the
change in thickness along the slot. Check the final laminate and
both shells throughout the stroke. In the registered assembly
the inboard end retreats 0.95 mm along the curve to leave stock
beside the joint. The contact centre is 21.35 mm along the new arc.
A 30.35 mm trial ended at |X| = 65.02 mm, still open at |X| = 65.
The 29.70 mm lever keeps the contact station fixed and leaves shell
at both 65 mm sections. The archive is closed on L and partly open
on R there. The first opening at |X| = 33 is still 1–2 mm outboard
of the archive. Check these corner uncertainties on a donor.

Read `SHOULDER_PROJECTION` during `controller`. The [probe](interface.omg)
compares rearward reach against the upper wall at Y = 24.30 mm. Cast
from behind into the key at Y = 22.58 mm, above the engraving. Sample
|X| = 40…60 at 0.50 mm pitch at rest and fully pressed. Transform the
ray into the rest frame for the pressed measurement. At each station
the finger face must project beyond the wall. An independent ray 1.50 mm
along the arc must find the bridge covered within 0.05 mm of the nominal
face. These samples do not establish comfort, or a continuous bound on
access to the tip.

| Minimum projection, mm | Rest | Pressed |
| --- | ---: | ---: |
| Straight thickness, 31.30 mm | −0.244 | −1.069 |
| Taper, 30.20 mm in previous frame | 1.080 | 0.285 |
| Registered rails, 30.35 mm | 1.494 | 0.675 |
| Registered rails, 29.70 mm | 1.533 | 0.714 |

In the horizontal assembly, setting both additions to zero, setting
`ARC_MM` to 31.30 and restoring the 4.75 mm arm still passed left
shell clearance. The projection screen rejected the key at |X| = 60.

Use the same [held-out camera columns](../deck/README.md#plan-turn-above-l-and-r)
when comparing both assemblies. This table records the earlier facing change in the horizontal assembly. Compare the shell and both
released paddles together. The blue cord occludes much of the right
cheek. These pixel errors are photograph comparisons only.

| Camera and columns | Prior RMS, px | Revised RMS, px |
| --- | ---: | ---: |
| Grey 230…390 | 4.36 | 3.94 |
| Grey 570…690 | 6.20 | 5.21 |
| Blue 125…288 | 8.50 | 7.73 |
| Blue 640…675 | 12.08 | 8.62 |

### Shoulder height in the mechanical frame

Apply the −2.616 mm lower registration along raw Y first, then the
[mechanical transform](../deck/registration.md#establish-two-frames)
to both halves of [archive](../README.md#face-and-grip-reference)
`ee3d767e`. Subtract 4.80 mm from mechanical Y for the assembly datum.
For the initial fit, section each half at fixed X. Keep endpoints within 0.90 mm
of that half's greatest D. Subtract the highest lower Y from the
lowest upper Y. The old 0.064 taper rose only 1.60 mm in 25 mm.
The archive rises 4.70 on L and 4.60 on R. A common Y translation
cannot change the open heights.

| Absolute X, mm | Archive L, mm | Archive R, mm | Old cut, mm | New cut, mm |
| ---: | ---: | ---: | ---: | ---: |
| 35 | 13.24 | 13.54 | 10.07 | 13.39 |
| 40 | 12.30 | 12.63 | 9.75 | 12.47 |
| 50 | 10.45 | 10.78 | 9.11 | 10.63 |
| 60 | 8.60 | 9.00 | 8.47 | 8.79 |

The aperture runs from Y = 10.80 + 0.184 × (|X| − 35.50) to
Y = 24.10 mm. The key is inset 0.32 mm at each edge. Its web turns
between Y = 12.82 and 22.88 mm in a flat pocket 0.32 mm wider at
each end along the axis. The upper seat finishes 0.25 mm below the
upper return. A 0.05 mm difference left an unresolved non-neighbour
pair at (42.065, 23.433, −59.102) even with good stroke clearances.

### Depth of both returns

The cage has one span between the hinge and outside corner. Moving
only its controls brought opening height within 0.283 mm at all 56
integer sections from |X| = 35 to 62. Depth RMS was still 0.857 mm
above and 0.577 mm below. Fit the two guide curves directly from
the mean of both sides at |X| = 34…65, in 1 mm steps.

| Guide | Tangency X, mm | Tangency depth, mm | Initial slope | Radius, mm | Fit RMS, mm |
| --- | ---: | ---: | ---: | ---: | ---: |
| Upper | 49.75 | 63.100 | −0.146 | 28.50 | 0.031 |
| Lower | 48.75 | 62.785 | −0.138 | 32.75 | 0.037 |

[The guide](../shoulders.omg) sends six columns per side to
[Fabrica](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/solid_kernel/sections/rails.omg)
in the assembly frame before refining, hollowing and splitting.
Using |X| = 31.25…34.50 for the inboard transition reduced the depth
residual but folded two inner faces near (−32.66, 8.51, −64.31).
The 31.50…35.75 transition left both inner and outer surfaces
consistently oriented. On the same 56 integer sections the finished
trial STLs gave depth RMS 0.148 and 0.192 mm. These are fit errors
against a derivative model with uncertain registration.

Read `SHOULDER_SECTIONS` for an interleaved check on the actual solids.
[The survey](sections.omg) checks |X| = 35.50…63.50 in 4 mm steps.
Use [clipped sections](https://github.com/CathedralOS/Fabrica/blob/main/source/geometry/reference/README.md#inspect-a-band)
to include the complete interval from Dmax − 0.90 mm to Dmax on each half.
Recomputing the independent archive at these stations corrected four
upper edge readings by 0.003…0.038 mm. At X = −51.50 the first approach
reported Y = 24.034 mm because the next endpoint lay beyond the band.
The crossing at the band limit sets the lower edge at Y = 23.996 mm.
Both methods retain the same three peak errors in the guided trial.
Removing only the guide raises the upper depth error to 1.270 mm.
This survey has no dependency on the design curves.
Require the peak absolute deviations of both depths, both edge heights
and total opening to stay within 0.80 mm. This is a regression limit.
The two archived lower edges already differ by 0.826 mm at |X| = 63.5.
They cannot establish manufacturing tolerances.

| Trial | Maximum upper D error, mm | Maximum lower D error, mm | Maximum opening error, mm |
| --- | ---: | ---: | ---: |
| Horizontal assembly in its own frame | 2.379 | 3.179 | 3.408 |
| Registered pocket in old net | 1.432 | 1.855 | 0.749 |
| Revised cage tangents | 1.270 | 1.138 | 0.749 |
| Guided trial | 0.493 | 0.579 | 0.749 |

## Shell around the slot

In the horizontal assembly at X = 40 mm the previous lower skin ended at D = 60.18 mm while the key started at D = 62.14 mm. The 1.96 mm gap in plan exposed the underside of the PCB. Compare sections 0.025 mm below the nominal tapered sill and 0.01 mm above the key bottom. [Four cage rows](../shoulders.omg) carried the lower skin to D = 64.09 mm at that station. The nominal 0.32 mm axial gap remains. Moving only the lower tangent row folded the offset surface.

The [pocket](solid.omg) opens the actuator window through Y = 21.75 mm and reduces the relief by Y = 22.15 mm. The [return](return.omg) reserves stock from Y = 22.25 mm across the opening and down beside each lever tip. The [donor outline](../../../../consoles/n64/hardware/board/controller_profile.omg) locates the inside wall. These are proposed fit dimensions. Check the pad, guides, board and both keys together.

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

### Cover the board through the stroke

The previous return began at Y = 23.45 mm. Both shoulder fans passed
while the lower edge of the PCB was visible above the button from
a rear oblique angle. Round the ends of the aperture on the same
lever as the key. The [profile](solid.omg) retreats along the quarter
circle in 30° steps at each end, with a 0.90 mm radius on the key and
0.60 mm on the pocket. This alone still exposed the board. Lower the
return to 0.15 mm below the nominal board. A deeper trial to 21.80 mm
left two disconnected fragments near |X| = 45.56…47.80 mm.
Reducing the reach of the arm opening from 43 to 40.6 mm also left
two disconnected fragments near the hub.

Read `SHOULDER_SHIELD` on both sides. Check 4235 requires two overlapping
[prisms](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/README.md#prism-occupancy)
entirely within the finished upper solid. Follow the flat then bevelled
donor edge at a depth offset of 1.60 mm and require 0.45 mm of stock
normal to each edge. Both prisms end 0.65 mm above the board.

* Start the inner one at |X| = 42 mm, Y = 23.30 mm to clear the
  Y = 23.20 mm arm slot roof. Extend 0.15 mm past the flat.
* From the actual break at X = −43.25 or +43.75 mm, follow the bevel
  out to |X| = 64 mm starting 0.07 mm below the nominal board. Extending
  this prism inboard to 42 mm incorrectly crossed the arm opening.

Restoring only the old return height cut both prisms on both hands.
The lower beam also needs clearance to the solder tails. Check 4236
requires 0.10 mm from the upper shell to the two lead envelopes on
each side. Nominal minimum gaps were 1.769 mm left and 1.669 mm right.
The existing lower-shell check gave 5.133 and 5.342 mm. Confirm actual
lead lengths, assembly order and solder fillets before manufacture.

For a separate visibility review cast from the 167 × 24 cell centres
on each PCB bevel over Y = 22.40…24.00 mm. Use the exported shell and
key triangles, then repeat with the key rotated to full travel. Place
the eye 142.08 mm from (±54, 16, −57) along the unit vector of
(±u, v, −1), with u = 0.65, 1.15, 1.65 and v = 0.18…0.34 in steps of
0.04. Both signs follow the hand. The 30 views give 120,240 paths per
pose. The original trial exposed 734 at rest and 41 held. The lowered
return blocked all sampled paths with or without the key installed.
These directions cover the observed fault. Check the remaining angles
on a physical assembly.

The [rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg)
suggests a letter height of roughly half the local face height.
The proposed 5.40 mm engraving height gives about 52% at the centre.
Its dimensions and stroke weight still need a donor measurement.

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
foot 0.02 mm per mm toward the skin and allow 1.60 mm extra stock
towards the board until 2.60 mm above the pocket floor. Ease back over
1.65 mm before the split. Without that stock the right web near X = 40,
D = 58 measured 0.542 mm after the PA12 allowance. Carrying it through
the joint instead left a detached chip at Y = 18.71 mm. Check both
the local wall survey and single-component finish. The finished journal
in the guided trial has a continuous 8.302…10.950 mm span on axis. Assess the thicker root
for distortion and possible coring independently of the pin clearance.

### Brace the inboard guide

The inboard lip of each [switch guide](socket.omg) now continues along
the lower shell towards the journal. The 7.50 mm brace is 1.60 mm thick
along N. Its inboard end steps back 1.95 mm towards the card along N to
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

Cut the switch opening to |X| = 60.00 mm. Start the mating step 0.35 mm farther inboard, before applying the side allowance. [Finished measurements](return.omg) retain X = ±66.4, D = 47.4 and 48.7 mm, and add 64 stations on each return parallel to the actual board bevel at 0.10 mm pitch. Each of the 130 pairs must meet both clearance targets within 0.005 mm and give at least 0.35 mm positive vertical overlap. Restoring the old start and 32.10 mm blade to the first stepped build failed `SHOULDER_RETURN_FAILED`. The geometry checks and the camera views are independent. They sample the joint and do not establish closure from every possible angle.

### Inspect the outer end with the electronics installed

Compare the [outer bend](../../review/README.md#inspect-the-outer-bend-of-a-shoulder) on both exported halves with ee3d767e. The grip used to turn into a straight side too early. Advancing the cage corner from D = 55.45 to 51.85 mm lowered the RMS half-width error over D = 38…55 from 1.379 to 0.396 mm on the upper and 1.065 to 0.284 mm on the lower. The reference for these numbers is the mean of the archived sides. They informed this fit and cannot certify dimensional accuracy. Keep the tangent at 75.313 mm and station 10 of the upper guide at 31.60 mm. A narrower trial brought the upper wall within 0.003 mm of the expanded board envelope against a 0.10 mm requirement.

Check the geometry under the switch as well. At yaw +130° and pitch −10°, the old grip with the opening at |X| = 62.50 mm showed 18 pixels of the J6 stick card at rest. The revised contour with that same cut exposed 113. Ending the opening at 61.00 mm still exposed 36. The 60.00 mm cut initially hid that view at rest, but yaw 128° still exposed three samples. A deeper 2.48 mm ramp with the cut at 59.80 mm passed the five original views in each pose. The extended survey found nine locations below 18 mm near the new end and 77 exposed pixels at a shallower pitch. Use the full 116-view test and inspect additional angles after changes.

The [switch passage](solid.omg) has three height zones. The switch mouth reaches |X| = 57.325 mm. Carry the actuator clearance through 57.50 mm. In the local passage frame, the mouth reaches T = 7.069 mm, the card 8.182 and the guide lip 8.446. Keep full roof relief over the lip to 8.60 mm. Start the sill ramp at 8.00 mm, leaving 2.754 mm relief at the lip. Check the board and wire sweeps separately. The outer chamfer on the guide reaches |X| = 59.351 mm at D = 53.791. The nominal switch opening begins 0.649 mm farther out. This single-axis difference alone cannot establish clearance.

The card uses the same selection ID as the upper shell. Check its emitted triangle range independently with [shoulder-paths](../../../n64_mechanics/README.md). Repeat the installed checks after changing the key, return, wiring or stick keeper.

### Check the lateral path as well

The extended lip cleared the rear camera but created an open path along the joint. At rest the left and right views then showed 5 and 13 board pixels. A short perpendicular turn in the return left the side path open. A diagonal turn thinned the tongue below the 1 mm stock limit after allowance.

[Both halves](../../controller_compile.omg) now split on a shared ramp under the actuator. [Its height field](return.omg) falls by 2.32 mm at |X| = 59.375, at depths 45.00 through 56.25. It returns to the previous surface at the adjacent grid stations, 11.875 mm away along X and 11.25 along D. The nominal joint gap and lever stroke stay unchanged.

The [Fabrica fan](https://github.com/CathedralOS/Fabrica/blob/main/source/platform/headless/solid/parting.omg) tests 17 outside stations per side from D = 48.92 to 50.92 at |X| = 68.35. Each looks inwards 2.70 mm with five offsets up to ±0.432 along the depth axis. Allow a vertical slope of ±0.01 along each sightline. Require at least 0.10 mm remaining overlap and both 0.18 mm axial gaps within ±0.005. This is a geometric reserve. Assess shrink, warpage and registration separately.

To reproduce the previous failure, keep the extended lip and set the ramp height to zero. The first paths have signed reserves of −0.181 and −0.204 mm. A 1.28 mm fall cleared the original cameras with only 0.029 mm on the right. At 1.76 mm that reserve rose to 0.139. At 2.08 mm the earlier left and right minima were 0.291 and 0.185. In revision 42 with the 2.32 mm ramp they were 0.278 and 0.280. Read both indexed minima on the `SHOULDER_FAN` line.

### Parting along the grip

The wing profile used to give way to an inverse-distance average of
the cage near the end of the shoulder. On revision 42 this dropped the
split by more than 1.3 mm at Z = −52. Correcting height alone reduced
the RMS error to 0.098 and 0.155 mm but raised the peak changes of
inclination from 6.18° and 4.65° to 7.86° and 8.27°.

Use the [two archived halves](../README.md#face-and-grip-reference) from
`ee3d767e`. Lower the archived bottom by 2.616 mm for the 2.436 mm
overlap and 0.180 mm joint. Map current STLs through
[the inverse fixture](../fixture.omg). Keep the downward faces
of the upper and upward faces of the lower with absolute normal Y
above 0.8. At each Z from −52 to +43.5 in 0.1 mm steps take the
outermost X crossing on each side of each shell. Average the four
archived heights. At Z = −45 the left heights are 23.803 and 23.534 mm
and the right heights are 20.146 and 19.687. The large difference
between hands limits what a symmetric fit can establish.

The [parting check](../feature_checks.omg) now includes |X| = 71.25,
Z = −45, just inside the edge, at the 21.79 mm mean. Keep the original
17 checks, the 0.65 mm height limit and 0.180 ± 0.010 mm gap. Revert
the [split](../blank.omg) alone to revision 42 for a negative control.
The midpoint was 21.021 mm on both sides, 0.769 mm too low despite
the correct gap. The revised midpoint is 21.736 mm.

The [outside profile](../shoulders.omg) gives design heights for two
columns before pitch. The outer column lies beyond the skin and controls
the tangent. Fit Z = −56.25, −45 and −33.75 with the inner
station at −33.75 held to 23.17 mm to preserve the cavity. Keep the paddle rail at |X| = 59.375 fixed.
Fit against the finished edges of both hands, checking the turn across
adjacent 0.5 mm spans in Z. Each span's inclination is the arctangent
of its vertical rise over its horizontal length in XZ. Compare the
midpoint of the two lip crossings against the mean archive elevation.

From Z = −52 to −33 the RMS height errors fell from 0.710 and
0.731 mm to 0.311 and 0.273 mm. The peaks are 0.917 and 0.892 mm,
both at −52. Changes of inclination peak at 3.89° and 4.24°.
The [assembled side survey](../../review/README.md#inspect-the-joint-along-each-grip)
samples 0.5 mm inboard and gives 3.732° and 4.087° at the shoulder.
Check the cable side of the key and both held views too. The lateral
fan reserves became 0.446 and 0.428 mm. The sampled board clearance
bound at check 5171 fell from 1.054 to 0.331 mm against 0.10 mm
required. Review wall stock and clearance again after any change.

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

Check `SHOULDER_RETURN_OK stations=130 filled_columns=162`. On each
side measure the upper at |X| = 29.375 and D = 60.125…65.375 in
0.25 mm steps. For the outer end measure at |X| = 60.10…65.90 in
0.10 mm steps at 1.175 mm rearward of the bevel of the finished
board. At each station compare the first material span from below
to both extrema within 0.005 mm. Require entry between Y = 18.00
and 20.00 and a roof at or above 25.50 mm after transforming the
endpoints back into the exterior frame. Repeating this with the
upper STL at `43189045` found split sections on all 112 original columns. The revised
STL fills all 162. In the original frame the first right hinge
section was continuous at Y = 18.400…30.178 mm.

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

## Parallel journal play

[Codes 4233–4234](../../qualification/joints/shoulder.omg) use the second result of the [journal sweep](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/README.md#journal-sweep). Require at least 0.20 mm clearance on triangles extending outside R0.861 mm against each complete half. Keep the original 0.05 mm requirement on the entire key, including its pins.

- The nominal 32-sided pin contains an incircle of radius 0.86 cos(π/32) mm. The bore fits in a circle of radius 1 mm. The difference is 0.1442 mm. Reserve 0.15 mm for a parallel shift of key and pivot. The extra 0.001 mm in the hub radius captures the complete exported pin. On both binary STLs the outermost pin vertex lay at R0.860002 mm.
- The first 1.30 mm slot and 0.50 mm bevel left just 0.155 mm between the outboard guide lip and the held key at T = 6.999 mm, Y = 19.05 mm. Shifting key and pivot −0.130 mm along N and −0.030 mm along T left 0.019 mm at that ray. Restoring that guide alone retained 0.099 mm in both nominal lower sweeps. Both exterior bounds were also 0.099 mm and failed the new check.
- Reducing slot clearance to 0.20 mm and extending the bevel to the slot corner at T = 6.20 mm left 0.375 mm at that ray before shifting. The full nominal bounds reached 0.136 mm. Exterior bounds reached 0.220 and 0.221 mm against the lower and 0.320 mm against the upper. These are conservative swept bounds on this build. Both keys still need a loaded trial.
- A +0.133 mm shift along N left a 0.029 mm gap at the proposed pad centre on release. Compression at full travel remained at least 0.515 mm from the proposed free height among 65 samples. Verify contact, rattle, tilt, wear and retention physically. This check addresses nominal parallel play only.

## Backed contact study

Use the [proposed switch section](../../../../consoles/n64/hardware/board/layout/controller/shoulder_contact.omg)
with the finished paddles. The 4.20 mm foot, 3.30 mm head and 2.30 mm
conductive insert all share the coupon normal. The web height is
3.10 mm. The 1.40 mm thick insert starts 0.40 mm above the 35 µm
electrodes. These are design inputs for an elastomer trial.

Read `SHOULDER_CONTACT` and `face_rest` / `face_held` in the
[fit report](fit.omg). Across the 65 stations the face lay 2.957…2.997 mm
from the card at rest and 2.317…2.452 mm away when pressed, on each hand.
A 0.50 mm trip gap appeared adequate using only the 0.572 mm centre travel.
At the far held point with 0.15 mm journal motion the available take-up
was only 0.498 mm. Allowing another 0.05 mm stack error left 0.448 mm.

Checks 4238–4240 use the same error budget on release and at the stop.
Require 0.01 mm minimum margin in each of the following cases.

* At the nearest released station, keep the insert 0.057 mm off the pads.
* At the furthest held station, allow 0.048 mm of travel beyond first touch.
* At the nearest held station, the remaining 0.583 mm must be absorbed
  elastically. Screening against half the proposed insert thickness leaves
  0.117 mm. A 1.10 mm insert fails this screen.

These [samples](../../qualification/joints/position_test.omg) assume the
coupon is backed, the crown is loaded axially and the holder limits the
additional stack error to 0.05 mm. This is a tight assembly requirement.
A loose coupon shifted forward by the full 0.20 mm slot play can close
the contact at rest. A 0.23 mm journal shift can miss closure at full
travel. Verify backing, retention, loaded height and the actual wear
range before use. A supplier force curve and off-axis life test are
needed to establish safe compression. Test the finished actuator
electrically at release and at full stroke. Code 4227 stays open.

## Wire terminals on the main board

Use [the three terminal pairs](../../../../consoles/n64/hardware/board/layout/controller/leads.omg)
for placement and for the solder capsule in the [fit test](interface.omg).
Each signal is pin 1. Pin 2 returns to the same ground as U1.18.

| Hole pair | Command | Signal terminal | Ground terminal | Signal destination |
| --- | --- | --- | --- | --- |
| J3 | L | −43.868, 50.500 | −43.868, 53.000 | U1.58 |
| J4 | R | +44.448, 50.500 | +44.448, 53.000 | U1.21 |
| J5 | Z | +12.630, 32.787 | +15.130, 32.787 | U1.20 |

Coordinates are X and D in mm. The [pinned CFS8120 board](../../../../consoles/n64/hardware/board/controller_reference.md)
specifies Ø1 mm drills, 2.286 × 1.524 mm rounded lands and a quarter turn
at J5. The CAD envelope and prototype use conservative rectangles.
The [assembly check](../../qualification/joints/assembly.omg) at 4237
requires all six as plated pins on the intended nets at the expected
positions with centred lands and registered U1 pads. It also checks
physical connectivity on the routed board. Removing the left traces
keeps all six pin assignments valid but fails the copper test.
This checks the main board through the wire terminals. Check the leads
and switches separately.

## Upright switch and wire clearance

Run `qualify` for the [guide](socket.omg), [insertion and contact tests](interface.omg) and `build/shoulder-gauge.step`. This analytic STEP is a **12 × 5.40 × 1 mm unpowered plate** for both guides. It does not contain a contact pattern. Fit the loose plate from above before the main board. Wire the intended assembly separately.

The local origin is 21.35 mm along the released key centreline. T follows the arc, N points rearward from its centreline and Y points up. Centre the plate on T = 0. It runs from Y = 15.60 to 21.00 mm and its back bears on N = −5.95 mm. The 12.40 × 1.20 mm channel supports the bottom 3.50 mm. Opposed lips leave a 9.60 mm opening for the actuator. The upper 1.90 mm remains accessible. The [switch centre](../../../../consoles/n64/hardware/board/layout/controller/shoulder_contact.omg) stays 2.50 mm above the seat at Y = 18.10 mm. W1 stays at Y = 19.85 mm. Check the [free edge](../../../n64_mechanics/shoulder/README.md#export-the-unpowered-board) separately. In a first trial the 4.70 mm guide entered the proposed solder allowance by up to 0.77 mm.

- Code 4221 sweeps a 12.20 × 5.50 × 1.10 mm prism along Y, centered in the slot. The upper closure uses reversed motion. Stop 0.01 mm short and check 15 seating sections on the nominal backed footprint. This checks centred insertion and nominal seating. The lips have no latch. The full assembly, lead routing, vibration and retention still require a trial.
- Code 4222 uses [paired disk samples](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/rocking.omg) on the proposed pad axis and 64 rim stations at radius 2.10 mm. A 0.032 rad trial gave 0.525 mm at the centre but only 0.466 mm at the weakest edge. Both keys failed the 0.50 mm minimum. With the revised 0.035 rad motion and shorter arc, travel ran from 0.511 to 0.639 mm with 0.572 mm at the centre. A 3.10 mm free height implies about 0.10 mm initial compression. Code 4223 checks clearance to the surrounding wall. Verify the actual force curve, height, wipe and switch point.
- Codes 4224–4226 check J3/J4 lead and stock clearances. The [pinned KiCad source](../../../../consoles/n64/hardware/board/controller_reference.md) has paired pads at X = −43.868 and +44.448 mm, each at D = 50.50 and 53.00 mm. Envelope each pair using a capsule around the 2.286 × 1.524 mm pad corners plus registration allowance. Assume solder extends 1.50 mm below the lowest registered board. The coupon-to-stock height margin includes 0.10 mm extra coupon height. Code 4227 leaves wiring and electrical closure unverified.
- Codes 4228–4229 cast inward sections on both shells through every triangle centroid in the shoulder region. The search extends 4 mm. The first crossing contributes only when its outward normal lies within 30° of the ray. Check both measured sections and attempted rays. This catches thin films in the cut where the global area sample can miss them. The common cradle and flat web pocket keep the bearings connected to the shell. These samples do not bound every point.

Physical switch return, stop contact, journal wear, wiring and assembly stack-up require verification before release. Compare nominal lever travel with the 0.50 mm actuation target in the [trial](../../qualification/trial.omg). Neither a screen capture nor a mesh separation test establishes electrical closure.

## Installed leads

Build the [two upright coupons](../../../n64_mechanics/shoulder/README.md)
and [form each pair](../../../../consoles/n64/hardware/enclosure/controller/shoulder/wiring.omg)
in the backed pose. Both bare ends use the drilled centres. The whole
insulated control hull stays behind its own coupon and below the main
board. Each complete route includes both bare ends. The
[wire checks](harness.omg) use 48 subdivisions per cubic for conservative
length, radius and separation bounds. The [finished-solid test](https://github.com/CathedralOS/Fabrica/blob/main/source/design/assembly/README.md#cable-clearance)
includes every triangle of the lever and shells. Charge jacket radius
across even the stripped sections. Subtract the maximum displacement on
the entire lever arc and the same journal play used for the contact.
Each candidate curve must also stay clear of itself.

[Codes 4241–4245](../../qualification/joints/shoulder.omg) record lower,
upper and lever clearance, the separation of the two leads, and minimum
bend radius. Require 0.15 mm against each solid, 0.30 mm between jackets
and a 1.60 mm bend radius. Check placement, any other harness, the
soldered joint, tool access and the loaded guide separately. A nominal
route leaves electrical closure and wired assembly at 4227 unverified.
