// Cenas do vídeo "A dívida rural caduca?" (prescrição × reconhecer a dívida). Padrão de docs/video/DIRECAO_ARTISTICA.md.
// Linguagem única: à maneira de Eliseu Visconti (1866–1944), o impressionista brasileiro da luz quente entrando pela
// janela, das sombras violeta e da cor quebrada em toques pequenos.
//   as_mesa    — interior da sede no fim da tarde: janela de venezianas azuis aberta para o pasto, o facho de luz sobre a
//                mesa de tábuas; no foco (terço direito), o papel amarelado da dívida antiga com a linha da assinatura
//                e a caneta pousada; caneca esmaltada fumegando e chapéu de palha. Função: REVELAR (a assinatura).
//   as_galpao  — o galpão aberto com o trator parado; os anos passam (capim alto, ferrugem, trepadeira subindo na roda).
//                Função: MEDIR o prazo; e, na fala 5, os anos "voltam" (CAUSA E EFEITO da assinatura).
(() => {
  const W = 1920, H = 1080, { clamp, lerp, rng } = U, P = PAINT, M = MEDIUM, TAU = Math.PI * 2;
  const poly = (g, pts) => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); };
  const grad = (g, x0, y0, x1, y1, stops) => { const gr = g.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); return gr; };
  const ell = (g, x, y, rx, ry, rot, cor) => { g.fillStyle = cor; g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, TAU); g.fill(); };
  const rgba = (c, a) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
  const mix = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
  const ez = u => u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const tela = (c, id, cor) => { c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = 0.14; c.drawImage(P.texture(id, cor, { scale: 0.006, amt: 14, grain: 8, seed: 411 }), 0, 0); c.restore(); };
  const pinc = (cv, seed, o = {}) => M.broken(cv, Object.assign({ cell: 5, len: 10, wid: 6, passes: 3, angle: (x, y) => .3 + P.noise(x * .006, y * .006) * .8, seed, jit: 8, skip: 0.02, sat: 1.06, warm: [255, 220, 160], cool: [120, 100, 170] }, o));
  function tufo(g, x, y, h, cor, r, n = 9) {
    g.strokeStyle = cor; g.lineCap = 'round';
    for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + (r() - .5) * 1.3, l = h * (.6 + r() * .5); g.lineWidth = 1.5 + r() * 2.5;
      g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * .5, y + Math.sin(a) * l * .6, x + Math.cos(a) * l + (r() - .5) * 14, y + Math.sin(a) * l); g.stroke(); }
  }

  // ======================= as_mesa =======================
  const mesaF = (O) => (() => {
    let fundo, mesa, built = false;
    const JAN = [560, 110, 900, 560];                                   // janela: x0, y0, x1, y1
    const PAPEL = { x: 1130, y: 800, r: -.12 }, CANETA = { x: 1190, y: 850, r: -.62 };
    function build() {
      // ---------- parede, janela e a paisagem lá fora ----------
      fundo = P.canvas(); let g = fundo.getContext('2d');
      g.fillStyle = grad(g, 0, 0, W, 0, [[0, '#6a5a4c'], [.25, '#c9b48e'], [.55, '#e2cfa6'], [1, '#a88e6c']]); g.fillRect(0, 0, W, 700);
      const im = g.getImageData(0, 0, W, 700), d = im.data;                // caiação manchada
      for (let y = 0; y < 700; y++) for (let x = 0; x < W; x++) { const i = (y * W + x) * 4, n = P.fbm(x * .006, y * .006, 4), k = .88 + n * .25; d[i] *= k; d[i + 1] *= k; d[i + 2] *= k * .97; }
      g.putImageData(im, 0, 0);
      g.fillStyle = 'rgba(80,60,90,.18)'; g.fillRect(0, 620, W, 80);                                        // rodapé de sombra violeta
      // a paisagem: céu de fim de tarde, morro, pasto dourado, coqueiros e o curral
      const [x0, y0, x1, y1] = JAN; g.save(); g.beginPath(); g.rect(x0, y0, x1 - x0, y1 - y0); g.clip();
      g.fillStyle = grad(g, 0, y0, 0, y1, O.manha ? [[0, '#8ab4e0'], [.45, '#dfe8ee'], [.62, '#f4ead2'], [.63, '#98ac70'], [1, '#b8bc68']] : [[0, '#8fb0d6'], [.45, '#f2d6a8'], [.62, '#f6c486'], [.63, '#8a9a6c'], [1, '#c8a450']]); g.fillRect(x0, y0, x1 - x0, y1 - y0);
      g.fillStyle = '#7d8a74'; g.beginPath(); g.moveTo(x0, 400); for (let x = x0; x <= x1; x += 6) g.lineTo(x, 392 - 30 * P.fbm(x * .01, 3.3, 4)); g.lineTo(x1, 420); g.lineTo(x0, 420); g.fill();
      const r = rng(3); for (let i = 0; i < 300; i++) { const x = x0 + r() * (x1 - x0), y = 405 + r() * 160; ell(g, x, y, 3 + r() * 6, 1.5 + r() * 2, 0, rgba(mix([190, 160, 80], [236, 208, 130], r()), .8)); }
      for (const [x, s] of [[640, 1], [700, .8], [840, 1.1]]) { g.strokeStyle = '#5a4a34'; g.lineWidth = 4 * s; g.beginPath(); g.moveTo(x, 470); g.quadraticCurveTo(x + 6, 380, x - 4, 300 + (1 - s) * 60); g.stroke();
        for (let k = 0; k < 9; k++) { const a = -Math.PI + k * (Math.PI / 8); g.strokeStyle = 'rgba(70,96,60,.95)'; g.lineWidth = 3; g.beginPath(); g.moveTo(x - 4, 300 + (1 - s) * 60); g.quadraticCurveTo(x - 4 + Math.cos(a) * 26 * s, 290 + (1 - s) * 60 + Math.sin(a) * 10, x - 4 + Math.cos(a) * 46 * s, 310 + (1 - s) * 60 + Math.sin(a) * 18 + 10); g.stroke(); } }
      g.strokeStyle = '#6a5034'; g.lineWidth = 3; for (let k = 0; k < 7; k++) { g.beginPath(); g.moveTo(600 + k * 30, 470); g.lineTo(600 + k * 30, 500); g.stroke(); } for (const h of [476, 490]) { g.beginPath(); g.moveTo(600, h); g.lineTo(780, h); g.stroke(); }
      const sol = g.createRadialGradient(760, 380, 4, 760, 380, 200); sol.addColorStop(0, 'rgba(255,246,214,.95)'); sol.addColorStop(1, 'rgba(255,220,160,0)'); g.fillStyle = sol; g.fillRect(x0, y0, x1 - x0, y1 - y0);
      g.restore();
      // caixilho e venezianas azuis abertas
      g.fillStyle = '#ece4d2'; for (const [x, y, w, h] of [[x0 - 14, y0 - 14, x1 - x0 + 28, 14], [x0 - 14, y1, x1 - x0 + 28, 18], [x0 - 14, y0, 14, y1 - y0], [x1, y0, 14, y1 - y0], [(x0 + x1) / 2 - 5, y0, 10, y1 - y0], [x0, (y0 + y1) / 2 - 5, x1 - x0, 10]]) g.fillRect(x, y, w, h);
      g.fillStyle = 'rgba(60,40,30,.25)'; g.fillRect(x0 - 14, y1 + 18, x1 - x0 + 28, 8);
      const veneziana = (xa, xb, lado) => { g.fillStyle = '#4f7f8c'; poly(g, [[xa, y0 - 10], [xb, y0 + 10 * lado], [xb, y1 - 10 * lado], [xa, y1 + 10]]); g.fill();
        for (let y = y0 + 10; y < y1; y += 18) { g.strokeStyle = 'rgba(30,50,60,.5)'; g.lineWidth = 3; g.beginPath(); g.moveTo(xa, y); g.lineTo(xb, y + 8 * lado); g.stroke(); g.strokeStyle = 'rgba(200,230,230,.35)'; g.lineWidth = 2; g.beginPath(); g.moveTo(xa, y + 4); g.lineTo(xb, y + 12 * lado); g.stroke(); } };
      veneziana(x0 - 14, x0 - 140, 1); veneziana(x1 + 14, x1 + 130, 1);
      // cortina de renda presa de um lado da janela
      g.fillStyle = 'rgba(250,246,236,.55)'; poly(g, [[x1 - 60, y0 - 10], [x1 + 4, y0 - 10], [x1 + 4, y1 + 10], [x1 - 30, y1 + 10], [x1 - 10, (y0 + y1) / 2]]); g.fill();
      g.strokeStyle = 'rgba(200,190,170,.6)'; g.lineWidth = 2; for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(x1 - 50 + k * 9, y0); g.quadraticCurveTo(x1 - 20 + k * 4, (y0 + y1) / 2, x1 - 26 + k * 5, y1); g.stroke(); }
      // vaso de comigo-ninguém-pode no peitoril
      g.fillStyle = '#9a5a3a'; poly(g, [[x0 + 30, y1 + 2], [x0 + 90, y1 + 2], [x0 + 82, y1 - 50], [x0 + 38, y1 - 50]]); g.fill();
      const rv2 = rng(77); for (let k = 0; k < 9; k++) { const a = -Math.PI / 2 + (rv2() - .5) * 1.6, l = 60 + rv2() * 50; g.fillStyle = rgba(mix([50, 90, 50], [130, 170, 90], rv2()), .95); g.save(); g.translate(x0 + 60, y1 - 50); g.rotate(a + Math.PI / 2); g.beginPath(); g.ellipse(0, -l / 2, 12, l / 2, 0, 0, TAU); g.fill(); g.restore(); }
      // folhinha na parede (sem ano) e um prego com rosário de palha
      g.fillStyle = 'rgba(40,30,30,.25)'; g.fillRect(1206, 216, 150, 196); g.fillStyle = '#efe6d0'; g.fillRect(1200, 210, 150, 196); g.fillStyle = '#b8402a'; g.fillRect(1200, 210, 150, 46);
      g.fillStyle = 'rgba(60,50,40,.55)'; for (let rr = 0; rr < 5; rr++) for (let cc = 0; cc < 7; cc++) g.fillRect(1210 + cc * 19, 270 + rr * 24, 12, 10);
      fundo = pinc(fundo, 4101, { cell: 6, len: 12 });
      // ---------- a mesa de tábuas e os objetos ----------
      mesa = P.canvas(); g = mesa.getContext('2d');
      const topo = [[330, 640], [1590, 640], [1760, 1080], [160, 1080]];
      g.fillStyle = '#6a4a30'; poly(g, topo); g.fill();
      for (let k = 0; k <= 9; k++) { const u = k / 9, xa = lerp(330, 1590, u), xb = lerp(160, 1760, u); g.strokeStyle = 'rgba(30,18,10,.55)'; g.lineWidth = 3; g.beginPath(); g.moveTo(xa, 640); g.lineTo(xb, 1080); g.stroke();
        if (k < 9) { const xa2 = lerp(330, 1590, (k + 1) / 9), xb2 = lerp(160, 1760, (k + 1) / 9); g.fillStyle = rgba(mix([96, 66, 42], [128, 90, 58], P.noise(k * 3.1, 2) * .5 + .5), .7); poly(g, [[xa + 2, 640], [xa2 - 2, 640], [xb2 - 2, 1080], [xb + 2, 1080]]); g.fill(); } }
      const rv = rng(9); for (let i = 0; i < 260; i++) { const y = 650 + rv() * 420, u = rv(), x = lerp(lerp(330, 160, (y - 640) / 440), lerp(1590, 1760, (y - 640) / 440), u); g.strokeStyle = 'rgba(40,24,14,.35)'; g.lineWidth = 1; g.beginPath(); g.moveTo(x, y); g.lineTo(x + (x - 960) * .04, y + 30); g.stroke(); }   // veios
      g.fillStyle = '#4a3220'; g.fillRect(150, 640, 1620, 12);
      // o facho de luz da janela sobre a mesa (quente) e o resto em sombra violeta
      g.save(); g.globalCompositeOperation = 'multiply'; g.fillStyle = 'rgba(120,100,150,.45)'; poly(g, topo); g.fill(); g.restore();
      g.save(); g.globalCompositeOperation = 'screen'; g.fillStyle = grad(g, 700, 640, 1400, 1080, [[0, 'rgba(255,214,150,.55)'], [1, 'rgba(255,200,130,.25)']]); poly(g, [[560, 640], [1060, 640], [1560, 1080], [760, 1080]]); g.fill(); g.restore();
      // a janela projetada sobre a mesa: quatro vidraças de luz com a cruz do caixilho em sombra
      g.save(); g.globalCompositeOperation = 'screen';
      const pj = (u, v) => [lerp(lerp(640, 1120, u), lerp(760, 1500, u), v), lerp(690, 1040, v)];
      for (const [u0, u1, v0, v1] of [[0, .47, 0, .46], [.53, 1, 0, .46], [0, .47, .54, 1], [.53, 1, .54, 1]]) { g.fillStyle = 'rgba(255,214,150,.5)'; poly(g, [pj(u0, v0), pj(u1, v0), pj(u1, v1), pj(u0, v1)]); g.fill(); }
      g.restore();
      // caneca esmaltada
      { const x = 760, y = 760; ell(g, x + 30, y + 60, 70, 16, 0, 'rgba(50,30,40,.35)'); g.fillStyle = '#f2efe6'; g.fillRect(x - 50, y - 70, 100, 130); ell(g, x, y + 60, 50, 14, 0, '#e4e0d6'); ell(g, x, y - 70, 50, 14, 0, '#3a2a20'); g.strokeStyle = '#2f5fa0'; g.lineWidth = 6; g.beginPath(); g.ellipse(x, y - 70, 50, 14, 0, 0, TAU); g.stroke();
        g.fillStyle = 'rgba(120,110,150,.35)'; g.fillRect(x + 10, y - 66, 40, 126); g.strokeStyle = '#f2efe6'; g.lineWidth = 12; g.beginPath(); g.arc(x + 58, y - 10, 26, -1.2, 1.2); g.stroke(); g.strokeStyle = '#2f5fa0'; g.lineWidth = 3; g.beginPath(); g.ellipse(x, y + 60, 50, 14, 0, 0, Math.PI); g.stroke(); }
      // chapéu de palha à direita
      { const x = 1480, y = 700; ell(g, x + 20, y + 22, 170, 40, -.05, 'rgba(50,30,40,.3)'); ell(g, x, y, 170, 42, -.05, '#d8b468'); ell(g, x - 6, y - 30, 80, 46, -.05, '#c9a252'); g.fillStyle = '#5a3a20'; g.beginPath(); g.ellipse(x - 6, y - 8, 82, 14, -.05, 0, TAU); g.fill();
        for (let k = 0; k < 40; k++) { const a = k / 40 * TAU; g.strokeStyle = 'rgba(140,100,40,.45)'; g.lineWidth = 1.5; g.beginPath(); g.moveTo(x + Math.cos(a) * 90, y + Math.sin(a) * 22); g.lineTo(x + Math.cos(a) * 168, y + Math.sin(a) * 40); g.stroke(); } }
      mesa = pinc(mesa, 4201, { angle: (x, y) => Math.atan2(1080 - 640, (x - 960) * .3) - Math.PI / 2 + P.noise(x * .01, y * .01) * .4 });
      // por cima da pincelada, nítidos: o papel da dívida e a caneta (o foco)
      g = mesa.getContext('2d');
      if (O.manha) {                                                       // de manhã: a escritura guardada na pasta, a caneta tampada
        g.save(); g.translate(1110, 820); g.rotate(-.08); g.fillStyle = 'rgba(40,24,30,.35)'; g.fillRect(-176, -96, 360, 210);
        g.fillStyle = '#b08a58'; g.fillRect(-190, -110, 360, 210); g.fillStyle = 'rgba(255,230,190,.3)'; g.fillRect(-190, -110, 360, 40);
        g.strokeStyle = '#7a1e18'; g.lineWidth = 5; g.beginPath(); g.moveTo(-190, 0); g.lineTo(170, -10); g.stroke(); g.beginPath(); g.moveTo(-20, -110); g.lineTo(-10, 100); g.stroke();
        g.restore();
        g.save(); g.translate(1380, 900); g.rotate(-.2); g.fillStyle = 'rgba(40,24,30,.35)'; g.fillRect(-110, 10, 220, 8); g.fillStyle = '#1e1a1c'; g.beginPath(); g.roundRect(-110, -9, 220, 18, 9); g.fill();
        g.fillStyle = '#c9a040'; g.fillRect(60, -10, 40, 20); g.fillRect(-80, -12, 50, 4); g.restore();
      } else {
      g.save(); g.translate(PAPEL.x, PAPEL.y); g.rotate(PAPEL.r);
      g.fillStyle = 'rgba(40,24,30,.4)'; g.fillRect(-196, -128, 400, 270);
      g.fillStyle = '#e6d6aa'; g.fillRect(-210, -150, 390, 268); g.fillStyle = '#efe2bc'; g.fillRect(-200, -140, 390, 268);
      g.fillStyle = 'rgba(160,120,60,.25)'; for (const [x, y, r2] of [[-150, 80, 30], [130, -100, 22], [40, 60, 18]]) { g.beginPath(); g.arc(x, y, r2, 0, TAU); g.fill(); }   // manchas do tempo
      g.fillStyle = '#4a3a2c'; g.font = '700 22px Georgia, serif'; g.fillText('ESCRITURA DE VENDA', -150, -100);
      g.fillStyle = 'rgba(70,60,50,.55)'; for (let k = 0; k < 7; k++) g.fillRect(-170, -76 + k * 20, 320 - (k % 3) * 40, 5);
      g.strokeStyle = '#3a2e24'; g.lineWidth = 2; g.beginPath(); g.moveTo(-20, 92); g.lineTo(160, 92); g.stroke();
      g.fillStyle = '#3a2e24'; g.font = 'italic 16px Georgia, serif'; g.fillText('Vendedora', 34, 112); g.font = '700 22px Georgia, serif'; g.fillText('X', -42, 92);
      g.restore();
      g.save(); g.translate(CANETA.x, CANETA.y); g.rotate(CANETA.r);
      g.fillStyle = 'rgba(40,24,30,.35)'; g.fillRect(-150, 10, 300, 10);
      g.fillStyle = '#1e1a1c'; g.beginPath(); g.roundRect(-150, -9, 220, 18, 9); g.fill(); g.fillStyle = 'rgba(255,240,220,.35)'; g.fillRect(-140, -6, 200, 4);
      g.fillStyle = '#c9a040'; g.fillRect(60, -9, 8, 18); g.fillStyle = '#e0c060'; poly(g, [[70, -6], [104, 0], [70, 6]]); g.fill(); g.strokeStyle = '#7a5a18'; g.lineWidth = 1; g.beginPath(); g.moveTo(74, 0); g.lineTo(102, 0); g.stroke();
      g.fillStyle = '#c9a040'; g.fillRect(-120, -11, 60, 4);
      g.restore();
      }
    }
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt);
      c.drawImage(fundo, 0, 0);
      // nuvens e coqueiros lá fora mexendo de leve (a vida da janela)
      const [x0, y0, x1, y1] = JAN; c.save(); c.beginPath(); c.rect(x0, y0, x1 - x0, y1 - y0); c.clip(); c.globalCompositeOperation = 'screen';
      for (let i = 0; i < 3; i++) { const x = x0 + ((t * 8 + i * 140) % 420) - 40, y = 170 + i * 40; const s2 = c.createRadialGradient(x, y, 4, x, y, 60); s2.addColorStop(0, 'rgba(255,240,220,.35)'); s2.addColorStop(1, 'rgba(255,240,220,0)'); c.fillStyle = s2; c.fillRect(x0, y0, x1 - x0, y1 - y0); }
      c.restore();
      c.drawImage(mesa, 0, 0);
      // o facho de luz no ar, com poeira dourada
      c.save(); c.globalCompositeOperation = 'screen'; c.fillStyle = O.manha ? `rgba(255,248,226,${.05 + .01 * Math.sin(t * .7)})` : `rgba(255,220,160,${.07 + .015 * Math.sin(t * .7)})`; poly(c, [[x0, y0], [x1, y0], [1560, 1080], [760, 1080]]); c.fill();
      const rp = rng(41); for (let i = 0; i < 70; i++) { const u = rp(), v = ((rp() + t * (.01 + rp() * .02)) % 1), x = lerp(lerp(x0, 760, v), lerp(x1, 1560, v), u) + Math.sin(t * .6 + i) * 8, y = lerp(y0, 1080, v);
        c.fillStyle = `rgba(255,240,200,${.25 + .4 * rp()})`; c.fillRect(x, y, 2.5, 2.5); } c.restore();
      // vapor da caneca
      c.save(); c.globalCompositeOperation = 'screen'; for (let k = 0; k < 3; k++) { c.strokeStyle = `rgba(255,250,240,${.18 - k * .04})`; c.lineWidth = 6; c.beginPath();
        for (let y = 680; y > 520; y -= 6) { const x = 760 + k * 12 + Math.sin(y * .04 + t * 1.6 + k) * 10 * (680 - y) / 160; y === 680 ? c.moveTo(x, y) : c.lineTo(x, y); } c.stroke(); } c.restore();
      const vg = c.createRadialGradient(1100, 700, 260, 1100, 700, 900); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(30,20,40,.42)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, O.manha ? 'canvas_asm2' : 'canvas_asm', '#efe2c8');
    }
    return { draw };
  })();
  SCENES['as_mesa'] = mesaF({});
  SCENES['as_manha'] = mesaF({ manha: true });

  // ======================= as_mangueira =======================
  // O trator parado debaixo da mangueira, na beira do pasto, no fim da tarde. Os anos passam (MEDIR): capim alto,
  // ferrugem, trepadeira na roda, folhas no chão. Na fala 5 os anos "voltam" (CAUSA E EFEITO da assinatura).
  function nuvem(g, x, y, s, seed, luz, sombra, n = 26) {
    const r = rng(seed);
    for (let i = 0; i < n; i++) { const a = r() * TAU, d = r() * 120 * s, lx = x + Math.cos(a) * d * 1.8, ly = y + Math.sin(a) * d * .42, rr = (44 + r() * 70) * s, t = clamp((y + 40 * s - ly) / (110 * s), 0, 1);
      const gr = g.createRadialGradient(lx - rr * .3, ly - rr * .35, rr * .1, lx, ly, rr); gr.addColorStop(0, rgba(mix(sombra, luz, .3 + .7 * t), 1)); gr.addColorStop(.82, rgba(mix(sombra, luz, .2 + .6 * t), .97)); gr.addColorStop(1, rgba(mix(sombra, luz, .15 + .5 * t), 0));
      g.fillStyle = gr; g.beginPath(); g.arc(lx, ly, rr, 0, TAU); g.fill(); }
  }
  function serra(g, base, amp, freq, seed, cor) { g.fillStyle = cor; g.beginPath(); g.moveTo(0, H); for (let x = 0; x <= W; x += 6) g.lineTo(x, base - amp * (.5 + P.fbm(x * freq + seed, seed * .37, 5))); g.lineTo(W, H); g.closePath(); g.fill(); }
  SCENES['as_galpao'] = (() => {
    let ceu, terra, trator, velho, trep, capim, copa, folhas, built = false;
    const T = window.AS_GALPAO || { ini: .8, fim: 6.5, zera: 99, zeraDur: 1.6 };
    const SOL = [760, 470], HZ = 640;
    const TX = 1230, TY = 900, S = .82;                                  // roda de trás do trator
    function desenhaTrator(g, ferr) {
      const P2 = (x, y) => [TX + x * S, TY + y * S];
      const verm = mix([186, 50, 34], [128, 72, 46], ferr), escuro = mix([116, 30, 22], [84, 52, 38], ferr), luz = mix([240, 120, 90], [176, 120, 80], ferr);
      ell(g, TX - 120 * S, TY + 130 * S, 380 * S, 30 * S, 0, 'rgba(30,24,30,.45)');
      const Q = pts => poly(g, pts.map(([x, y]) => P2(x, y)));
      g.fillStyle = rgba(verm, 1); Q([[-60, -126], [-340, -108], [-356, -24], [-60, -12]]); g.fill();                                // capô
      g.fillStyle = grad(g, ...P2(0, -126), ...P2(0, -12), [[0, rgba(luz, 1)], [.35, rgba(verm, 1)], [1, rgba(escuro, 1)]]); Q([[-60, -126], [-340, -108], [-356, -24], [-60, -12]]); g.fill();
      g.fillStyle = rgba(escuro, 1); Q([[-340, -108], [-356, -24], [-384, -34], [-368, -104]]); g.fill();                              // grade
      g.strokeStyle = 'rgba(30,14,14,.7)'; g.lineWidth = 3; for (let k = 0; k < 6; k++) { g.beginPath(); g.moveTo(...P2(-372 + k * 2.5, -96 + k * 12)); g.lineTo(...P2(-350 + k * 2.5, -98 + k * 12)); g.stroke(); }
      ell(g, ...P2(-330, -86), 12 * S, 12 * S, 0, '#e8e0c8'); ell(g, ...P2(-332, -88), 6 * S, 6 * S, 0, '#fffbe8');                     // farol
      g.strokeStyle = 'rgba(30,14,14,.5)'; g.lineWidth = 2; g.beginPath(); g.moveTo(...P2(-200, -118)); g.lineTo(...P2(-206, -18)); g.stroke();   // emenda do capô
      g.fillStyle = '#2a2622'; g.fillRect(...P2(-252, -196), 13 * S, 84 * S); ell(g, ...P2(-246, -198), 9 * S, 4 * S, 0, '#555');           // escapamento
      g.fillStyle = rgba(escuro, 1); g.fillRect(...P2(-74, -146), 130 * S, 130 * S);                                                     // corpo
      g.fillStyle = 'rgba(255,220,180,.18)'; g.fillRect(...P2(-74, -146), 40 * S, 130 * S);
      g.strokeStyle = '#26221e'; g.lineWidth = 8 * S; g.beginPath(); g.moveTo(...P2(-40, -146)); g.lineTo(...P2(-76, -212)); g.stroke(); g.beginPath(); g.ellipse(...P2(-82, -216), 36 * S, 9 * S, -.2, 0, TAU); g.stroke();
      g.fillStyle = '#2a2420'; g.beginPath(); g.ellipse(...P2(24, -178), 42 * S, 12 * S, 0, 0, TAU); g.fill(); g.fillRect(...P2(18, -178), 10 * S, 40 * S);
      const roda = (x, y, r) => { const [cx, cy] = P2(x, y); r *= S; ell(g, cx, cy, r, r, 0, '#1c1a18');
        for (let k = 0; k < 24; k++) { const a = k / 24 * TAU; g.strokeStyle = '#3e3a34'; g.lineWidth = r * .14; g.beginPath(); g.moveTo(cx + Math.cos(a) * r * .84, cy + Math.sin(a) * r * .84); g.lineTo(cx + Math.cos(a + .13) * r * .99, cy + Math.sin(a + .13) * r * .99); g.stroke(); }
        ell(g, cx, cy, r * .58, r * .58, 0, rgba(mix([206, 172, 58], [150, 106, 58], ferr), 1)); ell(g, cx + r * .12, cy - r * .12, r * .42, r * .42, 0, 'rgba(255,230,170,.28)'); ell(g, cx, cy, r * .17, r * .17, 0, '#3a3020');
        for (let k = 0; k < 8; k++) { const a = k / 8 * TAU; ell(g, cx + Math.cos(a) * r * .38, cy + Math.sin(a) * r * .38, 4 * S, 4 * S, 0, '#5a4a30'); }
        g.strokeStyle = 'rgba(255,220,170,.35)'; g.lineWidth = 3; g.beginPath(); g.arc(cx, cy, r * .97, -1.4, -.2); g.stroke(); };
      roda(0, 0, 156); roda(-300, 64, 84);
      g.fillStyle = rgba(verm, 1); g.beginPath(); g.arc(TX, TY, 176 * S, Math.PI * 1.05, Math.PI * 1.95); g.arc(TX, TY, 160 * S, Math.PI * 1.95, Math.PI * 1.05, true); g.closePath(); g.fill();   // para-lama
      g.strokeStyle = rgba(luz, .8); g.lineWidth = 3; g.beginPath(); g.arc(TX, TY, 175 * S, Math.PI * 1.15, Math.PI * 1.6); g.stroke();
      g.globalCompositeOperation = 'source-atop'; g.fillStyle = 'rgba(255,200,130,.22)'; g.fillRect(TX - 400 * S, TY - 260 * S, 260 * S, 420 * S); g.globalCompositeOperation = 'source-over';   // luz do sol pelo lado esquerdo
    }
    function build() {
      ceu = P.canvas(); let g = ceu.getContext('2d');
      g.fillStyle = grad(g, 0, 0, 0, 660, [[0, '#6f8fbc'], [.45, '#c9c4c0'], [.78, '#f4cf98'], [1, '#f6b878']]); g.fillRect(0, 0, W, 660);
      const halo = g.createRadialGradient(SOL[0], SOL[1], 10, SOL[0], SOL[1], 560); halo.addColorStop(0, 'rgba(255,244,214,.95)'); halo.addColorStop(.16, 'rgba(255,220,160,.5)'); halo.addColorStop(1, 'rgba(255,210,150,0)'); g.fillStyle = halo; g.fillRect(0, 0, W, 700);
      [[420, 170, .9, 1], [980, 120, 1.1, 2], [1500, 200, .9, 3]].forEach(([x, y, s, k]) => nuvem(g, x, y, s, 900 + k, [255, 232, 196], [150, 140, 170]));
      ceu = pinc(ceu, 4301, { cell: 7, len: 18, wid: 9, angle: (x, y) => .05 + P.noise(x * .004, y * .004) * .45 });
      terra = P.canvas(); g = terra.getContext('2d');
      serra(g, 600, 90, .0016, 41, '#a3a6b8'); serra(g, 628, 56, .0026, 47, '#8a8e86');
      const im = g.getImageData(0, 0, W, H), d = im.data;
      for (let y = 590; y < H; y++) for (let x = 0; x < W; x++) { const hz = HZ - 16 * P.fbm(x * .003 + 47, 17.4, 5); if (y < hz) continue;
        const i = (y * W + x) * 4, k = (y - hz) / (H - hz), n = P.fbm(x * .004, y * .012, 4);
        let c = mix([196, 176, 104], [92, 100, 46], Math.pow(k, .7)); c = mix(c, [226, 198, 120], clamp(.3 + n, 0, 1) * (1 - k) * .5);
        c = mix(c, [255, 214, 140], clamp(1 - Math.hypot(x - SOL[0], (y - HZ) * 2.2) / 1300, 0, 1) * .38);
        d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255; }
      g.putImageData(im, 0, 0);
      const r = rng(5); for (let i = 0; i < 80; i++) { const x = r() * W, y = HZ - 4 + r() * 12 - 16 * P.fbm(x * .003 + 47, 17.4, 5), s = 8 + r() * 18; ell(g, x, y, s * 1.3, s, 0, rgba(mix([60, 76, 60], [96, 104, 80], r()), .95)); ell(g, x - s * .4, y - s * .4, s * .6, s * .4, 0, 'rgba(255,214,150,.3)'); }
      g.strokeStyle = 'rgba(80,60,44,.7)'; g.lineWidth = 2; for (let x = 380; x < 1560; x += 46) { g.beginPath(); g.moveTo(x, 690); g.lineTo(x, 660); g.stroke(); } for (const h of [668, 680]) { g.beginPath(); g.moveTo(380, h); g.lineTo(1560, h); g.stroke(); }   // cerca ao fundo
      for (const [x, y, s2] of [[560, 708, .9], [620, 714, 1]]) { ell(g, x, y, 16 * s2, 8 * s2, 0, '#efe8dc'); ell(g, x + 14 * s2, y - 5 * s2, 6 * s2, 5 * s2, 0, '#e4dccc'); g.fillStyle = '#5a5048'; g.fillRect(x - 9 * s2, y + 5 * s2, 3, 8 * s2); g.fillRect(x + 8 * s2, y + 5 * s2, 3, 8 * s2); }
      // a sombra da mangueira no chão, embaixo do trator
      g.save(); g.globalCompositeOperation = 'multiply'; ell(g, 1180, 960, 560, 120, 0, 'rgba(90,80,120,.55)'); g.restore();
      const rt = rng(9); for (let i = 0; i < 500; i++) { const y = 700 + Math.pow(rt(), .8) * 380, x = 380 + rt() * 1180; tufo(g, x, y, 6 + (y - 680) * .07, rgba(mix([96, 100, 44], [216, 190, 110], rt()), .85), rt, 5); }
      // tronco da mangueira à direita (moldura), com raízes
      g.fillStyle = '#3a2e28'; poly(g, [[1430, 1080], [1460, 720], [1440, 430], [1500, 300], [1560, 300], [1540, 460], [1560, 760], [1620, 1080]]); g.fill();
      g.fillStyle = 'rgba(255,200,140,.25)'; poly(g, [[1440, 1080], [1462, 720], [1446, 440], [1470, 380], [1466, 720], [1460, 1080]]); g.fill();
      for (const [a, l] of [[-2.2, 260], [-2.6, 320], [-1.9, 200]]) { g.strokeStyle = '#3a2e28'; g.lineWidth = 34; g.lineCap = 'round'; g.beginPath(); g.moveTo(1500, 360); g.quadraticCurveTo(1500 + Math.cos(a) * l * .5, 360 + Math.sin(a) * l * .3, 1500 + Math.cos(a) * l, 360 + Math.sin(a) * l * .6); g.stroke(); }
      terra = pinc(terra, 4401, { cell: 6, len: 13, wid: 7, angle: (x, y) => (y < HZ ? 0 : -0.2 + P.noise(x * .01, y * .01) * .6) });
      // a copa da mangueira: massa escura no alto, com luz de borda do lado do sol
      copa = P.canvas(); g = copa.getContext('2d'); const fo = rng(31);
      const centros = []; for (let i = 0; i < 70; i++) { const a = Math.PI * (1 + fo() * .9), dd = Math.sqrt(fo()); centros.push([1460 + Math.cos(a) * 640 * dd, 230 + Math.sin(a) * 260 * dd * .8 + 60]); }
      for (const cam of [0, 1, 2]) for (const [tx, ty] of centros) for (let i = 0; i < 30; i++) { const a = fo() * TAU, d2 = Math.sqrt(fo()) * 70, x = tx + Math.cos(a) * d2 * 1.3, y = ty + Math.sin(a) * d2 * .7, lado = -Math.cos(a) * .8 + Math.sin(a) * -.3;
        if (cam === 0 && lado > .1) continue; if (cam === 2 && lado < .5) continue;
        const cor = [[22, 38, 28], [44, 70, 44], [150, 150, 80]][cam]; g.fillStyle = rgba(cor, .95); g.beginPath(); g.ellipse(x, y, 7 + fo() * 7, 4 + fo() * 4, fo() * 3, 0, TAU); g.fill(); }
      copa = pinc(copa, 4801, { cell: 5, len: 9, wid: 6, passes: 2, angle: () => -.3, base: false });
      trator = P.canvas(); desenhaTrator(trator.getContext('2d'), 0); trator = pinc(trator, 4501, { cell: 3, len: 6, wid: 4, passes: 2, base: false });
      velho = P.canvas(); g = velho.getContext('2d'); desenhaTrator(g, 1);
      const rf = rng(15); g.globalCompositeOperation = 'source-atop'; for (let i = 0; i < 500; i++) ell(g, TX - 340 + rf() * 520, TY - 200 + rf() * 340, 4 + rf() * 12, 3 + rf() * 7, rf() * 3, `rgba(${130 + rf() * 40},${66 + rf() * 30},28,.6)`);
      g.fillStyle = 'rgba(200,180,150,.25)'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'source-over';           // poeira
      velho = pinc(velho, 4502, { cell: 3, len: 6, wid: 4, passes: 2, base: false });
      trep = P.canvas(); g = trep.getContext('2d'); const rr = rng(21);
      const ramo = (x, y, a, l, n) => { if (n <= 0) return; const x2 = x + Math.cos(a) * l, y2 = y + Math.sin(a) * l; g.strokeStyle = '#3a5a2a'; g.lineWidth = 2.5; g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke();
        for (let k = 0; k < 2; k++) ell(g, x2 + (rr() - .5) * 16, y2 + (rr() - .5) * 16, 8, 5, rr() * 3, rgba(mix([60, 100, 50], [140, 170, 80], rr()), .95));
        ramo(x2, y2, a + (rr() - .5) * 1.0, l * .96, n - 1); if (rr() < .22) ramo(x2, y2, a + (rr() < .5 ? -1 : 1) * .9, l * .8, n - 3); };
      for (const [x, y, a] of [[TX - 80, TY + 120, -1.9], [TX + 60, TY + 120, -1.3], [TX - 250, TY + 120, -1.6]]) ramo(x, y, a, 16, 18);
      trep = pinc(trep, 4601, { cell: 3, len: 6, wid: 4, passes: 2, base: false });
      capim = P.canvas(); g = capim.getContext('2d'); const rc = rng(33);
      for (let i = 0; i < 1100; i++) { const x = 380 + rc() * 1180, y = 1080 - rc() * 140; tufo(g, x, y, 30 + rc() * 60, rgba(mix([96, 110, 50], [210, 186, 104], rc()), .9), rc, 4); }
      capim = pinc(capim, 4701, { cell: 4, len: 9, base: false, angle: () => -Math.PI / 2 });
      folhas = P.canvas(); g = folhas.getContext('2d'); const rl = rng(35); for (let i = 0; i < 260; i++) ell(g, 800 + rl() * 760, 930 + rl() * 140, 9, 4, rl() * 3, rgba(mix([120, 90, 40], [190, 150, 70], rl()), .9));   // folhas secas no chão
    }
    const idade = t => { const sobe = ez(clamp((t - T.ini) / (T.fim - T.ini), 0, 1)), volta = ez(clamp((t - T.zera) / T.zeraDur, 0, 1)); return sobe * (1 - volta); };
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt), a = idade(t);
      c.save(); c.translate(-t * 2.5, 0); c.scale(1.03, 1.03); c.drawImage(ceu, 0, 0); c.restore();
      c.drawImage(terra, 0, 0);
      if (a > 0) { c.save(); c.globalAlpha = a; c.drawImage(folhas, 0, 0); c.restore(); }
      c.drawImage(trator, 0, 0); if (a > 0) { c.save(); c.globalAlpha = a; c.drawImage(velho, 0, 0); c.restore(); }
      if (a > 0) { c.save(); c.beginPath(); c.rect(0, lerp(1080, 640, a), W, 1080); c.clip(); c.drawImage(trep, 0, 0); c.restore();
        c.save(); c.globalAlpha = clamp(a * 1.4, 0, 1); c.translate(0, lerp(150, 0, a)); c.drawImage(capim, 0, 0); c.restore(); }
      c.save(); c.translate(1500, 360); c.rotate(Math.sin(t * .7) * .004); c.translate(-1500, -360); c.drawImage(copa, 0, 0); c.restore();
      c.save(); c.globalCompositeOperation = 'screen'; for (let k = 0; k < 4; k++) { const an = .15 + k * .1 + Math.sin(t * .3 + k) * .01; c.fillStyle = `rgba(255,226,170,${.04 + .015 * Math.sin(t * .8 + k)})`;
        poly(c, [[SOL[0], SOL[1]], [SOL[0] + Math.cos(an) * 1400, SOL[1] + Math.sin(an) * 1400], [SOL[0] + Math.cos(an + .04) * 1400, SOL[1] + Math.sin(an + .04) * 1400]]); c.fill(); } c.restore();
      const rp = rng(43); c.save(); for (let i = 0; i < 50; i++) { const x = 500 + rp() * 1000 + Math.sin(t * .5 + i) * 16, y = 380 + ((rp() * 500 - t * (4 + rp() * 6)) % 500 + 500) % 500; c.fillStyle = `rgba(255,236,190,${.2 + .3 * rp()})`; c.fillRect(x, y, 2.5, 2.5); } c.restore();
      c.save(); c.strokeStyle = 'rgba(50,40,40,.7)'; c.lineWidth = 2; for (let i = 0; i < 3; i++) { const x = 600 + ((t * 28 + i * 80) % 700), y = 300 + i * 14 + Math.sin(t * 2 + i) * 4, w = Math.sin(t * 8 + i) * 4; c.beginPath(); c.moveTo(x - 9, y - w); c.quadraticCurveTo(x - 4, y - 5, x, y); c.quadraticCurveTo(x + 4, y - 5, x + 9, y - w); c.stroke(); } c.restore();
      const vg = c.createRadialGradient(1050, 680, 300, 1050, 680, 900); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(30,20,30,.38)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, 'canvas_asg', '#efe2c8');
    }
    return { draw };
  })();
  // ======================= as_mapa: a fazenda vista de cima (meação × herança) =======================
  // Função: MEDIR + TRANSFORMAR. A divisa da fazenda; a metade que já é da mãe (meação) acende em dourado; a outra metade
  // se reparte entre os herdeiros; até a partilha, tudo vira um bloco só "DE TODOS". As divisões são tracejadas porque são
  // partes ideais, não pedaços de chão.
  SCENES['as_mapa'] = (() => {
    let base, built = false;
    const T = window.AS_MAPA || { meacao: 1.0, heranca: 3.5, todos: 6.5, carimbo: 9.0 };
    const DIV = [[560, 170], [1080, 120], [1400, 260], [1440, 640], [1300, 960], [820, 990], [520, 760], [500, 420]];
    const dentro = (pt, pol) => { let c = false; for (let i = 0, j = pol.length - 1; i < pol.length; j = i++) { const [xi, yi] = pol[i], [xj, yj] = pol[j]; if (((yi > pt[1]) !== (yj > pt[1])) && (pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi) + xi)) c = !c; } return c; };
    const MEIO = y => 960 + (y - 560) * .08;                       // a linha da meação
    const alt = (x, y) => .18 * P.fbm(x * .005, y * .005, 3) + .4 * Math.exp(-(((x - 1300) / 160) ** 2 + ((y - 230) / 120) ** 2));
    const rioX = y => 1500 + 40 * Math.sin(y * .01);
    function build() {
      base = P.canvas(); const g = base.getContext('2d');
      const im = g.createImageData(W, H), d = im.data, Lx = -.55, Ly = -.6, Lz = .6;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const h = alt(x, y), hx = alt(x + 3, y) - h, hy = alt(x, y + 3) - h, nx = -hx * 70, ny = -hy * 70, nl = Math.hypot(nx, ny, 1), sh = clamp((nx * Lx + ny * Ly + Lz) / nl, 0, 1), n = P.fbm(x * .02, y * .02, 3);
        let c;
        if (dentro([x, y], DIV)) {
          if (y > 600 && x < 1000) { c = [206, 180, 96]; if (Math.sin((x * .5 + y) * .2) > .4) c = [128, 148, 64]; }            // lavoura em linhas
          else if (x > 1150) c = mix([108, 146, 70], [146, 176, 92], clamp(n + .5, 0, 1));                                   // pasto
          else c = mix([132, 160, 80], [170, 186, 104], clamp(n + .5, 0, 1));
        } else c = mix([150, 158, 120], [176, 176, 146], clamp(n + .5, 0, 1));                                                 // vizinhança, apagada
        if (Math.abs(x - rioX(y)) < 30) c = mix([40, 70, 44], [74, 104, 60], clamp(n + .5, 0, 1));
        if (h > .32) c = mix(c, [52, 80, 48], clamp((h - .32) * 6, 0, 1));
        c = mix(mix(c, [80, 70, 100], .3), mix(c, [255, 236, 196], .22), sh);
        const i = (y * W + x) * 4; d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255;
      }
      g.putImageData(im, 0, 0);
      g.lineCap = 'round'; g.strokeStyle = 'rgba(96,140,168,.98)'; g.lineWidth = 9; g.beginPath(); for (let y = 0; y <= H; y += 6) { const x = rioX(y); y ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
      const r = rng(3); for (let i = 0; i < 14; i++) { const x = 1180 + r() * 220, y = 360 + r() * 500; if (!dentro([x, y], DIV)) continue; ell(g, x + 2, y + 2, 7, 4, .3, 'rgba(30,30,20,.3)'); ell(g, x, y, 7, 4, .3, '#f4f0e6'); }
      for (let i = 0; i < 16; i++) { const a = r() * TAU, rr = r() * 60; ell(g, 760 + Math.cos(a) * rr, 380 + Math.sin(a) * rr * .6, 11, 11, 0, 'rgba(50,80,44,.95)'); }
      g.strokeStyle = 'rgba(150,118,84,.85)'; g.lineWidth = 8; g.beginPath(); g.moveTo(820, 330); g.bezierCurveTo(900, 200, 700, 120, 640, 0); g.stroke();
      const ra = rng(57);
      for (let i = 0; i < 60; i++) { const x = 560 + ra() * 900, y = 160 + ra() * 820; if (!dentro([x, y], DIV) || (y > 600 && x < 1000)) continue; const s2 = 9 + ra() * 12; ell(g, x + 4, y + 4, s2, s2, 0, 'rgba(30,40,20,.35)'); ell(g, x, y, s2, s2, 0, rgba(mix([46, 78, 44], [90, 116, 62], ra()), 1)); ell(g, x - 3, y - 3, s2 * .5, s2 * .4, 0, 'rgba(255,240,200,.3)'); }   // árvores soltas no pasto
      ell(g, 1120, 760, 70, 40, .3, 'rgba(90,130,160,.95)'); ell(g, 1112, 752, 50, 24, .3, 'rgba(200,226,240,.35)'); ell(g, 1120, 760, 82, 50, .3, 'rgba(0,0,0,0)');   // açude
      g.strokeStyle = 'rgba(90,64,40,.9)'; g.lineWidth = 3; g.strokeRect(900, 380, 70, 50); for (let k = 0; k < 5; k++) { g.beginPath(); g.moveTo(900 + k * 17, 380); g.lineTo(900 + k * 17, 430); g.stroke(); }   // curral
      g.strokeStyle = 'rgba(150,118,84,.8)'; g.lineWidth = 5; g.beginPath(); g.moveTo(860, 350); g.bezierCurveTo(980, 520, 1100, 600, 1120, 720); g.stroke(); g.beginPath(); g.moveTo(800, 360); g.bezierCurveTo(760, 520, 820, 640, 760, 900); g.stroke();   // carreadores
      base = pinc(base, 4901, { cell: 5, len: 10, wid: 6, angle: (x, y) => -.4 + P.noise(x * .006, y * .006) * .6 });
      { const g = base.getContext('2d');
        g.save(); g.translate(820, 330); g.rotate(-.06); g.fillStyle = 'rgba(40,20,10,.35)'; g.fillRect(-36, -16, 80, 40); g.fillStyle = '#b8643a'; g.fillRect(-40, -22, 80, 38); g.fillStyle = 'rgba(255,220,180,.35)'; g.fillRect(-40, -22, 80, 16); g.restore();
        g.fillStyle = '#efe2c4'; g.fillRect(872, 320, 30, 22);
        g.strokeStyle = 'rgba(60,36,20,.9)'; g.lineWidth = 4; g.setLineDash([]); poly(g, DIV); g.stroke(); }
    }
    const rot = (c, txt, x, y, tam, cor, a = 1) => { if (a <= 0) return; c.save(); c.globalAlpha = a; c.font = `italic 700 ${tam}px Georgia, serif`; c.textAlign = 'center'; c.lineWidth = 7; c.strokeStyle = 'rgba(250,240,215,.92)'; c.strokeText(txt, x, y); c.fillStyle = cor; c.fillText(txt, x, y); c.restore(); };
    const clipDiv = c => { c.beginPath(); poly(c, DIV); c.clip(); };
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt), um = ez(clamp((t - T.meacao) / 1.2, 0, 1)), uh = ez(clamp((t - T.heranca) / 1.2, 0, 1)), ut = ez(clamp((t - T.todos) / 1.0, 0, 1));
      c.drawImage(base, 0, 0);
      c.save(); c.globalCompositeOperation = 'multiply'; for (let i = 0; i < 2; i++) { const x = ((t * 18 + i * 900) % 2200) - 200, y = 400 + i * 380; const s2 = c.createRadialGradient(x, y, 10, x, y, 240); s2.addColorStop(0, 'rgba(70,80,110,.22)'); s2.addColorStop(1, 'rgba(70,80,110,0)'); c.fillStyle = s2; c.fillRect(0, 0, W, H); } c.restore();
      // meação: a metade da esquerda (com a sede) acende em dourado
      if (um > 0) { c.save(); clipDiv(c); c.beginPath(); c.moveTo(0, 0); for (let y = 0; y <= H; y += 10) c.lineTo(MEIO(y), y); c.lineTo(0, H); c.closePath(); c.fillStyle = `rgba(240,190,60,${.38 * um * (1 - .6 * ut)})`; c.fill(); c.restore();
        c.save(); c.setLineDash([16, 10]); c.strokeStyle = `rgba(60,30,10,${um * (1 - ut)})`; c.lineWidth = 5; c.beginPath(); for (let y = 100; y <= lerp(100, 1000, um); y += 10) y === 100 ? c.moveTo(MEIO(y), y) : c.lineTo(MEIO(y), y); c.stroke(); c.restore(); }
      // herança: a outra metade em três faixas de herdeiros
      if (uh > 0) { const cores = [[120, 160, 210], [196, 120, 160], [120, 190, 150]];
        for (let k = 0; k < 3; k++) { c.save(); clipDiv(c); c.beginPath(); const y0 = 120 + k * 290, y1 = y0 + 290; c.moveTo(MEIO(y0), y0); c.lineTo(1500, y0); c.lineTo(1500, y1); c.lineTo(MEIO(y1), y1); c.closePath();
          c.fillStyle = rgba(cores[k], .34 * clamp(uh * 3 - k, 0, 1) * (1 - ut)); c.fill(); c.restore(); }
        c.save(); clipDiv(c); c.setLineDash([12, 9]); c.strokeStyle = `rgba(40,30,60,${uh * (1 - ut)})`; c.lineWidth = 4; for (const y of [410, 700]) { c.beginPath(); c.moveTo(MEIO(y), y); c.lineTo(1500, y - 10); c.stroke(); } c.restore(); }
      // até a partilha: tudo vira um bloco só, hachurado
      if (ut > 0) { c.save(); clipDiv(c); c.strokeStyle = `rgba(150,40,20,${.45 * ut})`; c.lineWidth = 3; for (let k = -60; k < 60; k++) { c.beginPath(); c.moveTo(900 + k * 18, 0); c.lineTo(900 + k * 18 + 500, 1080); c.stroke(); } c.restore();
        c.save(); c.strokeStyle = `rgba(150,40,20,${ut})`; c.lineWidth = 7; poly(c, DIV); c.stroke(); c.restore(); }
      rot(c, 'SEDE', 820, 290, 28, '#4a2a14', clamp((t - .2) * 2, 0, 1) * (1 - ut));
      rot(c, 'MEAÇÃO DA MÃE', 720, 560, 40, '#7a4a00', um * (1 - ut));
      rot(c, 'HERDEIROS', 1210, 560, 38, '#2a2a4a', uh * (1 - ut));
      rot(c, 'DE TODOS ATÉ A PARTILHA', 960, 570, 44, '#8a1a10', ut);
      c.save(); c.translate(1420, 1010); c.globalAlpha = .9; c.fillStyle = '#5a3e26'; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(0, -30); c.lineTo(6, 0); c.lineTo(-6, 0); c.closePath(); c.fill(); c.rotate(Math.PI / 2); }
      c.font = 'italic 700 20px Georgia, serif'; c.textAlign = 'center'; c.fillText('N', 0, -36); c.restore();
      const vg = c.createRadialGradient(960, 560, 340, 960, 560, 880); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(40,24,10,.34)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, 'canvas_asp', '#efe2c8');
    }
    return { draw };
  })();
  // ======================= as_casa: a casa da sede ao entardecer =======================
  // Função: COMPARAR (o outro lado: a casa onde a mãe continua morando). Visconti dos jardins: canteiros floridos em toques
  // de cor, a casa caiada com janelas azuis e varanda, a cadeira de balanço vazia, a jabuticabeira e o céu violeta e laranja.
  // A luz da janela acende em "morar" (window.AS_CASA.luz).
  SCENES['as_casa'] = (() => {
    let ceu, terra, casa, frente, built = false;
    const T = window.AS_CASA || { luz: 6.5 };
    const SOL = [600, 560], HZc = 690;
    const CX = 1080, CY = 700;                                          // pé da fachada (centro)
    function build() {
      ceu = P.canvas(); let g = ceu.getContext('2d');
      g.fillStyle = grad(g, 0, 0, 0, 720, [[0, '#4a5a8a'], [.35, '#9a8aa8'], [.65, '#eab088'], [.85, '#f6c27c'], [1, '#f4a868']]); g.fillRect(0, 0, W, 720);
      const halo = g.createRadialGradient(SOL[0], SOL[1], 10, SOL[0], SOL[1], 520); halo.addColorStop(0, 'rgba(255,236,196,.9)'); halo.addColorStop(1, 'rgba(255,200,140,0)'); g.fillStyle = halo; g.fillRect(0, 0, W, 720);
      [[360, 180, .9, 1], [920, 130, 1.1, 2], [1500, 200, 1.0, 3]].forEach(([x, y, s, k]) => nuvem(g, x, y, s, 960 + k, [255, 214, 170], [110, 100, 150]));
      ceu = pinc(ceu, 5001, { cell: 7, len: 18, wid: 9, angle: (x, y) => .05 + P.noise(x * .004, y * .004) * .45 });
      terra = P.canvas(); g = terra.getContext('2d');
      serra(g, 650, 70, .0018, 53, '#8a86a0'); serra(g, 676, 44, .0028, 59, '#6e7a6a');
      const im = g.getImageData(0, 0, W, H), d = im.data;
      for (let y = 640; y < H; y++) for (let x = 0; x < W; x++) { const hz = HZc - 10 * P.fbm(x * .003 + 59, 21.8, 5); if (y < hz) continue;
        const i = (y * W + x) * 4, k = (y - hz) / (H - hz), n = P.fbm(x * .006, y * .014, 4);
        let c = mix([150, 156, 90], [60, 82, 44], Math.pow(k, .7)); c = mix(c, [196, 176, 110], clamp(.3 + n, 0, 1) * (1 - k) * .4);
        c = mix(c, [255, 200, 130], clamp(1 - Math.hypot(x - SOL[0], (y - HZc) * 2) / 1200, 0, 1) * .3);
        d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255; }
      g.putImageData(im, 0, 0);
      // caminho de terra até a varanda
      g.fillStyle = 'rgba(196,150,104,.95)'; g.beginPath(); g.moveTo(880, 1080); g.bezierCurveTo(940, 900, 1060, 820, 1080, 720); g.lineTo(1120, 720); g.bezierCurveTo(1140, 830, 1100, 950, 1180, 1080); g.closePath(); g.fill();
      terra = pinc(terra, 5101, { cell: 6, len: 13, angle: (x, y) => (y < HZc ? 0 : -0.2 + P.noise(x * .01, y * .01) * .6) });
      // ---------- a casa ----------
      casa = P.canvas(); g = casa.getContext('2d');
      const X0c = CX - 330, X1c = CX + 330, YT = CY - 220;
      ell(g, CX + 40, CY + 6, 420, 26, 0, 'rgba(60,40,70,.4)');
      g.fillStyle = '#efe6d6'; g.fillRect(X0c, YT, X1c - X0c, 220);                                                         // parede caiada
      g.fillStyle = 'rgba(140,110,150,.18)'; g.fillRect(X0c, YT, X1c - X0c, 220);                                           // sombra violeta (sol atrás, à esquerda)
      g.fillStyle = 'rgba(255,210,160,.4)'; poly(g, [[X0c, YT], [X0c + 60, YT], [X0c + 20, CY], [X0c, CY]]); g.fill();         // luz rasante na quina
      g.fillStyle = '#a24a2c'; poly(g, [[X0c - 50, YT + 10], [CX, YT - 150], [X1c + 50, YT + 10]]); g.fill();               // telhado de telha
      g.fillStyle = '#c86a42'; poly(g, [[X0c - 50, YT + 10], [CX, YT - 150], [CX - 30, YT - 140], [X0c - 10, YT + 6]]); g.fill();
      for (let k = 0; k < 16; k++) { g.strokeStyle = 'rgba(90,30,20,.45)'; g.lineWidth = 2; g.beginPath(); g.moveTo(X0c - 50 + k * 30, YT + 10); g.lineTo(CX - 10 + k * 2, YT - 146); g.stroke(); }
      g.fillStyle = '#5a2a1c'; g.fillRect(X0c - 50, YT + 6, X1c - X0c + 100, 12);
      // varanda: colunas, piso e a cadeira de balanço
      g.fillStyle = 'rgba(70,50,60,.4)'; g.fillRect(X0c + 20, CY - 150, X1c - X0c - 40, 150);
      for (let k = 0; k < 6; k++) { const x = X0c + 30 + k * 120; g.fillStyle = '#f4ece0'; g.fillRect(x, CY - 150, 18, 150); g.fillStyle = 'rgba(120,100,140,.35)'; g.fillRect(x + 10, CY - 150, 8, 150); }
      g.fillStyle = '#efe6d6'; g.fillRect(X0c, CY - 160, X1c - X0c, 14);
      g.fillStyle = '#8a6a4a'; g.fillRect(X0c, CY - 10, X1c - X0c, 14);
      { const x = 985, y = CY - 12; g.strokeStyle = '#4a3020'; g.lineWidth = 5; g.beginPath(); g.moveTo(x - 40, y); g.quadraticCurveTo(x, y + 12, x + 40, y); g.stroke();   // cadeira de balanço vazia
        g.beginPath(); g.moveTo(x - 26, y - 4); g.lineTo(x - 30, y - 50); g.lineTo(x + 20, y - 50); g.lineTo(x + 24, y - 4); g.stroke(); g.beginPath(); g.moveTo(x + 20, y - 50); g.lineTo(x + 30, y - 110); g.stroke(); g.beginPath(); g.moveTo(x - 30, y - 50); g.lineTo(x - 22, y - 110); g.lineTo(x + 30, y - 110); g.stroke();
        for (let k = 0; k < 4; k++) { g.lineWidth = 2; g.beginPath(); g.moveTo(x - 22 + k * 15, y - 108); g.lineTo(x - 26 + k * 15, y - 52); g.stroke(); } }
      // janelas e porta azuis (a janela da direita é a que acende)
      for (const x of [CX - 180, CX + 150]) { g.fillStyle = '#e8dcc8'; g.fillRect(x - 6, CY - 136, 72, 96); g.fillStyle = '#2e5a72'; g.fillRect(x, CY - 130, 60, 84); g.fillStyle = 'rgba(200,230,240,.25)'; g.fillRect(x, CY - 130, 60, 10); }
      g.fillStyle = '#e8dcc8'; g.fillRect(CX - 46, CY - 146, 92, 140); g.fillStyle = '#2e5a72'; g.fillRect(CX - 40, CY - 140, 80, 134); g.fillStyle = '#c9a040'; g.fillRect(CX + 26, CY - 76, 6, 6);
      casa = pinc(casa, 5201, { cell: 4, len: 8, wid: 5, base: false });
      // ---------- jabuticabeira à esquerda e o jardim florido em primeiro plano ----------
      frente = P.canvas(); g = frente.getContext('2d'); const rf = rng(61);
      g.strokeStyle = '#3a2e2a'; g.lineCap = 'round';
      for (const [a, l, w] of [[-1.7, 360, 30], [-2.2, 300, 22], [-1.3, 280, 20]]) { g.lineWidth = w; g.beginPath(); g.moveTo(470, 1080); g.quadraticCurveTo(470 + Math.cos(a) * l * .4, 1080 + Math.sin(a) * l * .5, 470 + Math.cos(a) * l, 1080 + Math.sin(a) * l); g.stroke(); }
      for (const cam of [0, 1, 2]) for (let i = 0; i < 900; i++) { const a = rf() * TAU, dd = Math.sqrt(rf()), x = 440 + Math.cos(a) * 250 * dd, y = 580 + Math.sin(a) * 190 * dd, lado = -Math.cos(a) * .7 - Math.sin(a) * .5;
        if (cam === 0 && lado > .1) continue; if (cam === 2 && lado < .45) continue;
        g.fillStyle = rgba([[24, 40, 30], [48, 74, 48], [170, 150, 90]][cam], .95); g.beginPath(); g.ellipse(x, y, 6 + rf() * 6, 4 + rf() * 3, rf() * 3, 0, TAU); g.fill(); }
      for (let i = 0; i < 1600; i++) { const x = 380 + rf() * 1180, y = 900 + Math.pow(rf(), .7) * 180; if (y < 900 + 70 * P.fbm(x * .01, 3.3, 3) + 30 || (x > 860 && x < 1200 && y < 1030)) continue;
        const cor = [[214, 60, 90], [240, 190, 60], [236, 236, 230], [170, 90, 190], [240, 120, 60]][(rf() * 5) | 0], s2 = 3 + (y - 900) * .05;
        ell(g, x, y + 8, s2 * 1.6, s2 * .6, 0, 'rgba(40,70,40,.7)'); ell(g, x, y, s2, s2 * .8, 0, rgba(cor, .95)); }
      frente = pinc(frente, 5301, { cell: 4, len: 8, wid: 5, passes: 2, base: false, angle: () => -.3 });
    }
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt), luz = ez(clamp((t - T.luz) / .8, 0, 1));
      c.save(); c.translate(-t * 2.5, 0); c.scale(1.03, 1.03); c.drawImage(ceu, 0, 0); c.restore();
      c.drawImage(terra, 0, 0); c.drawImage(casa, 0, 0);
      // a janela acesa: luz quente de lamparina, com o reflexo no chão da varanda
      if (luz > 0) { const x = CX + 150, y = CY - 130; c.save(); c.globalAlpha = luz; c.fillStyle = '#ffd88a'; c.fillRect(x + 4, y + 4, 52, 76); c.fillStyle = 'rgba(255,240,200,.8)'; c.fillRect(x + 4, y + 4, 52, 18);
        c.strokeStyle = '#2e5a72'; c.lineWidth = 4; c.beginPath(); c.moveTo(x + 30, y); c.lineTo(x + 30, y + 84); c.moveTo(x, y + 42); c.lineTo(x + 60, y + 42); c.stroke();
        c.globalCompositeOperation = 'screen'; const gl = c.createRadialGradient(x + 30, y + 40, 10, x + 30, y + 40, 220); gl.addColorStop(0, `rgba(255,210,130,${.5 + .05 * Math.sin(t * 6)})`); gl.addColorStop(1, 'rgba(255,210,130,0)'); c.fillStyle = gl; c.fillRect(x - 220, y - 200, 500, 460);
        c.fillStyle = 'rgba(255,214,140,.35)'; poly(c, [[x, y + 130], [x + 60, y + 130], [x + 120, y + 180], [x + 20, y + 180]]); c.fill(); c.restore(); }
      c.save(); c.translate(470, 1080); c.rotate(Math.sin(t * .7) * .004); c.translate(-470, -1080); c.drawImage(frente, 0, 0); c.restore();
      // vagalumes começando a piscar e andorinhas no céu
      const rp = rng(73); c.save(); for (let i = 0; i < 26; i++) { const x = 420 + rp() * 1080 + Math.sin(t * .7 + i) * 20, y = 760 + rp() * 260 + Math.cos(t * .5 + i) * 10, a = Math.max(0, Math.sin(t * 2.2 + i * 1.7)) * clamp(t / 3, 0, 1);
        c.fillStyle = `rgba(255,250,180,${.8 * a})`; c.beginPath(); c.arc(x, y, 2.6, 0, TAU); c.fill(); } c.restore();
      c.save(); c.strokeStyle = 'rgba(40,30,40,.7)'; c.lineWidth = 2; for (let i = 0; i < 3; i++) { const x = 700 + ((t * 34 + i * 90) % 700), y = 260 + i * 18 + Math.sin(t * 2 + i) * 5, w = Math.sin(t * 9 + i) * 4; c.beginPath(); c.moveTo(x - 9, y - w); c.quadraticCurveTo(x - 4, y - 5, x, y); c.quadraticCurveTo(x + 4, y - 5, x + 9, y - w); c.stroke(); } c.restore();
      const vg = c.createRadialGradient(1080, 600, 300, 1080, 600, 900); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(30,20,40,.4)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, 'canvas_asc', '#efe2c8');
    }
    return { draw };
  })();
})();
