# NUS-005 shoulder keys

Run the [CAD compiler](../../README.md) with `controller`. [Shared dimensions](../../../../consoles/n64/hardware/enclosure/controller/shoulder/layout.omg) use millimetres. The lever drawing plane is X,D with rear depth D = −Z. Its normal is +Y. [Motion](../../../../consoles/n64/hardware/enclosure/controller/shoulder/motion.omg) rotates the exported key in this frame before placing it at the solved desk pitch.

## Evidence and design choices

The [controller teardown](https://github.com/SaifSabban/N64-WirelessControllerMod/blob/a16913c54285d93179c4f2024222964697c1a0a0/Extra/Images/9.jpg) shows inboard hinges and upright contact boards. The [open housing](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/4.jpg) and [rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) also show the supports, labels and taper. These modified units provide qualitative evidence only. J3 and J4 on the [reference board](../../../../consoles/n64/hardware/board/controller_reference.md) locate lead terminations. A switch centre cannot be inferred from the hole pair alone.

The pivot locations, angles and dimensions are a proposed mechanism. Each pin turns about Y. The left and right keys rotate +0.032 and −0.032 rad respectively. Fit both pins to the lower shell before closing the upper half. Each key stays in both journals through the nominal stroke. The finger surface has a 0.90 mm edge round and [recessed legend](legend.omg). The rear return rises above the board top while the separate arm sits inboard of the return. The tapered underside follows the grip. [Both tools](solid.omg) use the same swinging profile. A relief below the PCB opens the actuator side of the key toward the switch. Omitting that relief left a thin film across the slot.

## Checks

[Finished geometry](fit.omg) supplies all limiting faces. Compile output reports the lower then upper full-stroke clearance bounds and a point on each limiting moving region in its rest pose. The nominal shell minimum is 0.05 mm. For the PCB, split the stroke into eight equal intervals. Rotate the key to each midpoint, clip against [all profile edges](../../qualification/joints/perimeter.omg) over the extended height band and subtract the registration allowance and the longest remaining arc of any key vertex in that interval. Require 0.10 mm residual. Seventeen axial sections check the pin, blind ends and both shoulder lands. These tests address rigid parts on the intended axes.

[Workbench checks](../../../../apps/workbench/nus001/view_review.omg) compare the resolved pivot and tip to the CAD orbit under L alone, R alone, both together and release. Inspect both sloping board edges from the rear at rest, half stroke and full stroke. The original r5 assembly exposed 210 of the 224 sampled targets at rest. Occlusion is a sampled check.

## Bearing and wear allowances

The proposed pivot is at X = ±35.50, D = 59.65 mm. An early trial at D = 59.80 left only 0.92 mm nominal radial wall in the lower shell. A later trial at D = 59.55 gave 0.066 mm clearance against the registered PCB at the upper bearing. The intermediate position with Ø1.72 molded pins, Ø2.00 blind journals and Ø4.40 supporting bosses retains material while leaving the bare-board edge accessible. Check each new shell against both constraints.

[Measurements](bearing.omg) and [qualification checks](../../qualification/joints/shoulder.omg) use these limits.

- Codes 4210–4211 use the signed angular sweep of all final triangles. The first face is the moving key and its neighbor belongs to the indicated shell. The witness is on the limiting region at rest. Code 4212 pairs a midpoint key face with the stock edge index. The witness is on that edge. The maximum arc remainder covers continuous travel.
- Code 4213 casts 32 radial rays on three planes in each engaged journal. Two planes straddle the engaged length 0.025 mm inside each end and a third lies at its midpoint. Apply the PA12 profile to the narrowest observed wall. The witness and its two faces belong to the limiting shell. These sparse rays cannot bound every surface between them.
- Codes 4214–4216 assume finished bore and pin radii each held within 0.02 mm, relative axis error up to 0.04 mm, total axial stack error up to 0.10 mm and a 0.03 mm wear allowance. Inspect and finish bores and pins before assembly. Check the smallest bore against the largest pin. Compare the largest worn play to the radial opening allowance. At one blind end the other journal can lose both axial gaps. The 1.55 mm projection leaves 0.78 mm engagement after 2 × 0.32 mm gaps, axial error and wear.
- Code 4217 screens a 5 N radial reaction on one bearing at minimum projected area against the project's 5 MPa pressure limit. Reaction is a load case. Determine actual reactions from finger, pad and stop force measurements. Code 4220 subtracts the full worn parallel-axis play from the bare-board sweep bound. Verify tilt, flexure, axial play and combined errors separately.

The fit budgets and load are unverified engineering assumptions. Screen the as-built assembly at both travel limits and after cycling. Measure tip motion, pad return, stop force, pin bending, ovality and wear under load. Codes 4218–4219 remain unresolved.

Physical switch return, stop contact, journal wear, wiring and assembly stack-up require verification before release. Compare nominal lever travel with the 0.50 mm actuation target in the [trial](../../qualification/trial.omg). Neither a screen capture nor a mesh separation test establishes electrical closure.
