#!/usr/bin/env node
// Headless V8/WASM32 Boot-to-Gameplay Profiler for CathedralOS/Nostalgia NUS-001.
// Loads the compiled `nus001_workbench.wasm` directly in Node/V8 (zero browser upload dialogs),
// resolves subsystem anchors automatically from the WASM static call graph, drives 18 diverse
// retail N64 ROMs from drop -> first live VI frame -> live 3D gameplay, and captures exact
// per-subsystem wall-clock ms/frame + hardware counters + L2 WebGPU upload bytes/frame.

import fs from 'node:fs';
import inspector from 'node:inspector';
import { performance } from 'node:perf_hooks';

// N64 controller bitmasks (`consoles/n64/core/pif/pif.omg`)
const BTN_A = 0x8000;
const BTN_B = 0x4000;
const BTN_Z = 0x2000;
const BTN_START = 0x1000;

const SHOWCASE_ROMS = [
  { id: 'sm64',     name: 'Super Mario 64',     path: '/Users/zcanann/Games/Super Mario 64 (USA).z64', warmup: 320 },
  { id: 'oot',      name: 'Ocarina of Time',    path: '/Users/zcanann/Games/Legend of Zelda, The - Ocarina of Time (U) (V1.2) [!].z64', warmup: 340 },
  { id: 'mm',       name: "Majora's Mask",      path: "/Users/zcanann/Games/Legend of Zelda, The - Majora's Mask (USA).z64", warmup: 360 },
  { id: 'mk64',     name: 'Mario Kart 64',      path: '/Users/zcanann/Games/Mario Kart 64 (USA).z64', warmup: 320 },
  { id: 'fzerox',   name: 'F-Zero X',           path: '/Users/zcanann/Games/N64/F-Zero X (U) [!].z64', warmup: 320 },
  { id: 'bt',       name: 'Banjo-Tooie',        path: '/Users/zcanann/Games/N64/Banjo-Tooie (U) [!].z64', warmup: 360 },
  { id: 'yoshi',    name: "Yoshi's Story",      path: '/Users/zcanann/Games/N64/Yoshi_s Story (U) [!].z64', warmup: 340 },
  { id: 'ge007',    name: 'GoldenEye 007',      path: '/Users/zcanann/Games/GoldenEye 007 (USA).z64', warmup: 360 },
  { id: 'pd',       name: 'Perfect Dark',       path: '/Users/zcanann/Games/N64/Perfect Dark (U) (V1.1) [!].z64', warmup: 380 },
  { id: 'pmario',   name: 'Paper Mario',        path: '/Users/zcanann/Games/N64/Paper Mario (U) [!].z64', warmup: 340 },
  { id: 'starfox',  name: 'Star Fox 64',        path: '/Users/zcanann/Games/N64/Star Fox 64 (U) [!].z64', warmup: 320 },
  { id: 'smash',    name: 'Super Smash Bros.',  path: '/Users/zcanann/Games/Super Smash Bros. (USA).z64', warmup: 320 },
  { id: 'dk64',     name: 'Donkey Kong 64',     path: '/Users/zcanann/Games/Donkey Kong 64 (USA).z64', warmup: 380 },
  { id: 'conker',   name: "Conker's BFD",       path: '/Users/zcanann/Games/N64/Conker_s Bad Fur Day (U) [!].z64', warmup: 380 },
  { id: 'rogue',    name: 'Rogue Squadron',     path: '/Users/zcanann/Games/N64/Star Wars - Rogue Squadron (U) (!).n64', warmup: 360 },
  { id: 're2',      name: 'Resident Evil 2',    path: '/Users/zcanann/Games/N64/Resident Evil 2 (U) [!].z64', warmup: 360 },
  { id: 'snap',     name: 'Pokemon Snap',       path: '/Users/zcanann/Games/N64/Pokemon Snap (U) [!].z64', warmup: 320 },
  { id: 'stadium2', name: 'Pokemon Stadium 2',  path: '/Users/zcanann/Games/Pokemon Stadium 2 (USA).z64', warmup: 340 },
];

