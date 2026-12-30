// AGB-001 browser services for the shared Gui host. The Omega workbench
// supplies the complete geometry, lettering, control map and hit regions.
function createHandheldBridge(app,state) {
  const decoder = new TextDecoder(), palette = new Map();
  const surface = document.createElement('canvas');
  const context = surface.getContext('2d',{alpha:false});
  let boardAddress = 0, boardImage = null;
  function paintBoard(plot,grid,x,y,w,h) {
    const left = Math.round(grid.a*x + grid.e), top = Math.round(grid.d*y + grid.f);
    const cols = Math.round(grid.a*(x+w) + grid.e) - left;
    const rows = Math.round(grid.d*(y+h) + grid.f) - top;
    if (cols <= 16 || rows <= 16 || cols*rows > 16777216) return;
    if (!app.studio_board_pixels(state,boardAddress,cols,rows)) return;
    if (!boardImage || boardImage.data.buffer !== app.memory.buffer ||
        boardImage.width !== cols || boardImage.height !== rows) {
      const rgba = new Uint8ClampedArray(app.memory.buffer,boardAddress,cols*rows*4);
      boardImage = new ImageData(rgba,cols,rows);
    }
    plot.putImageData(boardImage,left,top);
  }
  const paths = new Map();
  function outline(index,key) {
    if (paths.has(key)) return paths.get(key);
    const packet = app.studio_outline(state,index);
    const edges = new Int32Array(app.memory.buffer,Number(packet>>32n),Number(packet&0xffffffffn)*4);
    const path = new Path2D();
    for (let i=0; i<edges.length; i+=4) {
      if (!i || edges[i] !== edges[i-2] || edges[i+1] !== edges[i-1])
        path.moveTo(edges[i]/64,edges[i+1]/64);
      path.lineTo(edges[i+2]/64,edges[i+3]/64);
    }
    if (paths.size >= 1024) paths.delete(paths.keys().next().value);
    paths.set(key,path);
    return path;
  }
  function replay(plot,packet) {
    const address = Number(packet >> 32n), count = Number(packet & 0xffffffffn);
    // Grow before creating the typed views. Wasm growth detaches them.
    if (!boardAddress) {
      const words = new Int32Array(app.memory.buffer,address,count*20);
      for (let index=0; index<words.length; index+=20) {
        if (words[index]===5) { boardAddress=app.memory.grow(1024)*65536; break; }
      }
    }
    const memory = app.memory.buffer;
    const data = new Int32Array(memory, address, count * 20);
    const bytes = new Uint8Array(memory, address, count * 80);
    const grid = plot.getTransform();

    for (let i=0; i<data.length; i+=20) {
      const kind=data[i], x=data[i+1], y=data[i+2], w=data[i+3], h=data[i+4], size=data[i+5];

      if (kind === 5) {
        if (boardAddress) paintBoard(plot,grid,x,y,w,h);
        continue;
      }
      const color = data[i+6] >>> 0;
      if (!palette.has(color)) palette.set(color,'#'+color.toString(16).padStart(8,'0'));
      plot.fillStyle = palette.get(color);
      if (!kind) {
        if (!size) plot.fillRect(x,y,w,h);
        else {
          plot.beginPath();
          plot.roundRect(x,y,w,h,size);
          plot.fill();
        }
        continue;
      }
      const offset=i*4+32;
      const text=decoder.decode(bytes.subarray(offset,offset+data[i+7]));
      const path=outline(i/20,[kind,size,w,h,text].join('/'));
      plot.save();
      // Align the run as a whole. Keep Scribe's subpixel glyph spacing.
      if (data[i+7]) {
        plot.setTransform(grid.a,0,0,grid.d,Math.round(grid.e+x*grid.a),Math.round(grid.f+y*grid.d));
      } else plot.translate(x,y);
      if (w) {
        plot.beginPath();
        plot.rect(0,0,w,h);
        plot.clip();
      }
      plot.fill(path);
      plot.restore();
    }
  }

  function diagram(width,height,logicalWidth,logicalHeight,dirty) {
    const packet = app.studio_diagram(state);
    if (!packet) return null;
    if (dirty || surface.width!==width || surface.height!==height) {
      if (surface.width!==width) surface.width=width;
      if (surface.height!==height) surface.height=height;
      context.setTransform(width/logicalWidth,0,0,height/logicalHeight,0,0);
      context.fillStyle='#080f1b';
      context.fillRect(0,0,logicalWidth,logicalHeight);
      replay(context,packet);
    }
    return surface;
  }

  const steamProducts = [0x1302,0x1303,0x1304,0x1305];
  const steamFilters = steamProducts.map(productId => ({
    vendorId:0x28de, productId, usagePage:0xff00, usage:1
  }));
  const directKey = 'nostalgia.agb001.steamHid';
  const slots = new Set();
  let liveSlot = null, report = null, receivedAt = 0, connection = 0;
  let opening = false, directEnabled = false;
  function steamStatus(value) {
    if (value !== connection) {
      connection = value;
      app.steam_status(state,value);
    }
  }
  function steamSlot(device) {
    return device.vendorId === 0x28de && steamProducts.includes(device.productId) &&
      device.collections.some(group => group.usagePage === 0xff00 && group.usage === 1);
  }
  function steamReport({device,reportId,data}) {
    if ((reportId !== 0x42 && reportId !== 0x45) || data.byteLength < 17 ||
        !slots.has(device) || !document.hasFocus()) return;
    const now = performance.now();
    if (liveSlot && liveSlot !== device && now-receivedAt < 500) return;
    liveSlot = device;
    report = data;
    receivedAt = now;
  }
  function clearSteamReport() {
    if (!liveSlot) return;
    liveSlot = report = null;
    app.set_gamepad_raw(state,0,0,0,0,0,0,0,0);
    if (slots.size) steamStatus(2);
    else steamStatus(1);
  }
  function closeSteamSlot(device) {
    if (!slots.delete(device)) return;
    device.removeEventListener('inputreport',steamReport);
    if (liveSlot === device) clearSteamReport();
    if (device.opened) device.close().catch(()=>{});
    if (!slots.size) steamStatus(1);
  }
  function disconnectSteam() {
    directEnabled = false;
    try { localStorage.removeItem(directKey); } catch {}
    for (const device of slots) closeSteamSlot(device);
    steamStatus(1);
  }
  async function openSteamSlots(devices) {
    await Promise.all(devices.filter(steamSlot).map(async device => {
      if (slots.has(device)) return;
      try {
        if (!device.opened) await device.open();
        if (!directEnabled) { await device.close(); return; }
        slots.add(device);
        device.addEventListener('inputreport',steamReport);
      } catch { /* Some receiver slots can be busy. Try the others. */ }
    }));
    if (!directEnabled) return;
    if (slots.size) {
      try { localStorage.setItem(directKey,'1'); } catch {}
      if (!liveSlot) steamStatus(2);
    } else steamStatus(devices.length ? 4 : 1);
  }
  async function connectSteam() {
    if (opening || !navigator.hid) return;
    opening = true;
    steamStatus(6);
    try {
      const devices = await navigator.hid.requestDevice({filters:steamFilters});
      if (!devices.length) { steamStatus(slots.size ? 2 : 1); return; }
      directEnabled = true;
      await openSteamSlots(devices);
    } catch (error) {
      steamStatus(error.name === 'NotFoundError' ? 1 : 4);
    } finally { opening = false; }
  }
  function setupSteam() {
    if (!navigator.hid || (window !== window.top && !document.documentElement.classList.contains('in-catalog'))) {
      steamStatus(5);
      return;
    }
    steamStatus(1);
    try { directEnabled = localStorage.getItem(directKey) === '1'; } catch {}
    const resume = async () => {
      if (!directEnabled) return;
      try {
        const devices = await navigator.hid.getDevices();
        if (directEnabled) await openSteamSlots(devices);
      } catch { steamStatus(4); }
    };
    navigator.hid.addEventListener('connect',({device})=>{
      if (directEnabled && steamSlot(device)) openSteamSlots([device]);
    });
    navigator.hid.addEventListener('disconnect',({device})=>closeSteamSlot(device));
    window.addEventListener('pagehide',()=>{ for (const device of slots) closeSteamSlot(device); });
    window.addEventListener('pageshow',event=>{ if(event.persisted) resume(); });
    resume();
  }

  // The GUI host owns the swapchain and composites its controls above this
  // texture. Keep diagram backing pixels independent of the logical hit grid.
  function uploadGpu(device, texture, image, redraw) {
    if (redraw) device.queue.copyExternalImageToTexture({source:image},{texture},
      [image.width,image.height]);
  }
  function uploadGl(gl, texture, image, redraw) {
    if (!redraw) return;
    gl.activeTexture(gl.TEXTURE8);
    gl.bindTexture(gl.TEXTURE_2D,texture);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,1);
    gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA,gl.RGBA,gl.UNSIGNED_BYTE,image);
    gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL,0);
  }
  setupSteam();
  window.addEventListener('blur',clearSteamReport);
  function poll() {
    if (report && performance.now()-receivedAt>=500) clearSteamReport();
    if (!report) return false;
    steamStatus(3);
    app.steam_input(state,report.getUint32(1,true),report.getUint32(5,true),
      report.getUint32(9,true),report.getUint32(13,true));
    return true;
  }
  function action(code) {
    if (code===17) {
      if (slots.size) disconnectSteam();
      else connectSteam();
    } else if (code===18) {
      const intent=new URL('https://twitter.com/intent/tweet');
      const link=new URL('https://cathedralos.github.io/Nostalgia/agb001.html?card=2');
      if (app.workbench_open(state)) link.hash='workbench';
      intent.searchParams.set('url',link.href);
      window.open(intent.href,'_blank','noopener,noreferrer');
    }
  }
  return {diagram,poll,action,uploadGpu,uploadGl};
}
let handheldBridge;
