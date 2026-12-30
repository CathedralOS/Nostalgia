# NES apps

Start at [Studio](studio/main.omg) for interactive use or [headless](headless/build.omg) for the engine. The [user guide](../../docs/nes/README.md) covers controls and [verification](../../docs/nes/VERIFICATION.md) lists the checks.

Use the [tiered runner](jit/README.md) to compare burst, cached 6502 and native execution.

## Studio

- [main.omg](studio/main.omg) chooses [commands](studio/command.omg), [checks](studio/tests/check.omg) or the [desktop loop](studio/desktop.omg).
- [workspace.omg](studio/workspace.omg) owns live state. [Settings](studio/settings/settings.omg) persist user choices. [Playback](studio/playback.omg) advances the session.
- Follow [events](studio/input/events.omg) to controls and forms. Follow [render](studio/views/render.omg) to panels, the library and the [debugger](studio/debug/debugger.omg).

## Shared host

- Follow [session.omg](host/session.omg) to [cartridge wiring](host/cartridge/wiring.omg) for board selection and [storage](host/io/storage.omg) for saves. [ZIP](host/archive/zip.omg) handles archive members and decompression.
- The [catalog](host/catalog.omg) lists games. [Movie import](host/movies/movie.omg) reads FM2 and GCM into the [input tape](host/movies/tape.omg). [Replay](host/replay.omg) runs a recording and [probe](host/probe.omg) supports debugger stepping.
- The [host test plan](host/build.omg) checks archive reads. [Native checks](../../tests/nes/main.omg) exercise the session and controller paths.

Keep file access and UI outside the [console core](../../consoles/nes/core/build.omg). When moving a host module, update package imports, the [Makefile](Makefile) prerequisites and the guides together.
