#!/usr/bin/env node
// Pixel-to-Eye `<canvas>` Visual Fidelity Harness (`tools/perceptual_qa/visual_qa.mjs`).
//
// Starts a short-lived local static HTTP server (`127.0.0.1:0`, strictly closed in
// `finally`) + headless Chromium/Brave via native Node 22 CDP (`WebSocket`), loading
// media via same-origin `/__qa_media/<id>` with ZERO `setInputFiles` upload prompts.
//
// For each canary, captures actual rendered Chromium `<canvas>` frames across:
//   1. Canonical 1x CPU VRAM (`app.gpu_screen_rgba_ptr`)
//   2. WebGPU 4x HD 3D CRT view
//   3. WebGPU 4x HD Fullscreen view
//   4. WebGL2 (`?gpu=webgl2`) 3D CRT view
//
// Asserts:
//   - Canvas-vs-VRAM SSIM & Sobel high-frequency edge retention (catches 160x120 crush / font dropout)
//   - 4x HD Downsample Parity (`SSIM(box_downsample(WebGPU_4x_Fullscreen), 1x_CPU_VRAM)`)
//   - Zero console/page errors across all renders
//   - Emits side-by-side PNG contact sheets into `/tmp/perceptual_qa_sheets/`
import fs from 'node:fs';
import http from 'node:http';
import path from 'node:path';
import os from 'node:os';
import { spawn } from 'node:child_process';
import {
  SITE_DIR, decodePngRgba, encodePngRgba, boxResizeRgba, cropRgba,
  computeSsim, computePsnr, computeSobelEdgeEnergy, stitchContactSheet,
} from './common.mjs';

const SHEET_DIR = '/tmp/perceptual_qa_sheets';

function findBrowserBinary() {
  const candidates = [
    '/Applications/Brave Browser.app/Contents/MacOS/Brave Browser',
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
  ];
  for (const p of candidates) {
    if (fs.existsSync(p)) return p;
  }
  return null;
}

class CdpClient {
  constructor(ws) {
    this.ws = ws;
    this.id = 0;
    this.pending = new Map();
    this.consoleErrors = [];
    ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(msg.error.message));
        else resolve(msg.result);
      } else if (msg.method === 'Runtime.exceptionThrown') {
        this.consoleErrors.push(msg.params?.exceptionDetails?.text || 'Runtime exception');
      } else if (msg.method === 'Runtime.consoleAPICalled' && msg.params?.type === 'error') {
        const txt = (msg.params.args || []).map(a => a.value || a.description || '').join(' ');
        this.consoleErrors.push(txt);
      }
    });
  }
  send(method, params = {}) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      this.pending.set(id, { resolve, reject });
      this.ws.send(JSON.stringify({ id, method, params }));
    });
  }
  async eval(expression) {
    const r = await this.send('Runtime.evaluate', { expression, awaitPromise: true, returnByValue: true });
    if (r.exceptionDetails) throw new Error('Eval error: ' + JSON.stringify(r.exceptionDetails));
    return r.result?.value;
  }
  close() { try { this.ws.close(); } catch (_) {} }
}

async function launchHeadlessBrowser() {
  const bin = findBrowserBinary();
  if (!bin) throw new Error('No Chromium/Brave browser found for Visual QA');
  const userDataDir = fs.mkdtempSync(path.join(os.tmpdir(), 'nostalgia-qa-prof-'));
  const proc = spawn(bin, [
    '--headless=new',
    '--remote-debugging-port=0',
    '--no-first-run',
    '--no-default-browser-check',
    '--disable-background-networking',
    '--enable-unsafe-webgpu',
    '--use-angle=metal',
    '--window-size=1280,800',
    `--user-data-dir=${userDataDir}`,
    'about:blank',
  ], { stdio: ['ignore', 'pipe', 'pipe'] });

  const wsUrl = await new Promise((resolve, reject) => {
    const timer = setTimeout(() => reject(new Error('Browser CDP launch timed out')), 15000);
    let stderr = '';
    proc.stderr.on('data', (d) => {
      stderr += d.toString();
      const m = stderr.match(/DevTools listening on (ws:\/\/[^\s]+)/);
      if (m) { clearTimeout(timer); resolve(m[1]); }
    });
    proc.on('exit', (code) => { clearTimeout(timer); reject(new Error(`Browser exited ${code}: ${stderr.slice(0, 400)}`)); });
  });

  const port = Number(new URL(wsUrl).port);
  return {
    port,
    close: () => {
      try { proc.kill('SIGKILL'); } catch (_) {}
      try { fs.rmSync(userDataDir, { recursive: true, force: true }); } catch (_) {}
    },
  };
}

