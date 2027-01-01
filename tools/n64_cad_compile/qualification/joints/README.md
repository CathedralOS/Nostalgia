# Controller joint checks

[Qualification](../README.md) · [Controller construction](../../controller/README.md) · [Board datums](../../../../consoles/n64/hardware/board/controller_reference.md)

| Question | Inspection |
| --- | --- |
| Do all seven nominal screws engage without bottoming? | [assembly.omg](assembly.omg) measures seats and material along the full axial bands. |
| Is there enough supporting material? | [web.omg](web.omg) measures the bearing web and checks the two exposed lower mouths separately. |
| Can a threaded post locate this PCB? | [locator.omg](locator.omg) computes the allowable OD interval under process variation. |
| How can the spacing be checked on a physical part? | [fixture.omg](fixture.omg) emits the GO and NO-GO gauge. |
| Does the D-pad avoid the shell as it moves? | [rocking.omg](rocking.omg) checks the finished pair over the tilt and plunge envelope. |

## Design decisions

**Board location.** Keep the CFS8120 board, holes and 2.5 mm screw major diameter fixed for this experiment. Under the proposed PA12 process, holding H1 on centre and allowing for pitch error limits a common spigot diameter to 4.206 mm. The one-millimetre post-thread wall requires at least 4.677 mm. Even a centred pin at the wall limit can print at 4.832 mm against a nominal 4.800 mm hole. The current Ø4.10 permits nominal seating but leaves a predicted 0.717 mm wall. Board error and thread runout would use additional clearance.

Do not enlarge the common spigot to chase the wall failure. A follow-up experiment should separate the locating surface from the thread load path. Test a precision bushing with a separate receiver or relocate the locating datums on a revised board. Establish the available height, bearing area, mask thickness and screw procurement before choosing. Recheck registration, torque and pullout on the manufactured article.

**Rocker.** Preserve the measured board coordinates, proposed pivot and membrane plane. A 1.25 mm flange keeps a conservative 0.155 mm model clearance to the upper through the full ±0.069 rad tilt disk and independent 0–0.20 mm plunge. At least proportional plunge throughout a commanded stroke gives 0.241 mm. The 1.35 mm alternative certified only 0.069 mm in the independent case. A bound below the required 0.13 mm leaves clearance unresolved. These are rounded lower bounds. They do not identify the exact closest contact.

Both sweeps apply X then Z rotation and translate in −Y. The 0.25 mm subdivision target controls how far to refine the bound. The sample column counts triangle pairs after culling. Witness coordinates identify a limiting moving subtriangle at rest. Verify initial seating independently. The model omits deformation, as-built play, membrane hysteresis and thermal expansion.
