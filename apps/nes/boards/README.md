# Running NES boards

Follow [runner.omg](runner.omg) into the [scene](scene.omg) and each
[instance](instance.omg). Check [library selection](library.omg) first
when only a particular image fails.

- For a mismatch on an input transition, compare the frame durations in [workload.omg](workload.omg) with [input handling](inputs.omg). For a rewind, inspect the poll count, pixels and emphasis saved in [branch.omg](branch.omg).
- For worker scaling, compare [scheduling](scheduler.omg) and [cost](cost.omg) under the same [benchmark](benchmark.omg) workload.
