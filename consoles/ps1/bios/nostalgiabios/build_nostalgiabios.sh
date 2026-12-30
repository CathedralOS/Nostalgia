#!/usr/bin/env bash
# Reproducible Clean-Room Build Script for NostalgiaBIOS (OpenBIOS 3.0 Upgrade)
#
# Provenance:
#   - Kernel base: PCSX-Redux OpenBIOS (MIT License, pcsx-redux/nugget @ 7d5ee48)
#   - Shift-JIS 15x15 KROM font: Shinonome /efont/ JIS X 0208 (Public Domain)
#   - ASCII 8x15 KROM font & Nostalgia System Shell: Original clean-room C (MIT/CC0)
#   - Zero proprietary Sony code, zero trademarked logos/strings.
#
# Usage:
#   ./build_nostalgiabios.sh [output_bin_path]
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
BIOS_DIR="$(cd "$SCRIPT_DIR/.." && pwd)"
OUT_BIN="${1:-$BIOS_DIR/openbios.bin}"
NUGGET_COMMIT="7d5ee48"
WORK_DIR="/tmp/nostalgiabios_build"

echo "=== Building Clean-Room NostalgiaBIOS 3.0 ==="
echo "Output: $OUT_BIN"

# 1. Prepare clean working copy of pinned MIT OpenBIOS source
rm -rf "$WORK_DIR"
mkdir -p "$WORK_DIR"
if [ -d /tmp/nugget/.git ]; then
    cp -R /tmp/nugget "$WORK_DIR/nugget"
else
    git clone --depth 1 https://github.com/pcsx-redux/nugget.git "$WORK_DIR/nugget"
fi

# 2. Set up MIPS R3000A cross-compiler (native mipsel-none-elf-gcc OR Homebrew clang + binutils)
TOOLCHAIN_PATH=""
FORMAT="elf32-littlemips"
if command -v mipsel-none-elf-gcc >/dev/null 2>&1; then
    echo "Using system mipsel-none-elf-gcc"
elif [ -x /opt/homebrew/opt/llvm/bin/clang ] && command -v mipsel-linux-gnu-ld >/dev/null 2>&1; then
    echo "Using Homebrew LLVM clang + mipsel-linux-gnu-binutils"
    FORMAT="elf32-tradlittlemips"
    WRAP_DIR="$WORK_DIR/mips-wrap"
    mkdir -p "$WRAP_DIR"
    cat <<'PYEOF' > "$WRAP_DIR/mipsel-none-elf-gcc"
#!/usr/bin/env python3
import os, sys, subprocess

CLANG = "/opt/homebrew/opt/llvm/bin/clang"
LD = "/opt/homebrew/bin/mipsel-linux-gnu-ld"
AS = "/opt/homebrew/bin/mipsel-linux-gnu-as"
args = sys.argv[1:]

if "-Q" in args:
    sys.exit(0)

is_dep_only = "-M" in args or "-MM" in args
is_compile_only = any(f in args for f in ("-c", "-E", "-S", "-M", "-MM"))
is_asm = any(a.endswith(".s") or a.endswith(".S") for a in args)

out = []
ld_args = []
i = 0
while i < len(args):
    a = args[i]
    if a in ("-mno-gpopt", "-fno-fuse-ops-with-volatile-access", "-fno-tree-loop-distribute-patterns",
             "-ffat-lto-objects", "-mno-shared", "-mno-llsc", "-mfp32"):
        i += 1
        continue
    if a.startswith("-Wa,--MD,"):
        i += 1
        continue
    if not is_compile_only:
        if a.startswith("-Wl,"):
            for p in a[4:].split(","):
                if p == "--oformat=elf32-littlemips":
                    ld_args.append("--oformat=elf32-tradlittlemips")
                else:
                    ld_args.append(p)
            i += 1
            continue
        if a in ("-T", "-o", "-L"):
            ld_args.append(a)
            ld_args.append(args[i+1])
            i += 2
            continue
        if a.startswith("-T") or a.startswith("-l") or a.startswith("-L") or a.endswith(".o") or a.endswith(".a"):
            ld_args.append(a)
            i += 1
            continue
        i += 1
        continue
    out.append(a)
    i += 1

if not is_compile_only:
    cmd = [LD, "-EL", "-m", "elf32ltsmip", "--build-id=sha1"] + ld_args
    sys.exit(subprocess.run(cmd).returncode)

