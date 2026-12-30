// Shared helpers, zero-dependency PNG codec, and perceptual image metrics
// (SSIM, PSNR, Sobel high-frequency edge energy, box resampling, contact sheets)
// for Nostalgia's Cross-Console Perceptual QA Gauntlet.
import fs from 'node:fs';
import path from 'node:path';
import zlib from 'node:zlib';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
export const REPO_ROOT = path.resolve(__dirname, '../..');
export const SITE_DIR = path.join(REPO_ROOT, 'site');

export const ALL_CONSOLES = [
  'agb001', 'ags101', 'cgb001', 'nes001', 'sns001', 'nus001',
  'dol001', 'rvl001', 'scph1001', 'scph30001', 'hkt3020', 'x00805',
];

export const AUDIO_CONSOLES = ['scph1001', 'nus001', 'agb001', 'ags101', 'cgb001'];

export function extractScriptBase64(html, id) {
  const re = new RegExp(`<script id="${id}"[^>]*>([\\s\\S]*?)<\\/script>`);
  const m = html.match(re);
  if (!m) return null;
  const txt = m[1].replace(/\s+/g, '');
  return txt.length > 0 ? Buffer.from(txt, 'base64') : null;
}

export async function instantiateWorkbench(consoleId, extraBytes = 1048576) {
  const htmlPath = path.join(SITE_DIR, `${consoleId}.html`);
  const html = fs.readFileSync(htmlPath, 'utf8');
  const wasmBytes = extractScriptBase64(html, 'module');
  if (!wasmBytes || wasmBytes.length < 10000) {
    throw new Error(`${consoleId}.html: missing embedded WASM module`);
  }
  const t0 = performance.now();
  const { instance } = await WebAssembly.instantiate(wasmBytes, {});
  const app = instance.exports;
  const maxW = typeof app.max_width === 'function' ? Number(app.max_width()) : 2560;
  const maxH = typeof app.max_height === 'function' ? Number(app.max_height()) : 1440;
  const sessionSize = Number(app.session_bytes());
  const state = (app.memory.buffer.byteLength + 15) & ~15;
  const pixelsPtr = (state + sessionSize + 15) & ~15;
  const tailPtr = (pixelsPtr + maxW * maxH * 4 + 15) & ~15;
  const needed = tailPtr + extraBytes + 65536;
  if (needed > app.memory.buffer.byteLength) {
    app.memory.grow(Math.ceil((needed - app.memory.buffer.byteLength) / 65536));
  }
  app.boot(state);
  const defBios = extractScriptBase64(html, 'default-bios');
  if (defBios && typeof app.default_bios_buf_ptr === 'function' && typeof app.load_default_bios === 'function') {
    new Uint8Array(app.memory.buffer, Number(app.default_bios_buf_ptr(state)), defBios.length).set(defBios);
    app.load_default_bios(state, defBios.length);
  }
  if (typeof app.gpu_set_active === 'function') app.gpu_set_active(state, 1);
  if (typeof app.paint === 'function') app.paint(state, pixelsPtr);
  const bootMs = performance.now() - t0;
  return { consoleId, html, app, state, pixelsPtr, tailPtr, sessionSize, bootMs };
}

// --- Zero-Dependency PNG Encoder / Decoder (RGBA8) ---
const CRC_TABLE = (() => {
  const t = new Uint32Array(256);
  for (let n = 0; n < 256; n++) {
    let c = n;
    for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
    t[n] = c >>> 0;
  }
  return t;
})();

function crc32(buf) {
  let c = 0xFFFFFFFF;
  for (let i = 0; i < buf.length; i++) c = CRC_TABLE[(c ^ buf[i]) & 0xFF] ^ (c >>> 8);
  return (c ^ 0xFFFFFFFF) >>> 0;
}