async function openTab(port, url) {
  const resp = await fetch(`http://127.0.0.1:${port}/json/new?about:blank`, { method: 'PUT' });
  const target = await resp.json();
  const ws = new WebSocket(target.webSocketDebuggerUrl);
  await new Promise((res, rej) => { ws.addEventListener('open', res); ws.addEventListener('error', rej); });
  const cdp = new CdpClient(ws);
  await cdp.send('Runtime.enable');
  await cdp.send('Page.enable');
  await cdp.send('Emulation.setDeviceMetricsOverride', { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
  const loaded = new Promise((resolve) => {
    const onMsg = (ev) => {
      const m = JSON.parse(ev.data);
      if (m.method === 'Page.loadEventFired') { ws.removeEventListener('message', onMsg); resolve(); }
    };
    ws.addEventListener('message', onMsg);
  });
  await cdp.send('Page.navigate', { url });
  await Promise.race([loaded, new Promise(r => setTimeout(r, 8000))]);
  return {
    cdp,
    close: async () => {
      cdp.close();
      try { await fetch(`http://127.0.0.1:${port}/json/close/${target.id}`); } catch (_) {}
    },
  };
}

function startStaticServer(mediaMap) {
  return new Promise((resolve) => {
    const srv = http.createServer((req, res) => {
      const u = new URL(req.url, 'http://127.0.0.1');
      if (u.pathname.startsWith('/__qa_media/')) {
        const key = decodeURIComponent(u.pathname.slice('/__qa_media/'.length));
        const fp = mediaMap.get(key);
        if (!fp || !fs.existsSync(fp)) { res.writeHead(404); res.end('Not found'); return; }
        const st = fs.statSync(fp);
        res.writeHead(200, { 'Content-Type': 'application/octet-stream', 'Content-Length': st.size });
        fs.createReadStream(fp).pipe(res);
        return;
      }
      const rel = u.pathname === '/' ? 'index.html' : u.pathname.replace(/^\/+/, '');
      const full = path.join(SITE_DIR, rel);
      if (!full.startsWith(SITE_DIR) || !fs.existsSync(full)) { res.writeHead(404); res.end('Not found'); return; }
      const ext = path.extname(full);
      const mime = ext === '.html' ? 'text/html; charset=utf-8' : (ext === '.js' ? 'application/javascript' : 'application/octet-stream');
      res.writeHead(200, { 'Content-Type': mime });
      fs.createReadStream(full).pipe(res);
    });
    srv.listen(0, '127.0.0.1', () => {
      const addr = srv.address();
      resolve({ port: addr.port, close: () => new Promise(r => srv.close(r)) });
    });
  });
}

// Inject a disc via same-origin fetch into WASM memory (zero setInputFiles prompts),
// Fast-Boot past blank BIOS frames, step `extraFrames` (+ optional button presses), and render.
async function loadAndStepInPage(cdp, mediaKey, extraFrames, keysScript = []) {
  return await cdp.eval(`(async () => {
    for (let i = 0; i < 100; i++) {
      if (window.__nostalgiaStudio && window.__nostalgiaStudio.app && window.__gui2) break;
      await new Promise(r => setTimeout(r, 50));
    }
    if (!window.__nostalgiaStudio) throw new Error('studio bridge not ready');
    const app = window.__nostalgiaStudio.app;
    const state = window.__nostalgiaStudio.state;
    const resp = await fetch('/__qa_media/${encodeURIComponent(mediaKey)}');
    if (!resp.ok) throw new Error('media fetch failed ' + resp.status);
    const bytes = new Uint8Array(await resp.arrayBuffer());
    const maxW = Number(app.max_width()), maxH = Number(app.max_height());
    const sessionSize = Number(app.session_bytes());
    const pixelsPtr = (state + sessionSize + 15) & ~15;
    const arenaPtr = (pixelsPtr + maxW * maxH * 4 + 15) & ~15;
    const needed = arenaPtr + bytes.length + 65536;
    if (needed > app.memory.buffer.byteLength) {
      app.memory.grow(Math.ceil((needed - app.memory.buffer.byteLength) / 65536));
    }
    new Uint8Array(app.memory.buffer, arenaPtr, bytes.length).set(bytes);
    const ok = Number(app.load_disc(state, arenaPtr, bytes.length));
    if (ok !== 1) throw new Error('load_disc returned ' + ok);
    // Fast-boot synchronously to first visible frame
    let fb = 0;
    while (Number(app.is_fast_booting(state)) !== 0 && fb < 950) {
      app.tick_dt_disc(state, arenaPtr, 16.6667, 0);
      app.audio_drain(state);
      fb++;
    }
    const script = ${JSON.stringify(keysScript)};
    for (let f = 0; f < ${extraFrames}; f++) {
      for (const ev of script) {
        if (ev.frame === f) {
          if (ev.down) app.key(state, ev.kc, 0);
          else app.key_up(state, ev.kc);
        }
      }
      app.tick_dt_disc(state, arenaPtr, 16.6667, 0);
      app.audio_drain(state);
    }
    // Freeze wall clock (dtMs === 0) so plan_frame_steps(state, 0) === 0 while GPU
    // compositing & WebGPU L2 compute present cleanly — locks 1x VRAM, WebGPU 4x, and WebGL2
    // to the EXACT same frame even during 30 FPS MDEC FMVs!
    const frozenNow = performance.now();
    performance.now = () => frozenNow;
    window.__qaArenaPtr = arenaPtr;
    return { fb, w: Number(app.l2_disp_w(state)), h: Number(app.l2_disp_h(state)), backend: window.__gui2.backend() };
  })()`);
}

async function capturePagePng(cdp) {
  // Wait 3 rAFs so GPU command buffer presents cleanly
  await cdp.eval(`new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => requestAnimationFrame(r))))`);
  const res = await cdp.send('Page.captureScreenshot', { format: 'png' });
  return decodePngRgba(Buffer.from(res.data, 'base64'));
}

async function extractCanonicalVramRgba(cdp) {
  const obj = await cdp.eval(`(() => {
    const app = window.__nostalgiaStudio.app;
    const state = window.__nostalgiaStudio.state;
    const ptr = Number(app.gpu_screen_rgba_ptr(state));
    const w = Number(app.gpu_screen_rgba_w(state));
    const h = Number(app.gpu_screen_rgba_h(state));
    if (!ptr || !w || !h) return null;
    const bytes = new Uint8Array(app.memory.buffer, ptr, w * h * 4);
    let bin = '';
    for (let i = 0; i < bytes.length; i += 8192) {
      bin += String.fromCharCode.apply(null, bytes.subarray(i, Math.min(bytes.length, i + 8192)));
    }
    return { w, h, b64: btoa(bin) };
  })()`);
  if (!obj) return null;
  return { rgba: new Uint8Array(Buffer.from(obj.b64, 'base64')), width: obj.w, height: obj.h };
}

// Calibrate the exact PVM-14 CRT glass rectangle inside 1280x800 Fullscreen capture
// using the bright blue full-frame border of 240p Test Suite (excluding top-right UI pill).
let calibratedCrtBox = null;

function calibrateCrtGlassBox(img) {
  const { rgba, width, height } = img;
  let x0 = width, y0 = height, x1 = 0, y1 = 0;
  for (let y = 0; y < height; y++) {
    for (let x = 0; x < width; x++) {
      if (x >= 1020 && y <= 64) continue; // ignore top-right floating studio buttons
      const i = (y * width + x) * 4;
      const r = rgba[i], g = rgba[i + 1], b = rgba[i + 2];
      if (b > 175 && r < 115 && g > 75) {
        if (x < x0) x0 = x; if (x > x1) x1 = x;
        if (y < y0) y0 = y; if (y > y1) y1 = y;
      }
    }
  }
  if (x1 > x0 + 400 && y1 > y0 + 300) {
    calibratedCrtBox = { x: x0, y: y0, w: x1 - x0 + 1, h: y1 - y0 + 1 };
  }
}

function findFullscreenContentBox(img) {
  if (calibratedCrtBox) return calibratedCrtBox;
  const { width, height } = img;
  return { x: Math.round((width - height * 4 / 3) / 2), y: 0, w: Math.round(height * 4 / 3), h: height };
}

// Locate the 3D CRT screen region inside the default Console Hero 1280x800 render
function cropCrtHero(img) {
  // SCPH-1001 hero camera frames the PVM-14 CRT prominently in upper-center-left
  return { rgba: cropRgba(img.rgba, img.width, img.height, 260, 80, 620, 440), width: 620, height: 440 };
}

async function runPs1VisualCanary(browserPort, httpPort, canary) {
  const { name, mediaKey, extraFrames, keysScript } = canary;
  // 1. WebGPU tab (captures canonical 1x VRAM + WebGPU 4x 3D CRT + WebGPU 4x Fullscreen)
  const wgpuTab = await openTab(browserPort, `http://127.0.0.1:${httpPort}/scph1001.html`);
  let vram = null, wgpuCrt = null, wgpuFull = null, wgpuBackend = 'unknown', wgpuErrs = [];
  try {
    const info = await loadAndStepInPage(wgpuTab.cdp, mediaKey, extraFrames, keysScript);
    wgpuBackend = info.backend;
    wgpuCrt = await capturePagePng(wgpuTab.cdp);
    // Enter Fullscreen via clicking the Hero Fullscreen button (rightmost 36x36 button)
    await wgpuTab.cdp.eval(`(() => {
      const app = window.__nostalgiaStudio.app;
      const state = window.__nostalgiaStudio.state;
      app.button(state, 0, 1, 1244, 28);
      app.button(state, 0, 0, 1244, 28);
      app.paint(state, (state + Number(app.session_bytes()) + 15) & ~15);
    })()`);
    wgpuFull = await capturePagePng(wgpuTab.cdp);
    // Extract canonical 1x CPU VRAM immediately after Fullscreen capture so live FMV frames match!
    vram = await extractCanonicalVramRgba(wgpuTab.cdp);
    wgpuErrs = [...wgpuTab.cdp.consoleErrors];
  } finally {
    await wgpuTab.close();
  }

  // 2. WebGL2 tab (`?gpu=webgl2`, captures WebGL2 3D CRT + WebGL2 1x Fullscreen)
  const glTab = await openTab(browserPort, `http://127.0.0.1:${httpPort}/scph1001.html?gpu=webgl2`);
  let glCrt = null, glFull = null, glBackend = 'unknown', glErrs = [];
  try {
    const info = await loadAndStepInPage(glTab.cdp, mediaKey, extraFrames, keysScript);
    glBackend = info.backend;
    glCrt = await capturePagePng(glTab.cdp);
    await glTab.cdp.eval(`(() => {
      const app = window.__nostalgiaStudio.app;
      const state = window.__nostalgiaStudio.state;
      app.button(state, 0, 1, 1244, 28);
      app.button(state, 0, 0, 1244, 28);
      app.paint(state, (state + Number(app.session_bytes()) + 15) & ~15);
    })()`);
    glFull = await capturePagePng(glTab.cdp);
    glErrs = [...glTab.cdp.consoleErrors];
  } finally {
    await glTab.close();
  }

  // Metrics:
  // A. Calibrate exact PVM-14 CRT glass rectangle from 240p Test Suite
  if (name === '240p Test Suite PS1') calibrateCrtGlassBox(wgpuFull);
  const fullCropBox = findFullscreenContentBox(wgpuFull);
  const fsWgpuCrop = cropRgba(wgpuFull.rgba, wgpuFull.width, wgpuFull.height, fullCropBox.x, fullCropBox.y, fullCropBox.w, fullCropBox.h);
  const fsGlCrop = cropRgba(glFull.rgba, glFull.width, glFull.height, fullCropBox.x, fullCropBox.y, fullCropBox.w, fullCropBox.h);
  const down4x = boxResizeRgba(fsWgpuCrop, fullCropBox.w, fullCropBox.h, vram.width, vram.height);
  const downGl = boxResizeRgba(fsGlCrop, fullCropBox.w, fullCropBox.h, vram.width, vram.height);

  // 1) WebGPU 4x HD Fullscreen vs WebGL2 1x Fullscreen (same exact curved PVM-14 CRT mesh & frozen frame):
  //    immediately catches ANY 4x HD UV shift, broken 2D font quad, CLUT hazard, or blend regression!
  const hd4xVs1xSsim = computeSsim(down4x, downGl, vram.width, vram.height);
  const hd4xVs1xPsnr = computePsnr(down4x, downGl, vram.width, vram.height);

  // 2) Canvas-vs-VRAM structural agreement (downsampled 4x CRT glass vs canonical 1x CPU VRAM)
  const vramSsim = computeSsim(down4x, vram.rgba, vram.width, vram.height);

  // 3) High-frequency Sobel edge retention (catches 160x120 crush or nearest-neighbor font stroke dropout)
  const vramEdge = computeSobelEdgeEnergy(vram.rgba, vram.width, vram.height);
  const fullEdge = computeSobelEdgeEnergy(down4x, vram.width, vram.height);
  const edgeRatio = vramEdge > 1.0 ? (fullEdge / vramEdge) : 1.0;

  // 4) WebGPU 3D CRT vs WebGL2 3D CRT structural agreement
  const crtWgpu = cropCrtHero(wgpuCrt);
  const crtGl = cropCrtHero(glCrt);
  const crtParitySsim = computeSsim(crtWgpu.rgba, crtGl.rgba, crtWgpu.width, crtWgpu.height);

  // Save side-by-side contact sheet (1x VRAM | WebGPU 4x 3D CRT | WebGPU 4x Fullscreen | WebGL2 3D CRT)
  fs.mkdirSync(SHEET_DIR, { recursive: true });
  const sheetBuf = stitchContactSheet([
    vram,
    crtWgpu,
    { rgba: fsWgpuCrop, width: fullCropBox.w, height: fullCropBox.h },
    crtGl,
  ], 400, 300);
  const safeName = name.toLowerCase().replace(/[^a-z0-9]+/g, '_');
  const sheetPath = path.join(SHEET_DIR, `${safeName}.png`);
  fs.writeFileSync(sheetPath, sheetBuf);

  const failures = [];
  if (wgpuErrs.length > 0) failures.push(`wgpuErrs=${wgpuErrs.length}`);
  if (glErrs.length > 0) failures.push(`glErrs=${glErrs.length}`);
  if (vramEdge < 0.5) failures.push(`blankVRAM(edge=${vramEdge.toFixed(2)})`);
  if (hd4xVs1xSsim < 0.88) failures.push(`hd4xVs1xSsim=${hd4xVs1xSsim.toFixed(3)}<0.88`);
  if (crtParitySsim < 0.90) failures.push(`crtWgpuVsGl2Ssim=${crtParitySsim.toFixed(3)}<0.90`);
  if (edgeRatio < 0.70) failures.push(`edgeRetention=${edgeRatio.toFixed(3)}<0.70`);
  if (vramSsim < 0.35) failures.push(`vramSsim=${vramSsim.toFixed(3)}<0.35`);

  const passed = failures.length === 0;
  console.log(
    `[${passed ? 'PASS' : 'FAIL'}] Visual ${name.padEnd(22)} ${vram.width}x${vram.height} (${wgpuBackend}/${glBackend}) ` +
    `4xVs1xSSIM=${hd4xVs1xSsim.toFixed(3)} PSNR=${hd4xVs1xPsnr.toFixed(1)}dB vramSSIM=${vramSsim.toFixed(3)} edgeRet=${edgeRatio.toFixed(2)} CRT=${crtParitySsim.toFixed(3)} -> ${sheetPath}` +
    (failures.length ? ` | ${failures.join(', ')}` : '')
  );
  return { name, passed, failures, sheetPath, vramDims: `${vram.width}x${vram.height}`, hd4xVs1xSsim, hd4xVs1xPsnr, vramSsim, edgeRatio, crtParitySsim, wgpuBackend, glBackend };
}

export async function runVisualGauntlet() {
  const mediaFiles = [
    { key: '240p', name: '240p Test Suite PS1', path: '/Users/zcanann/Games/ps1-hw-tests/240p/240pTestSuitePS1-EMU.bin', extraFrames: 90, keysScript: [] },
    {
      key: '240p',
      name: '240p Sharpness Pattern',
      path: '/Users/zcanann/Games/ps1-hw-tests/240p/240pTestSuitePS1-EMU.bin',
      extraFrames: 145,
      // Press Cross (Z=90) to open Test Patterns, Down x4 to Sharpness/Monoscope, Cross to open
      keysScript: [
        { frame: 75, kc: 90, down: true }, { frame: 82, kc: 90, down: false },
        { frame: 95, kc: 40, down: true }, { frame: 100, kc: 40, down: false },
        { frame: 112, kc: 90, down: true }, { frame: 118, kc: 90, down: false },
      ],
    },
    { key: 'sotn_intro', name: 'SotN PAL 640x240', path: '/Users/zcanann/Games/Castlevania - Symphony of the Night.bin', extraFrames: 35, keysScript: [] },
    {
      key: 'sotn_intro',
      name: 'SotN PAL Active FMV',
      path: '/Users/zcanann/Games/Castlevania - Symphony of the Night.bin',
      extraFrames: 360,
      keysScript: [],
    },
    { key: 'silent_hill', name: 'Silent Hill', path: '/Users/zcanann/Games/Silent Hill/Silent Hill (v1.1).bin', extraFrames: 120, keysScript: [] },
    { key: 'chrono_cross', name: 'Chrono Cross D1', path: '/Users/zcanann/Games/Chrono Cross (Disc 1)/Chrono Cross (Disc 1).bin', extraFrames: 120, keysScript: [] },
    { key: 'gt2', name: 'Gran Turismo 2 480i', path: '/Users/zcanann/Games/Gran Turismo 2 (D1) (Arcade Mode).bin', extraFrames: 120, keysScript: [] },
    { key: 'mgs', name: 'Metal Gear Solid D1', path: '/Users/zcanann/Games/Metal Gear Solid (Disc 1).bin', extraFrames: 120, keysScript: [] },
  ];

  const mediaMap = new Map();
  const activeCanaries = [];
  for (const m of mediaFiles) {
    if (fs.existsSync(m.path)) {
      mediaMap.set(m.key, m.path);
      activeCanaries.push({ name: m.name, mediaKey: m.key, extraFrames: m.extraFrames, keysScript: m.keysScript });
    }
  }

  const server = await startStaticServer(mediaMap);
  const browser = await launchHeadlessBrowser();
  const results = [];
  try {
    // Verify built-in demos on N64, GBA, GBC, DOL render cleanly with zero console errors in Chromium
    for (const cid of ['nus001', 'agb001', 'cgb001', 'dol001']) {
      const tab = await openTab(browser.port, `http://127.0.0.1:${server.port}/${cid}.html`);
      try {
        const info = await tab.cdp.eval(`(async () => {
          for (let i = 0; i < 80; i++) {
            if (window.__gui2 && window.__nostalgiaStudio) break;
            await new Promise(r => setTimeout(r, 50));
          }
          await new Promise(r => setTimeout(r, 250));
          return { backend: window.__gui2 ? window.__gui2.backend() : 'none', gui: window.__gui2 ? window.__gui2.guiCount() : 0 };
        })()`);
        const shot = await capturePagePng(tab.cdp);
        const edge = computeSobelEdgeEnergy(shot.rgba, shot.width, shot.height);
        const errs = [...tab.cdp.consoleErrors];
        const passed = errs.length === 0 && info.gui > 0 && edge > 3.0;
        results.push({ name: `Studio:${cid}`, passed, failures: passed ? [] : [`errs=${errs.length}`, `gui=${info.gui}`, `edge=${edge.toFixed(1)}`] });
        console.log(`[${passed ? 'PASS' : 'FAIL'}] Visual Studio:${cid.padEnd(14)} backend=${info.backend} gui=${info.gui} edge=${edge.toFixed(1)} errs=${errs.length}`);
      } finally {
        await tab.close();
      }
    }

    for (const c of activeCanaries) {
      results.push(await runPs1VisualCanary(browser.port, server.port, c));
    }
  } finally {
    browser.close();
    await server.close();
  }
  return { passed: results.every(r => r.passed), results };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const res = await runVisualGauntlet();
  if (!res.passed) process.exit(1);
}
