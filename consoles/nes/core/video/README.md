# Following a PPU dot

Begin at `tick` in [ppu.omg](ppu.omg). Keep register effects,
mapper-visible fetches and interrupt samples in dot order.

- **CPU access**. Check [registers](registers.omg), [scroll](scroll.omg) and [PPU bus accesses](ppu_bus.omg). For a mapper-specific fetch, follow the [cartridge driver](../cartridge/mappers/README.md).
- **Missing object**. Follow [OAM](oam.omg) through [evaluation](sprite_eval.omg) into [sprite rendering](sprite.omg).
- **Wrong pixel**. Compare [background](background.omg) and sprite results at [scanout](scanout.omg). Check [RGB variants](rgb_ppu.omg) for machine-specific colors.
