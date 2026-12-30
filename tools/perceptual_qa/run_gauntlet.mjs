#!/usr/bin/env node
// Unified Cross-Console Perceptual QA Gauntlet Runner (`tools/perceptual_qa/run_gauntlet.mjs`).
// Runs:
//   1. DSP Audio Health Analyzer (60/120/144 Hz rAF x NTSC/PAL + ~ turbo transitions)
//   2. Real-Time UX & Frame-Time Latency Budgets (all 12 workbenches + PS1 Fast Boot)
//   3. Pixel-to-Eye `<canvas>` Visual Fidelity Harness (WebGPU 4x + WebGL2 + SSIM + contact sheets)
import { runAudioGauntlet } from './audio_qa.mjs';
import { runLatencyGauntlet } from './latency_qa.mjs';
import { runVisualGauntlet } from './visual_qa.mjs';

console.log('=== 1. DSP Audio Health Analyzer ===');
const audio = await runAudioGauntlet();

console.log('\n=== 2. Real-Time UX & Frame-Time Latency Budgets ===');
const latency = await runLatencyGauntlet();

console.log('\n=== 3. Pixel-to-Eye <canvas> Visual Fidelity Harness ===');
const visual = await runVisualGauntlet();

console.log('\n=== PERCEPTUAL QA GAUNTLET SCORECARD ===');
console.log(`Audio DSP Health   : ${audio.passed ? 'PASS' : 'FAIL'} (${audio.results.filter(r => r.passed).length}/${audio.results.length})`);
console.log(`UX & Latency Budget: ${latency.passed ? 'PASS' : 'FAIL'} (${latency.results.filter(r => r.passed).length}/${latency.results.length})`);
console.log(`Visual <canvas> QA : ${visual.passed ? 'PASS' : 'FAIL'} (${visual.results.filter(r => r.passed).length}/${visual.results.length})`);

if (!audio.passed || !latency.passed || !visual.passed) {
  process.exit(1);
}
console.log('ALL PERCEPTUAL QA GAUNTLET GATES PASSED');
