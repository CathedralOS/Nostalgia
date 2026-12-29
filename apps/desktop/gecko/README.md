# Gecko Cheat Engine Room (`apps/desktop/gecko/`)

Pure (`reaches none`) Dolphin/WiiRD Gecko hex cheat parser and per-VI-frame MEM1 execution engine with `ppc_cache` self-modifying-code (SMC) page invalidation.

## Entry Point
- **[gecko.omg](gecko.omg)** — `$Name` / `XXXXXXXX YYYYYYYY` hex code parser (`parse_gecko_code_text`) and MEM1 execution engine (`apply_gecko_codes_to_mem1`).

## Files
| File | Responsibility |
| --- | --- |
| [gecko.omg](gecko.omg) | Room entry point: `GeckoCodeList`, `GeckoApplySummary`, parser, and opcode dispatcher (`00`/`02`/`04`/`06`, `20`–`2A`, `40`/`42`/`48`/`4A`, `E0`/`E2`). |
| [mem_ops.omg](mem_ops.omg) | Hex word decoding, MEM1 big-endian read/write with `ppc_cache` SMC invalidation, conditional depth tracking, and bounded repeat fills. |
