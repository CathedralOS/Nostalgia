OMEGA ?= $(if $(wildcard build/sdk/bin/omega),build/sdk/bin/omega,omega)
MOS = ../Silicon/processors/mos
CORE_SOURCES = $(wildcard consoles/nes/core/*.omg consoles/nes/core/*/*.omg)
SOURCES = $(CORE_SOURCES) $(wildcard consoles/nes/lab/*.omg apps/nes/headless/*.omg $(MOS)/*.omg)
.PHONY: all desktop test
all: build/engine/omega-program

build/engine/omega-program: apps/nes/Makefile $(SOURCES)
	$(OMEGA) build --offline --build-dir build/engine apps/nes/headless/build.omg

.PHONY: fleet wall audit
audit:
	$(OMEGA) build --offline --build-dir build/audit apps/nes/audit/build.omg

wall:
	$(OMEGA) build --offline --build-dir build/wall apps/nes/wall/build.omg

fleet:
	$(OMEGA) build --offline --build-dir build/fleet apps/nes/fleet/build.omg

# The studio uses the same versions of the native drawing packages on
# every build. Keep checkout state and generated artifacts separate.
GUI ?= ../Gui
SCRIBE ?= ../Scribe
ILLUMINATION ?= ../Vector
GUI_REV = 3bdcddef90d1aa8b553a5c9807d65af00a4c39d8
SCRIBE_REV = 29f39b5461425eca4fa18f3472708a60312c6392
ILLUMINATION_REV = 164f5989473526335504f570133f2b14987518ec
UI_DEPS = build/deps/.ui-$(GUI_REV)-$(SCRIBE_REV)-$(ILLUMINATION_REV)
STUDIO = build/studio/omega-program
APP = $(HOME)/Applications/GameCom.app

$(UI_DEPS):
	mkdir -p build/deps
	git -C "$(GUI)" archive --prefix=Gui/ --output="$(abspath build/deps/gui.tar)" $(GUI_REV) '*.omg'
	git -C "$(SCRIBE)" archive --prefix=Scribe/ --output="$(abspath build/deps/scribe.tar)" $(SCRIBE_REV) '*.omg'
	git -C "$(ILLUMINATION)" archive --prefix=Illumination/ --output="$(abspath build/deps/illumination.tar)" $(ILLUMINATION_REV) '*.omg'
	tar -xf build/deps/gui.tar -C build/deps
	tar -xf build/deps/scribe.tar -C build/deps
	tar -xf build/deps/illumination.tar -C build/deps
	find build/deps -maxdepth 1 -name '.ui-*' -delete
	touch $@

desktop: $(STUDIO)

$(STUDIO): apps/nes/Makefile $(UI_DEPS) $(CORE_SOURCES) $(wildcard consoles/nes/lab/*.omg apps/nes/host/*.omg apps/nes/host/*/*.omg apps/nes/studio/*.omg apps/nes/studio/*/*.omg apps/nes/sdl/*.omg)
	$(OMEGA) build --offline --build-dir build/studio apps/nes/studio/build.omg

.PHONY: test-desktop app
test-desktop: desktop
	SDL_AUDIODRIVER=dummy SDL_VIDEODRIVER=dummy $(STUDIO) --check-ui

test: all test-desktop test-host check-kernel
	$(OMEGA) build --compare-tests $(MOS)/build.omg
	$(OMEGA) build --compare-tests consoles/nes/core/build.omg

app: desktop
	@test ! -e "$(APP)" || test "$$(plutil -extract CFBundleIdentifier raw "$(APP)/Contents/Info.plist")" = org.cathedralos.GameCom
	mkdir -p "$(APP)/Contents/MacOS" "$(APP)/Contents/Resources"
	cp apps/nes/macos/Info.plist "$(APP)/Contents/"
	cp apps/nes/macos/GameCom.icns "$(APP)/Contents/Resources/"
	printf '%s\n' '#!/bin/sh' 'exec "$(CURDIR)/apps/nes/GameCom.command"' > "$(APP)/Contents/MacOS/GameCom"
	chmod +x "$(APP)/Contents/MacOS/GameCom"

CHECKS = build/checks/omega-program
GAMES ?= $(HOME)/Games/NES
SUITE ?= build/conformance
MESEN ?= build/mesen
REFERENCE ?= $(abspath $(MESEN)/Libretro/mesen_libretro.dylib)

$(CHECKS): apps/nes/Makefile $(CORE_SOURCES) $(wildcard consoles/nes/lab/*.omg apps/nes/host/*.omg apps/nes/host/*/*.omg tests/nes/*.omg)
	$(OMEGA) build --offline --build-dir build/checks tests/nes/build.omg

.PHONY: test-host diagnostics retail replay optical oracle check-kernel powerup inventory
inventory: $(CHECKS)
	$(CHECKS) inventory "$(GAMES)" --report build/inventory.tsv

powerup: $(CHECKS)
	$(CHECKS) powerup

test-host: $(CHECKS)
	$(CHECKS) test

diagnostics: $(CHECKS)
	$(CHECKS) accuracycoin "$(SUITE)/AccuracyCoin.nes"
	$(CHECKS) suite "$(SUITE)"

retail: $(CHECKS)
	$(CHECKS) retail "$(GAMES)"

replay: $(CHECKS)
	$(CHECKS) replay "$(GAMES)"

optical: $(CHECKS)
	$(CHECKS) optical "$(GAMES)"

build/oracle/omega-program: $(CHECKS) $(wildcard tests/nes/oracle/*.omg) tests/nes/oracle/libretro.c
	$(CC) -O2 -dynamiclib -I"$(MESEN)/Libretro" tests/nes/oracle/libretro.c -o build/libgamecom-retro.dylib
	$(OMEGA) build --offline --build-dir build/oracle tests/nes/oracle/build.omg

oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(GAMES)"

include tests/nes/oracle/experiments.mk

.PHONY: response response-tape
RESPONSE_REPORT ?= build/response.tsv
RESPONSE_TAPE ?= build/response.gcm
RESPONSE_FRAMES ?= 720
response: $(CHECKS)
	$(CHECKS) response "$(GAMES)" $(RETAIL_FIRST) $(RETAIL_COUNT) --report "$(RESPONSE_REPORT)"

response-tape: $(CHECKS)
	$(CHECKS) response-tape "$(ROM)" "$(RESPONSE_TAPE)" $(RESPONSE_FRAMES)

.PHONY: retail-oracle
RETAIL_FRAMES ?= 180
RETAIL_FIRST ?= 0
RETAIL_COUNT ?= 0
retail-oracle: build/oracle/omega-program
	build/oracle/omega-program "$(REFERENCE)" "$(GAMES)" --retail $(RETAIL_FRAMES) $(RETAIL_FIRST) $(RETAIL_COUNT) --report build/retail-oracle.tsv

.PHONY: timing-retail
TIMING_REPORT ?= build/timing-retail.tsv
timing-retail: build/oracle/omega-program $(TIMING_LIB)
	@echo "Isolated CPU timing comparison, 720 frames per cartridge"
	build/oracle/omega-program "$(abspath $(TIMING_LIB))" "$(GAMES)" --retail 720 $(RETAIL_FIRST) $(RETAIL_COUNT) --report "$(TIMING_REPORT)"

include tests/nes/tapes/checks.mk

build/generated.omg: tools/nes/kernel/build.omg tools/nes/kernel/main.omg
	$(OMEGA) build --offline --build-dir build/kernel tools/nes/kernel/build.omg
	build/kernel/omega-program > $@
	$(OMEGA) source format $@

check-kernel: build/generated.omg
	cmp build/generated.omg consoles/nes/core/audio/kernel.omg

# Optional independent PPU gate simulation. PPUSim caches PLA tables
# in its working directory, so scope that directory to its source revision.
BREAKNES ?= build/breaknes
PPU_REV = 215ab82e5ebaeab59312bbe8b38f03ea5429ce39
PPUSIM = $(BREAKNES)/Chips/PPUSim
LOGIC = $(BREAKNES)/Common/BaseLogicLib
PPU_CPP = $(wildcard $(PPUSIM)/*.cpp) $(LOGIC)/BaseLogic.cpp $(LOGIC)/Log.cpp
PPU_OUT = build/ppu-$(PPU_REV)

build/libgamecom-ppu.dylib: apps/nes/Makefile tests/nes/ppu/bridge.cpp $(PPU_CPP) $(wildcard $(PPUSIM)/*.h $(LOGIC)/*.h)
	@test "$$(git -C "$(BREAKNES)" rev-parse HEAD)" = "$(PPU_REV)"
	$(CXX) -std=c++20 -O2 -dynamiclib -I"$(PPUSIM)" tests/nes/ppu/bridge.cpp $(PPU_CPP) -o $@

$(PPU_OUT)/omega-program: build/libgamecom-ppu.dylib $(CHECKS) $(wildcard tests/nes/ppu/*.omg)
	$(OMEGA) build --offline --build-dir $(PPU_OUT) tests/nes/ppu/build.omg

.PHONY: ppu-probe ppu-line ppu-fields ppu-visibility vrc-fields ppu-evaluation
ppu-evaluation: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --evaluation

ppu-visibility: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --visibility

include tests/nes/ppu/experiments.mk
include tests/nes/ppu/fields.mk
include tests/nes/transistors/checks.mk

# Preserve spaces when resolving paths before entering the PLA directory.
probe_path = $(if $(1),$(if $(filter /%,$(firstword $(1))),$(1),$(CURDIR)/$(1)))
ppu-line: $(PPU_OUT)/omega-program
	@test -n "$(ROM)" && test -n "$(FRAME)" && test -n "$(LINE)"
	cd $(PPU_OUT) && ./omega-program "$(call probe_path,$(ROM))" "$(FRAME)" "$(LINE)" "$(LEAD)" "$(DELAY)" "$(call probe_path,$(DB))" "$(call probe_path,$(MOVIE))"

ppu-probe: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program

# Optional transistor-level 6502 checks. No cartridge files required.
PERFECT ?= build/perfect
PERFECT_REV = 09fc542877a84318291aa42dab143a3e2c3db974

build/libgamecom-cpu.dylib: apps/nes/Makefile tests/nes/cpu/bridge.c $(wildcard $(PERFECT)/*.c $(PERFECT)/*.h)
	@test "$$(git -C "$(PERFECT)" rev-parse HEAD)" = "$(PERFECT_REV)"
	$(CC) -O2 -dynamiclib -I"$(PERFECT)" tests/nes/cpu/bridge.c $(PERFECT)/netlist_sim.c -o $@

build/cpu/omega-program: build/libgamecom-cpu.dylib $(CHECKS) $(wildcard tests/nes/cpu/*.omg)
	$(OMEGA) build --offline --build-dir build/cpu tests/nes/cpu/build.omg

.PHONY: cpu-probe
cpu-probe: build/cpu/omega-program
	build/cpu/omega-program