function parseArgs(argv) {
  const opts = {
    wasm: '/tmp/nus001_wasm_build/nus001_workbench.wasm',
    mode: 'both', // '1x' | '4x' | 'both'
    games: null,
    measureFrames: 60,
    warmupOverride: null,
    profileTop: false,
    jsonOut: null,
  };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--wasm') opts.wasm = argv[++i];
    else if (a === '--mode') opts.mode = argv[++i];
    else if (a === '--games') opts.games = new Set(argv[++i].split(',').map(s => s.trim()));
    else if (a === '--frames') opts.measureFrames = Number(argv[++i]);
    else if (a === '--warmup') opts.warmupOverride = Number(argv[++i]);
    else if (a === '--profile-top') opts.profileTop = true;
    else if (a === '--json') opts.jsonOut = argv[++i];
  }
  return opts;
}

// Parse WASM binary to resolve exact `fn_NNN` names for each subsystem anchor.
// Zero hardcoded indices — survives every rebuild cleanly.
function buildWasmSubsystemAnchors(wasmBytes) {
  let p = 8;
  function uleb() {
    let r = 0, s = 0;
    while (true) {
      const b = wasmBytes[p++];
      r |= (b & 127) << s;
      if (!(b & 128)) return r >>> 0;
      s += 7;
    }
  }
  function sleb() {
    let r = 0, s = 0, b;
    do { b = wasmBytes[p++]; r |= (b & 127) << s; s += 7; } while (b & 128);
    return r;
  }

  let numImportedFuncs = 0;
  const exportsByName = new Map();
  const funcNameByIdx = new Map();
  const directCalls = new Map(); // funcIdx -> Set<calleeIdx>

  while (p < wasmBytes.length) {
    const id = wasmBytes[p++];
    const len = uleb();
    const end = p + len;
    if (id === 2) { // import
      const cnt = uleb();
      for (let i = 0; i < cnt; i++) {
        const ml = uleb(); p += ml;
        const fl = uleb(); p += fl;
        const kind = wasmBytes[p++];
        if (kind === 0) { uleb(); numImportedFuncs++; }
        else if (kind === 1) { p++; const flg = wasmBytes[p++]; uleb(); if (flg & 1) uleb(); }
        else if (kind === 2) { const flg = wasmBytes[p++]; uleb(); if (flg & 1) uleb(); }
        else if (kind === 3) { p += 2; }
      }
    } else if (id === 7) { // export
      const cnt = uleb();
      for (let i = 0; i < cnt; i++) {
        const nl = uleb();
        const name = wasmBytes.subarray(p, p + nl).toString('utf8'); p += nl;
        const kind = wasmBytes[p++];
        const idx = uleb();
        if (kind === 0) exportsByName.set(name, idx);
      }
    } else if (id === 10) { // code
      const cnt = uleb();
      for (let i = 0; i < cnt; i++) {
        const bodyLen = uleb();
        const bodyEnd = p + bodyLen;
        const fidx = numImportedFuncs + i;
        const localDecls = uleb();
        for (let l = 0; l < localDecls; l++) { uleb(); p++; }
        const calls = new Set();
        // Scan instructions accurately enough to extract all `call` (0x10) targets
        while (p < bodyEnd) {
          const op = wasmBytes[p++];
          if (op === 0x10 || op === 0x12) { // call / return_call (Omega tail calls!)
            calls.add(uleb());
          } else if (op === 0x11 || op === 0x13) { // call_indirect / return_call_indirect
            uleb(); uleb();
          } else if (op === 0x02 || op === 0x03 || op === 0x04) { // block/loop/if
            const bt = wasmBytes[p];
            if (bt === 0x40 || (bt >= 0x7b && bt <= 0x7f)) p++;
            else sleb();
          } else if (op === 0x0c || op === 0x0d) { // br / br_if
            uleb();
          } else if (op === 0x0e) { // br_table
            const n = uleb();
            for (let k = 0; k <= n; k++) uleb();
          } else if (op >= 0x20 && op <= 0x24) { // local/global get/set/tee
            uleb();
          } else if (op >= 0x28 && op <= 0x3e) { // load/store
            uleb(); uleb();
          } else if (op === 0x3f || op === 0x40) { // memory.size / memory.grow
            uleb();
          } else if (op === 0x41) { // i32.const
            sleb();
          } else if (op === 0x42) { // i64.const
            sleb();
          } else if (op === 0x43) { // f32.const
            p += 4;
          } else if (op === 0x44) { // f64.const
            p += 8;
          } else if (op === 0xfc) { // misc prefix
            const sub = uleb();
            if (sub === 8 || sub === 10 || sub === 12 || sub === 14) { uleb(); uleb(); }
            else if (sub === 9 || sub === 11 || sub === 13 || sub === 15 || sub === 16 || sub === 17) { uleb(); }
          } else if (op === 0xfd) { // simd prefix (skip conservatively if present)
            p = bodyEnd;
          }
        }
        directCalls.set(fidx, calls);
        p = bodyEnd;
      }
    } else if (id === 0) { // custom name section
      const nl = uleb();
      const cname = wasmBytes.subarray(p, p + nl).toString('utf8'); p += nl;
      if (cname === 'name') {
        while (p < end) {
          const subId = wasmBytes[p++];
          const subLen = uleb();
          const subEnd = p + subLen;
          if (subId === 1) {
            const cnt = uleb();
            for (let i = 0; i < cnt; i++) {
              const fidx = uleb();
              const fnl = uleb();
              const fn = wasmBytes.subarray(p, p + fnl).toString('utf8'); p += fnl;
              funcNameByIdx.set(fidx, fn);
            }
          }
          p = subEnd;
        }
      }
    }
    p = end;
  }

  function unwindSingleChain(startIdx, maxDepth = 5) {
    const chain = [];
    let cur = startIdx;
    for (let d = 0; d < maxDepth && cur !== undefined; d++) {
      chain.push(cur);
      const cs = directCalls.get(cur);
      if (!cs || cs.size === 0) break;
      if (cs.size === 1) {
        cur = [...cs][0];
      } else {
        // Add all direct callees at this level too
        for (const c of cs) chain.push(c);
        break;
      }
    }
    return chain;
  }

  function expandDepth(roots, maxDepth) {
    const out = new Set();
    let frontier = [...roots];
    for (let d = 0; d <= maxDepth; d++) {
      const next = [];
      for (const f of frontier) {
        if (out.has(f)) continue;
        out.add(f);
        const cs = directCalls.get(f);
        if (cs) for (const c of cs) if (!out.has(c)) next.push(c);
      }
      frontier = next;
    }
    return out;
  }

  const anchors = {
    rig: new Set(),
    rsp: new Set(),
    rdp: new Set(),
    vi: new Set(),
    audio: new Set(),
    l2: new Set(),
  };

  function addAnchorNames(bucket, indices) {
    for (const idx of indices) {
      const nm = funcNameByIdx.get(idx);
      if (nm) anchors[bucket].add(nm);
      anchors[bucket].add(`wasm-function[${idx}]`);
    }
  }

  const rigRoot = exportsByName.get('prof_anchor_rig');
  if (rigRoot !== undefined) addAnchorNames('rig', unwindSingleChain(rigRoot, 6));

  const rspRoot = exportsByName.get('prof_anchor_rsp');
  if (rspRoot !== undefined) addAnchorNames('rsp', unwindSingleChain(rspRoot, 6));

  const rdpCpuRoot = exportsByName.get('prof_anchor_rdp_cpu');
  if (rdpCpuRoot !== undefined) {
    // Unwind down through flush_n64_pending_rdp_cpu -> flush_pending_rdp_cpu -> process_rdp_commands -> execute
    addAnchorNames('rdp', expandDepth([rdpCpuRoot], 9));
  }
  const rdpExtRoot = exportsByName.get('prof_anchor_rdp_ext');
  if (rdpExtRoot !== undefined) addAnchorNames('rdp', expandDepth([rdpExtRoot], 6));

  const viRoot = exportsByName.get('prof_anchor_vi');
  if (viRoot !== undefined) addAnchorNames('vi', expandDepth([viRoot], 8));

  const audRoot = exportsByName.get('prof_anchor_audio');
  if (audRoot !== undefined) addAnchorNames('audio', expandDepth([audRoot], 4));
  const audDrainRoot = exportsByName.get('audio_drain_f32');
  if (audDrainRoot !== undefined) addAnchorNames('audio', [audDrainRoot, ...unwindSingleChain(audDrainRoot, 3)]);

  const l2Root = exportsByName.get('l2_prepare_frame');
  if (l2Root !== undefined) addAnchorNames('l2', [l2Root, ...unwindSingleChain(l2Root, 3)]);

  // VR4300 is everything inside `run_n64_until_frame` that isn't classified as RDP/RSP/VI/Audio/Rig
  // Find `run_n64_until_frame` as the callee inside `tick` not in rig/vi/audio/rdp
  const tickRoot = exportsByName.get('tick');
  const vr4300Set = new Set();
  if (tickRoot !== undefined) {
    // Walk down `tick` -> `ui::tick` -> `step_n64_into_crt` -> `step_physical_frame_*` -> `run_n64_until_frame`
    const nearTick = expandDepth([tickRoot], 6);
    for (const f of nearTick) {
      const nm = funcNameByIdx.get(f);
      if (nm) vr4300Set.add(nm);
    }
  }
  // Remove non-VR4300 buckets from the fallback
  for (const k of ['rig', 'rsp', 'rdp', 'vi', 'audio', 'l2']) {
    for (const nm of anchors[k]) vr4300Set.delete(nm);
  }
  anchors.vr4300Fallback = vr4300Set;

  return anchors;
}