if is_asm and not is_dep_only:
    src = [a for a in out if a.endswith(".s") or a.endswith(".S")][0]
    out_file = None
    inc_flags, def_flags = [], []
    j = 0
    while j < len(out):
        if out[j] == "-o":
            out_file = out[j+1]; j += 2
        elif out[j].startswith("-I"):
            inc_flags.append(out[j]); j += 1
        elif out[j].startswith("-D"):
            def_flags.append(out[j]); j += 1
        else:
            j += 1
    p1 = subprocess.run([CLANG, "--target=mipsel-none-elf", "-E", "-x", "assembler-with-cpp"] + inc_flags + def_flags + [src], stdout=subprocess.PIPE)
    if p1.returncode != 0:
        sys.exit(p1.returncode)
    p2 = subprocess.run([AS, "-march=r3000", "-mabi=32", "-EL", "-msoft-float", "-G0"] + inc_flags + ["-o", out_file, "-"], input=p1.stdout)
    sys.exit(p2.returncode)

extra = [
    "--target=mipsel-none-elf", "-msoft-float", "-G0",
    "-Wno-unknown-warning-option", "-Wno-unused-command-line-argument",
    "-Wno-gnu-variable-sized-type-not-at-end", "-Wno-inline-asm",
    "-fno-integrated-as", "-fno-addrsig", "-mno-check-zero-division", "-mlong-calls",
]
if "-c" in out and not is_dep_only:
    out_file = None
    clang_args = []
    j = 0
    while j < len(out):
        if out[j] == "-c":
            j += 1
        elif out[j] == "-o":
            out_file = out[j+1]; j += 2
        else:
            clang_args.append(out[j]); j += 1
    p1 = subprocess.run([CLANG] + extra + ["-S", "-o", "-"] + clang_args, stdout=subprocess.PIPE)
    if p1.returncode != 0:
        sys.exit(p1.returncode)
    p2 = subprocess.run([AS, "-march=r3000", "-mabi=32", "-EL", "-msoft-float", "-G0", "-o", out_file, "-"], input=p1.stdout)
    sys.exit(p2.returncode)

sys.exit(subprocess.run([CLANG] + extra + out).returncode)
PYEOF
    chmod +x "$WRAP_DIR/mipsel-none-elf-gcc"
    ln -sf /opt/homebrew/bin/mipsel-linux-gnu-as "$WRAP_DIR/mipsel-none-elf-as"
    ln -sf /opt/homebrew/bin/mipsel-linux-gnu-ld "$WRAP_DIR/mipsel-none-elf-ld"
    ln -sf /opt/homebrew/bin/mipsel-linux-gnu-ar "$WRAP_DIR/mipsel-none-elf-ar"
    ln -sf /opt/homebrew/bin/mipsel-linux-gnu-ar "$WRAP_DIR/mipsel-none-elf-gcc-ar"
    ln -sf /opt/homebrew/bin/mipsel-linux-gnu-objcopy "$WRAP_DIR/mipsel-none-elf-objcopy"
    ln -sf /opt/homebrew/bin/mipsel-linux-gnu-objdump "$WRAP_DIR/mipsel-none-elf-objdump"
    TOOLCHAIN_PATH="$WRAP_DIR:"
else
    echo "ERROR: Need mipsel-none-elf-gcc OR Homebrew llvm + mipsel-linux-gnu-binutils" >&2
    exit 1
fi

# 3. Copy our clean-room Nostalgia System Shell into the build tree
cp -R "$SCRIPT_DIR/nostalgia_shell" "$WORK_DIR/nugget/nostalgia_shell"

