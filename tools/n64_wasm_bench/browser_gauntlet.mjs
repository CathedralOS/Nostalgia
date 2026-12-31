#!/usr/bin/env node
// Real Headless Chromium (Brave) WebGPU 18-Game Showcase Gauntlet for `site/nus001.html`.
// Zero npm dependencies, zero Python, zero browser file-upload prompts:
// serves `site/` and `/roms/<id>.z64` over local 127.0.0.1 HTTP, launches headless Brave
// with Apple Metal WebGPU enabled, drives all 18 showcase retail N64 ROMs via `?rom=...`,
// asserts 0 console/JS/WASM/WGSL errors, measures real browser boot time + 4x & 1x WebGPU
// FPS, and captures crisp 1280x720 PNG screenshots for visual inspection.

import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import { spawn } from 'node:child_process';
import { performance } from 'node:perf_hooks';

const REPO_ROOT = path.resolve(path.dirname(new URL(import.meta.url).pathname), '..', '..');
const SITE_DIR = path.join(REPO_ROOT, 'site');
const BRAVE_BIN = '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser';

const SHOWCASE_ROMS = [
  { id: 'sm64',     name: 'Super Mario 64',     path: '/Users/zcanann/Games/Super Mario 64 (USA).z64', warmupMs: 3200 },
  { id: 'oot',      name: 'Ocarina of Time',    path: '/Users/zcanann/Games/Legend of Zelda, The - Ocarina of Time (U) (V1.2) [!].z64', warmupMs: 4000 },
  { id: 'mm',       name: "Majora's Mask",      path: "/Users/zcanann/Games/Legend of Zelda, The - Majora's Mask (USA).z64", warmupMs: 4500 },
  { id: 'mk64',     name: 'Mario Kart 64',      path: '/Users/zcanann/Games/Mario Kart 64 (USA).z64', warmupMs: 3600 },
  { id: 'fzerox',   name: 'F-Zero X',           path: '/Users/zcanann/Games/N64/F-Zero X (U) [!].z64', warmupMs: 3200 },
  { id: 'bt',       name: 'Banjo-Tooie',        path: '/Users/zcanann/Games/N64/Banjo-Tooie (U) [!].z64', warmupMs: 4200 },
  { id: 'yoshi',    name: "Yoshi's Story",      path: '/Users/zcanann/Games/N64/Yoshi_s Story (U) [!].z64', warmupMs: 3600 },
  { id: 'ge007',    name: 'GoldenEye 007',      path: '/Users/zcanann/Games/GoldenEye 007 (USA).z64', warmupMs: 3800 },
  { id: 'pd',       name: 'Perfect Dark',       path: '/Users/zcanann/Games/N64/Perfect Dark (U) (V1.1) [!].z64', warmupMs: 4200 },
  { id: 'pmario',   name: 'Paper Mario',        path: '/Users/zcanann/Games/N64/Paper Mario (U) [!].z64', warmupMs: 3800 },
  { id: 'starfox',  name: 'Star Fox 64',        path: '/Users/zcanann/Games/N64/Star Fox 64 (U) [!].z64', warmupMs: 3400 },
  { id: 'smash',    name: 'Super Smash Bros.',  path: '/Users/zcanann/Games/Super Smash Bros. (USA).z64', warmupMs: 3600 },
  { id: 'dk64',     name: 'Donkey Kong 64',     path: '/Users/zcanann/Games/Donkey Kong 64 (USA).z64', warmupMs: 4200 },
  { id: 'conker',   name: "Conker's BFD",       path: '/Users/zcanann/Games/N64/Conker_s Bad Fur Day (U) [!].z64', warmupMs: 4200 },
  { id: 'rogue',    name: 'Rogue Squadron',     path: '/Users/zcanann/Games/N64/Star Wars - Rogue Squadron (U) (!).n64', warmupMs: 3600 },
  { id: 're2',      name: 'Resident Evil 2',    path: '/Users/zcanann/Games/N64/Resident Evil 2 (U) [!].z64', warmupMs: 4000 },
  { id: 'snap',     name: 'Pokemon Snap',       path: '/Users/zcanann/Games/N64/Pokemon Snap (U) [!].z64', warmupMs: 3400 },
  { id: 'stadium2', name: 'Pokemon Stadium 2',  path: '/Users/zcanann/Games/Pokemon Stadium 2 (USA).z64', warmupMs: 3800 },
];