function summarizeCpuProfile(profile, totalMs, measureFrames, anchors) {
  const nodes = new Map();
  const parent = new Map();
  for (const node of profile.nodes || []) {
    nodes.set(node.id, node);
    for (const c of (node.children || [])) parent.set(c, node.id);
  }
  const timeDeltas = profile.timeDeltas || [];
  const samples = profile.samples || [];
  const selfByFunc = new Map();
  const buckets = { vr4300: 0, rsp: 0, rdp: 0, vi: 0, audio: 0, rig: 0, l2: 0, other: 0 };
  let totalUs = 0;

  function classifyNode(nodeId) {
    // Walk leaf -> root so inner subsystem wins (e.g. RDP inside RSP, RSP inside run_n64_until_frame)
    let cur = nodeId;
    let sawWasmTick = false;
    const seen = new Set();
    while (cur !== undefined && !seen.has(cur)) {
      seen.add(cur);
      const fn = nodes.get(cur)?.callFrame?.functionName || '';
      if (anchors.rdp.has(fn)) return 'rdp';
      if (anchors.rsp.has(fn)) return 'rsp';
      if (anchors.vi.has(fn)) return 'vi';
      if (anchors.audio.has(fn)) return 'audio';
      if (anchors.rig.has(fn)) return 'rig';
      if (anchors.l2.has(fn)) return 'l2';
      if (anchors.vr4300Fallback.has(fn)) sawWasmTick = true;
      cur = parent.get(cur);
    }
    return sawWasmTick ? 'vr4300' : 'other';
  }

  for (let i = 0; i < samples.length; i++) {
    const dt = timeDeltas[i] || 0;
    totalUs += dt;
    const node = nodes.get(samples[i]);
    const fn = node?.callFrame?.functionName || '(unknown)';
    selfByFunc.set(fn, (selfByFunc.get(fn) || 0) + dt);
    const b = classifyNode(samples[i]);
    buckets[b] += dt;
  }

  const scale = totalUs > 0 ? (totalMs / measureFrames) / totalUs : 0;
  const msPerFrame = {};
  for (const [k, v] of Object.entries(buckets)) {
    msPerFrame[k] = v * scale;
  }
  const topFuncs = [...selfByFunc.entries()]
    .sort((a, b) => b[1] - a[1])
    .slice(0, 12)
    .map(([fn, us]) => ({
      fn,
      pct: totalUs > 0 ? (us * 100) / totalUs : 0,
      msPerFrame: us * scale,
    }));
  return { msPerFrame, topFuncs };
}