function pngChunk(type, data) {
  const out = Buffer.alloc(12 + data.length);
  out.writeUInt32BE(data.length, 0);
  out.write(type, 4, 4, 'ascii');
  data.copy(out, 8);
  out.writeUInt32BE(crc32(out.subarray(4, 8 + data.length)), 8 + data.length);
  return out;
}

export function encodePngRgba(rgba, width, height) {
  const sig = Buffer.from([137, 80, 78, 71, 13, 10, 26, 10]);
  const ihdr = Buffer.alloc(13);
  ihdr.writeUInt32BE(width, 0);
  ihdr.writeUInt32BE(height, 4);
  ihdr[8] = 8; // 8-bit
  ihdr[9] = 6; // RGBA
  const raw = Buffer.alloc(height * (1 + width * 4));
  for (let y = 0; y < height; y++) {
    const dst = y * (1 + width * 4);
    raw[dst] = 0;
    const src = y * width * 4;
    for (let i = 0; i < width * 4; i++) raw[dst + 1 + i] = rgba[src + i];
  }
  const idat = zlib.deflateSync(raw, { level: 6 });
  return Buffer.concat([sig, pngChunk('IHDR', ihdr), pngChunk('IDAT', idat), pngChunk('IEND', Buffer.alloc(0))]);
}

function paeth(a, b, c) {
  const p = a + b - c;
  const pa = Math.abs(p - a), pb = Math.abs(p - b), pc = Math.abs(p - c);
  return (pa <= pb && pa <= pc) ? a : (pb <= pc ? b : c);
}

export function decodePngRgba(buf) {
  let off = 8;
  let width = 0, height = 0, bitDepth = 8, colorType = 6;
  const idats = [];
  while (off + 12 <= buf.length) {
    const len = buf.readUInt32BE(off);
    const type = buf.toString('ascii', off + 4, off + 8);
    const data = buf.subarray(off + 8, off + 8 + len);
    if (type === 'IHDR') {
      width = data.readUInt32BE(0);
      height = data.readUInt32BE(4);
      bitDepth = data[8];
      colorType = data[9];
    } else if (type === 'IDAT') {
      idats.push(data);
    } else if (type === 'IEND') break;
    off += 12 + len;
  }
  if (bitDepth !== 8 || (colorType !== 6 && colorType !== 2)) {
    throw new Error(`Unsupported PNG format: bitDepth=${bitDepth} colorType=${colorType}`);
  }
  const bpp = colorType === 6 ? 4 : 3;
  const stride = width * bpp;
  const raw = zlib.inflateSync(Buffer.concat(idats));
  const recon = new Uint8Array(height * stride);
  for (let y = 0; y < height; y++) {
    const f = raw[y * (1 + stride)];
    const sRow = y * (1 + stride) + 1;
    const dRow = y * stride;
    for (let x = 0; x < stride; x++) {
      const xVal = raw[sRow + x];
      const a = x >= bpp ? recon[dRow + x - bpp] : 0;
      const b = y > 0 ? recon[dRow - stride + x] : 0;
      const c = (x >= bpp && y > 0) ? recon[dRow - stride + x - bpp] : 0;
      let v = xVal;
      if (f === 1) v = (xVal + a) & 0xFF;
      else if (f === 2) v = (xVal + b) & 0xFF;
      else if (f === 3) v = (xVal + ((a + b) >> 1)) & 0xFF;
      else if (f === 4) v = (xVal + paeth(a, b, c)) & 0xFF;
      recon[dRow + x] = v;
    }
  }
  if (bpp === 4) return { rgba: recon, width, height };
  const rgba = new Uint8Array(width * height * 4);
  for (let i = 0, j = 0; i < width * height; i++, j += 3) {
    rgba[i * 4] = recon[j];
    rgba[i * 4 + 1] = recon[j + 1];
    rgba[i * 4 + 2] = recon[j + 2];
    rgba[i * 4 + 3] = 255;
  }
  return { rgba, width, height };
}