function parseArgs(argv) {
  const opts = {
    games: null,
    outDir: '/tmp/n64_browser_gauntlet',
    jsonOut: '/tmp/n64_browser_gauntlet/results.json',
    measureMs: 2200,
    testPersistence: false,
  };
  for (let i = 2; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--games') opts.games = new Set(argv[++i].split(',').map(s => s.trim()));
    else if (a === '--out-dir') opts.outDir = argv[++i];
    else if (a === '--json') opts.jsonOut = argv[++i];
    else if (a === '--measure-ms') opts.measureMs = Number(argv[++i]);
    else if (a === '--test-persistence') opts.testPersistence = true;
  }
  return opts;
}

const sleep = ms => new Promise(r => setTimeout(r, ms));

class CdpClient {
  constructor(wsUrl) {
    this.wsUrl = wsUrl;
    this.nextId = 1;
    this.pending = new Map();
    this.listeners = new Map();
  }
  async connect() {
    this.ws = new WebSocket(this.wsUrl);
    await new Promise((res, rej) => {
      this.ws.addEventListener('open', res, { once: true });
      this.ws.addEventListener('error', rej, { once: true });
    });
    this.ws.addEventListener('message', ev => {
      const msg = JSON.parse(String(ev.data));
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(`${msg.error.message} (${msg.error.code})`));
        else resolve(msg.result);
      } else if (msg.method) {
        const list = this.listeners.get(msg.method);
        if (list) for (const fn of list) fn(msg.params);
      }
    });
  }
  on(method, fn) {
    if (!this.listeners.has(method)) this.listeners.set(method, []);
    this.listeners.get(method).push(fn);
  }
  send(method, params = {}) {
    const id = this.nextId++;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  async evalJson(expression) {
    const res = await this.send('Runtime.evaluate', {
      expression,
      awaitPromise: true,
      returnByValue: true,
    });
    if (res.exceptionDetails) {
      throw new Error(res.exceptionDetails.text || JSON.stringify(res.exceptionDetails));
    }
    return res.result ? res.result.value : undefined;
  }
  close() { try { this.ws.close(); } catch {} }
}