function scriptedInputForFrame(f) {
  if (f >= 40 && f < 260) {
    const phase = f % 36;
    if (phase < 4) return { buttons: BTN_START, sx: 0, sy: 0 };
    if (phase >= 14 && phase < 18) return { buttons: BTN_A, sx: 0, sy: 0 };
    if (phase >= 26 && phase < 29) return { buttons: BTN_A, sx: 0, sy: 48 };
  }
  if (f >= 260) {
    const ang = (f - 260) * 0.08;
    const sx = Math.round(Math.cos(ang) * 55);
    const sy = Math.round(Math.sin(ang) * 55);
    const buttons = (f % 45) < 3 ? BTN_A : 0;
    return { buttons, sx, sy };
  }
  return { buttons: 0, sx: 0, sy: 0 };
}

async function createWasmInstance(wasmModule) {
  const instance = await WebAssembly.instantiate(wasmModule, {});
  const app = instance.exports;
  const mem = app.memory;
  const sessionSize = Number(app.session_bytes());
  const alignedSession = (sessionSize + 65535) & ~65535;
  const basePtr = mem.buffer.byteLength;
  const pagesNeeded = Math.ceil(alignedSession / 65536) + 16;
  mem.grow(pagesNeeded);
  const state = basePtr;
  app.boot(state);
  app.gpu_set_active(state, 1); // GPU_WEBGPU
  app.set_l2_active(state, 1);
  if (typeof app.audio_set_host_rate === 'function') app.audio_set_host_rate(state, 48000);
  if (typeof app.prof_set_enabled === 'function') app.prof_set_enabled(state, 1);
  if (typeof app.l2_spec_ptr === 'function') app.l2_spec_ptr(state);
  return { app, state };
}

