# SNES replay and rollback

Start at [replay.omg](replay.omg). Keep expected observations outside
the machine so that restoring a checkpoint cannot rewind the reference.

- For input differences, compare [recorded runs](record.omg) with the [reader](tape.omg) and [wire format](tape_format.omg). Check the open run when branching.
- For state differences, compare [checkpoint capture](checkpoint.omg) with [rollback](rollback.omg). Check whether the mount takes the fixed decoder path or restores all state.
- For sound differences, inspect [the audio digest](audio.omg) and [sound replay](sound_replay.omg).

Return to the [core map](../core/README.md) for the device under test.
