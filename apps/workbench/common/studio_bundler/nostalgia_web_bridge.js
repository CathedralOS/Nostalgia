// Standardized cross-console Nostalgia browser host bridge (shared by all 12 studio pages).
// Provides:
//   1. Automatic `pagehide` / `visibilitychange` IndexedDB save-RAM flush (`sram:<hash>`).
//   2. Multi-slot Quick Savestate persistence (`F1`-`F4` slot select, `F5` save / `F9` load).
//   3. Same-origin `?rom=<url>` auto-loader (zero file-upload prompts for local dev & verification).
//   4. Feature-detected 2D Studio Diagram renderer (`app.studio_diagram`) & WebHID Steam Controller
//      receiver bridge (`app.steam_status` / `app.steam_input`) for handheld workbenches.
//   5. `window.__nostalgiaStudio` diagnostic & save import/export API.
function createNostalgiaWebBridge(app, state, host) {
  let lastFlushedHash = 0;
  const keyDec = new TextDecoder();

  function currentRomHash() {
    return typeof app.rom_id_hash === 'function' ? Number(app.rom_id_hash(state)) : 0;
  }

  function qsKey(slot) {
    if (slot && typeof app.set_save_slot === 'function') app.set_save_slot(state, Number(slot));
    if (typeof app.format_qs_key === 'function' && typeof app.qs_key_ptr === 'function') {
      const len = Number(app.format_qs_key(state));
      if (len > 0) return keyDec.decode(new Uint8Array(app.memory.buffer, Number(app.qs_key_ptr(state)), len));
    }
    return 'qs:' + currentRomHash();
  }

  function flushSaveRam() {
    if (!host || !host.idbPut) return Promise.resolve(false);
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
    if (!host || !host.idbPut) return false;
    if (typeof app.save_state !== 'function' || typeof app.state_buf_ptr !== 'function') return false;
    const n = Number(app.save_state(state));
    if (n <= 0) return false;
    const snap = new Uint8Array(app.memory.buffer, Number(app.state_buf_ptr(state)), n).slice();
    const ok = await host.idbPut(qsKey(slot), snap);
    if (typeof app.host_notify === 'function') app.host_notify(state, 5, ok ? 1 : 0);
    return !!ok;
  }

  async function quickLoad(slot) {
    if (!host || !host.idbGet) return false;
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

  async function loadRomFromUrl(url, skipSram) {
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
    if (ok && !skipSram && host && host.restoreSram) await host.restoreSram();
    return ok !== 0;
  }

  // --- Feature-detected 2D Studio Diagram renderer (used when `app.studio_diagram` is exported) ---
  const hasDiagram = typeof app.studio_diagram === 'function';
  const decoder = hasDiagram ? new TextDecoder() : null;
  const palette = hasDiagram ? new Map() : null;
  const surface = hasDiagram ? document.createElement('canvas') : null;
  const context = hasDiagram ? surface.getContext('2d', { alpha: false }) : null;
  const paths = hasDiagram ? new Map() : null;
  let boardAddress = 0, boardImage = null;

  function paintBoard(plot, grid, x, y, w, h) {
    const left = Math.round(grid.a * x + grid.e), top = Math.round(grid.d * y + grid.f);
    const cols = Math.round(grid.a * (x + w) + grid.e) - left;
    const rows = Math.round(grid.d * (y + h) + grid.f) - top;
    if (cols <= 16 || rows <= 16 || cols * rows > 16777216) return;
    if (!app.studio_board_pixels(state, boardAddress, cols, rows)) return;
    if (!boardImage || boardImage.data.buffer !== app.memory.buffer ||
        boardImage.width !== cols || boardImage.height !== rows) {
      const rgba = new Uint8ClampedArray(app.memory.buffer, boardAddress, cols * rows * 4);
      boardImage = new ImageData(rgba, cols, rows);
    }
    plot.putImageData(boardImage, left, top);
  }

  function outline(index, key) {
    if (paths.has(key)) return paths.get(key);
    const packet = app.studio_outline(state, index);
    const edges = new Int32Array(app.memory.buffer, Number(packet >> 32n), Number(packet & 0xffffffffn) * 4);
    const path = new Path2D();
    for (let i = 0; i < edges.length; i += 4) {
      if (!i || edges[i] !== edges[i - 2] || edges[i + 1] !== edges[i - 1])
        path.moveTo(edges[i] / 64, edges[i + 1] / 64);
      path.lineTo(edges[i + 2] / 64, edges[i + 3] / 64);
    }
    if (paths.size >= 1024) paths.delete(paths.keys().next().value);
    paths.set(key, path);
    return path;
  }

  function replayDiagram(plot, packet) {
    const address = Number(packet >> 32n), count = Number(packet & 0xffffffffn);
    // Grow before creating typed views; Wasm memory growth detaches them.
    if (!boardAddress) {
      const words = new Int32Array(app.memory.buffer, address, count * 20);
      for (let index = 0; index < words.length; index += 20) {
        if (words[index] === 5) { boardAddress = app.memory.grow(1024) * 65536; break; }
      }
    }
    const memory = app.memory.buffer;
    const data = new Int32Array(memory, address, count * 20);
    const bytes = new Uint8Array(memory, address, count * 80);
    const grid = plot.getTransform();

    for (let i = 0; i < data.length; i += 20) {
      const kind = data[i], x = data[i + 1], y = data[i + 2], w = data[i + 3], h = data[i + 4], size = data[i + 5];
      if (kind === 5) {
        if (boardAddress) paintBoard(plot, grid, x, y, w, h);
        continue;
      }
      const color = data[i + 6] >>> 0;
      if (!palette.has(color)) palette.set(color, '#' + color.toString(16).padStart(8, '0'));
      plot.fillStyle = palette.get(color);
      if (!kind) {
        if (!size) plot.fillRect(x, y, w, h);
        else {
          plot.beginPath();
          plot.roundRect(x, y, w, h, size);
          plot.fill();
        }
        continue;
      }
      const offset = i * 4 + 32;
      const text = decoder.decode(bytes.subarray(offset, offset + data[i + 7]));
      const path = outline(i / 20, [kind, size, w, h, text].join('/'));
      plot.save();
      if (data[i + 7]) {
        plot.setTransform(grid.a, 0, 0, grid.d, Math.round(grid.e + x * grid.a), Math.round(grid.f + y * grid.d));
      } else plot.translate(x, y);
      if (w) {
        plot.beginPath();
        plot.rect(0, 0, w, h);
        plot.clip();
      }
      plot.fill(path);
      plot.restore();
    }
  }

  function diagram(width, height, logicalWidth, logicalHeight, dirty) {
    if (!hasDiagram) return null;
    const packet = app.studio_diagram(state);
    if (!packet) return null;
    if (dirty || surface.width !== width || surface.height !== height) {
      if (surface.width !== width) surface.width = width;
      if (surface.height !== height) surface.height = height;
      context.setTransform(width / logicalWidth, 0, 0, height / logicalHeight, 0, 0);
      context.fillStyle = '#080f1b';
      context.fillRect(0, 0, logicalWidth, logicalHeight);
      replayDiagram(context, packet);
    }
    return surface;
  }

  function uploadGpu(device, texture, image, redraw) {
    if (redraw && image) device.queue.copyExternalImageToTexture({ source: image }, { texture }, [image.width, image.height]);
  }

  function uploadGl(gl, texture, image, redraw) {
    if (!redraw || !image) return;
    gl.activeTexture(gl.TEXTURE8);
    gl.bindTexture(gl.TEXTURE_2D, texture);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, 1);
    gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, gl.RGBA, gl.UNSIGNED_BYTE, image);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, 0);
  }

  // --- Feature-detected WebHID Steam Controller bridge (used when `app.steam_status` is exported) ---
  const hasSteam = typeof app.steam_status === 'function' && typeof app.steam_input === 'function';
  const steamProducts = [0x1302, 0x1303, 0x1304, 0x1305];
  const steamFilters = steamProducts.map(function (productId) {
    return { vendorId: 0x28de, productId: productId, usagePage: 0xff00, usage: 1 };
  });
  const directKey = 'nostalgia.agb001.steamHid';
  const slots = new Set();
  let liveSlot = null, report = null, receivedAt = 0, connection = 0;
  let opening = false, directEnabled = false;

  function steamStatus(value) {
    if (hasSteam && value !== connection) {
      connection = value;
      app.steam_status(state, value);
    }
  }
  function steamSlot(device) {
    return device.vendorId === 0x28de && steamProducts.includes(device.productId) &&
      device.collections.some(function (group) { return group.usagePage === 0xff00 && group.usage === 1; });
  }
  function steamReport(ev) {
    const device = ev.device, reportId = ev.reportId, data = ev.data;
    if ((reportId !== 0x42 && reportId !== 0x45) || data.byteLength < 17 ||
        !slots.has(device) || !document.hasFocus()) return;
    const now = performance.now();
    if (liveSlot && liveSlot !== device && now - receivedAt < 500) return;
    liveSlot = device;
    report = data;
    receivedAt = now;
  }
  function clearSteamReport() {
    if (!liveSlot) return;
    liveSlot = report = null;
    if (typeof app.set_gamepad_raw === 'function') app.set_gamepad_raw(state, 0, 0, 0, 0, 0, 0, 0, 0);
    if (slots.size) steamStatus(2);
    else steamStatus(1);
  }
  function closeSteamSlot(device) {
    if (!slots.delete(device)) return;
    device.removeEventListener('inputreport', steamReport);
    if (liveSlot === device) clearSteamReport();
    if (device.opened) device.close().catch(function () {});
    if (!slots.size) steamStatus(1);
  }
  function disconnectSteam() {
    directEnabled = false;
    try { localStorage.removeItem(directKey); } catch (_) {}
    for (const device of slots) closeSteamSlot(device);
    steamStatus(1);
  }
  async function openSteamSlots(devices) {
    await Promise.all(devices.filter(steamSlot).map(async function (device) {
      if (slots.has(device)) return;
      try {
        if (!device.opened) await device.open();
        if (!directEnabled) { await device.close(); return; }
        slots.add(device);
        device.addEventListener('inputreport', steamReport);
      } catch (_) {}
    }));
    if (!directEnabled) return;
    if (slots.size) {
      try { localStorage.setItem(directKey, '1'); } catch (_) {}
      if (!liveSlot) steamStatus(2);
    } else steamStatus(devices.length ? 4 : 1);
  }
  async function connectSteam() {
    if (opening || !navigator.hid) return;
    opening = true;
    steamStatus(6);
    try {
      const devices = await navigator.hid.requestDevice({ filters: steamFilters });
      if (!devices.length) { steamStatus(slots.size ? 2 : 1); return; }
      directEnabled = true;
      await openSteamSlots(devices);
    } catch (error) {
      steamStatus(error.name === 'NotFoundError' ? 1 : 4);
    } finally { opening = false; }
  }
  if (hasSteam) {
    if (!navigator.hid || (window !== window.top && !document.documentElement.classList.contains('in-catalog'))) {
      steamStatus(5);
    } else {
      steamStatus(1);
      try { directEnabled = localStorage.getItem(directKey) === '1'; } catch (_) {}
      const resume = async function () {
        if (!directEnabled) return;
        try {
          const devices = await navigator.hid.getDevices();
          if (directEnabled) await openSteamSlots(devices);
        } catch (_) { steamStatus(4); }
      };
      navigator.hid.addEventListener('connect', function (ev) {
        if (directEnabled && steamSlot(ev.device)) openSteamSlots([ev.device]);
      });
      navigator.hid.addEventListener('disconnect', function (ev) { closeSteamSlot(ev.device); });
      window.addEventListener('pagehide', function () { for (const device of slots) closeSteamSlot(device); });
      window.addEventListener('pageshow', function (ev) { if (ev.persisted) resume(); });
      resume();
    }
    window.addEventListener('blur', clearSteamReport);
  }

  function poll() {
    if (!hasSteam) return false;
    if (report && performance.now() - receivedAt >= 500) clearSteamReport();
    if (!report) return false;
    steamStatus(3);
    app.steam_input(state, report.getUint32(1, true), report.getUint32(5, true),
      report.getUint32(9, true), report.getUint32(13, true));
    return true;
  }

  function action(code) {
    if (code === 17 && hasSteam) {
      if (slots.size) disconnectSteam();
      else connectSteam();
    } else if (code === 18) {
      const intent = new URL('https://twitter.com/intent/tweet');
      const link = new URL('https://cathedralos.github.io/Nostalgia/agb001.html?card=2');
      if (typeof app.workbench_open === 'function' && app.workbench_open(state)) link.hash = 'workbench';
      intent.searchParams.set('url', link.href);
      window.open(intent.href, '_blank', 'noopener,noreferrer');
    }
  }

  window.addEventListener('pagehide', function () { flushSaveRam(); });
  document.addEventListener('visibilitychange', function () {
    if (document.visibilityState === 'hidden') flushSaveRam();
  });

  const api = {
    romHash: currentRomHash,
    activeSlot: function () { return typeof app.active_save_slot === 'function' ? Number(app.active_save_slot(state)) : 1; },
    setSlot: function (s) { return typeof app.set_save_slot === 'function' ? Number(app.set_save_slot(state, Number(s) || 1)) : 1; },
    qsKey: qsKey,
    flushSaveRam: flushSaveRam,
    restoreSaveRam: function () { return host && host.restoreSram ? host.restoreSram() : Promise.resolve(); },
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
    diagram: diagram,
    uploadGpu: uploadGpu,
    uploadGl: uploadGl,
    poll: poll,
    action: action,
    l2Info: function () {
      return {
        kind: typeof app.l2_kind === 'function' ? Number(app.l2_kind(state)) : 0,
        scale: typeof app.l2_scale === 'function' ? Number(app.l2_scale(state)) : 0,
        ready: typeof app.l2_ready === 'function' ? Number(app.l2_ready(state)) : 0,
        cmdWords: typeof app.l2_cmd_words === 'function' ? Number(app.l2_cmd_words(state)) : 0
      };
    },
    targetFpsX100: function () {
      return typeof app.target_fps_x100 === 'function' ? Number(app.target_fps_x100(state)) : 5994;
    },
    isFastForward: function () {
      return window.__gui2 && typeof window.__gui2.isFastForward === 'function' ? window.__gui2.isFastForward() : false;
    },
    setFastForward: function (on) {
      if (window.__gui2 && typeof window.__gui2.setFastForward === 'function') window.__gui2.setFastForward(on);
    },
    app: app,
    state: state
  };
  window.__nostalgiaStudio = api;

  try {
    const params = new URLSearchParams(location.search || '');
    const scaleParam = Number(params.get('scale') || 0);
    if (scaleParam > 0 && typeof app.set_render_scale === 'function') app.set_render_scale(state, scaleParam);
    const romParam = params.get('rom');
    const auditParam = params.get('audit');
    if (romParam) {
      loadRomFromUrl(romParam, !!auditParam).then(function (ok) {
        if (!ok || !auditParam || typeof app.set_audit_script !== 'function' || typeof app.audit_buf_ptr !== 'function') return;
        if (scaleParam > 0 && typeof app.set_render_scale === 'function') app.set_render_scale(state, scaleParam);
        const enc = new TextEncoder().encode(auditParam).subarray(0, 511);
        new Uint8Array(app.memory.buffer, Number(app.audit_buf_ptr(state)), enc.length).set(enc);
        app.set_audit_script(state, enc.length);
        let errCount = 0, settle = 0, ticks = 0;
        window.addEventListener('error', function () { errCount++; });
        window.addEventListener('unhandledrejection', function () { errCount++; });
        (function pump() {
          if (typeof app.audit_done === 'function' && Number(app.audit_done(state))) {
            if (host && host.renderFrame) host.renderFrame();
            if (++settle >= 2) {
              const rlen = typeof app.audit_report_len === 'function' ? Number(app.audit_report_len(state)) : 0;
              const rep = rlen > 0 ? keyDec.decode(new Uint8Array(app.memory.buffer, Number(app.audit_report_ptr(state)), rlen)) : '';
              fetch('/audit_done', { method: 'POST', body: rep + ' errs=' + errCount + ' ticks=' + ticks }).catch(function () {});
              return;
            }
          } else {
            ticks++;
            if (host && host.renderFrame) host.renderFrame();
          }
          setTimeout(pump, 16);
        })();
      }).catch(function (e) { console.warn('?rom autoload failed:', e); });
    }
  } catch (_) {}

  return api;
}
let nostalgiaWebBridge;
