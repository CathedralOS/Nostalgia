# NUS-005 controller layout

[Board revision and open issues](../../controller_reference.md) · [Offline routing](../../../../../../tools/n64_routing/README.md)

| Task | Source |
| --- | --- |
| Place components, terminals and named signals | [population.omg](population.omg) |
| Set CNT-NUS origin, package dimensions and lead mapping | [cnt_nus.omg](cnt_nus.omg) and [tests](cnt_nus_test.omg) |
| Verify switch travel and exposed electrodes | [key_contacts.omg](key_contacts.omg) |
| Place J3–J5 plated wire pairs and check both terminals against U1 | [leads.omg](leads.omg) and [mechanical evidence](../../../../../../tools/n64_cad_compile/controller/shoulder/README.md#wire-terminals-on-the-main-board) |
| Check L and R release and take-up with a backed switch | [shoulder_contact.omg](shoulder_contact.omg) and [fit evidence](../../../../../../tools/n64_cad_compile/controller/shoulder/README.md#backed-contact-study) |
| Trace the two upright coupons to J3 and J4 | [shoulder_card.omg](shoulder_card.omg) and [bare-board export](../../../../../../tools/n64_mechanics/shoulder/README.md) |
| Check the separate rear Z switch coupon against keeper play | [rear_contact.omg](rear_contact.omg) |
| Route the Z daughterboard to J5 and inspect the two wires | [rear_card.omg](rear_card.omg) and [CAM](../../../../../../tools/n64_mechanics/rear/README.md) |
| Check the proposed six-wire J6 breakout against the chip terminals | [stick_card.omg](stick_card.omg) and [CAM](../../../../../../tools/n64_mechanics/j6/README.md) |
| Reserve the mounting and bearing areas | [seats.omg](seats.omg) |
| Check the fourteen underside support lands after routing | [backing.omg](backing.omg) and [joint evidence](../../../../../../tools/n64_cad_compile/qualification/joints/README.md#switch-support). These checks run separately from the five router exclusions. |
| Load generated copper at boot | [route_asset.omg](route_asset.omg) through [nus_ctrl_pcb.omg](../../nus_ctrl_pcb.omg) |
| Map controller and motherboard laminate into the same atlas | [laminate.omg](laminate.omg) |

Keep the route packet generated. Run the offline driver after changes to geometry, placement, net assignments or keepouts, then compare its replay and independent DRC results. The current board remains an unpowered trial.

The board and [workbench](../../../../../../apps/workbench/nus001/README.md) use the same CAM marks and nominal white legend ink. On the current route, the 400 µm dot at X 57.010, Y 25.910 mm sits beside U1 pin 1. The lower-face mark at X 81.319, Y 45.400 mm aligns with J1 contact 1. J2–J6 have marks at their first terminals. The motherboard J1 lands and the controller switch and QFP lands already have physical thickness in the assembly. The laminate preview leaves their metal to the mesh.

The 200 µm legend exclusion assumes up to 100 µm of placement error. Check printing capability and label clipping at full scale. Display colours and print registration remain nominal. The KiCad review export uses hidden references and has no plotted silk. Inspect direct Fabrica Gerbers for the printed legend.
