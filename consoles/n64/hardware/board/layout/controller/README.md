# NUS-005 controller layout

[Board revision and open issues](../../controller_reference.md) · [Offline routing](../../../../../../tools/n64_routing/README.md)

| Task | Source |
| --- | --- |
| Place components, terminals and named signals | [population.omg](population.omg) |
| Set CNT-NUS origin, package dimensions and lead mapping | [cnt_nus.omg](cnt_nus.omg) and [tests](cnt_nus_test.omg) |
| Verify switch travel and exposed electrodes | [key_contacts.omg](key_contacts.omg) |
| Reserve the mounting and bearing areas | [seats.omg](seats.omg) |
| Load generated copper at boot | [route_asset.omg](route_asset.omg) through [nus_ctrl_pcb.omg](../../nus_ctrl_pcb.omg) |
| Map controller and motherboard laminate into the same atlas | [laminate.omg](laminate.omg) |

Keep the route packet generated. Run the offline driver after changes to geometry, placement, net assignments or keepouts, then compare its replay and independent DRC results. The current board remains an unpowered trial.
