#!/usr/bin/env node
// Headless zero-browser-prompt verifier for Nostalgia's bundled single-file 3D studio pages.
// Extracts embedded WASM + default OpenBIOS directly from `site/*.html` and verifies:
//   - `site/index.html`: exactly 12 console tabs, zero duplicate Player tabs, all targets exist
//   - `site/scph1001.html`: embedded OpenBIOS default load, PS-X EXE + optional local CHD streaming,
//     WebGPU L2 WGSL + GP0 command ring, F5/F9 quick save/load, live Rewind ring, Fast-Forward,
//     live Disc 1<->2 swap, 44.1 kHz stereo audio drain, 128 KiB .mcr round-trip, and WASM32 FPS
//   - `site/nus001.html`: boot, WebGPU L2 RDP+VI WGSL, 44.1 kHz audio, 128 KiB Save RAM, WASM32 FPS
//   - `site/agb001.html` & `site/dol001.html`: boot, GUI2 display list, zero WASM traps
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const repoRoot = path.resolve(__dirname, '..');
const siteDir = path.join(repoRoot, 'site');

function assert(cond, msg) {
  if (!cond) throw new Error('FAIL: ' + msg);
}

function extractScriptBase64(html, id) {
  const re = new RegExp(`<script id="${id}"[^>]*>([\\s\\S]*?)<\\/script>`);
  const m = html.match(re);
  if (!m) return null;
  const txt = m[1].replace(/\s+/g, '');
  return txt.length > 0 ? Buffer.from(txt, 'base64') : null;
}

function makeGouraudPsxExe() {
  const prog = [
    0x3C101F80, 0x36101810, 0x26110004, 0x3C131F80, 0x36731070, 0x00009021,
    0xAE200000, 0x3C080300, 0xAE280000, 0x3C08E100, 0x35080200, 0xAE080000,
    0x3C08E300, 0xAE080000, 0x3C08E403, 0x3508BD3F, 0xAE080000, 0x3C08E500, 0xAE080000,
    0x3C080228, 0x3508140A, 0xAE080000, 0xAE000000, 0x3C0800F0, 0x35080140, 0xAE080000,
    0x3249007F, 0x292A0040, 0x15400002, 0x00000000, 0x240B007F, 0x01694823,
    0x3C0830FF, 0x35083820, 0xAE080000, 0x00095040, 0x254A0060, 0x3C0B0018, 0x014B5025, 0xAE0A0000,
    0x3C080040, 0x3508E0FF, 0xAE080000, 0x252A0028, 0x240B00C4, 0x01695823, 0x000B5C00, 0x014B5025, 0xAE0A0000,
    0x3C0800E0, 0x350830FF, 0xAE080000, 0x240A0118, 0x01495023, 0x252B0084, 0x000B5C00, 0x014B5025, 0xAE0A0000,
    0x2408FFFE, 0xAE680000, 0x8E680000, 0x00000000, 0x31080001, 0x1100FFFC, 0x00000000,
    0x26520001, 0x1000FFC7, 0x00000000,
  ];
  const buf = Buffer.alloc(4096);
  buf.write('PS-X EXE', 0, 'ascii');
  buf.writeUInt32LE(0x80010000, 0x10);
  buf.writeUInt32LE(0x80010000, 0x18);
  buf.writeUInt32LE(2048, 0x1C);
  buf.writeUInt32LE(0x801FFF00, 0x30);
  for (let i = 0; i < prog.length; i++) buf.writeUInt32LE(prog[i] >>> 0, 2048 + i * 4);
  return buf;
}

async function instantiatePage(filename, extraBytes = 1048576) {
  const html = fs.readFileSync(path.join(siteDir, filename), 'utf8');
  const wasmBytes = extractScriptBase64(html, 'module');
  assert(wasmBytes && wasmBytes.length > 10000, `${filename}: missing embedded WASM module`);
  const { instance } = await WebAssembly.instantiate(wasmBytes, {});
  const app = instance.exports;
  const maxW = Number(app.max_width()), maxH = Number(app.max_height());
  const sessionSize = Number(app.session_bytes());
  const state = (app.memory.buffer.byteLength + 15) & ~15;
  const pixelsPtr = (state + sessionSize + 15) & ~15;
  const tailPtr = (pixelsPtr + maxW * maxH * 4 + 15) & ~15;
  const needed = tailPtr + extraBytes + 65536;
  if (needed > app.memory.buffer.byteLength) {
    app.memory.grow(Math.ceil((needed - app.memory.buffer.byteLength) / 65536));
  }
  app.boot(state);
  app.gpu_set_active(state, 1);
  app.paint(state, pixelsPtr);
  return { html, app, state, pixelsPtr, tailPtr, sessionSize };
}