function readProfStats(app, state) {
  const ptr = Number(app.prof_stats_ptr(state));
  const u64 = new BigUint64Array(app.memory.buffer, ptr, 16);
  return {
    viFrames: Number(u64[0]),
    vr4300Ops: Number(u64[1]),
    tier1Hits: Number(u64[2]),
    tier1Lifts: Number(u64[3]),
    smcExits: Number(u64[4]),
    rspOps: Number(u64[5]),
    rdpCmds: Number(u64[6]),
    cmdWords: Number(u64[7]),
    cmdCount: Number(u64[8]),
    viWidth: Number(u64[9] & 0xFFFF_FFFFn),
    viCtrl: Number((u64[9] >> 32n) & 0xFFFF_FFFFn),
    pcmFrames: Number(u64[10]),
    totalCycles: Number(u64[11]),
    pc: Number(u64[12] & 0xFFFF_FFFFn),
    fbReadbackFrames: Number(u64[13]),
    syncLocked: Number(u64[14]),
    trisDrawn: Number(u64[15]),
  };
}

function readL2PlanUploads(app, state) {
  const planPtr = Number(app.l2_frame_ptr(state));
  const plan = new Uint32Array(app.memory.buffer, planPtr, 160);
  const active = plan[0];
  const upCount = plan[1];
  const dispCount = plan[2];
  const screenW = plan[3];
  const screenH = plan[4];
  let uploadBytes = 0;
  for (let u = 0; u < upCount; u++) {
    uploadBytes += plan[8 + u * 4 + 3];
  }
  return { active, upCount, dispCount, screenW, screenH, uploadBytes };
}

