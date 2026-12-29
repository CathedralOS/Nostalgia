// Hardware 3D Triangle-Mesh PBR Renderer (WebGPU + WebGL 2) for Nostalgia/Fabrica scenes.
// Renders ONLY the 3D scene (1024x1024 PCF shadow map + 4x MSAA PBR + live LCD + 3D PCB)
// into the offscreen scene texture owned by CathedralOS/Gui's zero-DOM bootloader so
// Dual-Kawase frosted glass & GUI2 DisplayList composite cleanly over live 3D.

function createScene3DWebGPU(device, format) {
  const MESH_WGSL = /* wgsl */ `
const MAT_WOOD_SATIN: u32 = 1u;
const MAT_METAL: u32 = 2u;
const MAT_PCB_MASK: u32 = 4u;
const MAT_COPPER: u32 = 8u;
const MAT_GLASS: u32 = 16u;
const MAT_EMISSIVE: u32 = 32u;
const MAT_SCREEN: u32 = 64u;
const MAT_CUTAWAY: u32 = 128u;
const MAT_XRAY: u32 = 256u;
const MAT_ABS_PLASTIC: u32 = 512u;
const MAT_GLACIER_SHELL: u32 = 1024u;
const MAT_RUBBER: u32 = 2048u;
const MAT_GOLD_ENIG: u32 = 4096u;
const MAT_EPOXY_IC: u32 = 8192u;
const MAT_BRUSHED_METAL: u32 = 16384u;
const MAT_PCB_TEXTURED: u32 = 32768u;
const UFLAG_HAS_SCREEN: u32 = 1u;
const UFLAG_XRAY: u32 = 2u;
const UFLAG_CUTAWAY: u32 = 4u;
const UFLAG_CUTAWAY_KEEP_LESS: u32 = 8u;
const UFLAG_HAS_SHADOWS: u32 = 32u;
const UFLAG_HAS_PCB_TEX: u32 = 64u;
const DISPLAY_AGB_REFLECTIVE: u32 = 1u;
const DISPLAY_DMG_OLIVE: u32 = 2u;
const DISPLAY_OLED: u32 = 3u;
const PART_HIDDEN: u32 = 1u;
const PART_EMISSIVE: u32 = 2u;
const PART_HIGHLIGHT: u32 = 4u;
const PART_TRANSLUCENT: u32 = 8u;
const PI_F: f32 = 3.14159265;

struct MeshVertex {
  px: f32, py: f32, pz: f32,
  nx: f32, ny: f32, nz: f32,
  u: f32, v: f32,
  color_rgba: u32,
  vmeta: u32,
}

struct PartMatrix {
  m0: vec4<f32>,
  m1: vec4<f32>,
  m2: vec4<f32>,
  m3: vec4<f32>,
  flags_pad: vec4<u32>,
}

struct MeshUniforms {
  umeta: vec4<u32>,
  vp0: vec4<f32>,
  vp1: vec4<f32>,
  vp2: vec4<f32>,
  vp3: vec4<f32>,
  cam_pos: vec4<f32>,
  viewport_wh_flags: vec4<f32>,
  light_dir: vec4<f32>,
  sel_hover_bg: vec4<u32>,
  screen_params: vec4<f32>,
  screen_dims: vec4<u32>,
  lvp0: vec4<f32>,
  lvp1: vec4<f32>,
  lvp2: vec4<f32>,
  lvp3: vec4<f32>,
  reserved0: vec4<u32>,
  reserved1: vec4<u32>,
  reserved2: vec4<u32>,
  reserved3: vec4<u32>,
  reserved4: vec4<u32>,
}

@group(0) @binding(0) var<storage, read> verts: array<MeshVertex>;
@group(0) @binding(1) var<uniform> u: MeshUniforms;
@group(0) @binding(2) var<storage, read> parts: array<PartMatrix>;
@group(0) @binding(3) var<storage, read> lcd_words: array<u32>;
@group(0) @binding(4) var pcb_tex: texture_2d<f32>;
@group(0) @binding(5) var pcb_sampler: sampler;
@group(0) @binding(6) var shadow_tex: texture_depth_2d;
@group(0) @binding(7) var backdrop_tex: texture_2d<f32>;
@group(0) @binding(8) var backdrop_sampler: sampler;

struct FullOut {
  @builtin(position) pos: vec4<f32>,
  @location(0) uv: vec2<f32>,
}

@vertex
fn vs_shadow(@builtin(vertex_index) vid: u32) -> @builtin(position) vec4<f32> {
  let v = verts[vid];
  let part_id = v.vmeta & 255u;
  let pm = parts[part_id & 127u];
  if ((pm.flags_pad.x & PART_HIDDEN) != 0u) {
    return vec4<f32>(0.0, 0.0, 2.0, 1.0);
  }
  let wp = (pm.m0 * v.px + pm.m1 * v.py + pm.m2 * v.pz + pm.m3).xyz;
  return u.lvp0 * wp.x + u.lvp1 * wp.y + u.lvp2 * wp.z + u.lvp3;
}

@vertex
fn vs_fullscreen(@builtin(vertex_index) vid: u32) -> FullOut {
  var pts = array<vec2<f32>, 3>(vec2<f32>(-1.0, -1.0), vec2<f32>(3.0, -1.0), vec2<f32>(-1.0, 3.0));
  let p = pts[vid % 3u];
  var o: FullOut;
  o.pos = vec4<f32>(p, 0.9999, 1.0);
  o.uv = vec2<f32>(p.x * 0.5 + 0.5, 0.5 - p.y * 0.5);
  return o;
}

fn unpack_rgb24(hex: u32) -> vec3<f32> {
  return vec3<f32>(f32((hex >> 16u) & 255u), f32((hex >> 8u) & 255u), f32(hex & 255u)) / 255.0;
}

@fragment
fn fs_bg(in: FullOut) -> @location(0) vec4<f32> {
  let bdims = textureDimensions(backdrop_tex);
  if (bdims.x > 1u && bdims.y > 1u) {
    let sample_uv = clamp(in.uv, vec2<f32>(0.0), vec2<f32>(1.0));
    return vec4<f32>(textureSampleLevel(backdrop_tex, backdrop_sampler, sample_uv, 0.0).rgb, 1.0);
  }
  let top_c = unpack_rgb24(u.sel_hover_bg.z);
  let bot_c = unpack_rgb24(u.sel_hover_bg.w);
  let t = clamp(in.uv.y, 0.0, 1.0);
  let c_off = in.uv - vec2<f32>(0.5, 0.46);
  let d2 = dot(c_off, c_off);
  let glow = 0.055 / (1.0 + 6.0 * d2);
  let vignette = 1.0 - clamp(d2 * 0.42, 0.0, 0.28);
  let col = mix(top_c, bot_c, t) * vignette + vec3<f32>(glow, glow * 1.05, glow * 1.16);
  return vec4<f32>(clamp(col, vec3<f32>(0.0), vec3<f32>(1.0)), 1.0);
}

struct MeshVOut {
  @builtin(position) pos: vec4<f32>,
  @location(0) world_pos: vec3<f32>,
  @location(1) world_nrm: vec3<f32>,
  @location(2) uv: vec2<f32>,
  @location(3) albedo: vec4<f32>,
  @location(4) @interpolate(flat) part_id: u32,
  @location(5) @interpolate(flat) mat_flags: u32,
  @location(6) @interpolate(flat) state_flags: u32,
  @location(7) v_ao: f32,
}

@vertex
fn vs_mesh(@builtin(vertex_index) vid: u32) -> MeshVOut {
  let v = verts[vid];
  let part_id = v.vmeta & 255u;
  let mat_flags = (v.vmeta >> 8u) & 65535u;
  let ao_byte = (v.vmeta >> 24u) & 255u;
  let pm = parts[part_id & 127u];
  let sf = pm.flags_pad.x;
  var o: MeshVOut;
  o.part_id = part_id;
  o.mat_flags = mat_flags;
  o.state_flags = sf;
  o.v_ao = select((f32(ao_byte) / 255.0), (1.0), ao_byte < 16u);
  o.uv = vec2<f32>(v.u, v.v);
  let c = v.color_rgba;
  o.albedo = vec4<f32>(
    f32(c & 255u) / 255.0,
    f32((c >> 8u) & 255u) / 255.0,
    f32((c >> 16u) & 255u) / 255.0,
    f32((c >> 24u) & 255u) / 255.0
  );
  if ((sf & PART_HIDDEN) != 0u) {
    o.pos = vec4<f32>(0.0, 0.0, 2.0, 1.0);
    o.world_pos = vec3<f32>(0.0);
    o.world_nrm = vec3<f32>(0.0, 0.0, 1.0);
    return o;
  }
  let wp = (pm.m0 * v.px + pm.m1 * v.py + pm.m2 * v.pz + pm.m3).xyz;
  let wn = (pm.m0 * v.nx + pm.m1 * v.ny + pm.m2 * v.nz).xyz;
  o.world_pos = wp;
  let nlen = length(wn);
  o.world_nrm = select(vec3<f32>(0.0, 0.0, 1.0), wn / nlen, nlen > 1e-6);
  o.pos = u.vp0 * wp.x + u.vp1 * wp.y + u.vp2 * wp.z + u.vp3;
  return o;
}

fn sample_lcd_bgr555(uv: vec2<f32>) -> vec3<f32> {
  let sw = u.screen_dims.x;
  let sh = u.screen_dims.y;
  if (sw == 0u || sh == 0u) { return vec3<f32>(0.055, 0.072, 0.064); }
  let sx = min(u32(clamp(uv.x, 0.0, 0.9999) * f32(sw)), sw - 1u);
  let sy = min(u32(clamp(uv.y, 0.0, 0.9999) * f32(sh)), sh - 1u);
  let idx = sy * sw + sx;
  let widx = idx >> 1u;
  if (widx >= arrayLength(&lcd_words)) { return vec3<f32>(0.01, 0.01, 0.012); }
  let word = lcd_words[widx];
  let pix = select((word & 65535u), (word >> 16u), (idx & 1u) != 0u);
  let r5 = pix & 31u;
  let g5 = (pix >> 5u) & 31u;
  let b5 = (pix >> 10u) & 31u;
  return vec3<f32>(f32((r5 << 3u) | (r5 >> 2u)), f32((g5 << 3u) | (g5 >> 2u)), f32((b5 << 3u) | (b5 >> 2u))) / 255.0;
}

fn aces_tonemap(x: vec3<f32>) -> vec3<f32> {
  return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), vec3<f32>(0.0), vec3<f32>(1.0));
}

fn eval_ggx(n: vec3<f32>, v: vec3<f32>, l: vec3<f32>, base: vec3<f32>, f0: vec3<f32>, a2: f32, k_diff: f32, ndv: f32, light_col: vec3<f32>) -> vec3<f32> {
  let ndl = max(0.0, dot(n, l));
  if (ndl <= 1e-4) { return vec3<f32>(0.0); }
  let h = normalize(l + v);
  let ndh = max(0.0, dot(n, h));
  let hdv = max(0.0, dot(h, v));
  let d_den = ndh * ndh * (a2 - 1.0) + 1.0;
  let ndf = a2 / (PI_F * d_den * d_den + 1e-4);
  let om = 1.0 - hdv;
  let om5 = om * om * om * om * om;
  let fres = f0 + (vec3<f32>(1.0) - f0) * om5;
  let vis = 0.25 / (ndv * ndl + 0.14);
  return (k_diff * base + fres * (ndf * vis)) * light_col * ndl;
}

fn sample_shadow_pcf(world_pos: vec3<f32>, n: vec3<f32>, ndl: f32) -> f32 {
  if ((u.umeta.z & UFLAG_HAS_SHADOWS) == 0u) { return 1.0; }
  let world_span = 2.0 / max(length(u.lvp0.xyz), 1e-4);
  let n_off = clamp(world_span * 0.0014, 0.012, 0.25);
  let p_off = world_pos + n * n_off;
  let lc = u.lvp0 * p_off.x + u.lvp1 * p_off.y + u.lvp2 * p_off.z + u.lvp3;
  let suv = vec2<f32>(lc.x * 0.5 + 0.5, 0.5 - lc.y * 0.5);
  let ref_z = lc.z;
  if (suv.x < 0.002 || suv.x > 0.998 || suv.y < 0.002 || suv.y > 0.998 || ref_z <= 0.0 || ref_z >= 1.0) {
    return 1.0;
  }
  let bias = max(0.0012, u.light_dir.w * (1.0 - ndl));
  let base_c = vec2<i32>(i32(suv.x * 1024.0), i32(suv.y * 1024.0));
  var lit_sum: f32 = 0.0;
  for (var dy: i32 = -1; dy <= 1; dy = dy + 1) {
    for (var dx: i32 = -1; dx <= 1; dx = dx + 1) {
      let c = clamp(base_c + vec2<i32>(dx, dy), vec2<i32>(0), vec2<i32>(1023));
      let d = textureLoad(shadow_tex, c, 0);
      lit_sum += select(0.0, 1.0, (ref_z - bias) <= d);
    }
  }
  return mix(0.28, 1.0, lit_sum / 9.0);
}

fn shade_surface(in: MeshVOut, is_front: bool, uv_fw: f32, is_opaque: bool) -> vec3<f32> {
  let eye = u.cam_pos.xyz;
  let v = normalize(eye - in.world_pos);
  var n = normalize(in.world_nrm);
  if (!is_front && dot(n, v) < 0.0) { n = -n; }
  let mf = in.mat_flags;
  let sf = in.state_flags;
  var base = in.albedo.rgb;
  let key_l = normalize(u.light_dir.xyz);
  if ((mf & MAT_SCREEN) != 0u) {
    let powered = u.screen_params.z;
    let bright = u.screen_params.x;
    let sub_str = u.screen_params.y;
    let profile = u.screen_dims.w;
    var lcd = vec3<f32>(0.045, 0.060, 0.055);
    if (profile == DISPLAY_OLED) { lcd = vec3<f32>(0.01, 0.01, 0.012); }
    else if (profile == DISPLAY_DMG_OLIVE) { lcd = vec3<f32>(0.32, 0.40, 0.06); }
    if (powered > 0.5 && (u.umeta.z & UFLAG_HAS_SCREEN) != 0u && u.screen_dims.x > 0u && u.screen_dims.y > 0u) {
      let uv = clamp(in.uv, vec2<f32>(0.0), vec2<f32>(0.9999));
      let tex_rgb = sample_lcd_bgr555(uv);
      let dims = vec2<f32>(f32(u.screen_dims.x), f32(u.screen_dims.y));
      let grid = uv * dims;
      let cell = fract(grid);
      let px_size = uv_fw * f32(max(u.screen_dims.x, u.screen_dims.y));
      let zoom_fade = clamp((0.12 - px_size) * 14.0, 0.0, 1.0);
      let eff_sub = sub_str * zoom_fade;
      let row_mask = select(1.0, mix(1.0, 0.80, eff_sub), cell.y > 0.88);
      let stripe = vec3<f32>(
        select(0.80, 1.15, cell.x < 0.333),
        select(0.80, 1.15, cell.x >= 0.333 && cell.x < 0.666),
        select(0.80, 1.15, cell.x >= 0.666)
      );
      let sub_mask = mix(vec3<f32>(1.0), stripe, eff_sub) * row_mask;
      let ndl_k = max(0.0, dot(n, key_l));
      if (profile == DISPLAY_AGB_REFLECTIVE) {
        let luma = dot(tex_rgb, vec3<f32>(0.299, 0.587, 0.114));
        let vintage = mix(vec3<f32>(luma), tex_rgb, 0.78) * vec3<f32>(0.96, 0.99, 0.88);
        let refl_lit = (0.36 + 0.78 * max(0.12, ndl_k)) * clamp(bright, 0.65, 1.15);
        lcd = clamp(vintage * sub_mask * refl_lit + vec3<f32>(0.025, 0.032, 0.022), vec3<f32>(0.0), vec3<f32>(1.0));
      } else if (profile == DISPLAY_DMG_OLIVE) {
        let luma = dot(tex_rgb, vec3<f32>(0.299, 0.587, 0.114));
        var q = vec3<f32>(0.059, 0.220, 0.059);
        if (luma > 0.72) { q = vec3<f32>(0.608, 0.737, 0.059); }
        else if (luma > 0.45) { q = vec3<f32>(0.545, 0.675, 0.059); }
        else if (luma > 0.20) { q = vec3<f32>(0.188, 0.384, 0.188); }
        let dmg_lit = (0.48 + 0.62 * max(0.15, ndl_k)) * clamp(bright, 0.70, 1.15);
        lcd = clamp(q * dmg_lit, vec3<f32>(0.0), vec3<f32>(1.0));
      } else if (profile == DISPLAY_OLED) {
        let oled = clamp(tex_rgb * (tex_rgb * 0.28 + vec3<f32>(0.82)), vec3<f32>(0.0), vec3<f32>(1.0));
        let oled_sub = mix(vec3<f32>(1.0), sub_mask, 0.25);
        lcd = clamp(oled * oled_sub * bright, vec3<f32>(0.0), vec3<f32>(1.0));
      } else {
        lcd = clamp(tex_rgb * sub_mask * bright, vec3<f32>(0.0), vec3<f32>(1.0));
      }
    }
    let h = normalize(key_l + v);
    let ndv = max(0.01, dot(n, v));
    let omv_s = 1.0 - ndv;
    let omv_s2 = omv_s * omv_s;
    let omv_s4 = omv_s2 * omv_s2;
    let spec = pow(max(0.0, dot(n, h)), 140.0) * 0.16;
    let fres = omv_s4 * omv_s * 0.06;
    return clamp(lcd + vec3<f32>(spec + fres), vec3<f32>(0.0), vec3<f32>(1.0));
  }
  if ((mf & MAT_EMISSIVE) != 0u || (sf & PART_EMISSIVE) != 0u) {
    return clamp(base * 1.45 + vec3<f32>(0.14), vec3<f32>(0.0), vec3<f32>(1.0));
  }
  let is_abs = (mf & MAT_ABS_PLASTIC) != 0u;
  let is_brushed = (mf & MAT_BRUSHED_METAL) != 0u;
  let is_pcb_tex = (mf & MAT_PCB_TEXTURED) != 0u && (u.umeta.z & UFLAG_HAS_PCB_TEX) != 0u;
  let is_pcb = (mf & MAT_PCB_MASK) != 0u || is_pcb_tex;
  let is_gold = (mf & MAT_GOLD_ENIG) != 0u;
  let is_copper = (mf & MAT_COPPER) != 0u;
  let is_metal = (mf & (MAT_METAL | MAT_COPPER | MAT_GOLD_ENIG | MAT_BRUSHED_METAL)) != 0u;
  let is_plain_metal = (mf & MAT_METAL) != 0u && !is_brushed && !is_gold && !is_copper;
  let is_glass = (mf & (MAT_GLASS | MAT_GLACIER_SHELL)) != 0u;
  let is_ic = (mf & MAT_EPOXY_IC) != 0u;
  let is_rubber = (mf & MAT_RUBBER) != 0u;
  var pcb_met: f32 = 0.0;
  var abs_grain: f32 = 0.0;
  var brush_sig: f32 = 0.0;
  var metal_sig: f32 = 0.0;
  if (is_pcb_tex) {
    let ps = textureSampleLevel(pcb_tex, pcb_sampler, clamp(in.uv, vec2<f32>(0.0), vec2<f32>(1.0)), 0.0);
    base = ps.rgb;
    pcb_met = clamp((1.0 - ps.a) * 3.2, 0.0, 0.95);
  } else if (is_brushed) {
    let b_s1 = sin(in.world_pos.y * 44.0 + in.world_pos.z * 9.0 + sin(in.world_pos.x * 3.5) * 0.6);
    let b_s2 = sin(in.world_pos.z * 78.0 + in.world_pos.y * 19.0 - in.world_pos.x * 2.2);
    let b_s3 = cos(in.world_pos.x * 52.0 + in.world_pos.y * 112.0 + in.world_pos.z * 31.0);
    brush_sig = b_s1 * 0.50 + b_s2 * 0.32 + b_s3 * 0.18;
    base = clamp(base * (1.0 + brush_sig * 0.042), vec3<f32>(0.0), vec3<f32>(1.0));
    n = normalize(n + vec3<f32>(brush_sig * 0.014, brush_sig * 0.022, -brush_sig * 0.010));
  } else if (is_plain_metal) {
    metal_sig = sin(in.world_pos.x * 38.0 + in.world_pos.z * 62.0) * 0.55 + sin(in.world_pos.y * 46.0 - in.world_pos.z * 24.0) * 0.45;
    base = clamp(base * (1.0 + metal_sig * 0.020), vec3<f32>(0.0), vec3<f32>(1.0));
  } else if (is_abs) {
    let g1 = sin(in.world_pos.x * 58.0 + in.world_pos.z * 37.0) * cos(in.world_pos.y * 61.0 - in.world_pos.z * 43.0);
    let g2 = sin(in.world_pos.x * 131.0 - in.world_pos.y * 97.0 + in.world_pos.z * 83.0);
    abs_grain = g1 * 0.65 + g2 * 0.35;
    base = clamp(base * (1.0 + abs_grain * 0.018), vec3<f32>(0.0), vec3<f32>(1.0));
    n = normalize(n + vec3<f32>(g1 * 0.012, g2 * 0.012, (g1 - g2) * 0.007));
  }
  var rough: f32 = 0.44;
  if (is_pcb_tex) { rough = mix(0.36, 0.16, pcb_met); }
  else if (is_glass) { rough = 0.10; }
  else if (is_gold) { rough = 0.15; }
  else if (is_brushed) { rough = clamp(0.24 + brush_sig * 0.055, 0.16, 0.33); }
  else if (is_plain_metal) { rough = clamp(0.22 + metal_sig * 0.032, 0.16, 0.28); }
  else if (is_metal) { rough = 0.22; }
  else if (is_abs) { rough = clamp(0.31 + abs_grain * 0.040, 0.27, 0.36); }
  else if (is_pcb) { rough = 0.36; }
  else if (is_ic) { rough = 0.54; }
  else if (is_rubber) { rough = 0.70; }
  let metallic = select(select(select(select(0.0, 0.93, is_metal), 0.94, is_brushed), 0.96, is_gold), pcb_met, is_pcb_tex);
  let f0 = mix(vec3<f32>(0.04), base, metallic);
  let a2 = rough * rough * rough * rough;
  let k_diff = (1.0 - metallic) / PI_F;
  let ndv = max(0.001, dot(n, v));
  let ndl_key = max(0.0, dot(n, key_l));
  let alpha_ao = select((1.0), (clamp(in.albedo.a, 0.28, 1.0)), is_opaque);
  let ao = alpha_ao * clamp(in.v_ao, 0.06, 1.0);
  let spec_ao = clamp(ao * (0.22 + 0.78 * ao), 0.04, 1.0);
  let sh_vis = select((1.0), (sample_shadow_pcf(in.world_pos, n, ndl_key)), is_opaque);
  let fill_l = normalize(vec3<f32>(-0.72, 0.42, 0.56));
  let rim_l = normalize(vec3<f32>(-0.38, 0.64, -0.66));
  let c_key = eval_ggx(n, v, key_l, base, f0, a2, k_diff, ndv, vec3<f32>(2.62, 2.54, 2.40));
  let c_fill = eval_ggx(n, v, fill_l, base, f0, a2, k_diff, ndv, vec3<f32>(0.88, 0.99, 1.16));
  let c_rim = eval_ggx(n, v, rim_l, base, f0, a2, k_diff, ndv, vec3<f32>(1.32, 1.38, 1.50));
  var lit = c_key * mix(0.36, 1.0, ao) * sh_vis + (c_fill + c_rim) * ao;
  if (is_glass) {
    let h_cc = normalize(key_l + v);
    lit += vec3<f32>(pow(max(0.0, dot(n, h_cc)), 160.0) * 0.45);
  } else if (is_brushed) {
    let h_an = normalize(key_l + v);
    let ref_a = select(vec3<f32>(1.0, 0.0, 0.0), vec3<f32>(0.0, 1.0, 0.0), abs(n.y) < 0.9);
    let t_an = normalize(cross(n, ref_a));
    let tdh = dot(t_an, h_an);
    let ndh_a = max(0.0, dot(n, h_an));
    let an2 = ndh_a * ndh_a; let an4 = an2 * an2; let an8 = an4 * an4; let an16 = an8 * an8;
    lit += f0 * (an16 * max(0.0, 1.0 - tdh * tdh) * 0.24 * sh_vis * spec_ao);
  } else if (is_abs) {
    let h_ab = normalize(key_l + v);
    let ndh_a = max(0.0, dot(n, h_ab));
    let om_a = 1.0 - max(0.0, dot(h_ab, v));
    let om_a2 = om_a * om_a;
    let f_ab = 0.04 + 0.96 * om_a2 * om_a2 * om_a;
    let sat_k = (pow(ndh_a, 64.0) * 0.46 + pow(ndh_a, 16.0) * 0.08) * (0.40 + 2.20 * f_ab) * ndl_key * sh_vis * spec_ao;
    let h_rm = normalize(rim_l + v);
    let ndh_r = max(0.0, dot(n, h_rm));
    let ndl_r = max(0.0, dot(n, rim_l));
    let sat_r = pow(ndh_r, 32.0) * 0.24 * ndl_r * spec_ao;
    lit += vec3<f32>(1.02, 1.00, 0.97) * sat_k + vec3<f32>(0.92, 0.96, 1.05) * sat_r;
  }
  let hemi = 0.5 + 0.5 * n.y;
  let bounce = max(0.0, -n.y);
  let refl = reflect(-v, n);
  let sb_up = max(0.0, refl.y);
  let sb_lobe = pow(sb_up, mix(42.0, 5.0, rough)) * (0.28 - 0.18 * rough);
  let omv = 1.0 - ndv;
  let omv2 = omv * omv;
  let omv3 = omv2 * omv;
  let omv4 = omv2 * omv2;
  let fres_v = f0 + (vec3<f32>(1.0) - f0) * (omv4 * omv);
  let spec_mod = select((select((1.0), (1.0 + metal_sig * 0.06), is_plain_metal)), (1.0 + brush_sig * 0.12), is_brushed);
  var env_spec = fres_v * (vec3<f32>(0.34, 0.40, 0.50) * (0.35 + 0.65 * hemi) + vec3<f32>(1.02, 1.01, 1.00) * sb_lobe) * spec_mod;
  let graz = omv3 * (0.55 + 0.45 * hemi) * (1.0 - 0.45 * rough);
  if (is_metal) { env_spec += f0 * (graz * 0.28); }
  else if (is_abs) { env_spec += vec3<f32>(0.84, 0.90, 1.00) * (graz * 0.24); }
  else { env_spec += vec3<f32>(0.72, 0.80, 0.94) * (graz * 0.08); }
  let amb_diff = (mix(vec3<f32>(0.14, 0.16, 0.21), vec3<f32>(0.34, 0.39, 0.48), hemi) + vec3<f32>(0.17, 0.18, 0.21) * bounce) * base * (1.0 - 0.55 * metallic);
  let amb = amb_diff * ao + env_spec * spec_ao;
  var tm = aces_tonemap(amb + lit);
  let sel = (in.part_id != 0u && in.part_id == u.sel_hover_bg.x) || ((sf & PART_HIGHLIGHT) != 0u);
  let hov = (in.part_id != 0u && in.part_id == u.sel_hover_bg.y);
  let rim_f = omv * omv;
  if (sel) { tm += vec3<f32>(0.38, 0.25, 0.06) * rim_f + vec3<f32>(0.08, 0.05, 0.01); }
  else if (hov) { tm += vec3<f32>(0.14, 0.22, 0.30) * rim_f + vec3<f32>(0.03, 0.05, 0.07); }
  return clamp(tm, vec3<f32>(0.0), vec3<f32>(1.0));
}

fn check_cutaway(in: MeshVOut) -> bool {
  if ((u.umeta.z & UFLAG_CUTAWAY) == 0u || (in.mat_flags & MAT_CUTAWAY) == 0u) { return false; }
  let axis = u.umeta.w;
  var c = in.world_pos.z;
  if (axis == 0u) { c = in.world_pos.x; }
  else if (axis == 1u) { c = in.world_pos.y; }
  let plane = u.cam_pos.w;
  let keep_less = (u.umeta.z & UFLAG_CUTAWAY_KEEP_LESS) != 0u;
  return select((c < plane), (c > plane), keep_less);
}

@fragment
fn fs_opaque(in: MeshVOut, @builtin(front_facing) is_front: bool) -> @location(0) vec4<f32> {
  let uv_fw = max(fwidth(in.uv.x), fwidth(in.uv.y));
  if (check_cutaway(in)) { discard; }
  return vec4<f32>(shade_surface(in, is_front, uv_fw, true), 1.0);
}

@fragment
fn fs_translucent(in: MeshVOut, @builtin(front_facing) is_front: bool) -> @location(0) vec4<f32> {
  let uv_fw = max(fwidth(in.uv.x), fwidth(in.uv.y));
  if (check_cutaway(in)) { discard; }
  var rgb = shade_surface(in, is_front, uv_fw, false);
  let v = normalize(u.cam_pos.xyz - in.world_pos);
  var n = normalize(in.world_nrm);
  if (!is_front && dot(n, v) < 0.0) { n = -n; }
  let ndv = abs(dot(n, v));
  let fres = pow(1.0 - ndv, 3.0);
  var eff_a: f32;
  if ((in.mat_flags & MAT_GLASS) != 0u) {
    let key_l = normalize(u.light_dir.xyz);
    let h_g = normalize(key_l + v);
    let glass_spec = pow(max(0.0, dot(n, h_g)), 160.0) * 0.45;
    rgb = clamp(rgb + vec3<f32>(glass_spec), vec3<f32>(0.0), vec3<f32>(1.0));
    eff_a = clamp(0.06 + fres * 0.32 + glass_spec * 0.50, 0.04, 0.55);
  } else {
    var base_a = in.albedo.a;
    if ((in.mat_flags & MAT_GLACIER_SHELL) != 0u) {
      base_a = 0.32;
      rgb = mix(rgb, vec3<f32>(0.76, 0.88, 0.96), fres * 0.35);
    } else if (((u.umeta.z & UFLAG_XRAY) != 0u && (in.mat_flags & MAT_XRAY) != 0u) || ((in.state_flags & PART_TRANSLUCENT) != 0u)) {
      base_a = u.viewport_wh_flags.z;
    }
    eff_a = clamp(base_a + fres * 0.44, 0.05, 0.92);
  }
  return vec4<f32>(rgb, eff_a);
}
`;

  const module = device.createShaderModule({ code: MESH_WGSL });
  const shadowBgl = device.createBindGroupLayout({
    entries: [
      { binding: 0, visibility: GPUShaderStage.VERTEX, buffer: { type: 'read-only-storage' } },
      { binding: 1, visibility: GPUShaderStage.VERTEX, buffer: { type: 'uniform' } },
      { binding: 2, visibility: GPUShaderStage.VERTEX, buffer: { type: 'read-only-storage' } }
    ]
  });
  const bgl = device.createBindGroupLayout({
    entries: [
      { binding: 0, visibility: GPUShaderStage.VERTEX, buffer: { type: 'read-only-storage' } },
      { binding: 1, visibility: GPUShaderStage.VERTEX | GPUShaderStage.FRAGMENT, buffer: { type: 'uniform' } },
      { binding: 2, visibility: GPUShaderStage.VERTEX, buffer: { type: 'read-only-storage' } },
      { binding: 3, visibility: GPUShaderStage.FRAGMENT, buffer: { type: 'read-only-storage' } },
      { binding: 4, visibility: GPUShaderStage.FRAGMENT, texture: { sampleType: 'float' } },
      { binding: 5, visibility: GPUShaderStage.FRAGMENT, sampler: { type: 'filtering' } },
      { binding: 6, visibility: GPUShaderStage.FRAGMENT, texture: { sampleType: 'depth' } },
      { binding: 7, visibility: GPUShaderStage.FRAGMENT, texture: { sampleType: 'float' } },
      { binding: 8, visibility: GPUShaderStage.FRAGMENT, sampler: { type: 'filtering' } }
    ]
  });
  const shadowLayout = device.createPipelineLayout({ bindGroupLayouts: [shadowBgl] });
  const layout = device.createPipelineLayout({ bindGroupLayouts: [bgl] });
  const blendState = {
    color: { srcFactor: 'src-alpha', dstFactor: 'one-minus-src-alpha', operation: 'add' },
    alpha: { srcFactor: 'one', dstFactor: 'one-minus-src-alpha', operation: 'add' }
  };
  const shadowPipeline = device.createRenderPipeline({
    layout: shadowLayout,
    vertex: { module: module, entryPoint: 'vs_shadow' },
    depthStencil: { format: 'depth32float', depthWriteEnabled: true, depthCompare: 'less-equal' },
    primitive: { topology: 'triangle-list', cullMode: 'none' }
  });
  const bgPipeline = device.createRenderPipeline({
    layout: layout,
    vertex: { module: module, entryPoint: 'vs_fullscreen' },
    fragment: { module: module, entryPoint: 'fs_bg', targets: [{ format: format }] },
    depthStencil: { format: 'depth24plus', depthWriteEnabled: false, depthCompare: 'always' },
    primitive: { topology: 'triangle-list' },
    multisample: { count: 4 }
  });
  const opaquePipeline = device.createRenderPipeline({
    layout: layout,
    vertex: { module: module, entryPoint: 'vs_mesh' },
    fragment: { module: module, entryPoint: 'fs_opaque', targets: [{ format: format }] },
    depthStencil: { format: 'depth24plus', depthWriteEnabled: true, depthCompare: 'less-equal' },
    primitive: { topology: 'triangle-list', cullMode: 'none' },
    multisample: { count: 4 }
  });
  const transPipeline = device.createRenderPipeline({
    layout: layout,
    vertex: { module: module, entryPoint: 'vs_mesh' },
    fragment: { module: module, entryPoint: 'fs_translucent', targets: [{ format: format, blend: blendState }] },
    depthStencil: { format: 'depth24plus', depthWriteEnabled: false, depthCompare: 'less-equal' },
    primitive: { topology: 'triangle-list', cullMode: 'none' },
    multisample: { count: 4 }
  });

  const uniformBuf = device.createBuffer({ size: 320, usage: GPUBufferUsage.UNIFORM | GPUBufferUsage.COPY_DST });
  const partsBuf = device.createBuffer({ size: 10240, usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST });
  let vertCap = 4096;
  let vertBuf = device.createBuffer({ size: vertCap, usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST });
  let idxCap = 4096;
  let idxBuf = device.createBuffer({ size: idxCap, usage: GPUBufferUsage.INDEX | GPUBufferUsage.COPY_DST });
  let screenCap = 480 * 270 * 2;
  let screenBuf = device.createBuffer({ size: screenCap, usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST });
  let pcbW = 1, pcbH = 1;
  let pcbTex = device.createTexture({ size: [1, 1], format: 'rgba8unorm', usage: GPUTextureUsage.TEXTURE_BINDING | GPUTextureUsage.COPY_DST });
  device.queue.writeTexture({ texture: pcbTex }, new Uint8Array([22, 94, 61, 255]), { bytesPerRow: 4, rowsPerImage: 1 }, { width: 1, height: 1 });
  const pcbSampler = device.createSampler({ magFilter: 'linear', minFilter: 'linear', addressModeU: 'clamp-to-edge', addressModeV: 'clamp-to-edge' });
  let backdropW = 1, backdropH = 1, lastBackdropGen = -1;
  let backdropTex = device.createTexture({ size: [1, 1], format: 'rgba8unorm', usage: GPUTextureUsage.TEXTURE_BINDING | GPUTextureUsage.COPY_DST });
  device.queue.writeTexture({ texture: backdropTex }, new Uint8Array([11, 11, 33, 255]), { bytesPerRow: 4, rowsPerImage: 1 }, { width: 1, height: 1 });
  const backdropSampler = device.createSampler({ magFilter: 'nearest', minFilter: 'nearest', addressModeU: 'clamp-to-edge', addressModeV: 'clamp-to-edge' });
  const shadowTex = device.createTexture({ size: [1024, 1024], format: 'depth32float', usage: GPUTextureUsage.RENDER_ATTACHMENT | GPUTextureUsage.TEXTURE_BINDING });
  let rtW = 1, rtH = 1;
  let msaaTex = device.createTexture({ size: [1, 1], sampleCount: 4, format: format, usage: GPUTextureUsage.RENDER_ATTACHMENT });
  let depthTex = device.createTexture({ size: [1, 1], sampleCount: 4, format: 'depth24plus', usage: GPUTextureUsage.RENDER_ATTACHMENT });

  function makeShadowBG() {
    return device.createBindGroup({
      layout: shadowBgl,
      entries: [
        { binding: 0, resource: { buffer: vertBuf } },
        { binding: 1, resource: { buffer: uniformBuf } },
        { binding: 2, resource: { buffer: partsBuf } }
      ]
    });
  }
  function makeBG() {
    return device.createBindGroup({
      layout: bgl,
      entries: [
        { binding: 0, resource: { buffer: vertBuf } },
        { binding: 1, resource: { buffer: uniformBuf } },
        { binding: 2, resource: { buffer: partsBuf } },
        { binding: 3, resource: { buffer: screenBuf } },
        { binding: 4, resource: pcbTex.createView() },
        { binding: 5, resource: pcbSampler },
        { binding: 6, resource: shadowTex.createView() },
        { binding: 7, resource: backdropTex.createView() },
        { binding: 8, resource: backdropSampler }
      ]
    });
  }
  let shadowBindGroup = makeShadowBG();
  let bindGroup = makeBG();
  let lastGen = -1, lastPcbGen = -1, pcbUploadedOnce = false;
  let cachedOp = 0, cachedXr = 0, cachedTr = 0;

  return {
    isActive: function (app, state, mem) {
      const uPtr = Number(app.mesh_uniforms_ptr(state));
      const uView = new Uint32Array(mem, uPtr, 4);
      return uView[0] === 0x464d5348;
    },
    resize: function (w, h) {
      const nw = Math.max(1, w), nh = Math.max(1, h);
      if (nw === rtW && nh === rtH) return;
      rtW = nw; rtH = nh;
      msaaTex.destroy();
      depthTex.destroy();
      msaaTex = device.createTexture({ size: [rtW, rtH], sampleCount: 4, format: format, usage: GPUTextureUsage.RENDER_ATTACHMENT });
      depthTex = device.createTexture({ size: [rtW, rtH], sampleCount: 4, format: 'depth24plus', usage: GPUTextureUsage.RENDER_ATTACHMENT });
    },
    destroy: function () {
      try { uniformBuf.destroy(); } catch (_) {}
      try { partsBuf.destroy(); } catch (_) {}
      try { vertBuf.destroy(); } catch (_) {}
      try { idxBuf.destroy(); } catch (_) {}
      try { screenBuf.destroy(); } catch (_) {}
      try { pcbTex.destroy(); } catch (_) {}
      try { backdropTex.destroy(); } catch (_) {}
      try { shadowTex.destroy(); } catch (_) {}
      try { msaaTex.destroy(); } catch (_) {}
      try { depthTex.destroy(); } catch (_) {}
    },
    renderTo: function (encoder, targetTex, app, state, mem, dirtyMask, pW, pH) {
      if (pW !== rtW || pH !== rtH) this.resize(pW, pH);
      const uPtr = Number(app.mesh_uniforms_ptr(state));
      const pPtr = Number(app.mesh_parts_ptr(state));
      const uView = new Uint32Array(mem, uPtr, 80);
      device.queue.writeBuffer(uniformBuf, 0, new Uint8Array(mem, uPtr, 320));
      device.queue.writeBuffer(partsBuf, 0, new Uint8Array(mem, pPtr, 10240));
      const gen = typeof app.mesh_generation === 'function' ? Number(app.mesh_generation(state)) : 0;
      let bgDirty = false;
      if (gen !== lastGen) {
        const vCount = Number(app.mesh_verts_count(state));
        const vBytes = Math.max(40, vCount * 40);
        if (vBytes > vertCap) {
          vertBuf.destroy();
          vertCap = Math.max(vBytes, vertCap * 2);
          vertBuf = device.createBuffer({ size: vertCap, usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST });
          bgDirty = true;
        }
        if (vCount > 0) device.queue.writeBuffer(vertBuf, 0, new Uint8Array(mem, Number(app.mesh_verts_ptr(state)), vCount * 40));
        cachedOp = Number(app.mesh_opaque_count(state));
        cachedXr = Number(app.mesh_xray_count(state));
        cachedTr = Number(app.mesh_trans_count(state));
        const totalIdx = cachedOp + cachedXr + cachedTr;
        const iBytes = Math.max(4, totalIdx * 4);
        if (iBytes > idxCap) {
          idxBuf.destroy();
          idxCap = Math.max(iBytes, idxCap * 2);
          idxBuf = device.createBuffer({ size: idxCap, usage: GPUBufferUsage.INDEX | GPUBufferUsage.COPY_DST });
        }
        if (totalIdx > 0) device.queue.writeBuffer(idxBuf, 0, new Uint8Array(mem, Number(app.mesh_indices_ptr(state)), totalIdx * 4));
        lastGen = gen;
      }
      if (typeof app.mesh_pcb_tex_ptr === 'function' && typeof app.mesh_pcb_tex_w === 'function' && typeof app.mesh_pcb_tex_h === 'function') {
        const pw = Number(app.mesh_pcb_tex_w(state));
        const ph = Number(app.mesh_pcb_tex_h(state));
        const pGen = typeof app.mesh_pcb_tex_gen === 'function' ? Number(app.mesh_pcb_tex_gen(state)) : lastGen;
        if (pw > 0 && ph > 0 && (!pcbUploadedOnce || pGen !== lastPcbGen)) {
          if (pw !== pcbW || ph !== pcbH) {
            pcbTex.destroy();
            pcbW = pw; pcbH = ph;
            pcbTex = device.createTexture({ size: [pcbW, pcbH], format: 'rgba8unorm', usage: GPUTextureUsage.TEXTURE_BINDING | GPUTextureUsage.COPY_DST });
            bgDirty = true;
          }
          device.queue.writeTexture(
            { texture: pcbTex },
            new Uint8Array(mem, Number(app.mesh_pcb_tex_ptr(state)), pcbW * pcbH * 4),
            { bytesPerRow: pcbW * 4, rowsPerImage: pcbH },
            { width: pcbW, height: pcbH }
          );
          lastPcbGen = pGen;
          pcbUploadedOnce = true;
        }
      }
      if (typeof app.backdrop_ptr === 'function' && typeof app.backdrop_w === 'function' && typeof app.backdrop_h === 'function') {
        const bw = Number(app.backdrop_w(state));
        const bh = Number(app.backdrop_h(state));
        const bGen = typeof app.backdrop_gen === 'function' ? Number(app.backdrop_gen(state)) : 0;
        if (bw > 1 && bh > 1 && bGen > 0) {
          if (bw !== backdropW || bh !== backdropH) {
            backdropTex.destroy();
            backdropW = bw; backdropH = bh;
            backdropTex = device.createTexture({ size: [backdropW, backdropH], format: 'rgba8unorm', usage: GPUTextureUsage.TEXTURE_BINDING | GPUTextureUsage.COPY_DST });
            bgDirty = true;
            lastBackdropGen = -1;
          }
          if (bGen !== lastBackdropGen) {
            device.queue.writeTexture(
              { texture: backdropTex },
              new Uint8Array(mem, Number(app.backdrop_ptr(state)), backdropW * backdropH * 4),
              { bytesPerRow: backdropW * 4, rowsPerImage: backdropH },
              { width: backdropW, height: backdropH }
            );
            lastBackdropGen = bGen;
          }
        } else if (backdropW !== 1 || backdropH !== 1) {
          backdropTex.destroy();
          backdropW = 1; backdropH = 1;
          backdropTex = device.createTexture({ size: [1, 1], format: 'rgba8unorm', usage: GPUTextureUsage.TEXTURE_BINDING | GPUTextureUsage.COPY_DST });
          bgDirty = true;
          lastBackdropGen = 0;
        }
      }
      if (typeof app.gpu_screen_ptr === 'function' && typeof app.gpu_screen_len === 'function') {
        const rawLen = Number(app.gpu_screen_len(state));
        if (rawLen > 0) {
          const sw = uView[40] || 240, sh = uView[41] || 160;
          const pixCount = sw * sh;
          const uploadBytes = (pixCount > 0 && rawLen === pixCount) ? (pixCount * 2) : rawLen;
          const aligned = (uploadBytes + 3) & ~3;
          if (aligned > screenCap) {
            screenBuf.destroy();
            screenCap = aligned;
            screenBuf = device.createBuffer({ size: screenCap, usage: GPUBufferUsage.STORAGE | GPUBufferUsage.COPY_DST });
            bgDirty = true;
          }
          const scrPtr = Number(app.gpu_screen_ptr(state));
          device.queue.writeBuffer(screenBuf, 0, new Uint8Array(mem, scrPtr, uploadBytes));
        }
      }
      if (bgDirty) {
        shadowBindGroup = makeShadowBG();
        bindGroup = makeBG();
      }
      const xrayOn = (uView[2] & 2) !== 0;
      const shadowsOn = (uView[2] & 32) !== 0;
      const opDraw = xrayOn ? cachedOp : (cachedOp + cachedXr);
      const trFirst = opDraw;
      const trDraw = xrayOn ? (cachedXr + cachedTr) : cachedTr;
      if (shadowsOn && opDraw > 0) {
        const spass = encoder.beginRenderPass({
          colorAttachments: [],
          depthStencilAttachment: {
            view: shadowTex.createView(),
            depthClearValue: 1.0,
            depthLoadOp: 'clear',
            depthStoreOp: 'store'
          }
        });
        spass.setPipeline(shadowPipeline);
        spass.setBindGroup(0, shadowBindGroup);
        spass.setIndexBuffer(idxBuf, 'uint32');
        spass.drawIndexed(opDraw, 1, 0, 0, 0);
        spass.end();
      }
      const pass = encoder.beginRenderPass({
        colorAttachments: [{
          view: msaaTex.createView(),
          resolveTarget: targetTex.createView(),
          loadOp: 'clear',
          clearValue: { r: 0.051, g: 0.063, b: 0.086, a: 1.0 },
          storeOp: 'discard'
        }],
        depthStencilAttachment: {
          view: depthTex.createView(),
          depthClearValue: 1.0,
          depthLoadOp: 'clear',
          depthStoreOp: 'discard'
        }
      });
      pass.setPipeline(bgPipeline);
      pass.setBindGroup(0, bindGroup);
      pass.draw(3, 1, 0, 0);
      if (opDraw > 0) {
        pass.setPipeline(opaquePipeline);
        pass.setBindGroup(0, bindGroup);
        pass.setIndexBuffer(idxBuf, 'uint32');
        pass.drawIndexed(opDraw, 1, 0, 0, 0);
      }
      if (trDraw > 0) {
        pass.setPipeline(transPipeline);
        pass.setBindGroup(0, bindGroup);
        pass.setIndexBuffer(idxBuf, 'uint32');
        pass.drawIndexed(trDraw, 1, trFirst, 0, 0);
      }
      pass.end();
    }
  };
}