function startHttpServer(romMap) {
  return new Promise(resolve => {
    const srv = http.createServer((req, res) => {
      const u = new URL(req.url, 'http://127.0.0.1');
      if (u.pathname === '/roms/test_tpak.gb') {
        const gb = new Uint8Array(32768);
        const logo = [
          0xCE,0xED,0x66,0x66,0xCC,0x0D,0x00,0x0B,0x03,0x73,0x00,0x83,0x00,0x0C,0x00,0x0D,
          0x00,0x08,0x11,0x1F,0x88,0x89,0x00,0x0E,0xDC,0xCC,0x6E,0xE6,0xDD,0xDD,0xD9,0x99,
          0xBB,0xBB,0x67,0x63,0x6E,0x0E,0xEC,0xCC,0xDD,0xDC,0x99,0x9F,0xBB,0xB9,0x33,0x3E,
        ];
        gb.set(logo, 0x104);
        const title = 'POKEMON RED';
        for (let i = 0; i < title.length; i++) gb[0x134 + i] = title.charCodeAt(i);
        gb[0x147] = 0x13; // MBC3+RAM+BATTERY
        gb[0x148] = 0x00; // 32 KiB
        gb[0x149] = 0x03; // 32 KiB SRAM
        let chk = 0;
        for (let i = 0x134; i <= 0x14C; i++) chk = (chk - gb[i] - 1) & 0xFF;
        gb[0x14D] = chk;
        res.writeHead(200, { 'Content-Type': 'application/octet-stream', 'Cache-Control': 'no-store' });
        res.end(Buffer.from(gb));
        return;
      }
      if (u.pathname.startsWith('/roms/')) {
        const key = decodeURIComponent(u.pathname.slice('/roms/'.length));
        const fp = romMap.get(key);
        if (!fp || !fs.existsSync(fp)) {
          res.writeHead(404); res.end('ROM not found'); return;
        }
        res.writeHead(200, { 'Content-Type': 'application/octet-stream', 'Cache-Control': 'no-store' });
        fs.createReadStream(fp).pipe(res);
        return;
      }
      if (u.pathname === '/favicon.ico') {
        res.writeHead(204); res.end(); return;
      }
      const rel = u.pathname === '/' ? 'index.html' : u.pathname.replace(/^\/+/, '');
      const full = path.resolve(SITE_DIR, rel);
      if (!full.startsWith(SITE_DIR) || !fs.existsSync(full)) {
        console.error(`[http 404] ${req.url}`);
        res.writeHead(404); res.end('Not found'); return;
      }
      const ext = path.extname(full);
      const ct = ext === '.html' ? 'text/html; charset=utf-8'
        : ext === '.js' ? 'application/javascript; charset=utf-8'
        : ext === '.png' ? 'image/png'
        : ext === '.wasm' ? 'application/wasm'
        : 'application/octet-stream';
      res.writeHead(200, { 'Content-Type': ct, 'Cache-Control': 'no-store' });
      fs.createReadStream(full).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => {
      resolve({ server: srv, port: srv.address().port });
    });
  });
}

async function launchBrowser(userDataDir) {
  fs.rmSync(userDataDir, { recursive: true, force: true });
  fs.mkdirSync(userDataDir, { recursive: true });
  const proc = spawn(BRAVE_BIN, [
    '--headless=new',
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-background-timer-throttling',
    '--disable-renderer-backgrounding',
    '--disable-backgrounding-occluded-windows',
    '--enable-unsafe-webgpu',
    '--use-angle=metal',
    '--window-size=1280,720',
    '--remote-debugging-port=0',
    `--user-data-dir=${userDataDir}`,
    'about:blank',
  ], { stdio: ['ignore', 'pipe', 'pipe'] });

  const wsBrowserUrl = await new Promise((resolve, reject) => {
    let buf = '';
    const timer = setTimeout(() => reject(new Error('Timed out waiting for Brave DevTools URL')), 15000);
    proc.stderr.on('data', chunk => {
      buf += chunk.toString();
      const m = buf.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (m) { clearTimeout(timer); resolve(m[1]); }
    });
    proc.on('exit', code => { clearTimeout(timer); reject(new Error(`Brave exited early: ${code}\n${buf}`)); });
  });

  const debugPort = new URL(wsBrowserUrl).port;
  let pageTarget = null;
  for (let i = 0; i < 50; i++) {
    try {
      const targets = await (await fetch(`http://127.0.0.1:${debugPort}/json/list`)).json();
      pageTarget = targets.find(t => t.type === 'page' && t.webSocketDebuggerUrl) || targets.find(t => t.webSocketDebuggerUrl);
      if (pageTarget) break;
    } catch {}
    await sleep(100);
  }
  if (!pageTarget) throw new Error('Timed out waiting for Brave page target');
  return { proc, debugPort, pageWsUrl: pageTarget.webSocketDebuggerUrl };
}

async function runGame(cdp, port, game, opts) {
  const errors = [];
  const warnings = [];
  const onConsole = p => {
    const txt = (p.args || []).map(a => a.value ?? a.description ?? '').join(' ');
    if (p.type === 'error') errors.push(`console.error: ${txt}`);
    else if (p.type === 'warning') warnings.push(`console.warn: ${txt}`);
  };
  const onException = p => {
    errors.push(`exception: ${p.exceptionDetails?.text || ''} ${p.exceptionDetails?.exception?.description || ''}`);
  };
  const onLog = p => {
    if (p.entry?.level === 'error') errors.push(`log.error: ${p.entry.text}`);
  };
  cdp.on('Runtime.consoleAPICalled', onConsole);
  cdp.on('Runtime.exceptionThrown', onException);
  cdp.on('Log.entryAdded', onLog);

  const url = `http://127.0.0.1:${port}/nus001.html?rom=${encodeURIComponent('/roms/' + game.id + path.extname(game.path))}`;
  const navStart = performance.now();
  await cdp.send('Page.navigate', { url });

  // Wait for __nostalgiaStudio + ROM loaded + first live VI frame (boot_video_seen == 1 / is_fast_booting == 0)
  let bootInfo = null;
  const bootDeadline = performance.now() + 25000;
  while (performance.now() < bootDeadline) {
    try {
      const st = await cdp.evalJson(`(() => {
        const ns = window.__nostalgiaStudio;
        if (!ns || !ns.app) return null;
        const { app, state } = ns;
        if (typeof app.prof_set_enabled === 'function') app.prof_set_enabled(state, 1);
        const ptr = typeof app.prof_stats_ptr === 'function' ? Number(app.prof_stats_ptr(state)) : 0;
        const stats = ptr ? new BigUint64Array(app.memory.buffer, ptr, 16) : null;
        const viFrames = stats ? Number(stats[0]) : 0;
        const cmdWords = typeof app.l2_cmd_words === 'function' ? Number(app.l2_cmd_words(state)) : 0;
        const fb = typeof app.is_fast_booting === 'function' ? Number(app.is_fast_booting(state)) : 0;
        const vis = typeof app.vi_has_visible_pixels === 'function' ? Number(app.vi_has_visible_pixels(state)) : 0;
        const hash = ns.romHash();
        const l2 = ns.l2Info();
        const rb = stats ? Number(stats[13]) : 0;
        const viMeta = stats ? stats[9] : 0n;
        const viW = Number(viMeta & 0xFFFFFFFFn);
        const hasGpu = !!(navigator.gpu);
        return { hash, viFrames, cmdWords, fb, vis, l2, rb, viW, hasGpu };
      })()`);
      if (st && st.hash !== 0 && st.fb === 0 && (st.viFrames >= 2 || st.cmdWords > 0 || st.vis > 0)) {
        bootInfo = { ...st, bootMs: performance.now() - navStart };
        break;
      }
    } catch {}
    await sleep(60);
  }
  if (!bootInfo) {
    bootInfo = { bootMs: performance.now() - navStart, timedOut: true, viFrames: 0, l2: { scale: 0, ready: 0 } };
  }

  // Send gentle Start / A pulses during warmup to advance past splash screens into live 3D/gameplay
  const warmEnd = performance.now() + game.warmupMs;
  let pulse = 0;
  while (performance.now() < warmEnd) {
    if (pulse % 2 === 0) {
      await cdp.send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13 });
      await sleep(120);
      await cdp.send('Input.dispatchKeyEvent', { type: 'keyUp', key: 'Enter', code: 'Enter', windowsVirtualKeyCode: 13 });
    } else {
      await cdp.send('Input.dispatchKeyEvent', { type: 'keyDown', key: 'z', code: 'KeyZ', windowsVirtualKeyCode: 90 });
      await sleep(120);
      await cdp.send('Input.dispatchKeyEvent', { type: 'keyUp', key: 'z', code: 'KeyZ', windowsVirtualKeyCode: 90 });
    }
    pulse++;
    await sleep(450);
  }

  // Measure sustained WebGPU FPS at a given scale (4x or 1x)
  async function measureScale(scale) {
    return await cdp.evalJson(`(async () => {
      const ns = window.__nostalgiaStudio;
      const { app, state } = ns;
      if (typeof app.set_render_scale === 'function') app.set_render_scale(state, ${scale});
      if (typeof app.prof_set_enabled === 'function') app.prof_set_enabled(state, 1);
      await new Promise(r => setTimeout(r, 250));
      const readStats = () => {
        const ptr = Number(app.prof_stats_ptr(state));
        const s = new BigUint64Array(app.memory.buffer, ptr, 16);
        const fptr = typeof app.l2_frame_ptr === 'function' ? Number(app.l2_frame_ptr(state)) : 0;
        const fd = fptr ? new Uint32Array(app.memory.buffer, fptr, 48) : null;
        const pptr = typeof app.l2_params_ptr === 'function' ? Number(app.l2_params_ptr(state)) : 0;
        const vp = pptr ? Array.from(new Uint32Array(app.memory.buffer, pptr, 16)) : [];
        return {
          vi: Number(s[0]),
          cmdW: Number(s[7]),
          cmdC: Number(s[8]),
          rb: Number(s[13]),
          outW: fd ? fd[3] : 0,
          outH: fd ? fd[4] : 0,
          planActive: fd ? fd[0] : 0,
          planUp: fd ? fd[1] : 0,
          planDisp: fd ? fd[2] : 0,
          passIdx: fd ? fd[40] : 99,
          wgX: fd ? fd[41] : 0,
          l2Ready: Number(app.l2_ready(state)),
          l2Scale: Number(app.l2_scale(state)),
          backend: window.__gui2 && typeof window.__gui2.backend === 'function' ? window.__gui2.backend() : 'none',
          vp,
        };
      };
      const t0 = performance.now();
      const s0 = readStats();
      let rafs = 0;
      await new Promise(resolve => {
        const end = t0 + ${opts.measureMs};
        function tick(now) {
          rafs++;
          if (now >= end) resolve();
          else requestAnimationFrame(tick);
        }
        requestAnimationFrame(tick);
      });
      const dt = (performance.now() - t0) / 1000;
      const s1 = readStats();
      return {
        dt,
        viDelta: s1.vi - s0.vi,
        viFps: (s1.vi - s0.vi) / dt,
        rafFps: rafs / dt,
        outW: s1.outW,
        outH: s1.outH,
        rb: s1.rb > 0,
        l2Ready: s1.l2Ready,
        l2Scale: s1.l2Scale,
        cmdW: s1.cmdW,
        planActive: s1.planActive,
        planUp: s1.planUp,
        planDisp: s1.planDisp,
        passIdx: s1.passIdx,
        wgX: s1.wgX,
        cmdC: s1.cmdC,
        vp: s1.vp,
        backend: s1.backend,
      };
    })()`);
  }

  const m4x = await measureScale(4);
  // Capture 4x WebGPU screenshot while running live!
  const shot = await cdp.send('Page.captureScreenshot', { format: 'png' });
  const pngPath = path.join(opts.outDir, `${game.id}.png`);
  fs.writeFileSync(pngPath, Buffer.from(shot.data, 'base64'));

  const m1x = await measureScale(1);

  // Remove listeners for this run
  for (const [ev, fn] of [['Runtime.consoleAPICalled', onConsole], ['Runtime.exceptionThrown', onException], ['Log.entryAdded', onLog]]) {
    const arr = cdp.listeners.get(ev);
    if (arr) { const i = arr.indexOf(fn); if (i >= 0) arr.splice(i, 1); }
  }

  return {
    id: game.id,
    name: game.name,
    bootMs: bootInfo.bootMs,
    timedOut: !!bootInfo.timedOut,
    fps4x: m4x.viFps,
    raf4x: m4x.rafFps,
    out4x: `${m4x.outW}x${m4x.outH}`,
    fps1x: m1x.viFps,
    raf1x: m1x.rafFps,
    out1x: `${m1x.outW}x${m1x.outH}`,
    rb: m4x.rb,
    l2Ready: m4x.l2Ready,
    backend: m4x.backend,
    plan4x: `${m4x.planActive}/${m4x.planUp}/${m4x.planDisp}:p${m4x.passIdx}:wg${m4x.wgX}`,
    cmdW4x: m4x.cmdW,
    vp4x: m4x.vp,
    errors,
    warnings,
    pngPath,
  };
}