async function benchRom(wasmModule, session, anchors, romEntry, scale, opts) {
  if (!fs.existsSync(romEntry.path)) {
    return { id: romEntry.id, name: romEntry.name, scale, missing: true };
  }
  const romBytes = fs.readFileSync(romEntry.path);
  const { app, state } = await createWasmInstance(wasmModule);
  app.set_render_scale(state, scale);
  app.set_l2_active(state, 1);

  const romPtr = Number(app.rom_buf_ptr(state));
  const romCap = Number(app.rom_buf_cap(state));
  if (romBytes.length > romCap) {
    return { id: romEntry.id, name: romEntry.name, scale, error: `ROM too large (${romBytes.length} > ${romCap})` };
  }

  // 1. Measure ROM drop -> first live VI frame (plus max single-tick stall proving non-blocking fast-boot!)
  const tBoot0 = performance.now();
  new Uint8Array(app.memory.buffer, romPtr, romBytes.length).set(romBytes);
  const loadOk = Number(app.load_rom(state, romBytes.length));
  if (!loadOk) {
    return { id: romEntry.id, name: romEntry.name, scale, error: 'load_rom returned 0' };
  }
  let bootTicks = 0;
  let maxBootTickMs = 0;
  let visible = false;
  const maxBootTicks = 300;
  for (let t = 0; t < maxBootTicks; t++) {
    const tt0 = performance.now();
    app.tick(state);
    const tickDt = performance.now() - tt0;
    if (tickDt > maxBootTickMs) maxBootTickMs = tickDt;
    const l2Act = typeof app.l2_prepare_frame === 'function' ? Number(app.l2_prepare_frame(state)) : 0;
    if (typeof app.audio_drain_f32 === 'function') app.audio_drain_f32(state, 1024);
    bootTicks++;
    const st = readProfStats(app, state);
    const hasPixels = Number(app.vi_has_visible_pixels(state)) !== 0;
    const hasL2Draw = (l2Act !== 0) && (st.cmdCount > 0) && ((st.viCtrl & 3) >= 2) && (st.viWidth >= 256);
    if (hasPixels || hasL2Draw) {
      visible = true;
      break;
    }
  }
  const bootMs = performance.now() - tBoot0;

  // 2. Warmup into live gameplay with scripted inputs
  const warmupFrames = opts.warmupOverride !== null ? opts.warmupOverride : romEntry.warmup;
  for (let f = 0; f < warmupFrames; f++) {
    const inp = scriptedInputForFrame(f);
    app.set_gamepad_input(state, inp.buttons, inp.sx, inp.sy);
    app.tick(state);
    if (typeof app.l2_prepare_frame === 'function') app.l2_prepare_frame(state);
    if (typeof app.audio_drain_f32 === 'function') app.audio_drain_f32(state, 1024);
  }

  // 3. Measured gameplay window under V8 inspector CPU profiler
  const pre = readProfStats(app, state);
  let totalUploadBytes = 0;
  let totalUploads = 0;
  let totalDispatches = 0;
  let totalCmdWords = 0;
  let totalCmdCount = 0;
  let lastScreenW = 0;
  let lastScreenH = 0;

  await new Promise((res, rej) => session.post('Profiler.start', err => err ? rej(err) : res()));
  const t0 = performance.now();
  for (let f = 0; f < opts.measureFrames; f++) {
    const inp = scriptedInputForFrame(warmupFrames + f);
    app.set_gamepad_input(state, inp.buttons, inp.sx, inp.sy);
    app.tick(state);
    const l2Active = Number(app.l2_prepare_frame(state));
    if (l2Active) {
      const l2 = readL2PlanUploads(app, state);
      totalUploadBytes += l2.uploadBytes;
      totalUploads += l2.upCount;
      totalDispatches += l2.dispCount;
      lastScreenW = l2.screenW;
      lastScreenH = l2.screenH;
    }
    if (typeof app.audio_drain_f32 === 'function') app.audio_drain_f32(state, 1024);
    const cur = readProfStats(app, state);
    totalCmdWords += cur.cmdWords;
    totalCmdCount += cur.cmdCount;
  }
  const totalMs = performance.now() - t0;
  const { profile } = await new Promise((res, rej) =>
    session.post('Profiler.stop', (err, data) => err ? rej(err) : res(data))
  );
  const post = readProfStats(app, state);

  const mf = opts.measureFrames;
  const msPerFrame = totalMs / mf;
  const fps = 1000 / msPerFrame;
  const dOps = post.vr4300Ops - pre.vr4300Ops;
  const dHits = post.tier1Hits - pre.tier1Hits;
  const dLifts = post.tier1Lifts - pre.tier1Lifts;
  const dSmc = post.smcExits - pre.smcExits;
  const dRsp = post.rspOps - pre.rspOps;
  const dRdp = post.rdpCmds - pre.rdpCmds;
  const dTris = post.trisDrawn - pre.trisDrawn;
  const dVi = post.viFrames - pre.viFrames;
  const { msPerFrame: subMs, topFuncs } = summarizeCpuProfile(profile, totalMs, mf, anchors);

  return {
    id: romEntry.id,
    name: romEntry.name,
    scale,
    visible,
    bootMs,
    maxBootTickMs,
    bootTicks,
    msPerFrame,
    fps,
    viPerTick: dVi / mf,
    subMs,
    uploadKiBPerFrame: totalUploadBytes / (1024 * mf),
    uploadsPerFrame: totalUploads / mf,
    dispatchesPerFrame: totalDispatches / mf,
    vr4300KopsPerFrame: dOps / (1000 * mf),
    rspKopsPerFrame: dRsp / (1000 * mf),
    rdpCmdsPerFrame: (scale > 1 ? totalCmdCount : dRdp) / mf,
    cmdWordsPerFrame: totalCmdWords / mf,
    trisPerFrame: dTris / mf,
    tier1HitsPerFrame: dHits / mf,
    tier1LiftsPerFrame: dLifts / mf,
    smcExitsPerFrame: dSmc / mf,
    viWidth: post.viWidth,
    screenW: lastScreenW,
    screenH: lastScreenH,
    fbReadback: post.fbReadbackFrames > 0,
    topFuncs,
  };
}

