# RSP vector paths

Use the opcode to choose between [COP2 arithmetic](../vu.omg) and
[LWC2 or SWC2 transfers](../vmem.omg). Both operate on the same
[register file](../registers.omg).

- For arithmetic, compare [direct](direct.omg), [broadcast](broadcast.omg) and [half broadcast](half_broadcast.omg) with [general selection](general.omg). Check [lanes](lanes.omg) and [reciprocal operations](reciprocal.omg) for element-specific behavior.
- For memory, check the decoded address, element and suboperation before following [loads](loads.omg) or [stores](stores.omg).
- When the destination aliases a source, check the snapshot in [operands](operands.omg) before the first write. Its `VectorBase` bounds the whole eight-lane window. A `Lane` only bounds one element.
