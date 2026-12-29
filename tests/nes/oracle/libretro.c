// Libretro callbacks lack user data. Confine the single active core and
// callback storage to this adapter. Omega owns the test policy and comparison.
#include "libretro.h"
#include <dlfcn.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static void *library;
static __typeof__(&retro_run) run_frame;
static __typeof__(&retro_reset) reset_button;
static __typeof__(&retro_load_game) load;
static __typeof__(&retro_get_memory_data) memory;
static __typeof__(&retro_get_memory_size) size;
static __typeof__(&retro_set_controller_port_device) device;
static struct retro_game_info game;
static unsigned layout;
enum { PORT2_POWER_PAD = 8 };
static int loaded;
static __typeof__(&retro_unload_game) unload;
static __typeof__(&retro_deinit) deinit;
static const char *region;
static char home[64];
static uint8_t *frame;
static unsigned pads, coins;

static bool environment(unsigned cmd, void *value) {
    if (cmd == RETRO_ENVIRONMENT_GET_SYSTEM_DIRECTORY ||
        cmd == RETRO_ENVIRONMENT_GET_SAVE_DIRECTORY) {
        *(const char **)value = home;
        return true;
    }
    if (cmd == RETRO_ENVIRONMENT_GET_VARIABLE) {
        struct retro_variable *v = value;
        if (!strcmp(v->key, "mesen_palette")) v->value = "Raw";
        else if (!strcmp(v->key, "mesen_ramstate")) v->value = "All 0s (Default)";
        else if (!strcmp(v->key, "mesen_region")) v->value = region;
        else return false;
        return true;
    }
    return cmd == RETRO_ENVIRONMENT_SET_PIXEL_FORMAT &&
           *(enum retro_pixel_format *)value == RETRO_PIXEL_FORMAT_XRGB8888;
}
static int16_t input(unsigned port, unsigned device, unsigned index, unsigned id) {
    // The Mesen libretro frontend maps side B to twelve joypad
    // keys. Use the raw contact bits already recorded in the tape.
    if (layout == PORT2_POWER_PAD && port == 1 && device == RETRO_DEVICE_JOYPAD) {
        static const unsigned contact[] = {0, 2, 10, 11, 8, 9, 6, 7, 1, 3, 4, 5};
        if (id >= sizeof(contact) / sizeof(contact[0])) return 0;
        return (pads >> (16 + contact[id])) & 1;
    }
    static const int bit[] = {1,-1,2,3,4,5,6,7,0};
    if (port == 0 && device == RETRO_DEVICE_JOYPAD) {
        if (id == RETRO_DEVICE_ID_JOYPAD_L2) return coins & 1;
        if (id == RETRO_DEVICE_ID_JOYPAD_R2) return (coins >> 1) & 1;
    }
    if (port > 3 || device != RETRO_DEVICE_JOYPAD || id >= 9 || bit[id] < 0) return 0;
    return (pads >> (8 * port + bit[id])) & 1;
}
static void video(const void *src, unsigned w, unsigned h, size_t pitch) {
    if (frame && src && w == 256 && h == 240 && pitch == 1024) {
        memcpy(frame, src, pitch * h);
        frame = NULL;
    }
}
static void poll_input(void) {}
static void audio(int16_t l, int16_t r) {}
static size_t batch(const int16_t *samples, size_t n) { return n; }

static void connect_pads(void) {
    // The reference interprets RETRO_DEVICE_JOYPAD as "Auto". Its ROM
    // database can substitute a peripheral even on the first controller.
    // Drive the sockets requested by the tape, including disconnected ones.
    const unsigned pad = RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 0);
    for (unsigned i = 0; i < 4; ++i) {
        bool connected = layout == 4 || (i < 2 && !(layout & (1u << i)));
        if (i == 1 && layout == PORT2_POWER_PAD)
            device(i, RETRO_DEVICE_SUBCLASS(RETRO_DEVICE_JOYPAD, 1));
        else
            device(i, connected ? pad : RETRO_DEVICE_NONE);
    }
    device(4, RETRO_DEVICE_NONE);
}

int gc_load(const char *path, const char *rom, unsigned pal, unsigned sockets) {
    library = dlopen(path, RTLD_NOW | RTLD_LOCAL);
    if (!library) return 0;
#define GET(fn) __typeof__(&fn) fn = dlsym(library, #fn); if (!fn) goto fail
    GET(retro_set_environment); GET(retro_init); GET(retro_load_game);
    GET(retro_set_video_refresh); GET(retro_set_audio_sample_batch);
    GET(retro_set_audio_sample); GET(retro_set_input_poll);
    GET(retro_set_input_state); GET(retro_unload_game); GET(retro_deinit);
    GET(retro_run); GET(retro_set_controller_port_device);
    GET(retro_reset); GET(retro_get_memory_data); GET(retro_get_memory_size);
    run_frame = retro_run;
    reset_button = retro_reset;
    load = retro_load_game;
    memory = retro_get_memory_data;
    size = retro_get_memory_size;
    device = retro_set_controller_port_device;
    pads = coins = 0;
    layout = sockets;
    unload = retro_unload_game;
    deinit = retro_deinit;
    strcpy(home, "/tmp/GameCom-XXXXXX");
    if (!mkdtemp(home)) goto fail;
    region = pal ? "PAL" : "NTSC";
    retro_set_environment(environment);
    retro_init();
    retro_set_video_refresh(video);
    retro_set_audio_sample_batch(batch);
    retro_set_audio_sample(audio);
    retro_set_input_poll(poll_input);
    retro_set_input_state(input);
    game = (struct retro_game_info){.path = rom};
    loaded = load(&game);
    if (loaded) {
        connect_pads();
        return 1;
    }
    deinit();
    rmdir(home);
fail:
    dlclose(library);
    return 0;
}
// Libretro provides soft reset only. Reopen the loaded cartridge
// for power cycles and retain the core's own battery memory.
static int power_cycle(void) {
    size_t n = size(RETRO_MEMORY_SAVE_RAM);
    void *ram = memory(RETRO_MEMORY_SAVE_RAM);
    void *saved = n ? malloc(n) : NULL;
    if (n && (!saved || !ram)) { free(saved); return 0; }
    if (n) memcpy(saved, ram, n);
    unload();
    loaded = load(&game);
    if (loaded) connect_pads();
    int ok = loaded && size(RETRO_MEMORY_SAVE_RAM) == n;
    if (ok && n) {
        ram = memory(RETRO_MEMORY_SAVE_RAM);
        if (ram) memcpy(ram, saved, n);
        else ok = 0;
    }
    free(saved);
    return ok;
}

int gc_frame(unsigned input, unsigned command, unsigned contacts, uint8_t *dst) {
    if ((command & 2) && !power_cycle()) return 0;
    if (command & 1) reset_button();
    frame = dst;
    coins = contacts;
    pads = input;
    run_frame();
    int ok = frame == NULL;
    frame = NULL;
    return ok;
}
int gc_ram(uint8_t *dst) {
    if (!loaded || size(RETRO_MEMORY_SYSTEM_RAM) < 2048) return 0;
    const void *src = memory(RETRO_MEMORY_SYSTEM_RAM);
    if (!src) return 0;
    memcpy(dst, src, 2048);
    return 1;
}

void gc_unload(void) {
    if (loaded) unload();
    deinit();
    dlclose(library);
    rmdir(home);
}
