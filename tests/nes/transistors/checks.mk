# Optional PPU die simulation. See VERIFICATION.md for the pinned checkout.
VISUALNES ?= build/visual-chip
DIE_REV = f7dbdf2b2fb199e59d8ef583c6781aea9b2c8874
DIE_CORE = $(VISUALNES)/Core
DIE_CPP = $(addprefix $(DIE_CORE)/,chipsim.cpp datadefs.cpp macros.cpp ramedit.cpp wires.cpp)

build/libgamecom-die.dylib: tests/nes/transistors/checks.mk tests/nes/transistors/bridge.cpp $(DIE_CPP) $(wildcard $(DIE_CORE)/*.h)
	$(CXX) -std=c++17 -O3 -dynamiclib -I"$(DIE_CORE)" tests/nes/transistors/bridge.cpp $(DIE_CPP) -o $@

build/die/omega-program: build/libgamecom-die.dylib $(CHECKS) $(wildcard tests/nes/transistors/*.omg)
	$(OMEGA) build --offline --build-dir build/die tests/nes/transistors/build.omg

.PHONY: transistor-rows transistor-field check-die
check-die: build/die/omega-program
	@test "$$(git -C "$(VISUALNES)" rev-parse HEAD)" = "$(DIE_REV)"

.PHONY: transistor-visibility
transistor-visibility: check-die
	cd "$(DIE_CORE)" && "$(abspath build/die/omega-program)" --visibility

transistor-rows: check-die
	cd "$(DIE_CORE)" && "$(abspath build/die/omega-program)"

transistor-field: check-die
	@test -n "$(ROM)" && test -n "$(FRAME)"
	cd "$(DIE_CORE)" && "$(abspath build/die/omega-program)" "$(call probe_path,$(ROM))" "$(FRAME)" "$(call probe_path,$(DISCRETE_DB))"
