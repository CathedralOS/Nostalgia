# Xbox board devices

Start at [the board](../console.omg) and [physical address map](memory_map.omg).
Compare the failing address with its alias and check the access width.

- **Boot**. Trace [ROM mapping](rom.omg), [PCI](chipset/pci.omg) and [IDE](ide/ide.omg). Follow CPU startup into [Silicon reset](https://github.com/CathedralOS/Silicon/blob/main/processors/x86-reset/README.md).
- **Graphics**. Separate [NV2A setup](nv2a/nv2a.omg), [FIFO processing](nv2a/pfifo.omg) and [display scanout](nv2a/display/scanout.omg).
- **Peripheral timing**. Compare [board timing](timing.omg) with [OHCI](usb/ohci.omg), [AC97](audio/ac97.omg) and [PTIMER](nv2a/display/ptimer.omg).
