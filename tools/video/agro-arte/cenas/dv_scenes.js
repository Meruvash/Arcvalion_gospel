// Cenas do vídeo "O vizinho mudou a cerca?" (divisa, posse, ano e dia). Padrão de docs/video/DIRECAO_ARTISTICA.md:
// quadro completo, ponto focal nos terços do recorte 1080 (x 420..1500), 4 planos, luz com direção, paleta harmônica.
//   dv_costa  — à maneira de João Batista da Costa (1865–1926), paisagista brasileiro dos pastos de verde prateado,
//               cercas e árvores isoladas. Tarde de tempo fechado: nuvem carregada no alto e um rasgo de sol baixo que
//               acende o pasto. A cerca velha da divisa corre do primeiro plano até o horizonte (linha que conduz) e,
//               no terço direito, um trecho de cerca NOVA (mourão de eucalipto recém-cortado, arame brilhando) entra
//               na terra de quem assiste. Os mourões velhos ficaram de pé na linha certa, com o arame cortado.
//   dv_paz    — o MESMO enquadramento (COMPARAR), de manhã limpa: a cerca de volta à linha dos mourões velhos.
//   dv_mapa   — as duas fazendas vistas de cima, como mapa pintado. Função: LOCALIZAR + MEDIR + CAUSA E EFEITO. A faixa
//               entre a divisa certa e a cerca nova; os marcos que somem; a demarcação que se risca; a faixa em briga
//               dividida ao meio.
(() => {
  const W = 1920, H = 1080, { clamp, lerp, rng } = U, P = PAINT, M = MEDIUM, TAU = Math.PI * 2;
  const X0 = 420;
  const poly = (g, pts) => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); };
  const grad = (g, x0, y0, x1, y1, stops) => { const gr = g.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); return gr; };
  const ell = (g, x, y, rx, ry, rot, cor) => { g.fillStyle = cor; g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, TAU); g.fill(); };
  const rgba = (c, a) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
  const mix = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
  const ez = u => u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const tela = (c, id, cor) => { c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = 0.14; c.drawImage(P.texture(id, cor, { scale: 0.006, amt: 14, grain: 8, seed: 307 }), 0, 0); c.restore(); };

  function nuvem(g, x, y, s, seed, luz, sombra, n = 28) {
    const r = rng(seed);
    for (let i = 0; i < n; i++) {
      const a = r() * TAU, d = r() * 120 * s, lx = x + Math.cos(a) * d * 1.8, ly = y + Math.sin(a) * d * 0.42, rr = (44 + r() * 74) * s;
      const t = clamp((y + 40 * s - ly) / (110 * s), 0, 1);
      const gr = g.createRadialGradient(lx - rr * .3, ly - rr * .35, rr * .1, lx, ly, rr);
      gr.addColorStop(0, rgba(mix(sombra, luz, .3 + .7 * t), 1)); gr.addColorStop(.82, rgba(mix(sombra, luz, .2 + .6 * t), .97)); gr.addColorStop(1, rgba(mix(sombra, luz, .15 + .5 * t), 0));
      g.fillStyle = gr; g.beginPath(); g.arc(lx, ly, rr, 0, TAU); g.fill();
    }
  }
  function serra(g, base, amp, freq, seed, cor) {
    g.fillStyle = cor; g.beginPath(); g.moveTo(0, H);
    for (let x = 0; x <= W; x += 6) g.lineTo(x, base - amp * (0.5 + P.fbm(x * freq + seed, seed * .37, 5)));
    g.lineTo(W, H); g.closePath(); g.fill();
  }
  function tufo(g, x, y, h, cor, r, n = 9) {
    g.strokeStyle = cor; g.lineCap = 'round';
    for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + (r() - .5) * 1.3, l = h * (.6 + r() * .5); g.lineWidth = 1.5 + r() * 2.5;
      g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * .5, y + Math.sin(a) * l * .6, x + Math.cos(a) * l + (r() - .5) * 14, y + Math.sin(a) * l); g.stroke(); }
  }

  // ---------- perspectiva do chão: gx (lateral, m), gz (profundidade, m) -> tela ----------
  const HZ = 640, F = 900, CAMH = 1.7, CX = 960;
  const pj = (gx, gz, hh = 0) => [CX + F * gx / gz, HZ + F * (CAMH - hh) / gz];
  const velha = gz => -2.2 + .249 * gz;                          // a divisa certa (linha dos mourões velhos)
  const desvio = gz => { const a = clamp((gz - 8) / 3.5, 0, 1), b = clamp((30 - gz) / 6, 0, 1); return 3.4 * ez(Math.min(a, b)); };   // a cerca nova entra até 3,4 m na sua terra
  const nova = gz => velha(gz) + desvio(gz);
  const GZ_POSTES = (() => { const a = []; for (let gz = 4.2; gz < 120; gz *= 1.16) a.push(gz); return a; })();

  const cerca = (O) => (() => {
    let ceu, terra, frente, built = false;
    const SOL = O.manha ? [1320, 420] : [1380, 560];
    function build() {
      // ---------- céu ----------
      ceu = P.canvas(); let g = ceu.getContext('2d');
      if (O.manha) {
        g.fillStyle = grad(g, 0, 0, 0, 660, [[0, '#86a6cc'], [.5, '#c8d6e0'], [.85, '#f2e6cc'], [1, '#f8e8c4']]); g.fillRect(0, 0, W, 660);
        const halo = g.createRadialGradient(SOL[0], SOL[1], 10, SOL[0], SOL[1], 560); halo.addColorStop(0, 'rgba(255,248,224,.95)'); halo.addColorStop(.2, 'rgba(255,236,190,.45)'); halo.addColorStop(1, 'rgba(255,230,180,0)'); g.fillStyle = halo; g.fillRect(0, 0, W, 700);
        [[240, 190, .8, 1], [780, 150, 1.0, 2], [1350, 210, .75, 3], [1750, 160, .9, 4]].forEach(([x, y, s, k]) => nuvem(g, x, y, s, 700 + k, [255, 250, 238], [190, 196, 214], 22));
      } else {                                                                                       // tempo fechado com rasgo de sol baixo
        g.fillStyle = grad(g, 0, 0, 0, 660, [[0, '#3e4a5e'], [.38, '#5d6a7c'], [.72, '#a8a294'], [.9, '#e8c890'], [1, '#f2d49a']]); g.fillRect(0, 0, W, 660);
        const halo = g.createRadialGradient(SOL[0], SOL[1], 10, SOL[0], SOL[1], 640); halo.addColorStop(0, 'rgba(255,240,200,.95)'); halo.addColorStop(.18, 'rgba(255,214,150,.5)'); halo.addColorStop(1, 'rgba(255,200,140,0)'); g.fillStyle = halo; g.fillRect(0, 0, W, 700);
        [[160, 120, 1.5, 1], [700, 90, 1.7, 2], [1240, 130, 1.4, 3], [1780, 100, 1.5, 4], [520, 300, 1.0, 5], [1000, 270, .9, 6]].forEach(([x, y, s, k]) => nuvem(g, x, y, s, 600 + k, [214, 200, 180], [58, 66, 84], 34));
        for (let i = 0; i < 4; i++) { const x = 1050 + i * 120, gr2 = g.createLinearGradient(x, 300, x - 60, 640); gr2.addColorStop(0, 'rgba(90,100,120,0)'); gr2.addColorStop(1, 'rgba(90,100,120,.16)'); g.fillStyle = gr2; poly(g, [[x, 300], [x + 40, 300], [x - 30, 640], [x - 80, 640]]); g.fill(); }   // cortinas de chuva ao longe
      }
      ceu = M.broken(ceu, { cell: 7, len: 18, wid: 9, passes: 3, angle: (x, y) => .05 + P.noise(x * .004, y * .004) * .45, seed: 3001, jit: 9, skip: 0.02, sat: 1.0, warm: [255, 226, 180], cool: [90, 106, 150] });
      // ---------- terra ----------
      terra = P.canvas(); g = terra.getContext('2d');
      serra(g, 590, 90, .0016, 7, O.manha ? '#a9b6c6' : '#6f7a8c');
      serra(g, 622, 60, .0026, 13, O.manha ? '#8a9eac' : '#56665e');
      const im = g.getImageData(0, 0, W, H), d = im.data;
      for (let y = 600; y < H; y++) for (let x = 0; x < W; x++) {
        const hz = HZ - 22 * P.fbm(x * .003 + 13, 4.81, 5); if (y < hz) continue;
        const i = (y * W + x) * 4, k = (y - hz) / (H - hz), n = P.fbm(x * .004, y * .012, 4), n2 = P.fbm(x * .03, y * .07, 2);
        let c = O.manha ? mix([176, 186, 128], [84, 116, 60], Math.pow(k, .7)) : mix([150, 158, 104], [58, 80, 44], Math.pow(k, .7));   // verde prateado (Batista da Costa)
        c = mix(c, O.manha ? [206, 200, 140] : [176, 170, 110], clamp(.3 + n * .9, 0, 1) * (1 - k) * .55);
        c = mix(c, [44, 66, 38], clamp(n2 * .6 + .1, 0, 1) * k * .5);
        const sol = clamp(1 - Math.hypot(x - SOL[0], (y - HZ) * 2.2) / 1300, 0, 1);
        c = mix(c, O.manha ? [255, 236, 180] : [255, 206, 120], sol * (O.manha ? .25 : .42));
        if (!O.manha) c = mix(c, [40, 48, 56], clamp((x - 1400) / 600, 0, 1) * 0 + clamp((700 - x) / 900, 0, 1) * .32);   // sombra da nuvem sobre a esquerda
        d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255;
      }
      g.putImageData(im, 0, 0);
      // capões de mata no fundo e a sede do vizinho, pequena, à esquerda
      const r = rng(5);
      for (let i = 0; i < 70; i++) { const x = r() * W, y = HZ - 6 + r() * 16 - 22 * P.fbm(x * .003 + 13, 4.81, 5), s = 8 + r() * 20;
        if (x > 760 && x < 1100) continue;
        ell(g, x, y, s * 1.3, s, 0, rgba(mix([46, 66, 56], [82, 98, 76], r()), .95)); ell(g, x + (O.manha ? 1 : 1) * s * .4, y - s * .4, s * .6, s * .4, 0, O.manha ? 'rgba(255,240,200,.25)' : 'rgba(255,210,140,.3)'); }
      { const [x, y] = [640, 628]; g.fillStyle = O.manha ? '#efe6d2' : '#c9bfae'; g.fillRect(x, y - 16, 40, 16); g.fillStyle = '#9a4a2c'; poly(g, [[x - 4, y - 16], [x + 20, y - 28], [x + 44, y - 16]]); g.fill(); g.fillStyle = '#4a3a2c'; g.fillRect(x + 8, y - 10, 5, 8); g.fillRect(x + 24, y - 10, 5, 6); }
      // o gado zebu branco do lado do vizinho
      for (const [gx, gz, s2] of [[-9, 26, 1], [-12, 31, 1], [-7, 36, .95], [-15, 44, 1]]) { const [x, y] = pj(gx, gz), k = 900 / gz * .02 * s2;
        ell(g, x, y - 40 * k, 30 * k, 15 * k, 0, O.manha ? '#f2ede2' : '#ddd6c8'); ell(g, x + 26 * k, y - 48 * k, 10 * k, 9 * k, 0, '#e8e0d0'); ell(g, x - 4 * k, y - 52 * k, 9 * k, 6 * k, 0, '#e8e0d0');
        g.fillStyle = '#4a4440'; g.fillRect(x - 18 * k, y - 30 * k, 4 * k, 30 * k); g.fillRect(x + 14 * k, y - 30 * k, 4 * k, 30 * k); ell(g, x + 6 * k, y + 1, 34 * k, 5 * k, 0, 'rgba(30,30,20,.25)'); }
      // tufos e capim no chão (densidade e altura pela profundidade)
      const rt = rng(9); for (let i = 0; i < 900; i++) { const gz = 4 + Math.pow(rt(), 1.7) * 60, gx = (rt() - .5) * gz * 2.4, [x, y] = pj(gx, gz); if (x < 380 || x > 1560) continue;
        tufo(g, x, y, 260 / gz, rgba(mix(O.manha ? [104, 130, 64] : [70, 92, 44], O.manha ? [196, 190, 120] : [176, 160, 90], rt()), .85), rt, 5); }
      // trilha de gado que margeia a cerca, do lado do vizinho
      g.strokeStyle = O.manha ? 'rgba(168,128,84,.55)' : 'rgba(140,100,66,.55)'; g.lineCap = 'round';
      for (let gz = 4.5; gz < 70; gz *= 1.03) { const [x, y] = pj(velha(gz) - 1.1, gz), [x2, y2] = pj(velha(gz * 1.03) - 1.1, gz * 1.03); g.lineWidth = 60 / gz; g.beginPath(); g.moveTo(x, y); g.lineTo(x2, y2); g.stroke(); }
      // moldura escura do primeiro plano embaixo
      g.fillStyle = grad(g, 0, 940, 0, H, [[0, 'rgba(30,40,22,0)'], [1, 'rgba(26,34,18,.8)']]); g.fillRect(0, 940, W, 140);
      terra = M.broken(terra, { cell: 6, len: 13, wid: 7, passes: 3, angle: (x, y) => (y < HZ ? 0 : -0.2 + P.noise(x * .01, y * .01) * .6), seed: 3101, jit: 10, skip: 0.03, sat: 1.02, warm: [255, 220, 160], cool: [80, 96, 130] });
      // ---------- as cercas, nítidas por cima da pincelada ----------
      g = terra.getContext('2d');
      const ALT = [.35, .65, .95, 1.25];
      const mourao = (gx, gz, novo, inclina = 0) => {
        const [xb, yb] = pj(gx, gz), [xt, yt] = pj(gx + inclina, gz, 1.45), w = Math.max(2, 900 * (novo ? .13 : .15) / gz);
        g.fillStyle = 'rgba(30,28,20,.3)'; poly(g, [[xb, yb], [xb + w * 3, yb + w * .5], [xb + w * 3.2, yb + w * .8], [xb, yb + w * .6]]); g.fill();   // sombra curta
        g.fillStyle = novo ? '#c98a4a' : '#4a4038'; poly(g, [[xb - w / 2, yb], [xt - w / 2, yt], [xt + w / 2, yt], [xb + w / 2, yb]]); g.fill();
        g.fillStyle = novo ? 'rgba(255,214,150,.75)' : (O.manha ? 'rgba(255,240,210,.35)' : 'rgba(255,210,150,.4)'); poly(g, [[xb + w * .1, yb], [xt + w * .1, yt], [xt + w / 2, yt], [xb + w / 2, yb]]); g.fill();   // luz do lado do sol (direita)
        if (novo) { ell(g, xt, yt, w / 2, w * .22, 0, '#f2d6a2'); g.strokeStyle = 'rgba(150,96,48,.8)'; g.lineWidth = Math.max(.8, w * .08); g.beginPath(); g.arc(xt, yt, w * .2, 0, TAU); g.stroke(); }   // topo serrado, com o anel do cerne
        else { for (let k = 0; k < 3; k++) { g.strokeStyle = 'rgba(20,18,14,.55)'; g.lineWidth = Math.max(.6, w * .06); g.beginPath(); const yy = lerp(yt, yb, .2 + k * .25); g.moveTo(xt - w * .3, yy); g.lineTo(xt - w * .1, yy + w * .8); g.stroke(); } }   // rachaduras do mourão velho
        return [xt, yt];
      };
      const arame = (pts, h, brilho, cair) => {
        g.lineWidth = 1.4; g.strokeStyle = brilho ? 'rgba(238,236,226,.95)' : 'rgba(60,56,52,.75)'; g.beginPath();
        pts.forEach(([gx, gz], i) => { const [x, y] = pj(gx, gz, cair ? 0.02 + h * .05 : h); i ? g.quadraticCurveTo((g.__px + x) / 2, (g.__py + y) / 2 + (cair ? 0 : 6 * 4 / gz), x, y) : g.moveTo(x, y); g.__px = x; g.__py = y; }); g.stroke();
      };
      // trechos: velha antes do desvio, velha cortada durante o desvio, velha depois (todos na linha certa)
      const torta = !!O.torta;
      for (const h of ALT) {
        const antes = GZ_POSTES.filter(z => torta ? z <= 8.2 : true).map(z => [velha(z), z]);
        arame(antes.length > 1 ? antes : [], h, false, false);
        if (torta) { arame(GZ_POSTES.filter(z => z >= 30).map(z => [velha(z), z]), h, false, false);
          arame(GZ_POSTES.filter(z => z > 8 && z < 30).map(z => [velha(z), z]), h * .2, false, true); }       // o arame velho cortado, largado no chão
      }
      if (torta) for (const h of ALT) arame(GZ_POSTES.filter(z => z >= 6.5 && z <= 34).concat([8, 9.6, 11.2, 13, 27, 29]).sort((a, b) => a - b).map(z => [nova(z), z]), h, true, false);
      // mourões, do fundo para a frente
      const lista = [];
      GZ_POSTES.forEach((z, i) => lista.push({ z, gx: velha(z), novo: false, inc: torta && z > 8 && z < 30 ? ((i % 3) - 1) * .18 : 0 }));
      if (torta) [8, 9.6, 11.2, 13, 27, 29].forEach(z => lista.push({ z, gx: nova(z), novo: true, inc: 0 }));
      if (torta) GZ_POSTES.filter(z => z > 13.5 && z < 27).forEach(z => lista.push({ z: z + .01, gx: nova(z), novo: true, inc: 0 }));
      lista.sort((a, b) => b.z - a.z).forEach(p => mourao(p.gx, p.z, p.novo, p.inc));
      // marco de concreto caiado na linha certa, junto ao 1º mourão do desvio (fica do lado de fora da cerca nova)
      { const [x, y] = pj(velha(12) + .45, 12), s = 900 / 12 * .006;
        g.fillStyle = 'rgba(30,28,20,.3)'; ell(g, x + 10 * s, y + 2, 16 * s, 4 * s, 0, 'rgba(30,28,20,.3)');
        g.fillStyle = '#d8d2c2'; poly(g, [[x - 7 * s, y], [x - 6 * s, y - 22 * s], [x + 6 * s, y - 22 * s], [x + 7 * s, y]]); g.fill();
        g.fillStyle = '#f4f0e6'; poly(g, [[x, y], [x + 1 * s, y - 22 * s], [x + 6 * s, y - 22 * s], [x + 7 * s, y]]); g.fill();
        g.fillStyle = '#b84a2a'; g.fillRect(x - 6 * s, y - 25 * s, 12 * s, 4 * s); }
      if (torta) {                                                                                          // serragem e lascas no pé dos mourões novos
        const rs = rng(44); for (const z of [8, 9.6, 11.2]) { const [x, y] = pj(nova(z), z); for (let i = 0; i < 18; i++) ell(g, x + (rs() - .5) * 900 / z * .5, y + rs() * 4, 900 / z * .02, 900 / z * .008, rs() * 3, 'rgba(236,200,140,.9)'); }
        const [x, y] = pj(nova(15) + 1.2, 15); g.strokeStyle = 'rgba(200,200,196,.9)'; g.lineWidth = 2; for (let k = 0; k < 5; k++) { g.beginPath(); g.ellipse(x, y - 4 - k * 2, 18 - k, 5, 0, 0, TAU); g.stroke(); }   // o rolo de arame que sobrou
      }
      // ---------- a árvore-moldura da direita (angico de copa em guarda-chuva) ----------
      frente = P.canvas(); g = frente.getContext('2d');
      const rf = rng(13); g.strokeStyle = '#2c2418'; g.lineCap = 'round';
      const pontas = [];
      const galho = (x, y, a, l, w, n) => { if (n <= 3) pontas.push([x, y]); if (n === 0 || l < 8) return; const x2 = x + Math.cos(a) * l, y2 = y + Math.sin(a) * l; if (n < 6 && (y2 > 560 || x2 < 1240)) return;
        g.lineWidth = w; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo((x + x2) / 2 + (rf() - .5) * l * .2, (y + y2) / 2, x2, y2); g.stroke();
        galho(x2, y2, a - .5 + (rf() - .5) * .3, l * .72, w * .64, n - 1); galho(x2, y2, a + .42 + (rf() - .5) * .3, l * .72, w * .64, n - 1); };
      galho(1610, 1080, -Math.PI / 2 - .06, 270, 36, 7);
      const fo = rng(31);
      for (const camada of [0, 1, 2]) for (const [tx, ty] of pontas) {
        if (ty > 430) continue; const rr = 30 + fo() * 26;
        for (let i = 0; i < 46; i++) { const a = fo() * TAU, d2 = Math.sqrt(fo()) * rr, x = tx + Math.cos(a) * d2 * 1.4, y = ty + Math.sin(a) * d2 * .55;
          const lado = Math.cos(a) * .8 + Math.sin(a) * -.6;                       // >0: lado do sol (direita, alto)
          if (camada === 0 && lado > .2) continue; if (camada === 2 && lado < .4) continue;
          const cor = camada === 0 ? (O.manha ? [40, 64, 40] : [28, 42, 30]) : camada === 1 ? (O.manha ? [74, 104, 58] : [52, 74, 46]) : (O.manha ? [150, 170, 100] : [140, 140, 84]);
          g.fillStyle = rgba(cor, .92); g.beginPath(); g.ellipse(x, y, 5 + fo() * 6, 3 + fo() * 3, fo() * 3, 0, TAU); g.fill(); }
      }
      frente = M.broken(frente, { cell: 5, len: 9, wid: 6, passes: 2, angle: () => -0.2, seed: 3203, jit: 8, skip: 0.02, sat: 1.0, warm: [255, 226, 160], cool: [80, 90, 70], base: false });
    }
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt);
      c.save(); c.translate(-t * (O.manha ? 3 : 5), 0); c.scale(1.04, 1.04); c.drawImage(ceu, 0, 0); c.restore();
      c.drawImage(terra, 0, 0);
      c.save(); c.globalCompositeOperation = 'screen';                                       // raios do rasgo de sol
      for (let k = 0; k < 5; k++) { const a = Math.PI + .1 + k * .07 + Math.sin(t * .3 + k) * .01; c.fillStyle = `rgba(255,226,170,${(O.manha ? .035 : .06) + .02 * Math.sin(t * .8 + k)})`;
        poly(c, [[SOL[0], SOL[1]], [SOL[0] + Math.cos(a) * 1500, SOL[1] + Math.sin(a) * 1500 * -.15], [SOL[0] + Math.cos(a + .04) * 1500, SOL[1] + Math.sin(a + .04) * 1500 * -.15 + 60]]); c.fill(); }
      c.restore();
      if (!O.manha) { c.save(); c.globalCompositeOperation = 'multiply'; const x = 300 + t * 26, s2 = c.createRadialGradient(x, 820, 40, x, 820, 520); s2.addColorStop(0, 'rgba(60,70,90,.22)'); s2.addColorStop(1, 'rgba(60,70,90,0)'); c.fillStyle = s2; c.fillRect(0, 0, W, H); c.restore(); }   // sombra de nuvem correndo no pasto
      c.save(); c.translate(1610, 1080); c.rotate(Math.sin(t * .8) * .005); c.translate(-1610, -1080); c.drawImage(frente, 0, 0); c.restore();
      // capim do primeiro plano
      const rv = rng(19); c.save(); c.lineCap = 'round';
      for (let i = 0; i < 110; i++) { const x = X0 - 10 + rv() * 1100, y = 1085, l = 40 + rv() * 70, sw = Math.sin(t * (O.manha ? 1.1 : 1.8) + x * .01) * (O.manha ? 8 : 14);
        c.strokeStyle = rgba(mix([52, 68, 30], [170, 156, 84], rv()), .85); c.lineWidth = 2 + rv() * 2; c.beginPath(); c.moveTo(x, y); c.quadraticCurveTo(x + sw * .4, y - l * .6, x + sw, y - l); c.stroke(); }
      c.restore();
      // anus/quero-queros ao longe
      c.save(); c.strokeStyle = 'rgba(40,40,44,.7)'; c.lineWidth = 2; for (let i = 0; i < 3; i++) { const x = 600 + ((t * 30 + i * 70) % 800), y = 330 + i * 16 + Math.sin(t * 2 + i) * 4, w = Math.sin(t * 8 + i) * 4;
        c.beginPath(); c.moveTo(x - 9, y - w); c.quadraticCurveTo(x - 4, y - 5, x, y); c.quadraticCurveTo(x + 4, y - 5, x + 9, y - w); c.stroke(); } c.restore();
      const vg = c.createRadialGradient(1060, 680, 300, 1060, 680, 900); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, O.manha ? 'rgba(30,24,14,.28)' : 'rgba(16,18,24,.42)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, O.manha ? 'canvas_dvp' : 'canvas_dvc', '#efe2c8');
    }
    return { draw };
  })();
  SCENES['dv_costa'] = cerca({ torta: true });
  SCENES['dv_paz'] = cerca({ manha: true });

  // ---------- o mapa pintado das duas fazendas ----------
  SCENES['dv_mapa'] = (() => {
    let base, built = false;
    // divisa certa: reta levemente inclinada; cerca nova: barriga para dentro da sua terra (à direita)
    const DX = y => 930 + (y - 540) * .1;
    const Y0 = 270, Y1 = 830;
    const barriga = y => { const a = clamp((y - Y0) / 110, 0, 1), b = clamp((Y1 - y) / 110, 0, 1); return 150 * ez(Math.min(a, b)); };
    const NX = y => DX(y) + barriga(y), MX = y => DX(y) + barriga(y) / 2;
    const T = window.DV_MAPA || { marcos: 1.2, risca: 2.4, confusa: 5.0, meio: 6.6 };   // tempos internos (ajustados na montagem)
    const alt = (x, y) => .16 * P.fbm(x * .006, y * .006, 3) + .5 * Math.exp(-(((x - 520) / 150) ** 2 + ((y - 180) / 110) ** 2)) + .45 * Math.exp(-(((x - 1420) / 130) ** 2 + ((y - 930) / 100) ** 2));
    const corregoX = y => 600 + 46 * Math.sin(y * .011) + 18 * P.noise(y * .01, 9);
    function build() {
      base = P.canvas(); const g = base.getContext('2d');
      const im = g.createImageData(W, H), d = im.data, Lx = .55, Ly = -.6, Lz = .6;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const h = alt(x, y), hx = alt(x + 3, y) - h, hy = alt(x, y + 3) - h, nx = -hx * 70, ny = -hy * 70, nl = Math.hypot(nx, ny, 1), sh = clamp((nx * Lx + ny * Ly + Lz) / nl, 0, 1);
        const n = P.fbm(x * .02, y * .02, 3);
        let c;
        if (x > DX(y)) {
          if (x < DX(y) + 330) c = mix([118, 156, 72], [150, 178, 90], clamp(n + .5, 0, 1));                       // o seu pasto, verde vivo
          else { c = [206, 178, 92]; if (Math.sin((y + 50 * Math.sin(x * .006)) * .2) > .35) c = [120, 146, 60]; }  // a sua lavoura em curvas de nível
        } else c = mix([156, 166, 118], [128, 142, 96], clamp(n + .5, 0, 1));                                       // o pasto do vizinho, prateado
        const mata = Math.abs(x - corregoX(y)) < 34 + 16 * P.noise(y * .02, 3);                                     // mata ciliar
        if (mata) c = mix([40, 70, 44], [74, 104, 60], clamp(n + .5, 0, 1));
        if (h > .42) c = mix(c, mix([42, 70, 44], [78, 104, 60], clamp(n + .5, 0, 1)), clamp((h - .42) * 6, 0, 1));
        c = mix(mix(c, [70, 70, 80], .3), mix(c, [255, 240, 200], .22), sh);
        const i = (y * W + x) * 4; d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255;
      }
      g.putImageData(im, 0, 0);
      g.lineCap = 'round'; g.strokeStyle = 'rgba(96,140,168,.98)'; g.lineWidth = 10; g.beginPath(); for (let y = 0; y <= H; y += 6) { const x = corregoX(y); y ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
      g.strokeStyle = 'rgba(220,236,244,.45)'; g.lineWidth = 3; g.stroke();
      const r = rng(3);
      for (let i = 0; i < 16; i++) { const x = 680 + r() * 520 * .5, y = 140 + r() * 820; if (x > DX(y) - 20) continue; ell(g, x + 3, y + 3, 15, 15, 0, 'rgba(30,40,20,.35)'); ell(g, x, y, 15, 15, 0, rgba(mix([52, 82, 46], [86, 112, 62], r()), 1)); ell(g, x - 4, y - 4, 7, 6, 0, 'rgba(255,240,200,.3)'); }   // árvores soltas no pasto do vizinho
      for (let i = 0; i < 26; i++) { const x = 650 + r() * 260, y = 120 + r() * 860; if (x > DX(y) - 14) continue; ell(g, x + 2, y + 2, 7, 4, .3, 'rgba(30,30,20,.3)'); ell(g, x, y, 7, 4, .3, '#f4f0e6'); }   // gado branco do vizinho
      for (let i = 0; i < 12; i++) { const x = DX(0) + 200 + r() * 140, y = 120 + r() * 860; ell(g, x + 2, y + 2, 7, 4, -.4, 'rgba(30,30,20,.3)'); ell(g, x, y, 7, 4, -.4, '#8a5a36'); }   // o seu gado, vermelho
      for (let i = 0; i < 18; i++) { const a = r() * TAU, rr = r() * 60; ell(g, 1330 + Math.cos(a) * rr, 300 + Math.sin(a) * rr * .6, 11, 11, 0, 'rgba(50,80,44,.95)'); }   // pomar da sua sede
      base = M.broken(base, { cell: 5, len: 10, wid: 6, passes: 3, angle: (x, y) => -.4 + P.noise(x * .006, y * .006) * .6, seed: 3301, jit: 6, skip: 0.02, sat: 1.06, warm: [255, 228, 175], cool: [80, 96, 130] });
      { const g = base.getContext('2d');
        const casa = (x, y, telha, parede) => { g.save(); g.translate(x, y); g.rotate(.08); g.fillStyle = 'rgba(40,20,10,.35)'; g.fillRect(-28, -10, 64, 34); g.fillStyle = telha; g.fillRect(-32, -16, 64, 32); g.fillStyle = 'rgba(255,220,180,.35)'; g.fillRect(-32, -16, 64, 14); g.restore(); g.fillStyle = parede; g.fillRect(x + 44, y - 4, 26, 20); };
        casa(1330, 250, '#b8643a', '#efe2c4'); casa(470, 560, '#8a5a3a', '#e2d8c0');
        g.strokeStyle = 'rgba(150,118,84,.85)'; g.lineWidth = 7; g.beginPath(); g.moveTo(1330, 270); g.bezierCurveTo(1300, 480, 1420, 700, 1380, 1080); g.stroke(); }
    }
    const rot = (c, txt, x, y, tam, cor, a = 1) => { if (a <= 0) return; c.save(); c.globalAlpha = a; c.font = `italic 700 ${tam}px Georgia, serif`; c.textAlign = 'center'; c.lineWidth = 7; c.strokeStyle = 'rgba(250,240,215,.92)'; c.strokeText(txt, x, y); c.fillStyle = cor; c.fillText(txt, x, y); c.restore(); };
    const linha = (c, fx, y0, y1) => { c.beginPath(); for (let y = y0; y <= y1; y += 4) y === y0 ? c.moveTo(fx(y), y) : c.lineTo(fx(y), y); };
    const faixa = (c, fa, fb) => { c.beginPath(); for (let y = Y0; y <= Y1; y += 4) c.lineTo(fa(y), y); for (let y = Y1; y >= Y0; y -= 4) c.lineTo(fb(y), y); c.closePath(); };
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt);
      c.drawImage(base, 0, 0);
      const um2 = ez(clamp((t - T.marcos) / 1.0, 0, 1)), ur = ez(clamp((t - T.risca) / 1.8, 0, 1)), uc = ez(clamp((t - T.confusa) / .8, 0, 1)), um = ez(clamp((t - T.meio) / 1.4, 0, 1));
      // a faixa entre a divisa certa e a cerca nova
      c.save(); faixa(c, DX, NX); c.fillStyle = `rgba(226,92,48,${(.16 + .2 * uc) * (1 - um)})`; c.fill();
      if (uc > 0 && um < 1) { c.clip(); c.strokeStyle = `rgba(160,36,20,${.55 * uc * (1 - um)})`; c.lineWidth = 3; for (let k = -40; k < 40; k++) { c.beginPath(); c.moveTo(900 + k * 16, 240); c.lineTo(900 + k * 16 + 300, 860); c.stroke(); } }
      c.restore();
      if (um > 0) {
        c.save(); faixa(c, DX, MX); c.fillStyle = `rgba(156,166,118,${.85 * um})`; c.fill(); faixa(c, MX, NX); c.fillStyle = `rgba(136,170,80,${.85 * um})`; c.fill();
        c.setLineDash([12, 8]); c.strokeStyle = 'rgba(40,24,12,.95)'; c.lineWidth = 4; linha(c, MX, Y0, lerp(Y0, Y1, um)); c.stroke(); c.restore();
      }
      // a divisa certa (tracejada); some quando fica "confusa"
      c.save(); c.globalAlpha = 1 - .75 * uc; c.setLineDash([10, 7]); c.strokeStyle = 'rgba(60,36,20,.85)'; c.lineWidth = 3; linha(c, DX, 0, H); c.stroke(); c.restore();
      // a demarcação riscada em amarelo sobre a divisa certa, com estacas
      if (ur > 0) { const y1 = lerp(0, H, ur); c.save(); c.globalAlpha = 1 - uc; c.lineCap = 'round';
        for (const [w, cor] of [[24, 'rgba(255,214,80,.22)'], [9, 'rgba(255,196,36,.95)'], [3, 'rgba(255,250,210,.95)']]) { c.strokeStyle = cor; c.lineWidth = w; linha(c, DX, 0, y1); c.stroke(); }
        c.restore(); }
      // os marcos de concreto: os do trecho em briga somem
      for (const y of [110, 300, 540, 790, 990]) { const x = DX(y), noTrecho = y > Y0 - 40 && y < Y1 + 40, a = noTrecho ? 1 - um2 : 1;
        if (noTrecho && ur > 0 && uc < 1) { const ae = clamp((ur - (y / H)) * 6, 0, 1) * (1 - uc); ell(c, x, y, 8, 8, 0, `rgba(255,244,200,${ae})`); ell(c, x, y, 3.5, 3.5, 0, `rgba(122,74,0,${ae})`); }   // estaca nova
        c.save(); c.globalAlpha = a; c.fillStyle = 'rgba(30,20,10,.35)'; c.fillRect(x - 7, y - 5, 18, 18); c.fillStyle = '#f2ede0'; c.fillRect(x - 9, y - 9, 18, 18); c.fillStyle = '#b84a2a'; c.fillRect(x - 9, y - 9, 18, 5); c.restore();
        if (a < 1 && !(ur > 0 && uc < 1)) { c.save(); c.globalAlpha = (1 - a) * .9; c.strokeStyle = 'rgba(150,30,20,.9)'; c.lineWidth = 2; c.setLineDash([4, 4]); c.strokeRect(x - 11, y - 11, 22, 22); c.restore(); } }
      // a cerca nova (sólida, com mourões claros no trecho novo)
      c.save(); c.strokeStyle = '#5a3018'; c.lineWidth = 4; linha(c, NX, 0, H); c.stroke();
      for (let y = 16; y < H; y += 30) ell(c, NX(y), y, 5, 5, 0, barriga(y) > 2 ? '#eab06a' : '#4a3a2c'); c.restore();
      rot(c, 'SUA FAZENDA', 1250, 470, 44, '#6a2a14', clamp((t - .2) * 2, 0, 1));
      rot(c, 'VIZINHO', 560, 440, 36, '#3a3a2a', clamp((t - .5) * 2, 0, 1));
      rot(c, 'DIVISA', DX(170) - 80, 175, 28, '#4a2a14', clamp((t - .8) * 2, 0, 1) * (1 - uc));
      rot(c, 'CERCA NOVA', NX(560) + 112, 640, 28, '#7a2a10', clamp((t - .8) * 2, 0, 1));
      rot(c, 'EM BRIGA', MX(560), 555, 26, '#8a1a10', uc * (1 - um));
      rot(c, 'MEIO A MEIO', MX(Y0) + 10, Y0 - 26, 30, '#2a2010', um);
      c.save(); c.translate(1420, 990); c.globalAlpha = .9; c.fillStyle = '#5a3e26'; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(0, -34); c.lineTo(6, 0); c.lineTo(-6, 0); c.closePath(); c.fill(); c.rotate(Math.PI / 2); }
      c.font = 'italic 700 20px Georgia, serif'; c.textAlign = 'center'; c.fillText('N', 0, -40); c.restore();
      const vg = c.createRadialGradient(960, 560, 340, 960, 560, 880); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(40,24,10,.32)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, 'canvas_dvm', '#efe2c8');
    }
    return { draw };
  })();
})();