export function cropRgba(src, sw, sh, x0, y0, cw, ch) {
  const out = new Uint8Array(cw * ch * 4);
  for (let y = 0; y < ch; y++) {
    const sy = Math.max(0, Math.min(sh - 1, y0 + y));
    for (let x = 0; x < cw; x++) {
      const sx = Math.max(0, Math.min(sw - 1, x0 + x));
      const si = (sy * sw + sx) * 4;
      const di = (y * cw + x) * 4;
      out[di] = src[si]; out[di + 1] = src[si + 1]; out[di + 2] = src[si + 2]; out[di + 3] = 255;
    }
  }
  return out;
}

// Area-averaging box resize (exact 4x downsample when dw = sw/4, dh = sh/4).
export function boxResizeRgba(src, sw, sh, dw, dh) {
  const out = new Uint8Array(dw * dh * 4);
  const scaleX = sw / dw, scaleY = sh / dh;
  for (let y = 0; y < dh; y++) {
    const sy0 = y * scaleY, sy1 = (y + 1) * scaleY;
    const iy0 = Math.floor(sy0), iy1 = Math.min(sh, Math.ceil(sy1));
    for (let x = 0; x < dw; x++) {
      const sx0 = x * scaleX, sx1 = (x + 1) * scaleX;
      const ix0 = Math.floor(sx0), ix1 = Math.min(sw, Math.ceil(sx1));
      let r = 0, g = 0, b = 0, wsum = 0;
      for (let iy = iy0; iy < iy1; iy++) {
        const wy = Math.min(iy + 1, sy1) - Math.max(iy, sy0);
        for (let ix = ix0; ix < ix1; ix++) {
          const wx = Math.min(ix + 1, sx1) - Math.max(ix, sx0);
          const w = wx * wy;
          const idx = (iy * sw + ix) * 4;
          r += src[idx] * w; g += src[idx + 1] * w; b += src[idx + 2] * w; wsum += w;
        }
      }
      const di = (y * dw + x) * 4;
      const inv = wsum > 0 ? 1 / wsum : 0;
      out[di] = Math.round(r * inv);
      out[di + 1] = Math.round(g * inv);
      out[di + 2] = Math.round(b * inv);
      out[di + 3] = 255;
    }
  }
  return out;
}

// Compute luminance SSIM over 8x8 windows between two equal-sized RGBA buffers.
export function computeSsim(a, b, w, h) {
  const lumA = new Float32Array(w * h);
  const lumB = new Float32Array(w * h);
  for (let i = 0; i < w * h; i++) {
    lumA[i] = 0.299 * a[i * 4] + 0.587 * a[i * 4 + 1] + 0.114 * a[i * 4 + 2];
    lumB[i] = 0.299 * b[i * 4] + 0.587 * b[i * 4 + 1] + 0.114 * b[i * 4 + 2];
  }
  const C1 = 6.5025, C2 = 58.5225;
  let sum = 0, wins = 0;
  for (let y = 0; y + 8 <= h; y += 4) {
    for (let x = 0; x + 8 <= w; x += 4) {
      let ma = 0, mb = 0;
      for (let dy = 0; dy < 8; dy++) {
        const row = (y + dy) * w + x;
        for (let dx = 0; dx < 8; dx++) { ma += lumA[row + dx]; mb += lumB[row + dx]; }
      }
      ma /= 64; mb /= 64;
      let va = 0, vb = 0, cov = 0;
      for (let dy = 0; dy < 8; dy++) {
        const row = (y + dy) * w + x;
        for (let dx = 0; dx < 8; dx++) {
          const da = lumA[row + dx] - ma, db = lumB[row + dx] - mb;
          va += da * da; vb += db * db; cov += da * db;
        }
      }
      va /= 63; vb /= 63; cov /= 63;
      sum += ((2 * ma * mb + C1) * (2 * cov + C2)) / ((ma * ma + mb * mb + C1) * (va + vb + C2));
      wins++;
    }
  }
  return wins > 0 ? sum / wins : 0;
}