function pad(s, n, right = false) {
  const str = String(s);
  if (str.length >= n) return str.slice(0, n);
  return right ? ' '.repeat(n - str.length) + str : str + ' '.repeat(n - str.length);
}

function printTable(title, rows) {
  console.log('\n' + title);
  console.log('-'.repeat(142));
  console.log(
    pad('Game', 18) + ' ' +
    pad('Boot', 7, true) + ' ' +
    pad('MaxT', 6, true) + ' ' +
    pad('BTk', 4, true) + ' ' +
    pad('ms/f', 7, true) + ' ' +
    pad('FPS', 6, true) + ' ' +
    pad('vi/t', 4, true) + ' | ' +
    pad('VR43', 6, true) + ' ' +
    pad('RSP', 6, true) + ' ' +
    pad('RDP', 6, true) + ' ' +
    pad('Rig', 5, true) + ' ' +
    pad('VI', 5, true) + ' ' +
    pad('Aud', 5, true) + ' ' +
    pad('Oth', 5, true) + ' | ' +
    pad('UpKiB', 7, true) + ' ' +
    pad('Up#', 4, true) + ' ' +
    pad('CmdW', 6, true) + ' ' +
    pad('RSPk', 5, true) + ' ' +
    pad('OutRes', 9, true) + ' ' +
    pad('RB', 2, true)
  );
  console.log('-'.repeat(142));
  let sumMs = 0, sumUp = 0, sumBoot = 0, n = 0;
  let sumVR = 0, sumRSP = 0, sumRDP = 0, sumRig = 0, sumVI = 0, sumAud = 0;
  for (const r of rows) {
    if (r.missing || r.error) {
      console.log(`${pad(r.name, 18)}  SKIP/ERR: ${r.missing ? 'file not found' : r.error}`);
      continue;
    }
    sumMs += r.msPerFrame;
    sumUp += r.uploadKiBPerFrame;
    sumBoot += r.bootMs;
    sumVR += r.subMs.vr4300;
    sumRSP += r.subMs.rsp;
    sumRDP += r.subMs.rdp;
    sumRig += r.subMs.rig;
    sumVI += r.subMs.vi;
    sumAud += r.subMs.audio;
    n++;
    console.log(
      pad(r.name, 18) + ' ' +
      pad((r.bootMs / 1000).toFixed(2) + 's', 7, true) + ' ' +
      pad((r.maxBootTickMs ?? 0).toFixed(1), 6, true) + ' ' +
      pad(r.visible ? r.bootTicks : `>${r.bootTicks}`, 4, true) + ' ' +
      pad(r.msPerFrame.toFixed(2), 7, true) + ' ' +
      pad(r.fps.toFixed(1), 6, true) + ' ' +
      pad((r.viPerTick ?? 0).toFixed(1), 4, true) + ' | ' +
      pad(r.subMs.vr4300.toFixed(2), 6, true) + ' ' +
      pad(r.subMs.rsp.toFixed(2), 6, true) + ' ' +
      pad(r.subMs.rdp.toFixed(2), 6, true) + ' ' +
      pad(r.subMs.rig.toFixed(2), 5, true) + ' ' +
      pad(r.subMs.vi.toFixed(2), 5, true) + ' ' +
      pad(r.subMs.audio.toFixed(2), 5, true) + ' ' +
      pad((r.subMs.other + r.subMs.l2).toFixed(2), 5, true) + ' | ' +
      pad(r.uploadKiBPerFrame.toFixed(0), 7, true) + ' ' +
      pad(r.uploadsPerFrame.toFixed(1), 4, true) + ' ' +
      pad(r.cmdWordsPerFrame.toFixed(0), 6, true) + ' ' +
      pad(r.rspKopsPerFrame.toFixed(0), 5, true) + ' ' +
      pad(`${r.screenW}x${r.screenH}`, 9, true) + ' ' +
      pad(r.fbReadback ? 'Y' : '.', 2, true)
    );
  }
  if (n > 0) {
    const avgMs = sumMs / n;
    console.log('-'.repeat(142));
    console.log(
      pad(`AVERAGE (${n})`, 18) + ' ' +
      pad((sumBoot / (1000 * n)).toFixed(2) + 's', 7, true) + ' ' +
      pad('', 4) + ' ' +
      pad(avgMs.toFixed(2), 7, true) + ' ' +
      pad((1000 / avgMs).toFixed(1), 6, true) + ' | ' +
      pad((sumVR / n).toFixed(2), 6, true) + ' ' +
      pad((sumRSP / n).toFixed(2), 6, true) + ' ' +
      pad((sumRDP / n).toFixed(2), 6, true) + ' ' +
      pad((sumRig / n).toFixed(2), 5, true) + ' ' +
      pad((sumVI / n).toFixed(2), 5, true) + ' ' +
      pad((sumAud / n).toFixed(2), 5, true) + ' ' +
      pad('', 5) + ' | ' +
      pad((sumUp / n).toFixed(0), 7, true) + ' KiB/f'
    );
  }
}