async function runPersistenceSuite(cdp, port) {
  const errors = [];
  const onConsole = p => {
    if (p.type === 'error') errors.push(`console.error: ${p.args.map(a => a.value ?? a.description ?? '').join(' ')}`);
  };
  const onException = p => {
    const desc = p.exceptionDetails?.exception?.description || p.exceptionDetails?.text || 'exception';
    errors.push(`exception: ${desc}`);
  };
  const onLog = p => {
    if (p.entry?.level === 'error') errors.push(`log.error: ${p.entry.text}`);
  };
  cdp.on('Runtime.consoleAPICalled', onConsole);
  cdp.on('Runtime.exceptionThrown', onException);
  cdp.on('Log.entryAdded', onLog);

  const waitBoot = async (romPath) => {
    await cdp.send('Page.navigate', { url: 'about:blank' });
    await sleep(150);
    await cdp.send('Page.navigate', { url: `http://127.0.0.1:${port}/nus001.html?rom=${encodeURIComponent(romPath)}` });
    return await cdp.evalJson(`(async () => {
      const t0 = performance.now();
      while (performance.now() - t0 < 20000) {
        const s = window.__nostalgiaStudio;
        if (s && s.app && s.state && s.romHash() !== 0 && !Number(s.app.is_fast_booting(s.state))) {
          const w = Number(s.app.l2_cmd_words ? s.app.l2_cmd_words(s.state) : 0);
          if (w > 0 || Number(s.app.vi_has_visible_pixels(s.state)) !== 0) {
            return { ok: true, hash: s.romHash(), ms: performance.now() - t0 };
          }
        }
        await new Promise(r => setTimeout(r, 40));
      }
      return { ok: false, hash: window.__nostalgiaStudio ? window.__nostalgiaStudio.romHash() : 0 };
    })()`);
  };

  console.log('\n=== NUS-001 Real Browser Persistence, Savestate, Rumble & Transfer Pak Audit ===');

  // 1. IndexedDB Save-RAM persistence across full page reload (real checksum-valid SM64 EEPROM Slot A!)
  const b1 = await waitBoot('/roms/sm64.z64');
  if (!b1.ok) throw new Error('SM64 failed to boot for persistence test');
  const writeRes = await cdp.evalJson(`(async () => {
    const s = window.__nostalgiaStudio;
    // Build a genuine checksum-valid SM64 56-byte EEPROM Slot A (primary @ 0x00, backup @ 0x38)
    // so SM64's boot EEPROM integrity check accepts & preserves the save file!
    const eep = new Uint8Array(512);
    const slot = new Uint8Array(56);
    slot[0x0B] = 0x01; // VALID_SAVE_FILE flag
    slot[0x0C] = 0x7F; // Bob-omb Battlefield stars
    slot[0x0D] = 0x7F; // Whomp's Fortress stars
    slot[0x0E] = 0x55; // Distinctive pattern
    slot[0x34] = 0x44; // 'D'
    slot[0x35] = 0x41; // 'A'
    let sum = 0;
    for (let i = 0; i < 0x36; i++) sum = (sum + slot[i]) & 0xFFFF;
    slot[0x36] = (sum >> 8) & 0xFF;
    slot[0x37] = sum & 0xFF;
    eep.set(slot, 0x00);
    eep.set(slot, 0x38);
    const ok = await s.writeSaveBytes(eep);
    return { ok, hash: s.romHash(), sum };
  })()`);
  const b2 = await waitBoot('/roms/sm64.z64');
  if (!b2.ok) throw new Error('SM64 failed to reload for IndexedDB save check');
  const readRes = await cdp.evalJson(`(async () => {
    const s = window.__nostalgiaStudio;
    const got = s.readSaveBytes(112);
    const ok = got.length === 112
      && got[0x0B] === 0x01 && got[0x0C] === 0x7F && got[0x0D] === 0x7F && got[0x0E] === 0x55
      && got[0x34] === 0x44 && got[0x35] === 0x41
      && got[0x38 + 0x0B] === 0x01 && got[0x38 + 0x34] === 0x44 && got[0x38 + 0x35] === 0x41;
    return { len: got.length, ok, flags: got[0x0B], stars0: got[0x0C], magic: String.fromCharCode(got[0x34], got[0x35]) };
  })()`);
  const idbPass = writeRes.ok && readRes.ok;
  console.log(`  [${idbPass ? 'PASS' : 'FAIL'}] IndexedDB Save Persistence across reload: hash=${writeRes.hash} len=${readRes.len} magic=${readRes.magic} stars0=0x${(readRes.stars0 || 0).toString(16)}`);
  if (!idbPass) errors.push(`IndexedDB save mismatch: ${JSON.stringify(readRes)}`);

  // 2. F5/F9 Quick Savestate persistence across full page reload
  const qsSave = await cdp.evalJson(`(async () => {
    const s = window.__nostalgiaStudio;
    s.app.prof_set_enabled(s.state, 1);
    await new Promise(r => setTimeout(r, 800));
    const ptr = Number(s.app.prof_stats_ptr(s.state));
    const readFrames = () => Number(new BigUint64Array(s.app.memory.buffer, ptr, 16)[0]);
    const fSave = readFrames();
    const okSave = await s.quickSave(1);
    await new Promise(r => setTimeout(r, 1200));
    const fAdv = readFrames();
    return { okSave, fSave, fAdv };
  })()`);
  const b3 = await waitBoot('/roms/sm64.z64');
  if (!b3.ok) throw new Error('SM64 failed to reload for F5/F9 savestate check');
  const qsLoad = await cdp.evalJson(`(async () => {
    const s = window.__nostalgiaStudio;
    s.app.prof_set_enabled(s.state, 1);
    await new Promise(r => setTimeout(r, 400));
    const okLoad = await s.quickLoad(1);
    // Step 2 frames so prof_stats refreshes from restored console
    await new Promise(r => setTimeout(r, 250));
    const ptr = Number(s.app.prof_stats_ptr(s.state));
    const fAfter = Number(new BigUint64Array(s.app.memory.buffer, ptr, 16)[0]);
    return { okLoad, fAfter };
  })()`);
  const qsPass = qsSave.okSave && qsLoad.okLoad && (qsSave.fAdv > qsSave.fSave) && (qsLoad.fAfter >= qsSave.fSave) && (qsLoad.fAfter < qsSave.fSave + 40);
  console.log(`  [${qsPass ? 'PASS' : 'FAIL'}] F5/F9 Quick Savestate across reload: saved@f${qsSave.fSave} adv@f${qsSave.fAdv} restored@f${qsLoad.fAfter}`);
  if (!qsPass) errors.push(`F5/F9 quick savestate failed: ${JSON.stringify({ qsSave, qsLoad })}`);

  // 3. Rumble Pak WASM export + Port 1 controller pak switching
  const rumbleRes = await cdp.evalJson(`(() => {
    const s = window.__nostalgiaStudio;
    const hasExport = typeof s.app.get_rumble_active === 'function';
    const swOk = s.setControllerPak(0, 2); // RumblePak
    const val = s.rumbleActive();
    return { hasExport, swOk, val };
  })()`);
  const rumblePass = rumbleRes.hasExport && rumbleRes.swOk && (rumbleRes.val === 0 || rumbleRes.val === 1);
  console.log(`  [${rumblePass ? 'PASS' : 'FAIL'}] Rumble Pak Export & Pak Switch: export=${rumbleRes.hasExport} switch=${rumbleRes.swOk} active=${rumbleRes.val}`);
  if (!rumblePass) errors.push(`Rumble check failed: ${JSON.stringify(rumbleRes)}`);

  // 4. NUS-019 Transfer Pak (.gb/.gbc) loading on Pokemon Stadium 2 (both direct & drop-routed)
  const b4 = await waitBoot('/roms/stadium2.z64');
  if (!b4.ok) throw new Error('Pokemon Stadium 2 failed to boot for Transfer Pak check');
  const tpakRes = await cdp.evalJson(`(async () => {
    const s = window.__nostalgiaStudio;
    const directOk = await s.loadTpakFromUrl('/roms/test_tpak.gb');
    const dropOk = await s.loadRomFromUrl('/roms/test_tpak.gb'); // Auto-routed into Transfer Pak while N64 ROM stays loaded!
    await new Promise(r => setTimeout(r, 1500));
    return { directOk, dropOk, hashAfterDrop: s.romHash(), txCount: s.tpakTxCount() };
  })()`);
  const tpakPass = tpakRes.directOk && tpakRes.dropOk && tpakRes.hashAfterDrop === b4.hash;
  console.log(`  [${tpakPass ? 'PASS' : 'FAIL'}] NUS-019 Transfer Pak (.gb) Load & Drop-Route: direct=${tpakRes.directOk} dropRoute=${tpakRes.dropOk} n64Kept=${tpakRes.hashAfterDrop === b4.hash} tpakTx=${tpakRes.txCount}`);
  if (!tpakPass) errors.push(`Transfer Pak check failed: ${JSON.stringify(tpakRes)}`);

  console.log(`Persistence/Peripheral errors: ${errors.length}`);
  if (errors.length > 0) {
    for (const e of errors) console.error('  ERR:', e);
    return false;
  }
  return true;
}

