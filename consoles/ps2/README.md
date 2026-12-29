# PlayStation 2 boot media

The `nostalgia_console_ps2` package resolves the game executable named in a PS2 disc configuration and maps a validated executable into caller-owned Emotion Engine RAM. The caller supplies both files. No filesystem access or system clock is required.

## Integration sequence

1. Read `SYSTEM.CNF` from the root of the optical filesystem. Pass its bytes to [`parse_boot2`](boot/system_cnf.omg).
2. On `BootStatus::Found`, look up the first `length` bytes of `path` relative to the disc root. Resolve ISO names ignoring version suffixes. For example, `BOOT2 = cdrom0:\BIN\SLUS_123.45;2` produces `BIN/SLUS_123.45`. Missing and malformed directives return distinct statuses and an empty path.
3. Pass executable bytes to [`inspect_elf`](boot/elf.omg) for metadata only, or `load_elf(file, ram)` for installation. Both return an `ElfImage`. The loader checks all segments against the actual RAM slice before writing any bytes. The slice starts at physical address zero and normally spans `RAM_BYTES` (32 MiB).
4. On `ElfStatus::Ready`, `entry` is the original virtual PC and `segments` counts nonempty loadable segments. Only initialized image bytes and the zero-filled tails of these segments change. Errors leave RAM untouched.

## Scope

- The parser accepts the first line-leading `BOOT2` assignment with a case-insensitive key and `cdrom0:` or `cdrom:` device. It supports printable ASCII paths without whitespace or quotes up to 255 bytes, normalizes separators to `/`, and rejects dot components and empty internal components. It ignores PS1 `BOOT` directives.
- The loader supports static little-endian ELF32 MIPS executables with up to 128 program headers. It uses virtual addresses, checks alignment and extent, and rejects overlapping physical ranges, unmapped addresses, and dynamic linking. The PC must be word-aligned with an entire instruction in an executable file-backed segment.
- This stage models main RAM only, including the cached, uncached, accelerated and direct kernel aliases. It does not install a BIOS or kernel, execute MIPS instructions, implement TLB mappings, or establish that a game boots.

## Verification

From the repository root run

```sh
omega build --offline --compare-tests --build-dir build/ps2/tests consoles/ps2/build.omg
```

[Boot tests](tests/boot_tests.omg) construct synthetic configuration files and a two-segment ELF in memory. They compare exact instruction and data bytes, BSS, entry PC, untouched sentinel bytes and rejection statuses. No game or firmware images are needed.