async function main() {
  const opts = parseArgs(process.argv);
  const wasmBytes = fs.readFileSync(opts.wasm);
  const anchors = buildWasmSubsystemAnchors(wasmBytes);
  const wasmModule = await WebAssembly.compile(wasmBytes);
  const session = new inspector.Session();
  session.connect();
  await new Promise((res, rej) => session.post('Profiler.enable', err => err ? rej(err) : res()));
  await new Promise((res, rej) => session.post('Profiler.setSamplingInterval', { interval: 200 }, err => err ? rej(err) : res()));

  const roms = opts.games
    ? SHOWCASE_ROMS.filter(r => opts.games.has(r.id))
    : SHOWCASE_ROMS;

  const scales = opts.mode === 'both' ? [1, 4] : [opts.mode === '4x' ? 4 : 1];
  const allResults = {};

  for (const sc of scales) {
    const rows = [];
    for (const rom of roms) {
      const r = await benchRom(wasmModule, session, anchors, rom, sc, opts);
      rows.push(r);
      if (opts.profileTop && r.topFuncs) {
        console.log(`\n[Top WASM Hotspots: ${r.name} @ ${sc}x]`);
        for (const tf of r.topFuncs) {
          console.log(`  ${tf.pct.toFixed(1).padStart(5)}%  ${tf.msPerFrame.toFixed(2).padStart(6)} ms/f  ${tf.fn}`);
        }
      }
    }
    allResults[`${sc}x`] = rows;
    printTable(`=== NUS-001 WASM32 Profile @ ${sc}x (${opts.measureFrames} measured frames) ===`, rows);
  }

  if (opts.jsonOut) {
    fs.writeFileSync(opts.jsonOut, JSON.stringify(allResults, null, 2));
  }
  session.disconnect();
}

main().catch(err => {
  console.error(err);
  process.exit(1);
});