async function main() {
  const opts = parseArgs(process.argv);
  fs.mkdirSync(opts.outDir, { recursive: true });

  const selected = SHOWCASE_ROMS.filter(g => !opts.games || opts.games.has(g.id));
  const romMap = new Map();
  for (const g of SHOWCASE_ROMS) romMap.set(g.id + path.extname(g.path), g.path);

  const { server, port } = await startHttpServer(romMap);
  const userDataDir = `/tmp/n64_brave_gauntlet_${process.pid}`;
  let browser = null;
  let cdp = null;
  try {
    browser = await launchBrowser(userDataDir);
    cdp = new CdpClient(browser.pageWsUrl);
    await cdp.connect();
    await cdp.send('Page.enable');
    await cdp.send('Runtime.enable');
    await cdp.send('Log.enable');
    await cdp.send('Emulation.setDeviceMetricsOverride', {
      width: 1280, height: 720, deviceScaleFactor: 1, mobile: false,
    });

    if (opts.testPersistence) {
      const ok = await runPersistenceSuite(cdp, port);
      if (!ok) process.exitCode = 1;
      return;
    }

    console.log(`\n=== NUS-001 Real Headless Chromium (Brave) WebGPU Gauntlet (${selected.length} titles) ===`);
    console.log('-------------------------------------------------------------------------------------------------------------------');
    console.log('Game                  Boot   4x VI-FPS (rAF)     4x OutRes   1x VI-FPS (rAF)   RB  GPU     Errors');
    console.log('-------------------------------------------------------------------------------------------------------------------');

    const results = [];
    for (const game of selected) {
      const r = await runGame(cdp, port, game, opts);
      if (r.backend !== 'webgpu') r.errors.push(`expected webgpu backend, got ${r.backend}`);
      results.push(r);
      console.log(
        `${r.name.padEnd(20)} ` +
        `${(r.bootMs / 1000).toFixed(2).padStart(5)}s ` +
        `${r.fps4x.toFixed(1).padStart(6)} (${r.raf4x.toFixed(1).padStart(5)}) ` +
        `${r.out4x.padStart(11)} ` +
        `${r.fps1x.toFixed(1).padStart(8)} (${r.raf1x.toFixed(1).padStart(5)}) ` +
        `${(r.rb ? 'Y' : '.').padStart(3)} ` +
        `${String(r.backend).padEnd(7)} ` +
        `${r.errors.length === 0 ? '0' : r.errors.length + ' (' + r.errors[0].slice(0, 48) + ')'}`
      );
    }
    console.log('-------------------------------------------------------------------------------------------------------------------');
    const totalErrs = results.reduce((a, r) => a + r.errors.length, 0);
    console.log(`Total browser/console/WASM/WGSL errors across ${results.length} titles: ${totalErrs}`);
    fs.writeFileSync(opts.jsonOut, JSON.stringify(results, null, 2));
    if (totalErrs > 0) process.exitCode = 1;
  } finally {
    if (cdp) cdp.close();
    if (browser) { try { browser.proc.kill('SIGKILL'); } catch {} }
    server.close();
    await sleep(150);
    try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch {}
  }
}

main().catch(err => { console.error(err); process.exit(1); });
