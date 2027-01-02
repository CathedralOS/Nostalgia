// Browser side of the optional needs_tick ABI. Omega decides whether work
// remains. Only the browser can request vsync or observe tab visibility.
function createFrameDemand(exports) {
  const app = Object.assign(Object.create(null), exports);
  let requested = null, startFrame, pending = true, parked = true;
  let stepTime = 0;
  let pad = false, refresh = true, audio, flush, asleep = false;

  function schedule() {
    if (startFrame && !document.hidden && requested === null) {
      requested = requestAnimationFrame(startFrame);
    }
  }
  function wake() {
    pending = true;
    schedule();
  }
  function pauseAudio() {
    const context = audio();
    if (!context || asleep || context.state === 'closed') return;
    // Track the requested state. The browser may still report the old
    // state until earlier resume/suspend requests complete.
    asleep = true;
    flush();
    context.suspend().catch(() => { asleep = false; });
  }
  function visibility() {
    parked = true;
    if (document.hidden) {
      if (requested !== null) cancelAnimationFrame(requested);
      requested = null;
      pauseAudio();
    } else {
      refresh = true;
      wake();
    }
  }

  // Bind wakeups to completed host calls. This covers new canvases after
  // device loss, late IndexedDB reads and async GPU pipeline creation.
  for (const name of [
    'button', 'motion', 'scroll', 'cancel', 'key', 'key_char', 'key_up',
    'resize', 'set_dpr', 'set_route_hash', 'set_drop_hover', 'host_notify',
    'load_bios', 'load_rom', 'load_disc', 'swap_disc', 'load_save_ram',
    'load_state', 'load_keymap', 'set_save_slot', 'set_audit_script',
    'set_render_scale', 'set_l2_active', 'gpu_set_active', 'steam_input', 'steam_status'
  ]) {
    const call = exports[name];
    if (typeof call !== 'function') continue;
    app[name] = (...args) => {
      const result = call(...args);
      wake();
      return result;
    };
  }
  if (exports.set_gamepad_connected) {
    app.set_gamepad_connected = (state, connected) => {
      pad = !!connected;
      exports.set_gamepad_connected(state, connected);
    };
  }
  if (exports.audio_drain_f32) {
    app.audio_drain_f32 = (state, filled) => {
      const count = exports.audio_drain_f32(state, filled);
      if (count && asleep && !document.hidden) {
        asleep = false;
        audio().resume().catch(() => {});
      }
      return count;
    };
  }

  return {
    app,
    get suspended() { return asleep; },
    elapsed(dt) {
      if (!parked) return dt;
      stepTime = 0;
      return Math.min(dt, 1000 / 60);
    },
    // On faster displays some refreshes have no timed step. Carry those
    // intervals into the next UI tick without changing the simulation plan.
    stepInterval(steps, dt) {
      stepTime = Math.min(50, stepTime + dt);
      if (!steps) return 0;
      const ms = steps > 1 ? 16.6667 : Math.max(0.5, stepTime);
      stepTime = 0;
      return ms;
    },
    present(mask, state, steps) {
      return refresh || mask !== 0 || (steps > 0 && (app.needs_tick(state) & 2) !== 0);
    },
    start(state, frame, pollPad, linked, audioContext, flushAudio, motion) {
      audio = audioContext;
      flush = flushAudio;
      startFrame = now => {
        requested = null;
        if (document.hidden) return;
        // Gamepad buttons have no DOM change event. Keep polling a connected
        // pad at display cadence without touching the clock or renderer.
        pollPad();
        if (pending || !parked || app.needs_tick(state)) {
          pending = false;
          frame(now);
          refresh = false;
          parked = !pending && !linked() && !app.needs_tick(state);
          if (parked) pauseAudio();
        }
        if (!parked || pad) schedule();
      };
      window.addEventListener('gamepadconnected', wake);
      window.addEventListener('gamepaddisconnected', wake);
      window.addEventListener('pageshow', visibility);
      document.addEventListener('visibilitychange', visibility);
      if (motion && motion.addEventListener) motion.addEventListener('change', wake);
      schedule();
    }
  };
}
