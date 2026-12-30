// Standardized cross-console Nostalgia browser host bridge (shared by all 12 studio pages).
// Provides:
//   1. Automatic `pagehide` / `visibilitychange` IndexedDB save-RAM flush (`sram:<hash>`).
//   2. Multi-slot Quick Savestate persistence (`F1`-`F4` slot select, `F5` save / `F9` load).
//   3. Same-origin `?rom=<url>` auto-loader (zero file-upload prompts for local dev & verification).
//   4. `window.__nostalgiaStudio` diagnostic & save import/export API.
function createNostalgiaWebBridge(app, state, host) {
  let activeSlot = 1;
  let lastFlushedHash = 0;

  function currentRomHash() {
    return typeof app.rom_id_hash === 'function' ? (Number(app.rom_id_hash(state)) >>> 0) : 0;
  }

  function qsKey(slot) {
    const h = currentRomHash();
    const s = slot || activeSlot;
    return s === 1 ? ('qs:' + h) : ('qs:' + h + ':s' + s);
  }

  function flushSaveRam() {
    if (typeof app.save_ram_ptr !== 'function' || typeof app.save_ram_len !== 'function') return Promise.resolve(false);
    const h = currentRomHash();
    if (!h) return Promise.resolve(false);
    const n = Number(app.save_ram_len(state));
    if (n <= 0) return Promise.resolve(false);
    const bytes = new Uint8Array(app.memory.buffer, Number(app.save_ram_ptr(state)), n).slice();
    let nonZero = false;
    for (let i = 0; i < bytes.length; i++) { if (bytes[i] !== 0) { nonZero = true; break; } }
    if (!nonZero && lastFlushedHash !== h) return Promise.resolve(false);
    lastFlushedHash = h;
    return host.idbPut('sram:' + h, bytes);
  }

  async function quickSave(slot) {
    if (typeof app.save_state !== 'function' || typeof app.state_buf_ptr !== 'function') return false;
    const n = Number(app.save_state(state));
    if (n <= 0) return false;
    const snap = new Uint8Array(app.memory.buffer, Number(app.state_buf_ptr(state)), n).slice();
    const ok = await host.idbPut(qsKey(slot), snap);
    if (typeof app.host_notify === 'function') app.host_notify(state, 5, ok ? 1 : 0);
    return !!ok;
  }

  async function quickLoad(slot) {
    if (typeof app.load_state !== 'function' || typeof app.state_buf_ptr !== 'function') return false;
    const snap = await host.idbGet(qsKey(slot));
    let ok = 0;
    const cap = typeof app.state_buf_cap === 'function' ? Number(app.state_buf_cap(state)) : snap ? snap.length : 0;
    if (snap && snap.length > 0 && snap.length <= cap) {
      new Uint8Array(app.memory.buffer, Number(app.state_buf_ptr(state)), snap.length).set(snap);
      ok = Number(app.load_state(state, snap.length));
    }
    if (typeof app.host_notify === 'function') app.host_notify(state, 6, ok);
    return ok !== 0;
  }

  async function loadRomFromUrl(url) {
    if (!url || typeof app.rom_buf_ptr !== 'function' || typeof app.load_rom !== 'function') return false;
    const resolved = new URL(url, location.href);
    if (resolved.origin !== location.origin) return false;
    const resp = await fetch(resolved.href);
    if (!resp.ok) return false;
    const buf = new Uint8Array(await resp.arrayBuffer());
    const cap = Number(app.rom_buf_cap(state));
    if (buf.length <= 0 || buf.length > cap) return false;
    new Uint8Array(app.memory.buffer, Number(app.rom_buf_ptr(state)), buf.length).set(buf);
    const ok = Number(app.load_rom(state, buf.length));
    if (typeof app.host_notify === 'function') app.host_notify(state, 1, ok);
    if (ok && host.restoreSram) await host.restoreSram();
    return ok !== 0;
  }

  window.addEventListener('pagehide', function () { flushSaveRam(); });
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') flushSaveRam();
  });
  window.addEventListener('keydown', function (ev) {
    if (ev.key === 'F1' || ev.key === 'F2' || ev.key === 'F3' || ev.key === 'F4') {
      activeSlot = Number(ev.key.slice(1));
      ev.preventDefault();
    }
  });

  const api = {
    romHash: currentRomHash,
    activeSlot: function () { return activeSlot; },
    setSlot: function (s) { activeSlot = Math.max(1, Math.min(4, Number(s) || 1)); return activeSlot; },
    qsKey: qsKey,
    flushSaveRam: flushSaveRam,
    restoreSaveRam: function () { return host.restoreSram ? host.restoreSram() : Promise.resolve(); },
    readSaveBytes: function (n) {
      if (typeof app.save_ram_ptr !== 'function') return new Uint8Array(0);
      const len = Math.min(Number(app.save_ram_len(state)), n || 2048);
      return new Uint8Array(app.memory.buffer, Number(app.save_ram_ptr(state)), len).slice();
    },
    writeSaveBytes: async function (arr) {
      if (typeof app.save_ram_ptr !== 'function' || typeof app.load_save_ram !== 'function') return false;
      const cap = Number(app.save_ram_len(state));
      const n = Math.min(arr.length, cap);
      new Uint8Array(app.memory.buffer, Number(app.save_ram_ptr(state)), n).set(arr.subarray(0, n));
      const ok = Number(app.load_save_ram(state, n)) !== 0;
      if (ok) await flushSaveRam();
      return ok;
    },
    quickSave: quickSave,
    quickLoad: quickLoad,
    loadRomFromUrl: loadRomFromUrl,
    l2Info: function () {
      return {
        kind: typeof app.l2_kind === 'function' ? Number(app.l2_kind(state)) : 0,
        scale: typeof app.l2_scale === 'function' ? Number(app.l2_scale(state)) : 0,
        ready: typeof app.l2_ready === 'function' ? Number(app.l2_ready(state)) : 0,
        cmdWords: typeof app.l2_cmd_words === 'function' ? Number(app.l2_cmd_words(state)) : 0
      };
    }
  };
  window.__nostalgiaStudio = api;

  try {
    const params = new URLSearchParams(location.search || '');
    const romParam = params.get('rom');
    if (romParam) { loadRomFromUrl(romParam).catch(function (e) { console.warn('?rom autoload failed:', e); }); }
  } catch (_) {}

  return api;
}
let nostalgiaWebBridge;
