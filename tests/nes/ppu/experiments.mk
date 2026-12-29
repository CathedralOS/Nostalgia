# Experimental copies only. The normal probe always links unmodified PPUSim.
PRECHARGE = build/precharge-$(PPU_REV)
$(PRECHARGE)/libgamecom-ppu.dylib: build/libgamecom-ppu.dylib tests/nes/ppu/experiments.mk tests/nes/ppu/precharge.patch
	mkdir -p $(@D)/run
	patch -f -o $(abspath $(@D))/ppu.cpp $(PPUSIM)/ppu.cpp <$(filter %.patch,$^)
	$(CXX) -std=c++20 -O2 -dynamiclib -I"$(PPUSIM)" tests/nes/ppu/bridge.cpp $(@D)/ppu.cpp $(filter-out $(PPUSIM)/ppu.cpp,$(PPU_CPP)) -o $@

.PHONY: ppu-precharge
ppu-precharge: $(PPU_OUT)/omega-program $(PRECHARGE)/libgamecom-ppu.dylib
	cp $(PPU_OUT)/omega-program $(PRECHARGE)/run/

SETTLE = build/settle-$(PPU_REV)
PREFETCH = build/prefetch-$(PPU_REV)
$(SETTLE)/libgamecom-ppu.dylib: tests/nes/ppu/settle.patch
$(PREFETCH)/libgamecom-ppu.dylib: tests/nes/ppu/prefetch.patch

$(SETTLE)/libgamecom-ppu.dylib $(PREFETCH)/libgamecom-ppu.dylib: build/libgamecom-ppu.dylib tests/nes/ppu/experiments.mk
	mkdir -p $(@D)/run
	patch -f -o $(abspath $(@D))/fsm.cpp $(PPUSIM)/fsm.cpp <$(filter %.patch,$^)
	$(CXX) -std=c++20 -O2 -dynamiclib -I"$(PPUSIM)" tests/nes/ppu/bridge.cpp $(@D)/fsm.cpp $(filter-out $(PPUSIM)/fsm.cpp,$(PPU_CPP)) -o $@

# These fields exercise both the BLNK row transfer and the first
# visible dot. Reuse the two isolated source copies without modifying
# the stock library or either single-variable experiment.
COMBINED = build/precharge-settle-$(PPU_REV)
$(COMBINED)/libgamecom-ppu.dylib: $(PRECHARGE)/libgamecom-ppu.dylib $(SETTLE)/libgamecom-ppu.dylib
	mkdir -p $(@D)/run
	$(CXX) -std=c++20 -O2 -dynamiclib -I"$(PPUSIM)" tests/nes/ppu/bridge.cpp $(PRECHARGE)/ppu.cpp $(SETTLE)/fsm.cpp $(filter-out $(PPUSIM)/ppu.cpp $(PPUSIM)/fsm.cpp,$(PPU_CPP)) -o $@

.PHONY: ppu-combined
ppu-combined: $(PPU_OUT)/omega-program $(COMBINED)/libgamecom-ppu.dylib
	cp $(PPU_OUT)/omega-program $(COMBINED)/run/

.PHONY: ppu-settling ppu-prefetch prefetch-settling
ppu-settling: ppu-visibility $(SETTLE)/libgamecom-ppu.dylib
	cp $(PPU_OUT)/omega-program $(SETTLE)/run/
	cd $(SETTLE)/run && ./omega-program --settled

ppu-prefetch: $(PPU_OUT)/omega-program
	cd $(PPU_OUT) && ./omega-program --prefetch

prefetch-settling: $(PPU_OUT)/omega-program $(PREFETCH)/libgamecom-ppu.dylib
	cp $(PPU_OUT)/omega-program $(PREFETCH)/run/
	cd $(PREFETCH)/run && ./omega-program --prefetch
	cd $(PREFETCH)/run && ./omega-program "$(GAMES)/USA/Gotcha! (U).nes" 203 all 1 1 "$(call probe_path,$(DISCRETE_DB))"
