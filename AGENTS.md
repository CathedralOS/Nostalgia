# Working in Nostalgia

Read [the dependency rules](docs/dependency-rules.md) and the closest console guide. For a new board follow [adding a console](docs/adding-a-console.md).

- Start at `consoles/<system>/console.omg`. Keep board orchestration there. Register masks, packet decoding and device validation belong to the device. Silicon owns reusable processors and buses, Fabrica owns CAD primitives.
- Keep the runtime dependency order from sessions through timeline, execution, topology and machines. Runtime and media stay independent of boards, host and apps. Keep OS services in host or apps. Preserve deterministic clocks, snapshot bytes, fault ordering and crash-free simulation.
- Use [execution.omg](runtime/execution/execution.omg) as a small entry point example. For a console-specific bound, check the console package's domains first. Keep console types out of Silicon.

## Keep changes easy to follow

- Give each subsystem one obvious starting file named for the subsystem or its driver. Link back to its caller and forward to the next steps in a short header or local README when imports alone leave that unclear. Avoid circular imports for navigation.
- Aim for 3–8 distinct choices per level. Flat catalogs of interchangeable commands, instructions or tests are fine. Split mixed responsibilities behind meaningful entry points. Skip empty forwarding layers.
- Name parameters, locals and import aliases by role. Avoid single letters and generic numbered names. Preserve public field names and established technical vocabulary.
- Reuse an Omega domain for a recurring invariant. Validate at the boundary and carry the refined value through helpers. Keep relational bounds tied to their actual buffers. Introduce a domain with its first consumer.
- Update imports, links and examples in the same change. Keep refactors behavior-preserving and separate from new features.

## Verification

Run `omega build --offline --compare-tests consoles/<system>/build.omg` or the affected core plan, plus relevant replay tests. Use separate build directories for concurrent products. For dependency or layout changes run the [boundary scan](tools/boundary_check/README.md) from the repository root. Confirm the manifest count and review path changes in workbenches, runners and test plans.

Run `python tools/boundary_check/review.py . ../Silicon` for changes to the source layout, naming or documentation. Omit the sibling path if it is unavailable. For SNES changes start with the [core map](consoles/snes/core/README.md) and test the core, board and replay plans after moving modules.

For the [multigrid runner](apps/multigrid/README.md), keep page ownership in the caller through worker shutdown. Compare headless smoke runs with the same ROMs, mode and frame count. Use the emulated framebuffer hash for parity because the presentation surface includes live timing.

For [GameCube savestates](consoles/gamecube/state/savestate.omg), keep the wire order visible at the call site and pair each device encoder with its decoder. Run the console plan after changing either side.