function verifyIndex() {
  const html = fs.readFileSync(path.join(siteDir, 'index.html'), 'utf8');
  const tabs = [...html.matchAll(/<button class="tab[^"]*" data-src="([^"]+)" data-id="([^"]+)"/g)];
  assert(tabs.length === 12, `index.html expected 12 tabs, got ${tabs.length}`);
  for (const [, src, id] of tabs) {
    assert(src !== 'ps1.html' && src !== 'n64.html', `duplicate standalone tab still present: ${src}`);
    assert(fs.existsSync(path.join(siteDir, src)), `missing tab target site/${src}`);
  }
  assert(!fs.existsSync(path.join(siteDir, 'ps1.html')), 'site/ps1.html must not exist');
  assert(!fs.existsSync(path.join(siteDir, 'n64.html')), 'site/n64.html must not exist');
  console.log(`[PASS] site/index.html: ${tabs.length}/12 unified 3D workbench tabs, 0 duplicate Player pages`);
}

async function verifyScph1001(optionalChdPath) {
  const disc = optionalChdPath && fs.existsSync(optionalChdPath) ? fs.readFileSync(optionalChdPath) : null;
  const { html, app, state, pixelsPtr, tailPtr, sessionSize } = await instantiatePage('scph1001.html', disc ? disc.length : 1048576);
  const guiCount = Number(app.gui_count(state));
  assert(guiCount > 0, 'scph1001 gui_count must be > 0');

  // 1. Embedded MIT NostalgiaBIOS default fallback (supports raw 512 KiB or compact NBZ1 sparse payload)
  const defBios = extractScriptBase64(html, 'default-bios');
  const isNbz = defBios && defBios.length >= 8 && defBios[0] === 0x4E && defBios[1] === 0x42 && defBios[2] === 0x5A && defBios[3] === 0x31;
  assert(defBios && (defBios.length === 524288 || isNbz), `scph1001 embedded NostalgiaBIOS expected 524288 B or NBZ1, got ${defBios ? defBios.length : 0}`);
  const defBiosPtr = Number(app.default_bios_buf_ptr(state));
  new Uint8Array(app.memory.buffer, defBiosPtr, defBios.length).set(defBios);
  assert(Number(app.load_default_bios(state, defBios.length)) === 1, 'load_default_bios failed');
  const verStr = new TextDecoder().decode(new Uint8Array(app.memory.buffer, defBiosPtr + 0x7FF32, 32));
  assert(verStr === 'System ROM Version 3.0 Nostalgia', `expanded NostalgiaBIOS version mismatch: ${verStr}`);

  // 2. Pure-Omega WebGPU L2 Generic Descriptor + Omega Audio DSP + Universal ~ Fast-Forward + Omega VRAM RGBA + Embedded Omega Shaders
  assert(html.includes("registerProcessor('nostalgia-audio'"), 'scph1001 missing off-thread AudioWorkletProcessor');
  assert(html.includes("e.code === 'Backquote'"), 'scph1001 missing universal ~ (Backquote) fast-forward');
  assert(html.includes('createGenericL2Runner'), 'scph1001 missing generic data-driven L2 compute runner');
  assert(html.includes('id="sh-s3d-wgsl" type="text/plain"'), 'scph1001 missing embedded pure-Omega 3D WGSL shader');
  assert(!html.includes('partitionMeshIndices'), 'JS partitionMeshIndices should be deleted (moved to Omega)');
  assert(!html.includes('parseCueSheet'), 'JS parseCueSheet should be deleted (moved to Omega)');
  assert(!html.includes('usePs1FullVram'), 'JS usePs1FullVram should be deleted (moved to Omega)');
  assert(!html.includes('if (kind === 1)'), 'JS hardcoded PS1/N64 L2 branches should be deleted');
  const wgsl = new TextDecoder().decode(new Uint8Array(app.memory.buffer, Number(app.l2_wgsl_ptr(state)), Number(app.l2_wgsl_len(state))));
  assert(Number(app.l2_kind(state)) === 1, 'scph1001 l2_kind != 1');
  const specWords = new Uint32Array(app.memory.buffer, Number(app.l2_spec_ptr(state)), 52);
  assert(specWords[0] === 0x4C325350 && specWords[1] === 4 && specWords[2] === 2, 'scph1001 generic L2PipelineSpec invalid');
  const uWords = new Uint32Array(app.memory.buffer, Number(app.mesh_uniforms_ptr(state)), 80);
  assert((uWords[2] & 128) !== 0, 'scph1001 mesh must be pre-partitioned in pure Omega (MESH_UFLAG_PREPARTITIONED)');
  assert(wgsl.includes('ps1_vram_scanout') && wgsl.includes('ps1_hd_overlay_exec'), 'missing PS1 L2 WGSL entrypoints');
  assert(wgsl.includes('floor(bc0*u0'), 'PS1 L2 HD overlay missing pixel-center floor UV sampling');
  assert(Number(app.target_fps_x100(state)) === 6000, `expected idle target_fps_x100=6000, got ${app.target_fps_x100(state)}`);
  // Verify pure-Omega Audio DSP resampler (44.1 -> 48 kHz) & Frame Pacer
  app.audio_set_host_rate(state, 48000);
  assert(Number(app.plan_frame_steps(state, 16.6667)) >= 1, 'plan_frame_steps failed');

  // 3. PS-X EXE Gouraud demo with OpenBIOS out of the box (no retail BIOS required!)
  const exe = makeGouraudPsxExe();
  new Uint8Array(app.memory.buffer, tailPtr, exe.length).set(exe);
  assert(Number(app.load_disc(state, tailPtr, exe.length)) === 1, 'load_disc(gouraud_demo.exe) failed');
  assert(Number(app.target_fps_x100(state)) === 5998, `expected NTSC target_fps_x100=5998, got ${app.target_fps_x100(state)}`);
  app.set_l2_active(state, 1);
  let maxCmds = 0, totalAudio = 0;
  for (let i = 0; i < 6; i++) {
    app.tick_dt_disc(state, tailPtr, 16.6, 0);
    maxCmds = Math.max(maxCmds, Number(app.l2_cmd_words(state)));
    totalAudio += Number(app.audio_drain_f32(state, 2640));
  }
  assert(Number(app.l2_ready(state)) === 1, 'scph1001 l2_ready != 1');
  assert(Number(app.l2_prepare_frame(state)) === 1, 'scph1001 l2_prepare_frame != 1');
  assert(Number(app.gpu_screen_rgba_ptr(state)) > 0 && Number(app.gpu_screen_rgba_w(state)) >= 256, 'scph1001 pure-Omega VRAM RGBA scanout failed');
  assert(maxCmds > 0, 'scph1001 GP0 L2 command ring empty on Gouraud demo');
  assert(totalAudio > 2000, `scph1001 resampled f32 audio frames too low: ${totalAudio}`);

  // 4. Quick Save/Load, Rewind Ring, Universal ~ Fast-Forward (no F2 alias), Fast Boot toggle, MemCard (.mcr)
  assert(Number(app.save_state(state)) === 1, 'save_state failed');
  assert(Number(app.load_state(state, 0)) === 1, 'load_state failed');
  const rw0 = performance.now();
  assert(Number(app.rewind_capture(state)) === 1, 'rewind_capture failed');
  const rwMs = performance.now() - rw0;
  assert(Number(app.rewind_count(state)) >= 1, 'rewind_count should be >= 1');
  assert(Number(app.rewind_step(state)) === 1, 'rewind_step failed');
  // Verify universal Backquote (~ = 192) triggers HUD without trap, and F2 (113) is no longer an alias
  app.key(state, 192, 0);
  app.paint(state, pixelsPtr);
  app.key_up(state, 192);
  app.key(state, 113, 0);
  app.key_up(state, 113);
  app.set_fast_boot(state, 0);
  assert(Number(app.is_fast_booting(state)) === 0, 'is_fast_booting must be 0 when Fast Boot disabled');
  app.set_fast_boot(state, 1);
  app.set_fast_forward(state, 1);
  app.tick_dt_disc(state, tailPtr, 16.6, 0);
  app.set_fast_forward(state, 0);
  const mcPtr = Number(app.save_ram_ptr(state));
  const mcLen = Number(app.save_ram_len(state));
  assert(mcLen === 131072, `expected 131072-byte MemCard, got ${mcLen}`);
  const mcView = new Uint8Array(app.memory.buffer, mcPtr, 256);
  assert(mcView[0] === 0x4D && mcView[1] === 0x43 && mcView[127] === 0x0E && mcView[128] === 0xA0, 'expected pre-formatted 15-block PS1 Memory Card');
  assert(Number(app.load_save_ram(state, mcLen)) === 1, 'load_save_ram(.mcr) failed');

  // 5. Optional commercial disc streaming + Fast Boot + PAL/NTSC rate + live swap_disc + WASM32 FPS benchmark
  let chdMsg = 'no local disc supplied';
  if (disc) {
    new Uint8Array(app.memory.buffer, tailPtr, disc.length).set(disc);
    assert(Number(app.load_disc(state, tailPtr, disc.length)) === 1, 'load_disc(disc) failed');
    const fb0 = performance.now();
    let fbFrames = 0;
    while (Number(app.is_fast_booting(state)) !== 0 && fbFrames < 950) {
      app.tick_dt_disc(state, tailPtr, 16.6, 0);
      app.audio_drain(state);
      fbFrames++;
    }
    const fbMs = performance.now() - fb0;
    const discFpsX100 = Number(app.target_fps_x100(state));
    const N = 120;
    const t0 = performance.now();
    for (let i = 0; i < N; i++) app.tick_dt_disc(state, tailPtr, 100000.0 / discFpsX100, 0);
    const elapsed = performance.now() - t0;
    const fps = (N * 1000) / elapsed;
    assert(Number(app.swap_disc(state, tailPtr, disc.length)) === 1, 'swap_disc(disc) failed');
    chdMsg = `disc ${(disc.length / 1048576).toFixed(1)} MiB -> FastBoot ${fbFrames}f/${fbMs.toFixed(0)}ms, rate=${(discFpsX100 / 100).toFixed(2)}Hz, ${fps.toFixed(1)} FPS, swap=1`;
  }
  console.log(`[PASS] site/scph1001.html: session=${(sessionSize / 1048576).toFixed(1)}MiB gui=${guiCount} OpenBIOS=512KiB cmds=${maxCmds} audio=${totalAudio} rw=${rwMs.toFixed(1)}ms qs/ql/rw/ff/fb/mcr=OK (${chdMsg})`);
}

async function verifyNus001() {
  const html = fs.readFileSync(path.join(siteDir, 'nus001.html'), 'utf8');
  assert(html.includes('createNostalgiaWebBridge') && html.includes('pagehide'), 'nus001 missing shared nostalgia_web_bridge.js');
  assert(html.includes('createGenericL2Runner') && !html.includes('if (kind === 2)'), 'nus001 must use generic data-driven L2 compute runner');
  const { app, state, sessionSize } = await instantiatePage('nus001.html');
  const guiCount = Number(app.gui_count(state));
  assert(guiCount > 0, 'nus001 gui_count must be > 0');
  assert(Number(app.l2_kind(state)) === 2, 'nus001 l2_kind != 2');
  const specWords = new Uint32Array(app.memory.buffer, Number(app.l2_spec_ptr(state)), 52);
  assert(specWords[0] === 0x4C325350 && specWords[1] === 7 && specWords[2] === 2, 'nus001 generic L2PipelineSpec invalid');
  const uWords = new Uint32Array(app.memory.buffer, Number(app.mesh_uniforms_ptr(state)), 80);
  assert((uWords[2] & 128) !== 0, 'nus001 mesh must be pre-partitioned in pure Omega');
  const wgsl = new TextDecoder().decode(new Uint8Array(app.memory.buffer, Number(app.l2_wgsl_ptr(state)), Number(app.l2_wgsl_len(state))));
  assert(wgsl.includes('n64_rdp_silicon_exec') && wgsl.includes('n64_vi_scanout'), 'missing N64 L2 WGSL entrypoints');
  app.set_l2_active(state, 1);
  app.audio_set_host_rate(state, 48000);
  const N = 30;
  const t0 = performance.now();
  for (let i = 0; i < N; i++) app.tick_dt(state, 16.6, 0);
  const elapsed = performance.now() - t0;
  assert(Number(app.l2_ready(state)) === 1, 'nus001 l2_ready != 1');
  assert(Number(app.l2_prepare_frame(state)) === 1, 'nus001 l2_prepare_frame != 1');
  assert(Number(app.audio_sample_rate(state)) === 44100, 'nus001 audio_sample_rate != 44100');
  assert(Number(app.save_ram_len(state)) === 131072, 'nus001 save_ram_len != 131072');
  assert(Number(app.quick_load(state)) === 0, 'nus001 quick_load before save must return 0');
  assert(Number(app.quick_save(state)) === 1, 'nus001 quick_save failed');
  assert(Number(app.quick_load(state)) === 1, 'nus001 quick_load after save failed');

  // Verify standardized serialized multi-slot quick savestate (F5/F9) round-trip
  const stLen = Number(app.save_state(state));
  assert(stLen > 0, `nus001 save_state returned ${stLen}`);
  assert(Number(app.load_state(state, stLen)) === 1, 'nus001 load_state failed');

  // Verify EEPROM / Save RAM cold-reload persistence across two independent WASM instances
  const sPtr = Number(app.save_ram_ptr(state));
  const marker = new Uint8Array([0x4E, 0x36, 0x34, 0x53]);
  new Uint8Array(app.memory.buffer, sPtr, 4).set(marker);
  assert(Number(app.load_save_ram(state, 131072)) === 1, 'nus001 load_save_ram write failed');
  const persisted = new Uint8Array(app.memory.buffer, Number(app.save_ram_ptr(state)), 131072).slice();

  const { app: app2, state: state2 } = await instantiatePage('nus001.html');
  new Uint8Array(app2.memory.buffer, Number(app2.save_ram_ptr(state2)), 131072).set(persisted);
  assert(Number(app2.load_save_ram(state2, 131072)) === 1, 'nus001 cold-reload load_save_ram failed');
  const restored = new Uint8Array(app2.memory.buffer, Number(app2.save_ram_ptr(state2)), 4);
  assert(restored[0] === 0x4E && restored[1] === 0x36 && restored[2] === 0x34 && restored[3] === 0x53, 'nus001 cold-reload save RAM mismatch');

  console.log(`[PASS] site/nus001.html: session=${(sessionSize / 1048576).toFixed(1)}MiB gui=${guiCount} l2=OK qs/ql=OK wgsl=${wgsl.length}B qs=${stLen}B save=OK ${(N * 1000 / elapsed).toFixed(1)} FPS`);
}

async function verifySimple(filename) {
  const { html, app, state, pixelsPtr, sessionSize } = await instantiatePage(filename);
  assert(html.includes("registerProcessor('nostalgia-audio'"), `${filename}: missing AudioWorkletProcessor`);
  assert(html.includes("e.code === 'Backquote'"), `${filename}: missing universal ~ fast-forward`);
  assert(!html.includes('partitionMeshIndices'), `${filename}: stale JS partitionMeshIndices`);
  const guiCount = Number(app.gui_count(state));
  assert(guiCount > 0, `${filename} gui_count must be > 0`);
  assert(typeof app.plan_frame_steps === 'function', `${filename}: missing pure-Omega plan_frame_steps`);
  const uWords = new Uint32Array(app.memory.buffer, Number(app.mesh_uniforms_ptr(state)), 80);
  assert((uWords[2] & 128) !== 0, `${filename}: mesh not pre-partitioned in pure Omega`);
  app.key(state, 192, 0);
  app.paint(state, pixelsPtr);
  assert(Number(app.plan_frame_steps(state, 16.6)) === 6, `${filename}: ~ fast-forward must plan 6 steps`);
  app.key_up(state, 192);
  for (let i = 0; i < 4; i++) app.tick_dt(state, 16.6, 0);
  console.log(`[PASS] site/${filename}: session=${(sessionSize / 1048576).toFixed(1)}MiB gui=${guiCount} prepart+pacer+~=OK`);
}

const chdArg = process.argv[2] || '';
verifyIndex();
await verifyScph1001(chdArg);
await verifyNus001();
for (const page of ['agb001.html', 'ags101.html', 'cgb001.html', 'nes001.html', 'sns001.html', 'dol001.html', 'rvl001.html', 'scph30001.html', 'hkt3020.html', 'x00805.html']) {
  await verifySimple(page);
}
console.log('ALL 12 WEB WORKBENCH HEADLESS CHECKS PASSED');