function createScene3DWebGL2(gl) {
  const UNIFORMS_GLSL = `
layout(std140) uniform UniformsUBO {
  uvec4 u_meta;
  vec4 u_vp0; vec4 u_vp1; vec4 u_vp2; vec4 u_vp3;
  vec4 u_cam_pos;
  vec4 u_viewport_wh_flags;
  vec4 u_light_dir;
  uvec4 u_sel_hover_bg;
  vec4 u_screen_params;
  uvec4 u_screen_dims;
  vec4 u_lvp0; vec4 u_lvp1; vec4 u_lvp2; vec4 u_lvp3;
  uvec4 u_r0; uvec4 u_r1; uvec4 u_r2; uvec4 u_r3; uvec4 u_r4;
};`;

  const VS_FULL = `#version 300 es
precision highp float;
precision highp int;
out vec2 v_uv;
void main() {
  vec2 pts[3] = vec2[3](vec2(-1.0, -1.0), vec2(3.0, -1.0), vec2(-1.0, 3.0));
  vec2 p = pts[gl_VertexID % 3];
  gl_Position = vec4(p, 0.9999, 1.0);
  v_uv = vec2(p.x * 0.5 + 0.5, 0.5 - p.y * 0.5);
}`;

  const FS_BG = `#version 300 es
precision highp float;
precision highp int;
${UNIFORMS_GLSL}
uniform sampler2D u_backdrop_tex;
in vec2 v_uv;
out vec4 fragColor;
vec3 unpack_rgb24(uint hex) {
  return vec3(float((hex >> 16u) & 255u), float((hex >> 8u) & 255u), float(hex & 255u)) / 255.0;
}
void main() {
  ivec2 bdims = textureSize(u_backdrop_tex, 0);
  if (bdims.x > 1 && bdims.y > 1) {
    fragColor = vec4(texture(u_backdrop_tex, clamp(v_uv, 0.0, 1.0)).rgb, 1.0);
    return;
  }
  vec3 top_c = unpack_rgb24(u_sel_hover_bg.z);
  vec3 bot_c = unpack_rgb24(u_sel_hover_bg.w);
  float t = clamp(v_uv.y, 0.0, 1.0);
  vec2 c_off = v_uv - vec2(0.5, 0.46);
  float d2 = dot(c_off, c_off);
  float glow = 0.055 / (1.0 + 6.0 * d2);
  float vignette = 1.0 - clamp(d2 * 0.42, 0.0, 0.28);
  vec3 col = mix(top_c, bot_c, t) * vignette + vec3(glow, glow * 1.05, glow * 1.16);
  fragColor = vec4(clamp(col, 0.0, 1.0), 1.0);
}`;

  const VS_SHADOW = `#version 300 es
precision highp float;
precision highp int;
const uint PART_HIDDEN = 1u;
layout(location = 0) in vec3 a_pos;
layout(location = 4) in uint a_meta;
${UNIFORMS_GLSL}
layout(std140) uniform PartsUBO {
  vec4 u_parts[640];
};
void main() {
  uint part_id = a_meta & 255u;
  uint idx = (part_id & 127u) * 5u;
  uint sf = floatBitsToUint(u_parts[idx + 4u].x);
  if ((sf & PART_HIDDEN) != 0u) {
    gl_Position = vec4(0.0, 0.0, 2.0, 1.0);
    return;
  }
  vec3 wp = (u_parts[idx] * a_pos.x + u_parts[idx + 1u] * a_pos.y + u_parts[idx + 2u] * a_pos.z + u_parts[idx + 3u]).xyz;
  vec4 clip = u_lvp0 * wp.x + u_lvp1 * wp.y + u_lvp2 * wp.z + u_lvp3;
  clip.z = 2.0 * clip.z - clip.w;
  gl_Position = clip;
}`;

  const FS_SHADOW = `#version 300 es
precision highp float;
void main() {}`;

  const VS_MESH = `#version 300 es
precision highp float;
precision highp int;
const uint PART_HIDDEN = 1u;
layout(location = 0) in vec3 a_pos;
layout(location = 1) in vec3 a_nrm;
layout(location = 2) in vec2 a_uv;
layout(location = 3) in uint a_col;
layout(location = 4) in uint a_meta;
${UNIFORMS_GLSL}
layout(std140) uniform PartsUBO {
  vec4 u_parts[640];
};
out vec3 v_world_pos;
out vec3 v_world_nrm;
out vec2 v_uv;
out vec4 v_albedo;
out float v_ao;
flat out uint v_part_id;
flat out uint v_mat_flags;
flat out uint v_state_flags;
void main() {
  uint part_id = a_meta & 255u;
  uint mat_flags = (a_meta >> 8u) & 65535u;
  uint ao_byte = (a_meta >> 24u) & 255u;
  uint idx = (part_id & 127u) * 5u;
  vec4 c0 = u_parts[idx];
  vec4 c1 = u_parts[idx + 1u];
  vec4 c2 = u_parts[idx + 2u];
  vec4 c3 = u_parts[idx + 3u];
  uint sf = floatBitsToUint(u_parts[idx + 4u].x);
  v_part_id = part_id;
  v_mat_flags = mat_flags;
  v_state_flags = sf;
  v_ao = (ao_byte < 16u) ? 1.0 : (float(ao_byte) / 255.0);
  v_uv = a_uv;
  v_albedo = vec4(
    float(a_col & 255u) / 255.0,
    float((a_col >> 8u) & 255u) / 255.0,
    float((a_col >> 16u) & 255u) / 255.0,
    float((a_col >> 24u) & 255u) / 255.0
  );
  if ((sf & PART_HIDDEN) != 0u) {
    gl_Position = vec4(0.0, 0.0, 2.0, 1.0);
    v_world_pos = vec3(0.0);
    v_world_nrm = vec3(0.0, 0.0, 1.0);
    return;
  }
  vec3 wp = (c0 * a_pos.x + c1 * a_pos.y + c2 * a_pos.z + c3).xyz;
  vec3 wn = (c0 * a_nrm.x + c1 * a_nrm.y + c2 * a_nrm.z).xyz;
  v_world_pos = wp;
  float nlen = length(wn);
  v_world_nrm = (nlen > 1e-6) ? (wn / nlen) : vec3(0.0, 0.0, 1.0);
  vec4 clip = u_vp0 * wp.x + u_vp1 * wp.y + u_vp2 * wp.z + u_vp3;
  clip.z = 2.0 * clip.z - clip.w;
  gl_Position = clip;
}`;

  const FS_COMMON = `#version 300 es
precision highp float;
precision highp int;
const uint MAT_WOOD_SATIN = 1u;
const uint MAT_METAL = 2u;
const uint MAT_PCB_MASK = 4u;
const uint MAT_COPPER = 8u;
const uint MAT_GLASS = 16u;
const uint MAT_EMISSIVE = 32u;
const uint MAT_SCREEN = 64u;
const uint MAT_CUTAWAY = 128u;
const uint MAT_XRAY = 256u;
const uint MAT_ABS_PLASTIC = 512u;
const uint MAT_GLACIER_SHELL = 1024u;
const uint MAT_RUBBER = 2048u;
const uint MAT_GOLD_ENIG = 4096u;
const uint MAT_EPOXY_IC = 8192u;
const uint MAT_BRUSHED_METAL = 16384u;
const uint MAT_PCB_TEXTURED = 32768u;
const uint UFLAG_HAS_SCREEN = 1u;
const uint UFLAG_XRAY = 2u;
const uint UFLAG_CUTAWAY = 4u;
const uint UFLAG_CUTAWAY_KEEP_LESS = 8u;
const uint UFLAG_HAS_SHADOWS = 32u;
const uint UFLAG_HAS_PCB_TEX = 64u;
const uint DISPLAY_AGB_REFLECTIVE = 1u;
const uint DISPLAY_DMG_OLIVE = 2u;
const uint DISPLAY_OLED = 3u;
const uint PART_EMISSIVE = 2u;
const uint PART_HIGHLIGHT = 4u;
const uint PART_TRANSLUCENT = 8u;
const float PI_F = 3.14159265;
${UNIFORMS_GLSL}
uniform sampler2D u_lcd_tex;
uniform sampler2D u_pcb_tex;
uniform sampler2D u_shadow_tex;
in vec3 v_world_pos;
in vec3 v_world_nrm;
in vec2 v_uv;
in vec4 v_albedo;
in float v_ao;
flat in uint v_part_id;
flat in uint v_mat_flags;
flat in uint v_state_flags;
out vec4 fragColor;
vec3 aces_tonemap(vec3 x) {
  return clamp((x * (2.51 * x + 0.03)) / (x * (2.43 * x + 0.59) + 0.14), 0.0, 1.0);
}
vec3 eval_ggx(vec3 n, vec3 v, vec3 l, vec3 base, vec3 f0, float a2, float k_diff, float ndv, vec3 light_col) {
  float ndl = max(0.0, dot(n, l));
  if (ndl <= 1e-4) return vec3(0.0);
  vec3 h = normalize(l + v);
  float ndh = max(0.0, dot(n, h));
  float hdv = max(0.0, dot(h, v));
  float d_den = ndh * ndh * (a2 - 1.0) + 1.0;
  float ndf = a2 / (PI_F * d_den * d_den + 1e-4);
  float om = 1.0 - hdv;
  float om5 = om * om * om * om * om;
  vec3 fres = f0 + (vec3(1.0) - f0) * om5;
  float vis = 0.25 / (ndv * ndl + 0.14);
  return (k_diff * base + fres * (ndf * vis)) * light_col * ndl;
}
float sample_shadow_pcf(vec3 world_pos, vec3 n, float ndl) {
  if ((u_meta.z & UFLAG_HAS_SHADOWS) == 0u) return 1.0;
  float world_span = 2.0 / max(length(u_lvp0.xyz), 1e-4);
  float n_off = clamp(world_span * 0.0014, 0.012, 0.25);
  vec3 p_off = world_pos + n * n_off;
  vec4 lc = u_lvp0 * p_off.x + u_lvp1 * p_off.y + u_lvp2 * p_off.z + u_lvp3;
  vec2 suv = vec2(lc.x * 0.5 + 0.5, lc.y * 0.5 + 0.5);
  float ref_z = lc.z;
  if (suv.x < 0.002 || suv.x > 0.998 || suv.y < 0.002 || suv.y > 0.998 || ref_z <= 0.0 || ref_z >= 1.0) return 1.0;
  float bias = max(0.0012, u_light_dir.w * (1.0 - ndl));
  float texel = 1.0 / 1024.0;
  float lit_sum = 0.0;
  for (int dy = -1; dy <= 1; ++dy) {
    for (int dx = -1; dx <= 1; ++dx) {
      float d = texture(u_shadow_tex, suv + vec2(float(dx), float(dy)) * texel).r;
      lit_sum += ((ref_z - bias) <= d) ? 1.0 : 0.0;
    }
  }
  return mix(0.28, 1.0, lit_sum / 9.0);
}
bool check_cutaway() {
  if ((u_meta.z & UFLAG_CUTAWAY) == 0u || (v_mat_flags & MAT_CUTAWAY) == 0u) return false;
  uint axis = u_meta.w;
  float c = (axis == 0u) ? v_world_pos.x : ((axis == 1u) ? v_world_pos.y : v_world_pos.z);
  bool keep_less = (u_meta.z & UFLAG_CUTAWAY_KEEP_LESS) != 0u;
  return keep_less ? (c > u_cam_pos.w) : (c < u_cam_pos.w);
}
vec3 shade_surface(float uv_fw, bool is_opaque) {
  vec3 eye = u_cam_pos.xyz;
  vec3 v = normalize(eye - v_world_pos);
  vec3 n = normalize(v_world_nrm);
  if (!gl_FrontFacing && dot(n, v) < 0.0) n = -n;
  uint mf = v_mat_flags;
  uint sf = v_state_flags;
  vec3 base = v_albedo.rgb;
  vec3 key_l = normalize(u_light_dir.xyz);
  if ((mf & MAT_SCREEN) != 0u) {
    float powered = u_screen_params.z;
    float bright = u_screen_params.x;
    float sub_str = u_screen_params.y;
    uint profile = u_screen_dims.w;
    vec3 lcd = vec3(0.045, 0.060, 0.055);
    if (powered > 0.5 && (u_meta.z & UFLAG_HAS_SCREEN) != 0u && u_screen_dims.x > 0u && u_screen_dims.y > 0u) {
      vec2 uv = clamp(v_uv, 0.0, 0.9999);
      vec3 tex_rgb = texture(u_lcd_tex, uv).rgb;
      vec2 dims = vec2(float(u_screen_dims.x), float(u_screen_dims.y));
      vec2 cell = fract(uv * dims);
      float px_size = uv_fw * float(max(u_screen_dims.x, u_screen_dims.y));
      float zoom_fade = clamp((0.12 - px_size) * 14.0, 0.0, 1.0);
      float eff_sub = sub_str * zoom_fade;
      float row_mask = (cell.y > 0.88) ? mix(1.0, 0.80, eff_sub) : 1.0;
      vec3 stripe = vec3((cell.x < 0.333) ? 1.15 : 0.80, (cell.x >= 0.333 && cell.x < 0.666) ? 1.15 : 0.80, (cell.x >= 0.666) ? 1.15 : 0.80);
      vec3 sub_mask = mix(vec3(1.0), stripe, eff_sub) * row_mask;
      lcd = clamp(tex_rgb * sub_mask * bright, 0.0, 1.0);
    }
    vec3 h = normalize(key_l + v);
    float ndv = max(0.01, dot(n, v));
    float omv_s = 1.0 - ndv;
    float spec = pow(max(0.0, dot(n, h)), 140.0) * 0.16;
    float fres = omv_s * omv_s * omv_s * omv_s * omv_s * 0.06;
    return clamp(lcd + vec3(spec + fres), 0.0, 1.0);
  }
  if ((mf & MAT_EMISSIVE) != 0u || (sf & PART_EMISSIVE) != 0u) return clamp(base * 1.45 + vec3(0.14), 0.0, 1.0);
  bool is_abs = (mf & MAT_ABS_PLASTIC) != 0u;
  bool is_brushed = (mf & MAT_BRUSHED_METAL) != 0u;
  bool is_pcb_tex = (mf & MAT_PCB_TEXTURED) != 0u && (u_meta.z & UFLAG_HAS_PCB_TEX) != 0u;
  bool is_pcb = (mf & MAT_PCB_MASK) != 0u || is_pcb_tex;
  bool is_gold = (mf & MAT_GOLD_ENIG) != 0u;
  bool is_copper = (mf & MAT_COPPER) != 0u;
  bool is_metal = (mf & (MAT_METAL | MAT_COPPER | MAT_GOLD_ENIG | MAT_BRUSHED_METAL)) != 0u;
  bool is_plain_metal = (mf & MAT_METAL) != 0u && !is_brushed && !is_gold && !is_copper;
  bool is_glass = (mf & (MAT_GLASS | MAT_GLACIER_SHELL)) != 0u;
  bool is_ic = (mf & MAT_EPOXY_IC) != 0u;
  bool is_rubber = (mf & MAT_RUBBER) != 0u;
  float pcb_met = 0.0, abs_grain = 0.0, brush_sig = 0.0, metal_sig = 0.0;
  if (is_pcb_tex) {
    vec4 ps = texture(u_pcb_tex, clamp(v_uv, 0.0, 1.0));
    base = ps.rgb;
    pcb_met = clamp((1.0 - ps.a) * 3.2, 0.0, 0.95);
  } else if (is_brushed) {
    float b_s1 = sin(v_world_pos.y * 44.0 + v_world_pos.z * 9.0 + sin(v_world_pos.x * 3.5) * 0.6);
    float b_s2 = sin(v_world_pos.z * 78.0 + v_world_pos.y * 19.0 - v_world_pos.x * 2.2);
    float b_s3 = cos(v_world_pos.x * 52.0 + v_world_pos.y * 112.0 + v_world_pos.z * 31.0);
    brush_sig = b_s1 * 0.50 + b_s2 * 0.32 + b_s3 * 0.18;
    base = clamp(base * (1.0 + brush_sig * 0.042), 0.0, 1.0);
    n = normalize(n + vec3(brush_sig * 0.014, brush_sig * 0.022, -brush_sig * 0.010));
  } else if (is_plain_metal) {
    metal_sig = sin(v_world_pos.x * 38.0 + v_world_pos.z * 62.0) * 0.55 + sin(v_world_pos.y * 46.0 - v_world_pos.z * 24.0) * 0.45;
    base = clamp(base * (1.0 + metal_sig * 0.020), 0.0, 1.0);
  } else if (is_abs) {
    float g1 = sin(v_world_pos.x * 58.0 + v_world_pos.z * 37.0) * cos(v_world_pos.y * 61.0 - v_world_pos.z * 43.0);
    float g2 = sin(v_world_pos.x * 131.0 - v_world_pos.y * 97.0 + v_world_pos.z * 83.0);
    abs_grain = g1 * 0.65 + g2 * 0.35;
    base = clamp(base * (1.0 + abs_grain * 0.018), 0.0, 1.0);
    n = normalize(n + vec3(g1 * 0.012, g2 * 0.012, (g1 - g2) * 0.007));
  }
  float rough = 0.44;
  if (is_pcb_tex) rough = mix(0.36, 0.16, pcb_met);
  else if (is_glass) rough = 0.10;
  else if (is_gold) rough = 0.15;
  else if (is_brushed) rough = clamp(0.24 + brush_sig * 0.055, 0.16, 0.33);
  else if (is_plain_metal) rough = clamp(0.22 + metal_sig * 0.032, 0.16, 0.28);
  else if (is_metal) rough = 0.22;
  else if (is_abs) rough = clamp(0.31 + abs_grain * 0.040, 0.27, 0.36);
  else if (is_pcb) rough = 0.36;
  else if (is_ic) rough = 0.54;
  else if (is_rubber) rough = 0.70;
  float metallic = is_pcb_tex ? pcb_met : (is_gold ? 0.96 : (is_brushed ? 0.94 : (is_metal ? 0.93 : 0.0)));
  vec3 f0 = mix(vec3(0.04), base, metallic);
  float a2 = rough * rough * rough * rough;
  float k_diff = (1.0 - metallic) / PI_F;
  float ndv = max(0.001, dot(n, v));
  float ndl_key = max(0.0, dot(n, key_l));
  float alpha_ao = is_opaque ? clamp(v_albedo.a, 0.28, 1.0) : 1.0;
  float ao = alpha_ao * clamp(v_ao, 0.06, 1.0);
  float spec_ao = clamp(ao * (0.22 + 0.78 * ao), 0.04, 1.0);
  float sh_vis = is_opaque ? sample_shadow_pcf(v_world_pos, n, ndl_key) : 1.0;
  vec3 fill_l = normalize(vec3(-0.72, 0.42, 0.56));
  vec3 rim_l = normalize(vec3(-0.38, 0.64, -0.66));
  vec3 c_key = eval_ggx(n, v, key_l, base, f0, a2, k_diff, ndv, vec3(2.62, 2.54, 2.40));
  vec3 c_fill = eval_ggx(n, v, fill_l, base, f0, a2, k_diff, ndv, vec3(0.88, 0.99, 1.16));
  vec3 c_rim = eval_ggx(n, v, rim_l, base, f0, a2, k_diff, ndv, vec3(1.32, 1.38, 1.50));
  vec3 lit = c_key * mix(0.36, 1.0, ao) * sh_vis + (c_fill + c_rim) * ao;
  if (is_glass) {
    vec3 h_cc = normalize(key_l + v);
    lit += vec3(pow(max(0.0, dot(n, h_cc)), 160.0) * 0.45);
  } else if (is_abs) {
    vec3 h_ab = normalize(key_l + v);
    float ndh_a = max(0.0, dot(n, h_ab));
    float om_a = 1.0 - max(0.0, dot(h_ab, v));
    float om_a2 = om_a * om_a;
    float f_ab = 0.04 + 0.96 * om_a2 * om_a2 * om_a;
    float sat_k = (pow(ndh_a, 64.0) * 0.46 + pow(ndh_a, 16.0) * 0.08) * (0.40 + 2.20 * f_ab) * ndl_key * sh_vis * spec_ao;
    vec3 h_rm = normalize(rim_l + v);
    float sat_r = pow(max(0.0, dot(n, h_rm)), 32.0) * 0.24 * max(0.0, dot(n, rim_l)) * spec_ao;
    lit += vec3(1.02, 1.00, 0.97) * sat_k + vec3(0.92, 0.96, 1.05) * sat_r;
  }
  float hemi = 0.5 + 0.5 * n.y;
  float bounce = max(0.0, -n.y);
  vec3 refl = reflect(-v, n);
  float sb_lobe = pow(max(0.0, refl.y), mix(42.0, 5.0, rough)) * (0.28 - 0.18 * rough);
  float omv = 1.0 - ndv;
  float omv2 = omv * omv;
  float omv3 = omv2 * omv;
  float omv4 = omv2 * omv2;
  vec3 fres_v = f0 + (vec3(1.0) - f0) * (omv4 * omv);
  vec3 env_spec = fres_v * (vec3(0.34, 0.40, 0.50) * (0.35 + 0.65 * hemi) + vec3(1.02, 1.01, 1.00) * sb_lobe);
  float graz = omv3 * (0.55 + 0.45 * hemi) * (1.0 - 0.45 * rough);
  if (is_metal) env_spec += f0 * (graz * 0.28);
  else if (is_abs) env_spec += vec3(0.84, 0.90, 1.00) * (graz * 0.24);
  else env_spec += vec3(0.72, 0.80, 0.94) * (graz * 0.08);
  vec3 amb_diff = (mix(vec3(0.14, 0.16, 0.21), vec3(0.34, 0.39, 0.48), hemi) + vec3(0.17, 0.18, 0.21) * bounce) * base * (1.0 - 0.55 * metallic);
  vec3 tm = aces_tonemap(amb_diff * ao + env_spec * spec_ao + lit);
  bool sel = (v_part_id != 0u && v_part_id == u_sel_hover_bg.x) || ((sf & PART_HIGHLIGHT) != 0u);
  bool hov = (v_part_id != 0u && v_part_id == u_sel_hover_bg.y);
  float rim_f = omv * omv;
  if (sel) tm += vec3(0.38, 0.25, 0.06) * rim_f + vec3(0.08, 0.05, 0.01);
  else if (hov) tm += vec3(0.14, 0.22, 0.30) * rim_f + vec3(0.03, 0.05, 0.07);
  return clamp(tm, 0.0, 1.0);
}`;

  const FS_OPAQUE = FS_COMMON + `\nvoid main() { float uv_fw = max(fwidth(v_uv.x), fwidth(v_uv.y)); if (check_cutaway()) discard; fragColor = vec4(shade_surface(uv_fw, true), 1.0); }`;
  const FS_TRANS = FS_COMMON + `
void main() {
  float uv_fw = max(fwidth(v_uv.x), fwidth(v_uv.y));
  if (check_cutaway()) discard;
  vec3 rgb = shade_surface(uv_fw, false);
  vec3 v = normalize(u_cam_pos.xyz - v_world_pos);
  vec3 n = normalize(v_world_nrm);
  if (!gl_FrontFacing && dot(n, v) < 0.0) n = -n;
  float ndv = abs(dot(n, v));
  float fres = pow(1.0 - ndv, 3.0);
  float eff_a;
  if ((v_mat_flags & MAT_GLASS) != 0u) {
    vec3 key_l = normalize(u_light_dir.xyz);
    float glass_spec = pow(max(0.0, dot(n, normalize(key_l + v))), 160.0) * 0.45;
    rgb = clamp(rgb + vec3(glass_spec), 0.0, 1.0);
    eff_a = clamp(0.06 + fres * 0.32 + glass_spec * 0.50, 0.04, 0.55);
  } else {
    float base_a = v_albedo.a;
    if ((v_mat_flags & MAT_GLACIER_SHELL) != 0u) {
      base_a = 0.32;
      rgb = mix(rgb, vec3(0.76, 0.88, 0.96), fres * 0.35);
    } else if (((u_meta.z & UFLAG_XRAY) != 0u && (v_mat_flags & MAT_XRAY) != 0u) || ((v_state_flags & PART_TRANSLUCENT) != 0u)) {
      base_a = u_viewport_wh_flags.z;
    }
    eff_a = clamp(base_a + fres * 0.44, 0.05, 0.92);
  }
  fragColor = vec4(rgb, eff_a);
}`;

  function makeProg(vsSrc, fsSrc) {
    const vs = gl.createShader(gl.VERTEX_SHADER);
    gl.shaderSource(vs, vsSrc);
    gl.compileShader(vs);
    if (!gl.getShaderParameter(vs, gl.COMPILE_STATUS)) { console.error('3D VS:', gl.getShaderInfoLog(vs)); return null; }
    const fs = gl.createShader(gl.FRAGMENT_SHADER);
    gl.shaderSource(fs, fsSrc);
    gl.compileShader(fs);
    if (!gl.getShaderParameter(fs, gl.COMPILE_STATUS)) { console.error('3D FS:', gl.getShaderInfoLog(fs)); return null; }
    const p = gl.createProgram();
    gl.attachShader(p, vs); gl.attachShader(p, fs); gl.linkProgram(p);
    gl.deleteShader(vs); gl.deleteShader(fs);
    if (!gl.getProgramParameter(p, gl.LINK_STATUS)) { console.error('3D link:', gl.getProgramInfoLog(p)); return null; }
    return p;
  }

  const shadowProg = makeProg(VS_SHADOW, FS_SHADOW);
  const bgProg = makeProg(VS_FULL, FS_BG);
  const opProg = makeProg(VS_MESH, FS_OPAQUE);
  const trProg = makeProg(VS_MESH, FS_TRANS);
  if (!shadowProg || !bgProg || !opProg || !trProg) return null;

  const uProgs = [shadowProg, bgProg, opProg, trProg];
  for (let i = 0; i < uProgs.length; i++) {
    const ub = gl.getUniformBlockIndex(uProgs[i], 'UniformsUBO');
    if (ub !== gl.INVALID_INDEX) gl.uniformBlockBinding(uProgs[i], ub, 0);
  }
  const pProgs = [shadowProg, opProg, trProg];
  for (let i = 0; i < pProgs.length; i++) {
    const pb = gl.getUniformBlockIndex(pProgs[i], 'PartsUBO');
    if (pb !== gl.INVALID_INDEX) gl.uniformBlockBinding(pProgs[i], pb, 1);
  }
  gl.useProgram(bgProg);
  gl.uniform1i(gl.getUniformLocation(bgProg, 'u_backdrop_tex'), 4);
  gl.useProgram(opProg);
  gl.uniform1i(gl.getUniformLocation(opProg, 'u_lcd_tex'), 0);
  gl.uniform1i(gl.getUniformLocation(opProg, 'u_pcb_tex'), 2);
  gl.uniform1i(gl.getUniformLocation(opProg, 'u_shadow_tex'), 3);
  gl.useProgram(trProg);
  gl.uniform1i(gl.getUniformLocation(trProg, 'u_lcd_tex'), 0);
  gl.uniform1i(gl.getUniformLocation(trProg, 'u_pcb_tex'), 2);
  gl.uniform1i(gl.getUniformLocation(trProg, 'u_shadow_tex'), 3);

  const uniformBuf = gl.createBuffer();
  gl.bindBuffer(gl.UNIFORM_BUFFER, uniformBuf);
  gl.bufferData(gl.UNIFORM_BUFFER, 320, gl.DYNAMIC_DRAW);
  gl.bindBufferBase(gl.UNIFORM_BUFFER, 0, uniformBuf);

  const partsBuf = gl.createBuffer();
  gl.bindBuffer(gl.UNIFORM_BUFFER, partsBuf);
  gl.bufferData(gl.UNIFORM_BUFFER, 10240, gl.DYNAMIC_DRAW);
  gl.bindBufferBase(gl.UNIFORM_BUFFER, 1, partsBuf);

  const emptyVao = gl.createVertexArray();
  const meshVao = gl.createVertexArray();
  const vertBuf = gl.createBuffer();
  const idxBuf = gl.createBuffer();
  gl.bindVertexArray(meshVao);
  gl.bindBuffer(gl.ARRAY_BUFFER, vertBuf);
  gl.enableVertexAttribArray(0); gl.vertexAttribPointer(0, 3, gl.FLOAT, false, 40, 0);
  gl.enableVertexAttribArray(1); gl.vertexAttribPointer(1, 3, gl.FLOAT, false, 40, 12);
  gl.enableVertexAttribArray(2); gl.vertexAttribPointer(2, 2, gl.FLOAT, false, 40, 24);
  gl.enableVertexAttribArray(3); gl.vertexAttribIPointer(3, 1, gl.UNSIGNED_INT, 40, 32);
  gl.enableVertexAttribArray(4); gl.vertexAttribIPointer(4, 1, gl.UNSIGNED_INT, 40, 36);
  gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, idxBuf);
  gl.bindVertexArray(null);

  const lcdTex = gl.createTexture();
  let lcdW = 240, lcdH = 160;
  let lcdRgba = new Uint8Array(lcdW * lcdH * 4);
  gl.activeTexture(gl.TEXTURE0);
  gl.bindTexture(gl.TEXTURE_2D, lcdTex);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, lcdW, lcdH, 0, gl.RGBA, gl.UNSIGNED_BYTE, lcdRgba);

  const pcbTex = gl.createTexture();
  let pcbW = 1, pcbH = 1;
  gl.activeTexture(gl.TEXTURE2);
  gl.bindTexture(gl.TEXTURE_2D, pcbTex);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.LINEAR);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([22, 94, 61, 255]));

  const backdropTex = gl.createTexture();
  let backdropW = 1, backdropH = 1, lastBackdropGen = -1;
  gl.activeTexture(gl.TEXTURE4);
  gl.bindTexture(gl.TEXTURE_2D, backdropTex);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([11, 11, 33, 255]));

  const shadowTex = gl.createTexture();
  gl.activeTexture(gl.TEXTURE3);
  gl.bindTexture(gl.TEXTURE_2D, shadowTex);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MIN_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_MAG_FILTER, gl.NEAREST);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_S, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_WRAP_T, gl.CLAMP_TO_EDGE);
  gl.texParameteri(gl.TEXTURE_2D, gl.TEXTURE_COMPARE_MODE, gl.NONE);
  gl.texImage2D(gl.TEXTURE_2D, 0, gl.DEPTH_COMPONENT24, 1024, 1024, 0, gl.DEPTH_COMPONENT, gl.UNSIGNED_INT, null);

  const shadowFbo = gl.createFramebuffer();
  gl.bindFramebuffer(gl.FRAMEBUFFER, shadowFbo);
  gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.TEXTURE_2D, shadowTex, 0);
  gl.drawBuffers([gl.NONE]);
  gl.readBuffer(gl.NONE);
  const shadowFboOk = gl.checkFramebufferStatus(gl.FRAMEBUFFER) === gl.FRAMEBUFFER_COMPLETE;
  gl.bindFramebuffer(gl.FRAMEBUFFER, null);

  const msaaSamples = Math.min(4, gl.getParameter(gl.MAX_SAMPLES) || 4);
  const msaaFbo = gl.createFramebuffer();
  const msaaColorRb = gl.createRenderbuffer();
  const msaaDepthRb = gl.createRenderbuffer();
  const fallbackDepthRb = gl.createRenderbuffer();
  let rtW = 0, rtH = 0, msaaOk = false;

  function allocTargets(w, h) {
    rtW = Math.max(1, w); rtH = Math.max(1, h);
    gl.bindRenderbuffer(gl.RENDERBUFFER, fallbackDepthRb);
    gl.renderbufferStorage(gl.RENDERBUFFER, gl.DEPTH_COMPONENT24, rtW, rtH);
    if (msaaSamples <= 1) { msaaOk = false; return; }
    gl.bindFramebuffer(gl.FRAMEBUFFER, msaaFbo);
    gl.bindRenderbuffer(gl.RENDERBUFFER, msaaColorRb);
    gl.renderbufferStorageMultisample(gl.RENDERBUFFER, msaaSamples, gl.RGBA8, rtW, rtH);
    gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.RENDERBUFFER, msaaColorRb);
    gl.bindRenderbuffer(gl.RENDERBUFFER, msaaDepthRb);
    gl.renderbufferStorageMultisample(gl.RENDERBUFFER, msaaSamples, gl.DEPTH_COMPONENT24, rtW, rtH);
    gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, msaaDepthRb);
    msaaOk = gl.checkFramebufferStatus(gl.FRAMEBUFFER) === gl.FRAMEBUFFER_COMPLETE;
    gl.bindFramebuffer(gl.FRAMEBUFFER, null);
  }

  let lastGen = -1, lastPcbGen = -1, pcbUploadedOnce = false;
  let cachedOp = 0, cachedXr = 0, cachedTr = 0;

  return {
    isActive: function (app, state, mem) {
      const uPtr = Number(app.mesh_uniforms_ptr(state));
      const uView = new Uint32Array(mem, uPtr, 4);
      return uView[0] === 0x464d5348;
    },
    resize: function (w, h) {
      if (w !== rtW || h !== rtH) allocTargets(w, h);
    },
    renderTo: function (targetFbo, app, state, mem, dirtyMask, w, h) {
      if (w !== rtW || h !== rtH) allocTargets(w, h);
      const uPtr = Number(app.mesh_uniforms_ptr(state));
      const pPtr = Number(app.mesh_parts_ptr(state));
      const uView = new Uint32Array(mem, uPtr, 80);
      gl.bindBuffer(gl.UNIFORM_BUFFER, uniformBuf);
      gl.bufferSubData(gl.UNIFORM_BUFFER, 0, new Uint8Array(mem, uPtr, 320));
      gl.bindBufferBase(gl.UNIFORM_BUFFER, 0, uniformBuf);
      gl.bindBuffer(gl.UNIFORM_BUFFER, partsBuf);
      gl.bufferSubData(gl.UNIFORM_BUFFER, 0, new Uint8Array(mem, pPtr, 10240));
      gl.bindBufferBase(gl.UNIFORM_BUFFER, 1, partsBuf);

      const gen = typeof app.mesh_generation === 'function' ? Number(app.mesh_generation(state)) : 0;
      if (gen !== lastGen) {
        const vCount = Number(app.mesh_verts_count(state));
        cachedOp = Number(app.mesh_opaque_count(state));
        cachedXr = Number(app.mesh_xray_count(state));
        cachedTr = Number(app.mesh_trans_count(state));
        const totalIdx = cachedOp + cachedXr + cachedTr;
        gl.bindVertexArray(meshVao);
        if (vCount > 0) {
          gl.bindBuffer(gl.ARRAY_BUFFER, vertBuf);
          gl.bufferData(gl.ARRAY_BUFFER, new Uint8Array(mem, Number(app.mesh_verts_ptr(state)), vCount * 40), gl.STATIC_DRAW);
        }
        if (totalIdx > 0) {
          gl.bindBuffer(gl.ELEMENT_ARRAY_BUFFER, idxBuf);
          gl.bufferData(gl.ELEMENT_ARRAY_BUFFER, new Uint8Array(mem, Number(app.mesh_indices_ptr(state)), totalIdx * 4), gl.STATIC_DRAW);
        }
        gl.bindVertexArray(null);
        lastGen = gen;
      }

      if (typeof app.mesh_pcb_tex_ptr === 'function' && typeof app.mesh_pcb_tex_w === 'function' && typeof app.mesh_pcb_tex_h === 'function') {
        const pw = Number(app.mesh_pcb_tex_w(state));
        const ph = Number(app.mesh_pcb_tex_h(state));
        const pGen = typeof app.mesh_pcb_tex_gen === 'function' ? Number(app.mesh_pcb_tex_gen(state)) : lastGen;
        if (pw > 0 && ph > 0 && (!pcbUploadedOnce || pGen !== lastPcbGen)) {
          gl.activeTexture(gl.TEXTURE2);
          gl.bindTexture(gl.TEXTURE_2D, pcbTex);
          const pcbBytes = new Uint8Array(mem, Number(app.mesh_pcb_tex_ptr(state)), pw * ph * 4);
          if (pw !== pcbW || ph !== pcbH) {
            pcbW = pw; pcbH = ph;
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, pcbW, pcbH, 0, gl.RGBA, gl.UNSIGNED_BYTE, pcbBytes);
          } else {
            gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, pcbW, pcbH, gl.RGBA, gl.UNSIGNED_BYTE, pcbBytes);
          }
          lastPcbGen = pGen;
          pcbUploadedOnce = true;
        }
      }

      if (typeof app.backdrop_ptr === 'function' && typeof app.backdrop_w === 'function' && typeof app.backdrop_h === 'function') {
        const bw = Number(app.backdrop_w(state));
        const bh = Number(app.backdrop_h(state));
        const bGen = typeof app.backdrop_gen === 'function' ? Number(app.backdrop_gen(state)) : 0;
        gl.activeTexture(gl.TEXTURE4);
        gl.bindTexture(gl.TEXTURE_2D, backdropTex);
        if (bw > 1 && bh > 1 && bGen > 0) {
          if (bw !== backdropW || bh !== backdropH) {
            backdropW = bw; backdropH = bh;
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, backdropW, backdropH, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(mem, Number(app.backdrop_ptr(state)), backdropW * backdropH * 4));
            lastBackdropGen = bGen;
          } else if (bGen !== lastBackdropGen) {
            gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, backdropW, backdropH, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array(mem, Number(app.backdrop_ptr(state)), backdropW * backdropH * 4));
            lastBackdropGen = bGen;
          }
        } else if (backdropW !== 1 || backdropH !== 1) {
          backdropW = 1; backdropH = 1; lastBackdropGen = 0;
          gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, 1, 1, 0, gl.RGBA, gl.UNSIGNED_BYTE, new Uint8Array([11, 11, 33, 255]));
        }
      }

      if (typeof app.gpu_screen_ptr === 'function' && typeof app.gpu_screen_len === 'function') {
        const sw = uView[40] || 240, sh = uView[41] || 160;
        const pixCount = sw * sh;
        const rawLen = Number(app.gpu_screen_len(state));
        const uploadBytes = (pixCount > 0 && rawLen === pixCount) ? (pixCount * 2) : rawLen;
        if (pixCount > 0 && uploadBytes >= pixCount * 2) {
          if (sw !== lcdW || sh !== lcdH) {
            lcdW = sw; lcdH = sh;
            lcdRgba = new Uint8Array(pixCount * 4);
            gl.activeTexture(gl.TEXTURE0);
            gl.bindTexture(gl.TEXTURE_2D, lcdTex);
            gl.texImage2D(gl.TEXTURE_2D, 0, gl.RGBA, lcdW, lcdH, 0, gl.RGBA, gl.UNSIGNED_BYTE, lcdRgba);
          }
          const src16 = new Uint16Array(mem, Number(app.gpu_screen_ptr(state)), pixCount);
          for (let i = 0, o = 0; i < pixCount; i++, o += 4) {
            const p = src16[i];
            const r5 = p & 31, g5 = (p >> 5) & 31, b5 = (p >> 10) & 31;
            lcdRgba[o] = (r5 << 3) | (r5 >> 2);
            lcdRgba[o + 1] = (g5 << 3) | (g5 >> 2);
            lcdRgba[o + 2] = (b5 << 3) | (b5 >> 2);
            lcdRgba[o + 3] = 255;
          }
          gl.activeTexture(gl.TEXTURE0);
          gl.bindTexture(gl.TEXTURE_2D, lcdTex);
          gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, lcdW, lcdH, gl.RGBA, gl.UNSIGNED_BYTE, lcdRgba);
        }
      }

      const xrayOn = (uView[2] & 2) !== 0;
      const shadowsOn = (uView[2] & 32) !== 0;
      const opDraw = xrayOn ? cachedOp : (cachedOp + cachedXr);
      const trFirst = opDraw;
      const trDraw = xrayOn ? (cachedXr + cachedTr) : cachedTr;

      if (shadowFboOk && shadowsOn && opDraw > 0) {
        gl.bindFramebuffer(gl.FRAMEBUFFER, shadowFbo);
        gl.viewport(0, 0, 1024, 1024);
        gl.disable(gl.BLEND);
        gl.disable(gl.CULL_FACE);
        gl.enable(gl.DEPTH_TEST);
        gl.depthFunc(gl.LEQUAL);
        gl.depthMask(true);
        gl.clearDepth(1.0);
        gl.clear(gl.DEPTH_BUFFER_BIT);
        gl.useProgram(shadowProg);
        gl.bindVertexArray(meshVao);
        gl.drawElements(gl.TRIANGLES, opDraw, gl.UNSIGNED_INT, 0);
        gl.bindVertexArray(null);
      }

      if (msaaOk) {
        gl.bindFramebuffer(gl.FRAMEBUFFER, msaaFbo);
      } else {
        gl.bindFramebuffer(gl.FRAMEBUFFER, targetFbo);
        gl.framebufferRenderbuffer(gl.FRAMEBUFFER, gl.DEPTH_ATTACHMENT, gl.RENDERBUFFER, fallbackDepthRb);
      }
      gl.viewport(0, 0, rtW, rtH);
      gl.disable(gl.CULL_FACE);
      gl.depthMask(true);
      gl.clearColor(0.051, 0.063, 0.086, 1.0);
      gl.clearDepth(1.0);
      gl.clear(gl.COLOR_BUFFER_BIT | gl.DEPTH_BUFFER_BIT);

      gl.disable(gl.BLEND);
      gl.disable(gl.DEPTH_TEST);
      gl.depthMask(false);
      gl.activeTexture(gl.TEXTURE4); gl.bindTexture(gl.TEXTURE_2D, backdropTex);
      gl.useProgram(bgProg);
      gl.bindVertexArray(emptyVao);
      gl.drawArrays(gl.TRIANGLES, 0, 3);

      gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, lcdTex);
      gl.activeTexture(gl.TEXTURE2); gl.bindTexture(gl.TEXTURE_2D, pcbTex);
      gl.activeTexture(gl.TEXTURE3); gl.bindTexture(gl.TEXTURE_2D, shadowTex);
      gl.bindVertexArray(meshVao);
      gl.enable(gl.DEPTH_TEST);
      gl.depthFunc(gl.LEQUAL);
      if (opDraw > 0) {
        gl.depthMask(true);
        gl.disable(gl.BLEND);
        gl.useProgram(bgProg);
  gl.uniform1i(gl.getUniformLocation(bgProg, 'u_backdrop_tex'), 4);
  gl.useProgram(opProg);
        gl.drawElements(gl.TRIANGLES, opDraw, gl.UNSIGNED_INT, 0);
      }
      if (trDraw > 0) {
        gl.depthMask(false);
        gl.enable(gl.BLEND);
        gl.blendFuncSeparate(gl.SRC_ALPHA, gl.ONE_MINUS_SRC_ALPHA, gl.ONE, gl.ONE_MINUS_SRC_ALPHA);
        gl.useProgram(trProg);
        gl.drawElements(gl.TRIANGLES, trDraw, gl.UNSIGNED_INT, trFirst * 4);
      }
      gl.bindVertexArray(null);
      gl.disable(gl.DEPTH_TEST);
      gl.depthMask(true);

      if (msaaOk) {
        gl.bindFramebuffer(gl.READ_FRAMEBUFFER, msaaFbo);
        gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, targetFbo);
        gl.blitFramebuffer(0, 0, rtW, rtH, 0, 0, rtW, rtH, gl.COLOR_BUFFER_BIT, gl.NEAREST);
        gl.bindFramebuffer(gl.READ_FRAMEBUFFER, null);
        gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER, null);
      }
      gl.bindFramebuffer(gl.FRAMEBUFFER, null);
    }
  };
}
