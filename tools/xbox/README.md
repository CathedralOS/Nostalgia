# Original Xbox compatibility sweep

Run the [Xbox probe](../../apps/xbox_probe/README.md) against each XISO in a local directory of 7z archives. Use Python 3.11 or later with py7zr 1.1.4. Run from the Nostalgia root with a sibling Silicon checkout.

```powershell
omega build --offline --compare-tests --build-dir build/xbox-probe apps/xbox_probe/build.omg
python tools/xbox/test_sweep.py
python tools/xbox/sweep.py 'D:/Xbox' build/xbox-probe/nostalgia_xbox_probe.exe build/xbox-compatibility.json
```

The report is saved before extraction and replaced after each archive. The runner reads the originals and unpacks one archive at a time into a temporary directory beside the report. Allow 16 GiB of scratch space. Use a separate output file for a new run. After an interrupted run, append `--resume` to reuse checked rows from the same library with matching probe digest, archive length, member names, sizes and CRCs. This is a cache check. Use a fresh output for independent verification.

For a single title, add `--archive 'Title.7z'` and choose a new output. The report will also inventory the other archives. Specify the exact filename including its extension.

## Firmware reset

Use a fresh report and supply the flash, MCPX ROM, EEPROM and QCOW2 disk in that order. Keep firmware paths and local reports private.

```powershell
python tools/xbox/sweep.py 'D:/Xbox' build/xbox-probe/nostalgia_xbox_probe.exe build/xbox-boot.json --archive 'Title.7z' --loose --boot 'flash.bin' 'mcpx.bin' 'eeprom.bin' 'hdd.qcow2'
```

Omit `--archive` for the full library. Every successful preload starts a separate [firmware process](../../apps/xbox_probe/README.md#firmware-reset) with the disc mounted, new RAM and an empty write journal. Defaults are 64 MiB and 40 million steps. Use `--expanded` for 128 MiB or `--steps` to change the budget. Allow space for the HDD container and complete disc in memory. A firmware invocation times out after 15 minutes. Firmware runs do not reuse saved observations. The report omits private firmware paths, arbitrary reset output and register dumps.

For either mode, `--loose` checks adjacent ISO files against the archive's member lengths and CRCs. A missing or mismatched part causes the whole archive to be extracted into scratch instead.

## Reading results

* Each top-level `.7z` file gets a row. Partial downloads, unreadable archives and unsupported layouts get a blocker. The runner accepts regular, nonempty ISO members at the archive root. It groups `Title.1.iso` and `Title.2.iso` as one disc in numerical order and passes them to `--split`. Separately named discs get separate probe runs.
* A checked archive can still contain a failed disc. Read each disc's milestone, exit code, blocker and optional diagnostics. The runner records `XBE preloaded` only after the probe reports both the XBE extent and a successful section map. A timeout, missing summary or probe failure cannot advance the milestone.
* Preload alone leaves boot untested. With `--boot`, each disc retains the preload result, a separate `firmware` record and its stop reason. A zero firmware exit code can indicate a CPU or bus fault. `DVD packet issued` includes drive readiness checks. `DVD sector read` requires a completed transfer. Neither proves that the title executed.
* Framebuffer, controller response and gameplay remain unverified. No archive member is executed on the host.
