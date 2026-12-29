OMEGA ?= $(if $(wildcard ../../../build/sdk/bin/omega),$(abspath ../../../build/sdk/bin/omega),omega)
OUT = ../../../build/hardware
FABRICA = $(OUT)/Fabrica
FABRICA_REV = 6a8c0956c8d3cf58cd66f1c066b98bddfaa5b0c2
FABRICA_REPO ?= https://github.com/CathedralOS/Fabrica.git
FRAME ?= 180

.PHONY: all deps test capture receiver layout monitor eda-test
# The PCB exporter needs a newer Omega library than the desktop build.
EDA_OMEGA ?= $(if $(wildcard ../../../build/eda/sdk/bin/omega),$(abspath ../../../build/eda/sdk/bin/omega),omega)
EDA_REV = 61774e285bd64b92861c64a89a4178cccab7a472
EDA_DIR = ../../../build/eda/Fabrica-61774e2
all: receiver layout monitor

# Use a private checkout under the ignored build tree. Never move an existing checkout.
deps:
	$(MAKE) -C ../../.. -f apps/nes/Makefile all
	mkdir -p $(OUT)
	@test -d $(FABRICA)/.git || (git clone --no-checkout "$(FABRICA_REPO)" $(FABRICA) && git -C $(FABRICA) checkout --detach $(FABRICA_REV))
	@test "$$(git -C $(FABRICA) rev-parse HEAD)" = "$(FABRICA_REV)" || (echo "Expected $(FABRICA) at $(FABRICA_REV)" >&2 && exit 1)
	git -C $(FABRICA) diff --quiet HEAD -- source/electrical source/geometry

receiver: deps
	$(OMEGA) build --offline --build-dir $(OUT)/capture capture/build.omg

monitor: deps
	$(OMEGA) build --offline --build-dir $(OUT)/monitor monitor/build.omg

test: receiver layout monitor
	$(OMEGA) build --compare-tests --build-dir $(OUT)/tests build.omg
	$(OMEGA) build --compare-tests --build-dir $(OUT)/layout-tests layout/build.omg
	$(OUT)/capture/omega-program 0
# Eight fields, four short pre-render lines. Acquire sync mid-line.
	$(OUT)/capture/omega-program 0 --signal > $(OUT)/fixture.u16le
	test "$$(wc -c < $(OUT)/fixture.u16le)" -eq 11435712
	$(OUT)/capture/omega-program 0 --stream > $(OUT)/direct.ppms
	tail -c +184336 $(OUT)/direct.ppms > $(OUT)/reference.ppms
	test "$$(wc -c < $(OUT)/reference.ppms)" -eq 1290345
	tail -c +5163 $(OUT)/fixture.u16le | $(OUT)/monitor/omega-program > $(OUT)/locked.ppms
	cmp $(OUT)/reference.ppms $(OUT)/locked.ppms
# Drop a sample in field two. Suppress that partial picture and relock.
	(head -c 1500000 $(OUT)/fixture.u16le && tail -c +1500003 $(OUT)/fixture.u16le) | $(OUT)/monitor/omega-program > $(OUT)/recovered.ppms
	tail -c +184336 $(OUT)/reference.ppms > $(OUT)/remaining.ppms
	cmp $(OUT)/remaining.ppms $(OUT)/recovered.ppms

# Exercise both program ROM sizes with the same independent receiver.
GAMES ?= $(HOME)/Games/NES
.PHONY: nrom-test
nrom-test: receiver monitor
	@set -e; for rom in "$(GAMES)/USA/Ice Climber (U).nes" "$(GAMES)/World/Super Mario Bros (JU) (PRG 0).nes"; do \
		echo "$$rom"; \
		$(OUT)/capture/omega-program 12 --signal < "$$rom" > $(OUT)/nrom.u16le; \
		$(OUT)/monitor/omega-program < $(OUT)/nrom.u16le > $(OUT)/nrom-monitor.ppms; \
		$(OUT)/capture/omega-program 12 --stream < "$$rom" > $(OUT)/nrom-direct.ppms; \
		tail -c +184336 $(OUT)/nrom-direct.ppms > $(OUT)/nrom-sync.ppms; \
		test "$$(wc -c < $(OUT)/nrom-monitor.ppms)" -eq 2027685; \
		cmp $(OUT)/nrom-sync.ppms $(OUT)/nrom-monitor.ppms; \
	done

eda-test:
	mkdir -p ../../../build/eda
	@test -d $(EDA_DIR)/.git || (git clone --filter=blob:none --no-checkout "$(FABRICA_REPO)" $(EDA_DIR) && git -C $(EDA_DIR) sparse-checkout set source/geometry source/electrical source/pcb source/manufacturing && git -C $(EDA_DIR) checkout --detach $(EDA_REV))
	@test "$$(git -C $(EDA_DIR) rev-parse HEAD)" = "$(EDA_REV)" || (echo "Expected $(EDA_DIR) at $(EDA_REV)" >&2 && exit 1)
	git -C $(EDA_DIR) diff --quiet HEAD -- source
	"$(EDA_OMEGA)" build --offline --compare-tests --build-dir ../../../build/eda/tests eda/build.omg

capture: receiver
	@test -n "$(ROM)" && test "$(FRAME)" -gt 0
	$(OUT)/capture/omega-program "$(FRAME)" < "$(ROM)" > $(OUT)/screen.ppm.part
	mv $(OUT)/screen.ppm.part $(OUT)/screen.ppm

layout: deps
	$(OMEGA) build --offline --build-dir $(OUT)/layout layout/build.omg
	$(OUT)/layout/omega-program > $(OUT)/layout.ppm.part
	mv $(OUT)/layout.ppm.part $(OUT)/layout.ppm
