/* 3D booster pack for the draw page.
   Needs window.THREE (vendor/three.min.js, a trimmed Three.js build). Loaded on demand by index.html, never on its own.

   The pack, the tear and the card's flight are WebGL. The card face itself stays HTML: product images come from other
   sites and can't be drawn into WebGL, and HTML text stays sharp. So the 3D card flies onto the hidden HTML card and
   turns side-on as it lands; at exactly 90° (when neither face is visible) the HTML card takes over and finishes the turn.

   World units are CSS pixels on the z = 0 plane (the camera distance is set so that this holds), which makes landing on a
   DOM rectangle a plain position + scale. The pack itself is modelled in card widths and scaled up. */
(function () {
  'use strict';
  const T = window.THREE;
  if (!T) return;

  const RC = { ur: ['#ff8fc0', '#ffd77a', '#8ff5c4', '#86d3ff', '#c79bff'], ssr: ['#ffd36b', '#fff0c2', '#f6c351', '#ffe9a3'], sr: ['#8fbaff', '#d4e5ff', '#a7c8ff'], r: ['#eef1f5', '#ffffff', '#d5dbe2'], n: ['#f3eee4', '#ffffff'] };
  const EDGE = { ur: '#d4bafa', ssr: '#d6ab4e', sr: '#5f8fd0', r: '#c9ced4', n: '#c4bcae' };
  const GLOW = { ur: '#d9b3ff', ssr: '#ffcf63', sr: '#86b4ff', r: '#e6ebf1', n: '#efe8da' };
  const POW = { ur: 1, ssr: .72, sr: .42, r: .2, n: .1 };
  const CA = 96 / 63;                       // card height / width on the draw page
  const PW = 1.13, BH = 1.66, CH = .09;     // pack width, body height, crimp height (card widths)
  const PH = BH + 2 * CH, BULGE = .07;
  const E = {
    out: t => 1 - Math.pow(1 - t, 3), in: t => t * t * t, in2: t => t * t, io: t => t < .5 ? 4 * t * t * t : 1 - Math.pow(-2 * t + 2, 3) / 2,
    sio: t => t * t * (3 - 2 * t), back: t => { const c = 1.4; return 1 + (c + 1) * Math.pow(t - 1, 3) + c * Math.pow(t - 1, 2) }, lin: t => t
  };
  const lerp = (a, b, t) => a + (b - a) * t, clamp = (v, a, b) => Math.max(a, Math.min(b, v)), sstep = (a, b, v) => { const t = clamp((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t) };

  // ---------- textures (2D canvas). Foil parts go into every map at once: colour, roughness/metalness, emboss height, iridescence.
  const css = getComputedStyle(document.documentElement);
  const MONO = (css.getPropertyValue('--mono') || '').trim() || 'ui-monospace, SFMono-Regular, Menlo, monospace';
  const DISP = (css.getPropertyValue('--disp') || '').trim() || 'system-ui, sans-serif';
  const cv = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d')] };
  let ANISO = 4;
  const tex = (c, srgb = true) => { const t = new T.CanvasTexture(c); if (srgb) t.colorSpace = T.SRGBColorSpace; t.anisotropy = ANISO; return t };
  function spaced(g, s, x, y, font, sp) {   // letter-spaced text, centred on x
    g.font = font; const ws = [...s].map(ch => g.measureText(ch).width), tot = ws.reduce((a, b) => a + b, 0) + sp * (s.length - 1);
    let cx = x - tot / 2; [...s].forEach((ch, i) => { g.fillText(ch, cx, y); cx += ws[i] + sp });
  }
  // a set of layered canvases: c colour, o roughness (G) + metalness (B), b emboss height, i iridescence mask
  function layers(w, h) {
    const L = {}; for (const k of ['c', 'o', 'b', 'i']) { const [cn, g] = cv(w, h); L[k] = { cn, g } }
    L.w = w; L.h = h;
    // paint the same shape into the layers: `fill` per layer, or false to skip that layer
    L.paint = (draw, f) => { for (const k of ['c', 'o', 'b', 'i']) if (f[k] !== false && f[k] != null) { const g = L[k].g; g.save(); g.fillStyle = g.strokeStyle = f[k]; draw(g); g.restore() } };
    return L;
  }
  const ORM = (rough, metal) => `rgb(0,${Math.round(rough * 255)},${Math.round(metal * 255)})`;
  const FOIL = { o: ORM(.16, 1), b: '#ffffff', i: '#ffffff' };
  function base(L, back) {
    const { w, h } = L, g = L.c.g;
    const bg = g.createLinearGradient(0, 0, 0, h); bg.addColorStop(0, '#1a1a1f'); bg.addColorStop(.5, '#121216'); bg.addColorStop(1, '#0c0c0f');
    g.fillStyle = bg; g.fillRect(0, 0, w, h);
    // printed site motif, barely there
    g.strokeStyle = 'rgba(242,239,231,.045)'; g.lineWidth = 1.6;
    for (let y = 18; y < h; y += 36) for (let x = 18; x < w; x += 36) { g.beginPath(); g.moveTo(x - 6, y); g.lineTo(x + 6, y); g.moveTo(x, y - 6); g.lineTo(x, y + 6); g.stroke() }
    L.o.g.fillStyle = ORM(.48, .05); L.o.g.fillRect(0, 0, w, h);
    // a fine paper grain in the height map keeps the matte part from looking like plastic
    const bg2 = L.b.g, id = bg2.createImageData(w, h), d = id.data;
    for (let i = 0; i < d.length; i += 4) { const v = 120 + Math.random() * 16; d[i] = d[i + 1] = d[i + 2] = v; d[i + 3] = 255 } bg2.putImageData(id, 0, 0);
    L.i.g.fillStyle = back ? '#000' : '#141414'; L.i.g.fillRect(0, 0, w, h);
    // foil frame: a double line with corner ticks
    const fr = (g2, ins, lw, r) => { g2.lineWidth = lw; g2.beginPath(); g2.roundRect(ins, ins, w - 2 * ins, h - 2 * ins, r); g2.stroke() };
    L.paint(g2 => { fr(g2, 30, 4, 26); fr(g2, 44, 1.6, 16) }, { c: '#d9dbe0', ...FOIL });
    L.paint(g2 => { g2.lineWidth = 4; for (const [x, y, sx, sy] of [[30, 30, 1, 1], [w - 30, 30, -1, 1], [30, h - 30, 1, -1], [w - 30, h - 30, -1, -1]]) { g2.beginPath(); g2.moveTo(x + sx * 64, y + sy * 18); g2.lineTo(x + sx * 18, y + sy * 18); g2.lineTo(x + sx * 18, y + sy * 64); g2.stroke() } }, { c: '#d9dbe0', ...FOIL });
  }
  // ---------- the launchhog wordmark: Nunito 900, lower case, with the o drawn as a pig's snout (same proportions as .hogw/.hogs in index.html)
  const WMF = (css.getPropertyValue('--logo') || '').trim() || '"Nunito","Arial Rounded MT Bold",ui-rounded,system-ui,sans-serif', PINK = '#ff7fa8', PINKD = '#b02a58';
  const track = (g, v) => { if ('letterSpacing' in g) g.letterSpacing = v + 'px' };
  // The letters come from the page header's inline logo when it is there: outlines, so the artwork never waits for a web font.
  // Its numbers are read from the svg itself: the snout is .6 em wide and sits on the baseline. Without it, the font draws the letters.
  const WMP = (() => {
    try {
      const sv = document.querySelector('.brand svg.hogl'), d = sv && sv.querySelector('path')?.getAttribute('d'), e = sv && sv.querySelector('ellipse');
      if (!d || !e) return null;
      const num = k => parseFloat(e.getAttribute(k)), em = num('rx') / .3;
      return { path: new Path2D(d), em, base: num('cy') + num('ry'), sx: num('cx'), w: sv.viewBox.baseVal.width };
    } catch (err) { return null }
  })();
  function wmLayout(g, s, cx) {                // where the parts sit for a wordmark of font size s centred on cx
    if (WMP) { const k = s / WMP.em, x0 = cx - WMP.w * k / 2; return { x0, sx: x0 + WMP.sx * k } }
    g.save(); g.font = `900 ${s}px ${WMF}`; track(g, -.01 * s);
    const a = g.measureText('launchh').width, b = g.measureText('g').width, m = .04 * s, x0 = cx - (a + b + .6 * s + 2 * m) / 2; g.restore();
    return { x0, sx: x0 + a + m + .3 * s, gx: x0 + a + .6 * s + 2 * m };
  }
  function wmText(g, s, l, y) {
    if (WMP) { const k = s / WMP.em; g.save(); g.translate(l.x0, y - WMP.base * k); g.scale(k, k); g.fill(WMP.path); g.restore(); return }
    g.font = `900 ${s}px ${WMF}`; track(g, -.01 * s); g.textAlign = 'left'; g.textBaseline = 'alphabetic'; g.fillText('launchh', l.x0, y); g.fillText('g', l.gx, y); track(g, 0);
  }
  function snout(g, x, y, rx) { g.beginPath(); g.ellipse(x, y, rx, rx * 5 / 6, 0, 0, 7); g.fill() }
  function nostrils(g, x, y, rx) { for (const d of [-1, 1]) { g.beginPath(); g.ellipse(x + d * rx * .35, y, rx * .183, rx * .3, 0, 0, 7); g.fill() } }
  const SNOUT = { c: PINK, o: ORM(.2, 1), b: '#ffffff', i: '#4a4a4a' }, NOSE = { c: PINKD, o: ORM(.34, 1), b: '#4a4a4a', i: '#2a2a2a' };
  function wmFoil(L, s, cx, y) {               // the wordmark in foil, painted into every layer of L; y is the baseline
    const l = wmLayout(L.c.g, s, cx);
    L.paint(g => wmText(g, s, l, y), { c: '#eceef2', ...FOIL });
    L.paint(g => snout(g, l.sx, y - .25 * s, .3 * s), SNOUT);
    L.paint(g => nostrils(g, l.sx, y - .25 * s, .3 * s), NOSE);
  }
  function rosette(g, x, y, R, A, k, n, lw) { // guilloche: overlapping rose curves, like the fine print on banknotes
    g.lineWidth = lw;
    for (let j = 0; j < n; j++) {
      const ph = j / n * Math.PI * 2 / k; g.beginPath();
      for (let s = 0; s <= 720; s++) { const t = s / 720 * Math.PI * 2, r = R + A * Math.sin(k * t + ph); const px = x + r * Math.cos(t), py = y + r * Math.sin(t); s ? g.lineTo(px, py) : g.moveTo(px, py) }
      g.stroke();
    }
  }
  function packFront(pool) {
    const w = 1024, h = Math.round(w * BH / PW), L = layers(w, h); base(L, false);
    const cx = w / 2, cy = h * .478;
    L.paint(g => rosette(g, cx, cy, 262, 9, 30, 16, 1.1), { c: 'rgba(205,208,216,.42)', o: ORM(.2, 1), b: '#c0c0c0', i: '#ffffff' });
    L.paint(g => rosette(g, cx, cy, 318, 5, 48, 6, .9), { c: 'rgba(205,208,216,.26)', o: ORM(.22, .9), b: '#a8a8a8', i: '#cccccc' });
    L.paint(g => snout(g, cx, cy, 170), SNOUT);
    L.paint(g => nostrils(g, cx, cy, 170), NOSE);
    wmFoil(L, 158, cx, h * .193);
    L.paint(g => { g.textBaseline = 'middle'; spaced(g, 'INDIE AI BREAKOUTS', cx, h * .24, `600 38px ${MONO}`, 14) }, { c: '#c9cbd1', ...FOIL });
    L.paint(g => { g.textBaseline = 'middle'; spaced(g, 'BOOSTER PACK', cx, h * .75, `600 44px ${MONO}`, 14) }, { c: '#c9cbd1', ...FOIL });
    L.paint(g => { g.textBaseline = 'middle'; spaced(g, pool ? `1 CARD · ${pool} IN THE POOL` : '1 CARD', cx, h * .795, `500 32px ${MONO}`, 6) }, { c: '#8f8d86', o: false, b: false, i: false });
    const cols = ['#cfc6b5', '#d7dce2', '#6f9be0', '#e9c46a', '#cfa8ff'], sw = 74, gap = 16, x0 = cx - (cols.length * sw + (cols.length - 1) * gap) / 2;
    cols.forEach((col, i) => L.paint(g => { g.beginPath(); g.roundRect(x0 + i * (sw + gap), h * .85, sw, 12, 6); g.fill() }, { c: col, ...FOIL }));
    return L;
  }
  function packBack() {
    const w = 1024, h = Math.round(w * BH / PW), L = layers(w, h); base(L, true);
    const cx = w / 2;
    wmFoil(L, 112, cx, h * .41);
    L.paint(g => { g.textBaseline = 'middle'; spaced(g, 'INDIE AI BREAKOUTS', cx, h * .5, `600 30px ${MONO}`, 10) }, { c: '#c9cbd1', ...FOIL });
    L.paint(g => { g.textBaseline = 'middle'; spaced(g, 'OPEN FROM THE TOP', cx, h * .55, `500 22px ${MONO}`, 8) }, { c: '#77756f', o: false, b: false, i: false });
    L.paint(g => { for (let i = 0; i < 46; i++) { const bw = [2, 4, 3, 6, 2, 3][i % 6]; g.fillRect(cx - 170 + i * 7.4, h * .8, bw, 70) } }, { c: '#8c8a84', o: false, b: false, i: false });
    return L;
  }
  function crimpLayers() {
    const w = 1024, h = 128, L = layers(w, h);
    const g = L.c.g, gr = g.createLinearGradient(0, 0, w, 0); gr.addColorStop(0, '#6d6f76'); gr.addColorStop(.5, '#a9acb4'); gr.addColorStop(1, '#66686f');
    g.fillStyle = gr; g.fillRect(0, 0, w, h);
    L.o.g.fillStyle = ORM(.3, 1); L.o.g.fillRect(0, 0, w, h);
    for (let x = 0; x < w; x += 6) { const v = 128 + 100 * Math.sin(x / 6 * Math.PI); L.b.g.fillStyle = `rgb(${v},${v},${v})`; L.b.g.fillRect(x, 0, 3, h); L.b.g.fillStyle = 'rgb(40,40,40)'; L.b.g.fillRect(x + 3, 0, 3, h) }
    L.i.g.fillStyle = '#1a1a1a'; L.i.g.fillRect(0, 0, w, h);
    return L;
  }
  const memo = {}, once = (k, f) => memo[k] || (memo[k] = f());   // the painted layers are big: paint each set once, both stages use them
  function physical(L, extra) {
    return new T.MeshPhysicalMaterial(Object.assign({
      map: tex(L.c.cn), roughnessMap: tex(L.o.cn, false), metalnessMap: tex(L.o.cn, false), roughness: 1, metalness: 1,
      bumpMap: tex(L.b.cn, false), bumpScale: 1.4, iridescenceMap: tex(L.i.cn, false), iridescence: 1, iridescenceIOR: 1.5, iridescenceThicknessRange: [240, 720],
      clearcoat: .25, clearcoatRoughness: .3
    }, extra || {}));
  }
  function cardBack() {                      // matches .kface.kbk in index.html
    const w = 630, h = Math.round(630 * CA), [c, g] = cv(w, h);
    g.fillStyle = '#141414'; g.fillRect(0, 0, w, h);
    const rg = g.createRadialGradient(w * .3, h * .2, 0, w * .3, h * .2, w * .9); rg.addColorStop(0, '#2a2a2a'); rg.addColorStop(1, 'rgba(18,18,18,0)');
    g.fillStyle = rg; g.fillRect(0, 0, w, h);
    const [pc, pg] = cv(w, h); pg.strokeStyle = 'rgba(242,239,231,.9)'; pg.lineWidth = 1.4;
    for (let y = 7.5; y < h; y += 15) for (let x = 7.5; x < w; x += 15) { pg.beginPath(); pg.moveTo(x - 3, y); pg.lineTo(x + 3, y); pg.moveTo(x, y - 3); pg.lineTo(x, y + 3); pg.stroke() }
    pg.globalCompositeOperation = 'destination-in'; const m = pg.createRadialGradient(w * .42, h * .42, 0, w * .42, h * .42, Math.hypot(w, h) * .35);
    m.addColorStop(0, '#000'); m.addColorStop(.28, '#000'); m.addColorStop(.54, 'rgba(0,0,0,.5)'); m.addColorStop(.8, 'rgba(0,0,0,.14)'); m.addColorStop(1, 'rgba(0,0,0,0)');
    pg.fillStyle = m; pg.fillRect(0, 0, w, h); g.drawImage(pc, 0, 0);
    const ins = w * .055, r = w * .03;
    g.strokeStyle = 'rgba(242,239,231,.32)'; g.lineWidth = 2; g.beginPath(); g.roundRect(ins, ins, w - 2 * ins, h - 2 * ins, r); g.stroke();
    g.fillStyle = 'rgba(242,239,231,.8)'; g.textBaseline = 'middle';
    spaced(g, 'INDIE AI BREAKOUTS', w / 2, ins + w * .05 + 11, `500 ${w * .034}px ${MONO}`, w * .034 * .24); spaced(g, 'LEARN FROM THE BEST', w / 2, h - ins - w * .05 - 11, `500 ${w * .034}px ${MONO}`, w * .034 * .24);
    const ws = w * .145, wy = h / 2 + ws * .25, wl = wmLayout(g, ws, w / 2);
    g.fillStyle = '#f2efe7'; wmText(g, ws, wl, wy); g.fillStyle = PINK; snout(g, wl.sx, wy - .25 * ws, .3 * ws); g.fillStyle = PINKD; nostrils(g, wl.sx, wy - .25 * ws, .3 * ws);
    return tex(c);
  }
  function dot() { const [c, g] = cv(64, 64), r = g.createRadialGradient(32, 32, 0, 32, 32, 32); r.addColorStop(0, 'rgba(255,255,255,1)'); r.addColorStop(.22, 'rgba(255,255,255,.8)'); r.addColorStop(1, 'rgba(255,255,255,0)'); g.fillStyle = r; g.fillRect(0, 0, 64, 64); return tex(c, false) }
  function beamT() {
    const [c, g] = cv(256, 512);
    for (let i = 0; i < 16; i++) {      // soft rays fanning out from the bottom centre
      const a = (i / 15 - .5) * 1.2, x1 = 128 + Math.sin(a) * 620, gr = g.createLinearGradient(128, 512, 128, 0);
      gr.addColorStop(0, 'rgba(255,255,255,.5)'); gr.addColorStop(1, 'rgba(255,255,255,0)');
      g.fillStyle = gr; g.globalAlpha = .18 + (i % 3) * .1; g.beginPath(); g.moveTo(128 - 5, 512); g.lineTo(x1 - 30, 0); g.lineTo(x1 + 30, 0); g.lineTo(128 + 5, 512); g.fill();
    }
    g.globalAlpha = 1; g.globalCompositeOperation = 'destination-in';
    const m = g.createLinearGradient(0, 0, 256, 0); m.addColorStop(0, 'rgba(0,0,0,0)'); m.addColorStop(.5, '#000'); m.addColorStop(1, 'rgba(0,0,0,0)'); g.fillStyle = m; g.fillRect(0, 0, 256, 512);
    return tex(c, false);
  }

  // ---------- geometry
  function grid(nx, ny, flip) {
    const geo = new T.BufferGeometry(), n = (nx + 1) * (ny + 1), idx = [];
    for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) {
      const a = j * (nx + 1) + i, b = a + 1, c = a + nx + 1, d = c + 1;
      if (!flip) idx.push(a, b, d, a, d, c); else idx.push(a, d, b, a, c, d);
    }
    geo.setIndex(idx); geo.setAttribute('position', new T.BufferAttribute(new Float32Array(n * 3), 3)); geo.setAttribute('uv', new T.BufferAttribute(new Float32Array(n * 2), 2));
    return geo;
  }
  // one face of the pack body: a pillow sealed at the bottom and, until torn open there, at the top
  function pillow(nx, ny, sign) {
    const geo = grid(nx, ny, sign < 0), p = geo.attributes.position.array, uv = geo.attributes.uv.array;
    for (let j = 0; j <= ny; j++) for (let i = 0; i <= nx; i++) {
      const k = j * (nx + 1) + i, u = i / nx, v = j / ny;
      p[k * 3] = (u - .5) * PW; p[k * 3 + 1] = (v - .5) * BH; uv[k * 2] = sign > 0 ? u : 1 - u; uv[k * 2 + 1] = v;
    }
    geo.userData = { nx, ny, sign }; return geo;
  }
  // openAt(u) = how far the mouth is open above column u (0..1)
  function shapePillow(geo, openAt) {
    const { nx, ny, sign } = geo.userData, p = geo.attributes.position.array;
    for (let i = 0; i <= nx; i++) {
      const x = (i / nx - .5) * 2, fx = Math.sqrt(Math.max(0, 1 - Math.pow(Math.abs(x), 8))), op = openAt(i / nx);
      for (let j = 0; j <= ny; j++) {
        const k = j * (nx + 1) + i, y = (j / ny - .5) * 2, sealed = Math.sqrt(Math.max(0, 1 - Math.pow(Math.abs(y), 8)));
        const fy = y < 0 ? sealed : lerp(sealed, 1 - .16 * Math.pow(y, 4), op);
        p[k * 3 + 2] = sign * BULGE * fx * fy * (1 + (y > 0 ? .55 * op * Math.pow(y, 6) * fx : 0));
      }
    }
    geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
  }
  // a crimped seal strip as a ribbon of columns; the top one peels off column by column
  const RX = 96, RY = 3, TEETH = .02;
  function ribbon(top) {
    const geo = grid(RX, RY, false), uv = geo.attributes.uv.array, rest = new Float32Array((RX + 1) * (RY + 1) * 2);
    for (let j = 0; j <= RY; j++) for (let i = 0; i <= RX; i++) {
      const k = j * (RX + 1) + i, u = i / RX;
      let h = j / RY * CH;
      if (top && j === RY) h = CH - (i % 2) * TEETH;                       // serrated outer edge
      if (!top && j === 0) h = (i % 2) * TEETH;
      if (top && j === 0) h = (Math.sin(i * 1.7) * .5 + Math.sin(i * .61) * .5) * .006;   // ragged tear line
      rest[k * 2] = (u - .5) * PW; rest[k * 2 + 1] = h; uv[k * 2] = u; uv[k * 2 + 1] = h / CH;
    }
    geo.userData = { rest }; return geo;
  }
  // peel the top ribbon: columns left of the tear front `pf` (0..1) are pulled up and away, the way a hand pulls the strip;
  // the strip turns towards the viewer right behind the front, so it catches the light as a bright flap
  function peel(geo, pf) {
    const p = geo.attributes.position.array, rest = geo.userData.rest, xf = (pf - .5) * PW;
    for (let i = 0; i <= RX; i++) {
      const u = i / RX, d = Math.max(0, (pf - u) * PW);
      const ramp = sstep(0, .2, d), th = ramp * 1.15, ct = Math.cos(th), st = Math.sin(th);
      const bx = d > 0 ? xf - d * .93 : 0, by = d > 0 ? ramp * .02 + d * d * .22 + d * .1 : 0, bz = d > 0 ? ramp * .05 + d * .08 : 0;
      for (let j = 0; j <= RY; j++) {
        const k = j * (RX + 1) + i, h = rest[k * 2 + 1];
        if (d <= 0) { p[k * 3] = rest[k * 2]; p[k * 3 + 1] = h; p[k * 3 + 2] = 0 }
        else { p[k * 3] = bx; p[k * 3 + 1] = by + h * ct; p[k * 3 + 2] = bz + h * st }
      }
    }
    geo.attributes.position.needsUpdate = true; geo.computeVertexNormals();
  }
  function cardGeo() {
    const w = 1, h = CA, r = .05, s = new T.Shape(), x = -w / 2, y = -h / 2;
    s.moveTo(x + r, y); s.lineTo(x + w - r, y); s.quadraticCurveTo(x + w, y, x + w, y + r); s.lineTo(x + w, y + h - r); s.quadraticCurveTo(x + w, y + h, x + w - r, y + h);
    s.lineTo(x + r, y + h); s.quadraticCurveTo(x, y + h, x, y + h - r); s.lineTo(x, y + r); s.quadraticCurveTo(x, y, x + r, y);
    const geo = new T.ExtrudeGeometry(s, { depth: .014, bevelEnabled: true, bevelThickness: .003, bevelSize: .003, bevelSegments: 2, curveSegments: 10 });
    geo.translate(0, 0, -.007);
    const uv = geo.attributes.uv, p = geo.attributes.position;
    for (let i = 0; i < uv.count; i++) uv.setXY(i, (p.getX(i) + .5) / w, (p.getY(i) + h / 2) / h);
    return geo;
  }

  // ---------- particles: a pool with a life each; additive, so fading the colour to black fades the spark
  const NP = 700;
  let pts, pPos, pVel, pLife, pMax, pCol, pBase, pHead = 0;
  function emit(n, x, y, z, o) {
    const tc = new T.Color();
    for (let s = 0; s < n; s++) {
      const i = pHead; pHead = (pHead + 1) % NP;
      const a = (o.dir ?? Math.PI / 2) + (Math.random() - .5) * (o.spread ?? 1.2), sp = (o.speed ?? 300) * (.45 + Math.random() * .8);
      pPos[i * 3] = x + (Math.random() - .5) * (o.jx ?? 0); pPos[i * 3 + 1] = y + (Math.random() - .5) * (o.jy ?? 0); pPos[i * 3 + 2] = z + Math.random() * 30;
      pVel[i * 3] = Math.cos(a) * sp; pVel[i * 3 + 1] = Math.sin(a) * sp; pVel[i * 3 + 2] = (Math.random() - .3) * sp * .5;
      pMax[i] = pLife[i] = (o.life ?? 1) * (.6 + Math.random() * .7);
      tc.set(o.cols[(Math.random() * o.cols.length) | 0]); pBase[i * 3] = tc.r; pBase[i * 3 + 1] = tc.g; pBase[i * 3 + 2] = tc.b;
    }
  }
  function stepParticles(dt) {
    for (let i = 0; i < NP; i++) {
      if (pLife[i] <= 0) { pCol[i * 3] = pCol[i * 3 + 1] = pCol[i * 3 + 2] = 0; continue }
      pLife[i] -= dt; const f = Math.max(0, pLife[i] / pMax[i]), a = f * f;
      pVel[i * 3 + 1] -= 380 * dt; pVel[i * 3] *= 1 - dt * 1.2; pVel[i * 3 + 2] *= 1 - dt * 1.2;
      pPos[i * 3] += pVel[i * 3] * dt; pPos[i * 3 + 1] += pVel[i * 3 + 1] * dt; pPos[i * 3 + 2] += pVel[i * 3 + 2] * dt;
      pCol[i * 3] = pBase[i * 3] * a; pCol[i * 3 + 1] = pBase[i * 3 + 1] * a; pCol[i * 3 + 2] = pBase[i * 3 + 2] * a;
    }
    pts.geometry.attributes.position.needsUpdate = true; pts.geometry.attributes.color.needsUpdate = true;
  }

  // ---------- scene
  let host, canvas, R, scene, cam, D = 1000, W = 1, H = 1, opts = {}, ro;
  let root, idleG, shakeG, body, front, back, topG, topM, topMat, card, cardMats, glow, beam, leak, tip, flash, ptL;
  let curR = 'n', state = 'none', busy = false, raf = 0, running = false, last = 0, now = 0, speed = 1, clockT = 0, shakeAmp = 0, tearP = 0, openAll = 0;
  const tweens = [], procs = [], ptr = { x: 0, y: 0, sx: 0, sy: 0 };
  const additive = map => new T.MeshBasicMaterial({ map, transparent: true, depthWrite: false, blending: T.AdditiveBlending, opacity: 0 });

  function build() {
    canvas = document.createElement('canvas'); canvas.className = 'p3d'; canvas.setAttribute('aria-hidden', 'true');
    R = new T.WebGLRenderer({ canvas, alpha: true, antialias: true, powerPreference: 'high-performance' });
    R.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); R.toneMapping = T.ACESFilmicToneMapping; R.toneMappingExposure = 1.05; R.outputColorSpace = T.SRGBColorSpace;
    ANISO = Math.min(8, R.capabilities.getMaxAnisotropy());
    scene = new T.Scene();
    const pm = new T.PMREMGenerator(R); scene.environment = pm.fromScene(new T.RoomEnvironment(), .04).texture; scene.environmentIntensity = .5; pm.dispose();
    cam = new T.PerspectiveCamera(32, 1, 1, 10000);
    scene.add(new T.HemisphereLight('#ffffff', '#1a1a1e', .35));
    const key = new T.DirectionalLight('#ffffff', 1.2); key.position.set(-.5, .9, 1); scene.add(key);
    const rim = new T.DirectionalLight('#cfe0ff', 1.1); rim.position.set(.7, .5, -1); scene.add(rim);
    ptL = new T.PointLight('#fff6e8', .55, 0, 0); scene.add(ptL);

    root = new T.Group(); idleG = new T.Group(); shakeG = new T.Group(); root.add(idleG); idleG.add(shakeG); scene.add(root);
    front = new T.Mesh(pillow(40, 60, 1), physical(once('f' + opts.pool, () => packFront(opts.pool))));
    back = new T.Mesh(pillow(40, 60, -1), physical(once('b', packBack)));
    body = new T.Group(); body.add(front, back); shakeG.add(body);
    const CL = once('c', crimpLayers);
    const crimpMat = () => physical(CL, { side: T.DoubleSide, transparent: true, bumpScale: 2.2, clearcoat: .3 });
    const bot = new T.Mesh(ribbon(false), crimpMat()); peel(bot.geometry, 0); bot.position.y = -BH / 2 - CH; body.add(bot);
    topMat = crimpMat(); topM = new T.Mesh(ribbon(true), topMat); topG = new T.Group(); topG.add(topM); shakeG.add(topG);
    // card: back texture (unlit, so it matches the HTML back), metal edge in the rarity's colour
    cardMats = [new T.MeshStandardMaterial({ color: '#000000', emissive: '#ffffff', emissiveMap: cardBack(), roughness: .4, metalness: 0 }), new T.MeshPhysicalMaterial({ color: '#ffffff', metalness: 1, roughness: .25, clearcoat: .6 })];
    card = new T.Mesh(cardGeo(), cardMats); card.visible = false; scene.add(card);
    const dTex = dot(), plane = () => new T.PlaneGeometry(1, 1);
    glow = new T.Mesh(plane(), additive(dTex)); glow.renderOrder = -1; scene.add(glow);
    beam = new T.Mesh(plane(), additive(beamT())); beam.renderOrder = -1; shakeG.add(beam);
    leak = new T.Mesh(plane(), additive(dTex)); leak.renderOrder = 4; shakeG.add(leak);   // light along the torn part of the seal
    tip = new T.Mesh(plane(), additive(dTex)); tip.renderOrder = 4; shakeG.add(tip);      // the hot point where it's tearing
    flash = new T.Mesh(plane(), additive(dTex)); flash.renderOrder = 5; scene.add(flash);
    const sg = new T.BufferGeometry(); pPos = new Float32Array(NP * 3); pCol = new Float32Array(NP * 3); pVel = new Float32Array(NP * 3); pLife = new Float32Array(NP); pMax = new Float32Array(NP); pBase = new Float32Array(NP * 3);
    sg.setAttribute('position', new T.BufferAttribute(pPos, 3)); sg.setAttribute('color', new T.BufferAttribute(pCol, 3));
    pts = new T.Points(sg, new T.PointsMaterial({ size: 9, map: dTex, vertexColors: true, transparent: true, depthWrite: false, blending: T.AdditiveBlending }));
    pts.frustumCulled = false; pts.renderOrder = 6; scene.add(pts);
    resetPack(); root.visible = false;

    canvas.addEventListener('pointerdown', down); canvas.addEventListener('pointermove', hover);
    addEventListener('pointermove', e => {
      const b = canvas.getBoundingClientRect(); ptr.x = clamp((e.clientX - b.left) / b.width * 2 - 1, -1.5, 1.5); ptr.y = clamp((e.clientY - b.top) / b.height * 2 - 1, -1.5, 1.5);
    }, { passive: true });
    ro = new ResizeObserver(size);
  }
  function setOpen() { const f = u => Math.max(openAll, clamp((tearP - u) / .16, 0, 1)); shapePillow(front.geometry, f); shapePillow(back.geometry, f) }
  function resetPack() {
    tearP = 0; openAll = 0; setOpen(); peel(topM.geometry, 0);
    topG.position.set(0, BH / 2, 0); topG.rotation.set(0, 0, 0); topMat.opacity = 1; topG.visible = true;
    body.position.set(0, 0, 0); body.rotation.set(0, 0, 0); body.visible = true;
    shakeG.position.set(0, 0, 0); shakeG.rotation.set(0, 0, 0); shakeG.scale.setScalar(1);
    for (const m of [beam, leak, tip]) m.material.opacity = 0;
    beam.position.set(0, BH / 2 + .62, -.05); beam.scale.set(PW * 1.6, 1.4, 1);
    idleG.position.set(0, 0, 0); idleG.rotation.set(0, 0, 0);
  }
  function size() {
    const b = host.getBoundingClientRect(); W = Math.max(1, b.width); H = Math.max(1, b.height);
    R.setSize(W, H, false); cam.aspect = W / H; D = (H / 2) / Math.tan(T.MathUtils.degToRad(cam.fov / 2));
    cam.position.set(0, 0, D); cam.near = D / 20; cam.far = D * 10; cam.updateProjectionMatrix();
  }
  // the slot (empty placeholder or hidden HTML card) in world pixels
  function slot() {
    const r = opts.getRect && opts.getRect(), b = host.getBoundingClientRect();
    if (!r || !r.width) return { x: 0, y: 0, w: Math.min(W * .6, 320), h: Math.min(W * .6, 320) * CA };
    return { x: r.left - b.left + r.width / 2 - W / 2, y: -(r.top - b.top + r.height / 2 - H / 2), w: r.width, h: r.height };
  }
  const packScale = s => Math.min(s.h * .9 / PH, s.w * 1.08 / PW);

  // ---------- tweens and per-frame processes
  function tw(dur, fn, ease = E.out, delay = 0) { return new Promise(res => tweens.push({ t0: now + delay, dur: dur * 1000, fn, ease, res })) }
  function until(fn) { return new Promise(res => procs.push({ fn, res })) }   // runs fn(dt) every frame until it returns true
  function step(dt) {
    for (let i = tweens.length - 1; i >= 0; i--) {
      const k = tweens[i]; if (now < k.t0) continue;
      const t = clamp((now - k.t0) / k.dur, 0, 1); k.fn(k.ease(t), t);
      if (t >= 1) { tweens.splice(i, 1); k.res() }
    }
    for (let i = procs.length - 1; i >= 0; i--) if (procs[i].fn(dt)) { const k = procs.splice(i, 1)[0]; k.res() }
  }

  // ---------- loop
  let manual = false;
  function frame(ts) {
    raf = 0; if (!running) return;
    const dt = Math.min(.05, (ts - (last || ts)) / 1000) * speed; last = ts;
    if (!manual) { advance(dt); R.render(scene, cam) }
    raf = requestAnimationFrame(frame);
  }
  function advance(dt) {
    clockT += dt * 1000; now = clockT; const t = now / 1000;
    step(dt);
    ptr.sx += (ptr.x - ptr.sx) * Math.min(1, dt * 4); ptr.sy += (ptr.y - ptr.sy) * Math.min(1, dt * 4);
    if (state === 'idle' && !busy) {
      const s = slot(), k = packScale(s); root.position.set(s.x, s.y, 0); root.scale.setScalar(k);
      idleG.position.y = Math.sin(t * 1.2) * .012; idleG.rotation.set(ptr.sy * .2 + Math.sin(t * .8) * .03, ptr.sx * .34 + Math.sin(t * .5) * .07, Math.sin(t * .7) * .012);
    } else if (busy) { const f = Math.min(1, dt * 4); idleG.rotation.x *= 1 - f; idleG.rotation.y *= 1 - f; idleG.position.y *= 1 - f }
    if (curR === 'ur' && busy) { const h = (t * .3) % 1; for (const m of [beam, leak, tip, flash, glow]) m.material.color.setHSL(h, .8, .72) }
    // the light drifts on its own too, so the foil keeps catching it even when nobody moves the mouse
    ptL.position.set((ptr.sx + Math.sin(t * .45) * .35) * W * .45, (-ptr.sy + Math.cos(t * .35) * .25) * H * .45 + H * .12, D * .32);
    if (shakeAmp > 0) { shakeG.rotation.z = (Math.sin(t * 57) + Math.sin(t * 83) * .5) * .03 * shakeAmp; shakeG.position.x = Math.sin(t * 41) * .012 * shakeAmp } else if (state === 'idle') { shakeG.rotation.z = 0; shakeG.position.x = 0 }
    stepParticles(dt);
    const sh = cam.userData.shake || 0; cam.position.x = sh ? (Math.random() - .5) * sh : 0; cam.position.y = sh ? (Math.random() - .5) * sh : 0;
  }
  function run() { if (!running) { running = true; last = 0; raf = requestAnimationFrame(frame) } }

  // ---------- interaction: click the pack to open it
  const rc = new T.Raycaster(), nd = new T.Vector2();
  let waiting = false, go = false;   // a card is picked and the pack waits for a click; go = clicked
  function hit(e) { const b = canvas.getBoundingClientRect(); nd.set((e.clientX - b.left) / b.width * 2 - 1, -(e.clientY - b.top) / b.height * 2 + 1); rc.setFromCamera(nd, cam); return state === 'idle' && (!busy || waiting) && root.visible && rc.intersectObjects([front, back, topM], false).length > 0 }
  function hover(e) { canvas.style.cursor = hit(e) && !go ? 'pointer' : '' }
  function down(e) {
    if (!hit(e) || go) return; e.preventDefault(); canvas.style.cursor = '';
    if (waiting) go = true; else opts.onPack && opts.onPack();
  }

  // ---------- sequences
  // from: { x, y, h } on screen (CSS px, centre and pack height): start there instead of flying in from below — the home
  // page's pack hands over at that spot — and settle onto the slot
  async function intro(from) {
    state = 'intro'; resetPack(); card.visible = false; glow.material.opacity = 0;
    const s = slot(), k = packScale(s); root.visible = true; root.scale.setScalar(k);
    if (from) {
      const b = host.getBoundingClientRect(), fx = from.x - b.left - W / 2, fy = -(from.y - b.top - H / 2), fk = from.h / PH;
      root.position.set(fx, fy, 0); root.scale.setScalar(fk);
      await tw(.4, e => { const s = slot(), k = packScale(s); root.position.set(lerp(fx, s.x, e), lerp(fy, s.y, e), 0); root.scale.setScalar(lerp(fk, k, e)) }, E.sio);
    } else await tw(.9, e => { root.position.set(s.x + (1 - e) * W * .06, s.y + (1 - e) * H * .85, 0); idleG.rotation.set((1 - e) * .8, (1 - e) * -.55, (1 - e) * -.35) }, E.back);
    state = 'idle';
  }
  let introP = null;
  function ensurePack(from) { if (state === 'idle') return Promise.resolve(); if (state === 'intro' && introP) return introP; introP = intro(from); return introP }

  // position of the tear front, in world pixels
  function frontW() { const v = new T.Vector3((tearP - .5) * PW, BH / 2, BULGE * .4); return shakeG.localToWorld(v) }

  async function open(r, o = {}) {
    if (busy) return; busy = true; run();
    try {
      await ensurePack(o.from);
      curR = r; const pw = POW[r] ?? .1, col = RC[r] || RC.n, gc = GLOW[r] || '#fff', s = slot(), k = packScale(s);
      root.position.set(s.x, s.y, 0); root.scale.setScalar(k);
      for (const m of [beam, leak, tip, flash, glow]) m.material.color.set(gc);
      cardMats[1].color.set(EDGE[r] || '#ccc');
      // 1. wait for a click on the pack (or go straight on, when o.auto). Then a short build-up — the pack trembles, harder
      //    and longer for rarer cards — and the tear runs across the top in one continuous motion, left to right;
      //    behind the front the strip peels up, the mouth opens and light spills out
      tearP = 0; go = !!o.auto; let acc = 0, hintT = 0, goT = 0;
      const ant = .3 + pw * .55;
      leak.position.set(0, BH / 2 + .005, BULGE * .3 + .03);
      if (!go) { waiting = true; o.onWait && o.onWait() }
      await until(dt => {
        let du = 0;
        if (go) {
          goT += dt;
          if (goT < ant) { const e = E.in2(goT / ant); shakeAmp = e * (.25 + pw * .75); shakeG.scale.setScalar(1 + e * .025); leak.scale.set(PW * 1.1, .12 + .1 * pw, 1); leak.material.opacity = e * (.15 + .35 * pw); tip.material.opacity = 0; return false }
          du = (.55 + 1.6 * Math.sin(Math.PI * clamp(tearP, .02, .98))) * dt / .95;
        }
        tearP = Math.min(1, tearP + du);
        peel(topM.geometry, tearP); setOpen();
        const lw = tearP * PW;
        shakeAmp = go ? (.12 + pw * .2) * (1 - tearP * .5) : 0;
        if (!go) {
          // waiting: a light runs along the seal, so the pack looks ready to open
          hintT = (hintT + dt / 1.6) % 1; const hx = lerp(tearP, 1, E.io(hintT));
          tip.position.set((hx - .5) * PW, BH / 2 + .01, BULGE * .4 + .04); tip.scale.setScalar(.22); tip.material.opacity = Math.sin(hintT * Math.PI) * .7;
        } else {
          hintT = 0; tip.position.set((tearP - .5) * PW, BH / 2 + .01, BULGE * .4 + .04); tip.scale.setScalar(.3 + .2 * pw); tip.material.opacity = tearP > 0 ? .55 + .45 * pw : 0;
        }
        leak.position.set(-PW / 2 + lw / 2, BH / 2 + .02, BULGE * .4 + .03); leak.scale.set(Math.max(.05, lw * 1.25), .2 + .2 * pw, 1); leak.material.opacity = tearP > 0 ? .3 + .5 * pw : 0;
        beam.material.opacity = tearP * (.2 + .45 * pw);
        acc += du * (220 + 420 * pw); const n = acc | 0; acc -= n;
        if (n) { const fw = frontW(); emit(n, fw.x, fw.y, 40, { dir: Math.PI * .5, spread: 1.6, speed: 160 + 240 * pw, life: .7, cols: col }) }
        return tearP >= 1;
      });
      waiting = false; go = false; canvas.style.cursor = ''; o.onTorn && o.onTorn();
      const sink = tw(.75, e => { root.position.y = s.y - e * s.h * .24; root.scale.setScalar(k * (1 - .1 * e)) }, E.sio);
      // 3. the strip comes free: it flies off, the mouth opens fully, a flash in the card's colour
      shakeAmp = 0; tip.material.opacity = 0;
      const mw = shakeG.localToWorld(new T.Vector3(0, BH / 2, 0));
      emit(Math.round(140 + 260 * pw), mw.x, mw.y, 50, { dir: Math.PI / 2, spread: 2.2, speed: 300 + 420 * pw, life: 1.2, jx: PW * root.scale.x * .7, cols: col });
      cam.userData.shake = 2 + 10 * pw; tw(.45, e => cam.userData.shake = (2 + 10 * pw) * (1 - e), E.out);
      flash.position.set(mw.x, mw.y, 60);
      tw(.7, (e, t) => { const a = t < .14 ? t / .14 : 1 - (t - .14) / .86; flash.material.opacity = a * a * (.45 + .5 * pw); flash.scale.setScalar(PW * root.scale.x * (1 + 1.4 * pw) * (.7 + t)) }, E.lin);
      tw(.8, e => { topG.position.set(e * .9, BH / 2 + e * .7, e * .1); topG.rotation.set(-e * .5, e * .4, -e * .9); topMat.opacity = 1 - sstep(.45, 1, e) }, E.out).then(() => { topG.visible = false });
      tw(.3, e => { openAll = e; setOpen(); leak.material.opacity = (.3 + .5 * pw) * (1 - e); beam.material.opacity = (.2 + .45 * pw) + e * (.25 + .35 * pw); beam.scale.set(PW * (1.6 + pw), 1.4 + e * (1 + 1.4 * pw), 1) }, E.out);
      await sink;
      // 4. one continuous flight: out of the mouth, up, and down onto the HTML card, turning side-on as it lands
      const k2 = root.scale.x, py = root.position.y, s2 = slot(), half = CA * .5 * k2;
      const P0 = new T.Vector3(s.x, py, 0), A = new T.Vector3(s.x, Math.min(py + (BH / 2) * k2 + half * .55, H / 2 - 16 - half), 70), P3 = new T.Vector3(s2.x, s2.y, 0);
      const C = new T.Vector3(lerp(P0.x, P3.x, .5), 2 * A.y - (P0.y + P3.y) / 2, 90);
      card.visible = true; card.position.copy(P0); card.scale.setScalar(k2); card.rotation.set(0, 0, 0);
      tw(.8, e => { body.position.y = -e * (H / k2) * .95; body.rotation.z = e * .3; body.rotation.x = e * .35; beam.material.opacity *= (1 - e * .2) }, E.in, .25);
      tw(.9, e => beam.material.opacity = (.45 + .8 * pw) * (1 - e), E.in, .5);
      const glowTo = pw > .5 ? .3 : .12;
      await tw(1.5, (e, t) => {
        const u = e, iu = 1 - u;
        card.position.set(iu * iu * P0.x + 2 * u * iu * C.x + u * u * P3.x, iu * iu * P0.y + 2 * u * iu * C.y + u * u * P3.y, 0);
        // it stays inside the pack (between front and back) until it has cleared the mouth, then comes forward
        const clear = sstep(0, half * .5, card.position.y - half - (py + (BH / 2) * k2)), fz = clear * (1 - sstep(.6, 1, u));
        card.position.z = fz * 90;
        card.scale.setScalar(lerp(k2, s2.w, E.sio(clamp((u - .15) / .85, 0, 1))));
        // the turn starts while it is still travelling and runs on raw time, so it is still spinning (~265°/s) when the HTML card takes over
        const tt = clamp((t - .55) / .45, 0, 1);
        card.rotation.set(Math.sin(u * Math.PI) * -.16 * (1 - tt) * clear, tt * tt * Math.PI / 2 + Math.sin(clamp(u / .55, 0, 1) * Math.PI) * .2, Math.sin(u * Math.PI * 1.3) * .06 * (1 - u));
        glow.position.set(card.position.x, card.position.y, -40); glow.scale.set(card.scale.x * 2, card.scale.x * CA * 1.8, 1);
        glow.material.opacity = lerp(.25 + .55 * pw, glowTo, u);
      }, E.sio);
      card.position.copy(P3); card.scale.setScalar(s2.w); card.rotation.set(0, Math.PI / 2, 0);
      root.visible = false; state = 'none';
    } finally { busy = false; waiting = false; go = false; shakeAmp = 0; cam.userData.shake = 0 }
  }
  function handoff() { card.visible = false; tw(.7, e => glow.material.opacity *= (1 - e * .25), E.lin) }

  // ---------- a second, small stage: one sealed pack that floats and leans towards the pointer (the home page's draw stage).
  // It has its own renderer and scene, so it never touches the draw page's state. It shares the painted layers and the geometry code.
  function mini(el, o) {
    o = o || {};
    const cn = document.createElement('canvas'); cn.className = 'p3m'; cn.setAttribute('aria-hidden', 'true');
    const r = new T.WebGLRenderer({ canvas: cn, alpha: true, antialias: true });
    r.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); r.toneMapping = T.ACESFilmicToneMapping; r.toneMappingExposure = 1.05; r.outputColorSpace = T.SRGBColorSpace;
    const sc = new T.Scene(), pm = new T.PMREMGenerator(r); sc.environment = pm.fromScene(new T.RoomEnvironment(), .04).texture; sc.environmentIntensity = .5; pm.dispose();
    const cm = new T.PerspectiveCamera(32, 1, 1, 10000);
    sc.add(new T.HemisphereLight('#ffffff', '#1a1a1e', .35));
    const key = new T.DirectionalLight('#ffffff', 1.2); key.position.set(-.5, .9, 1); sc.add(key);
    const rim = new T.DirectionalLight('#cfe0ff', 1.1); rim.position.set(.7, .5, -1); sc.add(rim);
    const g = new T.Group(), f = new T.Mesh(pillow(40, 60, 1), physical(once('f' + o.pool, () => packFront(o.pool)))), b = new T.Mesh(pillow(40, 60, -1), physical(once('b', packBack)));
    shapePillow(f.geometry, () => 0); shapePillow(b.geometry, () => 0);
    const CL = once('c', crimpLayers), cmat = () => physical(CL, { side: T.DoubleSide, transparent: true, bumpScale: 2.2, clearcoat: .3 });
    const bot = new T.Mesh(ribbon(false), cmat()); peel(bot.geometry, 0); bot.position.y = -BH / 2 - CH;
    const top = new T.Mesh(ribbon(true), cmat()); peel(top.geometry, 0); top.position.y = BH / 2;
    g.add(f, b, bot, top); sc.add(g);
    let on = false, id = 0, lastT = 0, px = 0, py = 0, sx = 0, sy = 0, k = 1, held = false, hf = 0;
    const draw = ts => {
      const t = ts / 1000, dt = Math.min(.05, (ts - (lastT || ts)) / 1000); lastT = ts;
      hf += ((held ? 1 : 0) - hf) * Math.min(1, dt * 7); const w = 1 - hf;
      sx += ((held ? 0 : px) - sx) * Math.min(1, dt * (held ? 7 : 4)); sy += ((held ? 0 : py) - sy) * Math.min(1, dt * (held ? 7 : 4));
      g.position.y = Math.sin(t * 1.2) * .012 * k * w; g.rotation.set(sy * .2 + Math.sin(t * .8) * .03 * w, sx * .42 + Math.sin(t * .5) * .1 * w, ((o.tilt || 0) + Math.sin(t * .7) * .012) * w);
      r.render(sc, cm);
    };
    const size = () => {
      // the canvas is sized by CSS (larger than el, so a leaning pack isn't clipped); o.fit() is the height the pack should have, in CSS pixels
      const w = Math.max(1, cn.offsetWidth), h = Math.max(1, cn.offsetHeight), d = (h / 2) / Math.tan(T.MathUtils.degToRad(cm.fov / 2));
      r.setSize(w, h, false); cm.aspect = w / h; cm.position.set(0, 0, d); cm.near = d / 20; cm.far = d * 10; cm.updateProjectionMatrix();
      k = (o.fit ? o.fit() : h * .7) / PH; g.scale.setScalar(k); if (!on) draw(performance.now());
    };
    const loop = ts => { id = 0; if (!on) return; draw(ts); id = requestAnimationFrame(loop) };
    addEventListener('pointermove', e => { if (!on) return; const q = (o.area || el).getBoundingClientRect(); px = clamp((e.clientX - q.left) / q.width * 2 - 1, -1.4, 1.4); py = clamp((e.clientY - q.top) / q.height * 2 - 1, -1.4, 1.4) }, { passive: true });
    el.append(cn); new ResizeObserver(size).observe(el); size();
    return { el: cn, hold(v) { held = !!v }, start() { if (on) return; on = true; lastT = 0; id = requestAnimationFrame(loop) }, stop() { on = false; if (id) cancelAnimationFrame(id); id = 0 } };
  }

  window.Pack3D = {
    mini,
    init(el, o) {
      opts = o || {};
      if (!R) build();
      if (host !== el) { if (host) ro.unobserve(host); host = el; host.prepend(canvas); ro.observe(host); size() }
    },
    // show an idle pack (entering the page with nothing drawn yet)
    show() { run(); if (state === 'none' && !busy) ensurePack() },
    // the height a pack gets in a slot of this size (CSS px)
    packH(w, h) { return PH * packScale({ w, h }) },
    open, handoff,
    hide() { if (!busy) { root.visible = false; state = 'none' } },
    stop() { if (busy) return; running = false; if (raf) cancelAnimationFrame(raf); raf = 0 },
    get busy() { return busy },
    // debugging: change the speed, or freeze the clock and step it by hand (when the tab is throttled)
    set speed(v) { speed = v },
    pause() { manual = true }, resume() { manual = false },
    stepBy(ms) { for (let t = 0; t < ms; t += 16) advance(Math.min(16, ms - t) / 1000); R.render(scene, cam) },
    get debug() { return { waiting, state, now: Math.round(now), tweens: tweens.length, procs: procs.length, tearP: +tearP.toFixed(3) } }
  };
})();