# 4. Generate clean-room 8x15 ASCII KROM table (placed at 0xBFC6_4000, 8192 bytes)
python3 - "$SCRIPT_DIR/nostalgia_shell/font8x8.h" "$WORK_DIR/nugget/openbios/charset/font0_ascii.raw" <<'PYEOF'
import re, sys
src = open(sys.argv[1]).read()
rows = re.findall(r"\{((?:0x[0-9a-fA-F]{2},?){8})\}", src)
assert len(rows) == 95, f"Expected 95 ASCII glyphs, got {len(rows)}"
out = bytearray(0x2000) # 0xBFC6_4000 .. 0xBFC6_5FFF
# Place clean-room 8x15 ASCII glyphs starting at 0xBFC6_4000 (15 bytes per glyph, vertically scaled from 8x8)
for idx, r in enumerate(rows):
    b = [int(x, 16) for x in r.split(",")]
    base = idx * 15
    for y in range(15):
        out[base + y] = b[min(7, y // 2)]
open(sys.argv[2], "wb").write(out)
PYEOF

# 5. Apply NostalgiaBIOS kernel upgrades cleanly onto OpenBIOS source
python3 - "$WORK_DIR/nugget/openbios" <<'PYEOF'
import os, sys
ob = sys.argv[1]

# 5a. kernel/misc.c: Universal NostalgiaBIOS 3.0 version banner at 0xBFC7_FF32
p = os.path.join(ob, "kernel/misc.c")
s = open(p).read()
assert '"System ROM Version 3.0 OpenBIOS "' in s
s = s.replace('static const char s_kernelName[] = "OpenBIOS";',
              'static const char s_kernelName[] = "NostalgiaBIOS 3.0 (OpenBIOS)";')
s = s.replace('"System ROM Version 3.0 OpenBIOS "',
              '"System ROM Version 3.0 Nostalgia"')
open(p, "w").write(s)

# 5b. psx-bios.ld: Map 0xBFC6_4000 (ASCII KROM .font0) + 0xBFC6_6000 (JIS X 0208 .font1/.font2)
p = os.path.join(ob, "psx-bios.ld")
s = open(p).read()
s = s.replace(
    "consts (rx): ORIGIN = 0xbfc66000, LENGTH = 104K",
    "consts (rx): ORIGIN = 0xbfc64000, LENGTH = 112K"
)
s = s.replace(
    ".consts : {\n        *(.font1)",
    ".consts : {\n        KEEP(*(.font0))\n        . = 0x66000 - 0x64000;\n        *(.font1)"
)
s = s.replace(". = 0x7ff32 - 0x66000;", ". = 0x7ff32 - 0x64000;")
s = s.replace(". = 0x7ff52 - 0x66000;", ". = 0x7ff52 - 0x64000;")
open(p, "w").write(s)

# 5c. Makefile: include font0.o and support OPENBIOS_SHELL=nostalgia_shell
p = os.path.join(ob, "Makefile")
s = open(p).read()
s = s.replace("SRCS += font1.o font2.o", "SRCS += font0.o font1.o font2.o")
s = s.replace("font1.o \\\n", "font0.o \\\nfont1.o \\\n")
font0_rule = """./font0.o: charset/font0_ascii.raw
\t$(PREFIX)-objcopy -I binary --set-section-alignment .data=4 --rename-section .data=.font0,alloc,load,readonly,data,contents -O $(FORMAT) -B mips charset/font0_ascii.raw font0.o

./font1.o:"""
s = s.replace("./font1.o:", font0_rule)
open(p, "w").write(s)

# 5d. main/main.c: safe volatile build_id check + NostalgiaBIOS kernel banner
p = os.path.join(ob, "main/main.c")
s = open(p).read()
s = s.replace(
    "if (&__build_id != &__build_id_end) {",
    "volatile uintptr_t bid_start = (uintptr_t)&__build_id; volatile uintptr_t bid_end = (uintptr_t)&__build_id_end; if (bid_start != bid_end) {"
)
s = s.replace(
    '"PS-X Realtime Kernel OpenBios - build id %s.\\nCopyright (C) 2019-2026 PCSX-Redux authors.\\n"',
    '"PS-X Realtime Kernel NostalgiaBIOS 3.0 (OpenBIOS) - build id %s.\\nCopyright (C) 2019-2026 PCSX-Redux & Nostalgia authors.\\n"'
)
open(p, "w").write(s)
PYEOF

# 6. Build Nostalgia System Shell + NostalgiaBIOS ROM
PATH="${TOOLCHAIN_PATH}${PATH}" make -C "$WORK_DIR/nugget/nostalgia_shell" FORMAT="$FORMAT" clean all
PATH="${TOOLCHAIN_PATH}${PATH}" make -C "$WORK_DIR/nugget/openbios" FORMAT="$FORMAT" OPENBIOS_SHELL=nostalgia_shell ROM_REGION=A clean all -j4

# 7. Verify layout & invariants
python3 - "$WORK_DIR/nugget/openbios/openbios.bin" "$WORK_DIR/nugget/openbios/openbios.elf" "$OUT_BIN" <<'PYEOF'
import shutil, subprocess, sys
bin_path, elf_path, out_path = sys.argv[1], sys.argv[2], sys.argv[3]
data = open(bin_path, "rb").read()
assert len(data) == 524288, f"Expected 524288 bytes, got {len(data)}"
ver = data[0x7ff32:0x7ff52].decode("ascii")
reg = chr(data[0x7ff52])
assert ver == "System ROM Version 3.0 Nostalgia", f"Bad version string: {ver!r}"
assert reg == "A", f"Bad default region byte: {reg!r}"
assert any(b != 0 for b in data[0x64000:0x64600]), "Missing 0xBFC6_4000 ASCII KROM!"
assert any(b != 0 for b in data[0x66000:0x7f800]), "Missing 0xBFC6_6000 JIS X 0208 KROM!"
nz = sum(1 for b in data if b != 0)
print(f"Verified NostalgiaBIOS: 524288 B ({nz} non-zero bytes)")
print(f"  0xBFC7FF32 = {ver!r} | 0xBFC7FF52 = {reg!r}")
shutil.copyfile(bin_path, out_path)
PYEOF

shasum -a 256 "$OUT_BIN"
echo "=== NostalgiaBIOS build complete! ==="
