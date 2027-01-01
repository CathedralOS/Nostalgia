# NUS-005 shoulder keys

Run the [CAD compiler](../../README.md) with `controller`. [Shared dimensions](../../../../consoles/n64/hardware/enclosure/controller/shoulder/layout.omg) use millimetres. The lever drawing plane is X,D with rear depth D = −Z. Its normal is +Y. [Motion](../../../../consoles/n64/hardware/enclosure/controller/shoulder/motion.omg) rotates the exported key in this frame before placing it at the solved desk pitch.

## Evidence and design choices

The [controller teardown](https://github.com/SaifSabban/N64-WirelessControllerMod/blob/a16913c54285d93179c4f2024222964697c1a0a0/Extra/Images/9.jpg) shows inboard hinges and upright contact boards. The [open housing](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/4.jpg) and [rear view](https://github.com/Shyri/8bitdo-n64-oem-joystick/blob/61aef646485f0e935c8963657f5b4704329b4a8c/images/5.jpg) also show the supports, labels and taper. These modified units provide qualitative evidence only. J3 and J4 on the [reference board](../../../../consoles/n64/hardware/board/controller_reference.md) locate lead terminations. A switch centre cannot be inferred from the hole pair alone.

The pivot locations, angles and dimensions are a proposed mechanism. Each pin turns about Y. The left and right keys rotate +0.032 and −0.032 rad respectively. Fit both pins to the lower shell before closing the upper half. Each key stays in both journals through the nominal stroke. The finger surface has a 0.90 mm edge round and [recessed legend](legend.omg). The rear return rises above the board top while the separate arm sits inboard of the return. The tapered underside follows the grip. [Both tools](solid.omg) use the same swinging profile. A relief below the PCB opens the actuator side of the key toward the switch. Omitting that relief left a thin film across the slot.

## Checks

[Finished geometry](fit.omg) supplies all limiting faces. Compile output reports the lower then upper full-stroke clearance bounds and a point on each limiting moving region in its rest pose. The nominal shell minimum is 0.05 mm. For the PCB, rotate the key to half travel, clip against [all profile edges](../../qualification/joints/perimeter.omg) over the extended height band and subtract the registration allowance and the longest remaining arc of any key vertex. Require 0.10 mm residual. Seventeen axial sections check the pin, blind ends and both shoulder lands. These tests address rigid parts on the intended axes.

[Workbench checks](../../../../apps/workbench/nus001/view_review.omg) compare the resolved pivot and tip to the CAD orbit under L alone, R alone, both together and release. Inspect both sloping board edges from the rear at rest, half stroke and full stroke. The original r5 assembly exposed 210 of the 224 sampled targets at rest. Occlusion is a sampled check.

Physical switch return, stop contact, journal wear, wiring and assembly stack-up require verification before release. Compare nominal lever travel with the 0.50 mm actuation target in the [trial](../../qualification/trial.omg). Neither a screen capture nor a mesh separation test establishes electrical closure.