export function computePsnr(a, b, w, h) {
  let mse = 0;
  const n = w * h * 3;
  for (let i = 0; i < w * h; i++) {
    const dr = a[i * 4] - b[i * 4], dg = a[i * 4 + 1] - b[i * 4 + 1], db = a[i * 4 + 2] - b[i * 4 + 2];
    mse += dr * dr + dg * dg + db * db;
  }
  mse /= Math.max(1, n);
  return mse < 1e-6 ? 99.0 : 10 * Math.log10((255 * 255) / mse);
}

// High-frequency Sobel gradient energy (detects crushed resolution or dropped 1-px font strokes).
export function computeSobelEdgeEnergy(rgba, w, h) {
  const lum = new Float32Array(w * h);
  for (let i = 0; i < w * h; i++) {
    lum[i] = 0.299 * rgba[i * 4] + 0.587 * rgba[i * 4 + 1] + 0.114 * rgba[i * 4 + 2];
  }
  let energy = 0, cnt = 0;
  for (let y = 1; y < h - 1; y++) {
    for (let x = 1; x < w - 1; x++) {
      const gx = -lum[(y - 1) * w + x - 1] + lum[(y - 1) * w + x + 1]
        - 2 * lum[y * w + x - 1] + 2 * lum[y * w + x + 1]
        - lum[(y + 1) * w + x - 1] + lum[(y + 1) * w + x + 1];
      const gy = -lum[(y - 1) * w + x - 1] - 2 * lum[(y - 1) * w + x] - lum[(y - 1) * w + x + 1]
        + lum[(y + 1) * w + x - 1] + 2 * lum[(y + 1) * w + x] + lum[(y + 1) * w + x + 1];
      energy += Math.hypot(gx, gy);
      cnt++;
    }
  }
  return cnt > 0 ? energy / cnt : 0;
}

// Stitch panels horizontally into a clean contact sheet PNG buffer (resizing each panel to panelW x panelH).
export function stitchContactSheet(panels, panelW = 400, panelH = 300) {
  const pad = 8, hdrH = 22;
  const totalW = pad + panels.length * (panelW + pad);
  const totalH = pad + hdrH + panelH + pad;
  const out = new Uint8Array(totalW * totalH * 4);
  for (let i = 0; i < totalW * totalH; i++) {
    out[i * 4] = 16; out[i * 4 + 1] = 20; out[i * 4 + 2] = 28; out[i * 4 + 3] = 255;
  }
  for (let p = 0; p < panels.length; p++) {
    const { rgba, width, height } = panels[p];
    const scaled = (width === panelW && height === panelH) ? rgba : boxResizeRgba(rgba, width, height, panelW, panelH);
    const ox = pad + p * (panelW + pad);
    const oy = pad + hdrH;
    // Accent top bar per panel (distinct color: blue=VRAM, emerald=WGPU CRT, cyan=WGPU Full, amber=WebGL2)
    const barCols = [[90, 160, 255], [70, 220, 140], [80, 210, 240], [245, 180, 70]];
    const bc = barCols[p % barCols.length];
    for (let y = pad; y < pad + 4; y++) {
      for (let x = ox; x < ox + panelW; x++) {
        const di = (y * totalW + x) * 4;
        out[di] = bc[0]; out[di + 1] = bc[1]; out[di + 2] = bc[2]; out[di + 3] = 255;
      }
    }
    for (let y = 0; y < panelH; y++) {
      for (let x = 0; x < panelW; x++) {
        const si = (y * panelW + x) * 4;
        const di = ((oy + y) * totalW + (ox + x)) * 4;
        out[di] = scaled[si]; out[di + 1] = scaled[si + 1]; out[di + 2] = scaled[si + 2]; out[di + 3] = 255;
      }
    }
  }
  return encodePngRgba(out, totalW, totalH);
}
