#!/usr/bin/env bash
# Reproducibly build `apps/ps1_web` (WASM32 freestanding) and publish to `site/ps1/` + `site/ps1.html`
# for GitHub Pages (`cathedralos.github.io/Nostalgia/`). Leaves `site/scph1001.html` (Fabrica CAD) untouched.
set -euo pipefail

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
OMEGA_BIN="${OMEGA_BIN:-$(cd "$REPO_ROOT/.." && pwd)/Omega/target/release/omega}"

if [[ ! -x "$OMEGA_BIN" ]]; then
  OMEGA_BIN="$(command -v omega || true)"
fi
if [[ -z "$OMEGA_BIN" || ! -x "$OMEGA_BIN" ]]; then
  echo "error: omega compiler not found (set OMEGA_BIN=/path/to/omega)" >&2
  exit 1
fi

echo "Building apps/ps1_web (wasm32_freestanding)..."
"$OMEGA_BIN" build --target wasm32_freestanding "$REPO_ROOT/apps/ps1_web/build.omg"

mkdir -p "$REPO_ROOT/site/ps1"
cp "$REPO_ROOT/apps/ps1_web/build/nostalgia_ps1_web.wasm" "$REPO_ROOT/site/ps1/nostalgia_ps1_web.wasm"
cp "$REPO_ROOT/consoles/ps1/bios/openbios.bin" "$REPO_ROOT/site/ps1/openbios.bin"
cp "$REPO_ROOT/consoles/ps1/bios/LICENSE-OpenBIOS.txt" "$REPO_ROOT/site/ps1/LICENSE-OpenBIOS.txt"

python3 - "$REPO_ROOT/apps/ps1_web/index.html" "$REPO_ROOT/site/ps1.html" <<'PY'
import sys
src, dst = sys.argv[1], sys.argv[2]
html = open(src, "r", encoding="utf-8").read()
meta = (
    '  <meta name="ps1-wasm-url" content="./ps1/nostalgia_ps1_web.wasm" />\n'
    '  <meta name="ps1-openbios-url" content="./ps1/openbios.bin" />\n'
)
assert "</head>" in html, "missing </head>"
out = html.replace("</head>", meta + "</head>", 1)
open(dst, "w", encoding="utf-8").write(out)
print(f"Published {dst} ({len(out)} bytes)")
PY

ls -lh "$REPO_ROOT/site/ps1.html" "$REPO_ROOT/site/ps1/"
