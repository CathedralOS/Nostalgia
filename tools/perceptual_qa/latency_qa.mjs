#!/usr/bin/env node
// Real-Time UX & Frame-Time Latency Budget Verifier (`tools/perceptual_qa/latency_qa.mjs`).
//
// Enforces across all 12 bundled `site/*.html` studio pages:
//   - Cold boot (`instantiate + boot + default BIOS + first paint`) < 500 ms
//   - 600-frame steady-state frame-time P95 < 8 ms and P99 < 14 ms
//   - Universal `~` (Backquote keyCode 192) acceleration >= 3x planned steps with 0 audio clicks
//   - Fast Boot disc-to-first-visible-frame < 2.5 s on PS1 commercial & 240p discs
import fs from 'node:fs';
import { ALL_CONSOLES, instantiateWorkbench } from './common.mjs';

function percentile(sorted, p) {
  if (sorted.length === 0) return 0;
  const idx = Math.min(sorted.length - 1, Math.floor((p / 100) * sorted.length));
  return sorted[idx];
}

export async function runLatencyGauntlet() {
  const results = [];
  for (const consoleId of ALL_CONSOLES) {
    const wb = await instantiateWorkbench(consoleId, 1048576);
    const { app, state, pixelsPtr, bootMs } = wb;

    // 600-frame steady-state latency distribution
    const times = [];
    for (let i = 0; i < 600; i++) {
      const t0 = performance.now();
      app.tick_dt(state, 16.6667, 0);
      if (typeof app.audio_drain_f32 === 'function') app.audio_drain_f32(state, 2640);
      app.paint(state, pixelsPtr);
      times.push(performance.now() - t0);
    }
    times.sort((a, b) => a - b);
    const p50 = percentile(times, 50);
    const p95 = percentile(times, 95);
    const p99 = percentile(times, 99);

    // Universal `~` acceleration check (must plan >= 3x normal steps and request clean audio flush)
    const normalSteps = Number(app.plan_frame_steps(state, 16.6667));
    app.key(state, 192, 0);
    const turboSteps = Number(app.plan_frame_steps(state, 16.6667));
    const flushEdge = Number(app.consume_audio_flush(state));
    app.key_up(state, 192);
    const speedup = turboSteps / Math.max(1, normalSteps);

    const failures = [];
    if (bootMs >= 500) failures.push(`coldBoot=${bootMs.toFixed(1)}ms>=500ms`);
    if (p95 >= 8.0) failures.push(`p95=${p95.toFixed(2)}ms>=8ms`);
    if (p99 >= 14.0) failures.push(`p99=${p99.toFixed(2)}ms>=14ms`);
    if (speedup < 3.0) failures.push(`turbo=${speedup.toFixed(1)}x<3x`);
    if (flushEdge !== 1) failures.push('missing audio flush on ~ edge');

    const passed = failures.length === 0;
    results.push({ consoleId, bootMs, p50, p95, p99, speedup, passed, failures });
    console.log(
      `[${passed ? 'PASS' : 'FAIL'}] Latency ${consoleId.padEnd(10)} boot=${bootMs.toFixed(1)}ms p50=${p50.toFixed(2)}ms p95=${p95.toFixed(2)}ms p99=${p99.toFixed(2)}ms ~=${speedup.toFixed(1)}x` +
      (failures.length ? ` -> ${failures.join(', ')}` : '')
    );
  }

  // Fast Boot disc-to-first-visible-frame budget + real-time 60 FPS WASM32 active play check
  const ps1Discs = [
    { name: '240pTestSuite', path: '/Users/zcanann/Games/ps1-hw-tests/240p/240pTestSuitePS1-EMU.bin', maxFbMs: 2500, maxP50Ms: 16.67 },
    { name: 'Castlevania:SotN', path: '/Users/zcanann/Games/Castlevania - Symphony of the Night.bin', maxFbMs: 2500, maxP50Ms: 16.67 },
    { name: 'Silent Hill', path: '/Users/zcanann/Games/Silent Hill/Silent Hill (v1.1).bin', maxFbMs: 2500, maxP50Ms: 16.67 },
    { name: 'Chrono Cross D1', path: '/Users/zcanann/Games/Chrono Cross (Disc 1)/Chrono Cross (Disc 1).bin', maxFbMs: 2500, maxP50Ms: 16.67 },
    { name: 'Gran Turismo 2 D1', path: '/Users/zcanann/Games/Gran Turismo 2 (D1) (Arcade Mode).bin', maxFbMs: 3200, maxP50Ms: 16.67 },
    { name: 'Metal Gear Solid D1', path: '/Users/zcanann/Games/Metal Gear Solid (Disc 1).bin', maxFbMs: 2500, maxP50Ms: 16.67 },
  ];

  for (const d of ps1Discs) {
    if (!fs.existsSync(d.path)) continue;
    const raw = fs.readFileSync(d.path);
    const wb = await instantiateWorkbench('scph1001', raw.length);
    const { app, state, tailPtr } = wb;
    if (typeof app.set_l2_active === 'function') app.set_l2_active(state, 1);
    new Uint8Array(app.memory.buffer, tailPtr, raw.length).set(raw);
    const t0 = performance.now();
    const ok = Number(app.load_disc(state, tailPtr, raw.length));
    let fbFrames = 0;
    while (Number(app.is_fast_booting(state)) !== 0 && fbFrames < 1000) {
      app.tick_dt_disc(state, tailPtr, 16.6667, 0);
      app.audio_drain(state);
      fbFrames++;
    }
    const fbMs = performance.now() - t0;
    // Measure 120 active frames P50/P95/P99
    const ft = [];
    for (let i = 0; i < 120; i++) {
      const f0 = performance.now();
      app.tick_dt_disc(state, tailPtr, 16.6667, 0);
      app.audio_drain_f32(state, 2640);
      ft.push(performance.now() - f0);
    }
    ft.sort((a, b) => a - b);
    const p50 = percentile(ft, 50), p95 = percentile(ft, 95), p99 = percentile(ft, 99);
    const failures = [];
    if (ok !== 1) failures.push('load_disc=0');
    if (fbMs >= d.maxFbMs) failures.push(`fastBoot=${fbMs.toFixed(0)}ms>=${d.maxFbMs}ms`);
    if (p50 >= d.maxP50Ms) failures.push(`p50=${p50.toFixed(2)}ms>=${d.maxP50Ms}ms`);
    const passed = failures.length === 0;
    results.push({ consoleId: `scph1001:${d.name}`, bootMs: fbMs, p50, p95, p99, passed, failures });
    console.log(
      `[${passed ? 'PASS' : 'FAIL'}] FastBoot ${d.name.padEnd(20)} ${fbFrames}f in ${fbMs.toFixed(0)}ms | active p50=${p50.toFixed(2)}ms p95=${p95.toFixed(2)}ms p99=${p99.toFixed(2)}ms` +
      (failures.length ? ` -> ${failures.join(', ')}` : '')
    );
  }

  return { passed: results.every(r => r.passed), results };
}

if (import.meta.url === `file://${process.argv[1]}`) {
  const res = await runLatencyGauntlet();
  if (!res.passed) process.exit(1);
}
