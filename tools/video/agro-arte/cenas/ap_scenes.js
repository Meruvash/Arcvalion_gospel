// Cenas do vídeo "Terra arrendada: pode perder a área antes do fim do contrato?" (perda do imóvel × venda). Volta ao molde
// da cerca e da servidão (PADRAO_CASEIRO.md, 5.2.1): abertura ao ar livre, paisagem viva, o objeto da disputa no foco.
// Linguagem única: à maneira de Hipólito Caron (1862–1892), paisagista mineiro dos campos abertos e da luz clara.
//   ap_lavoura — a lavoura de soja verde em linhas que correm até o horizonte, manhã limpa; no terço direito a placa de
//                madeira "ÁREA ARRENDADA". Função: REVELAR (o que está em jogo: a safra plantada).
//   ap_plantio — o trator com a plantadeira cruzando o talhão ao longe, poeira dourada contra o sol, garças seguindo.
//                Função: COMPARAR (venda comum: você continua plantando). Um único movimento: o trator.
//   ap_mapa    — a fazenda vista de cima, com a área arrendada; a divisa fica vermelha ("perdida na Justiça") e a área do
//                contrato é riscada. Função: CAUSA E EFEITO. Até 12 s.
//   ap_madura  — o MESMO enquadramento da abertura, a soja madura e dourada no pôr do sol. Função: COMPARAR (a safra que se
//                protege conferindo a matrícula antes).
(() => {
  const W = 1920, H = 1080, { clamp, lerp, rng } = U, P = PAINT, M = MEDIUM, TAU = Math.PI * 2;
  const X0 = 420;
  const poly = (g, pts) => { g.beginPath(); pts.forEach(([x, y], i) => i ? g.lineTo(x, y) : g.moveTo(x, y)); g.closePath(); };
  const grad = (g, x0, y0, x1, y1, stops) => { const gr = g.createLinearGradient(x0, y0, x1, y1); stops.forEach(([o, c]) => gr.addColorStop(o, c)); return gr; };
  const ell = (g, x, y, rx, ry, rot, cor) => { g.fillStyle = cor; g.beginPath(); g.ellipse(x, y, rx, ry, rot, 0, TAU); g.fill(); };
  const rgba = (c, a) => `rgba(${c[0] | 0},${c[1] | 0},${c[2] | 0},${a})`;
  const mix = (a, b, t) => [lerp(a[0], b[0], t), lerp(a[1], b[1], t), lerp(a[2], b[2], t)];
  const ez = u => u < .5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const tela = (c, id) => { c.save(); c.globalCompositeOperation = 'multiply'; c.globalAlpha = 0.13; c.drawImage(P.texture(id, '#efe2c8', { scale: 0.006, amt: 14, grain: 8, seed: 511 }), 0, 0); c.restore(); };
  const pinc = (cv, seed, o = {}) => M.broken(cv, Object.assign({ cell: 6, len: 13, wid: 7, passes: 3, angle: (x, y) => .1 + P.noise(x * .005, y * .005) * .6, seed, jit: 9, skip: 0.02, sat: 1.05, warm: [255, 222, 165], cool: [90, 110, 150] }, o));
  function nuvem(g, x, y, s, seed, luz, sombra, n = 26) {
    const r = rng(seed);
    for (let i = 0; i < n; i++) { const a = r() * TAU, d = r() * 120 * s, lx = x + Math.cos(a) * d * 1.8, ly = y + Math.sin(a) * d * .42, rr = (44 + r() * 70) * s, t = clamp((y + 40 * s - ly) / (110 * s), 0, 1);
      const gr = g.createRadialGradient(lx - rr * .3, ly - rr * .35, rr * .1, lx, ly, rr); gr.addColorStop(0, rgba(mix(sombra, luz, .3 + .7 * t), 1)); gr.addColorStop(.82, rgba(mix(sombra, luz, .2 + .6 * t), .97)); gr.addColorStop(1, rgba(mix(sombra, luz, .15 + .5 * t), 0));
      g.fillStyle = gr; g.beginPath(); g.arc(lx, ly, rr, 0, TAU); g.fill(); }
  }
  function serra(g, base, amp, freq, seed, cor) { g.fillStyle = cor; g.beginPath(); g.moveTo(0, H); for (let x = 0; x <= W; x += 6) g.lineTo(x, base - amp * (.5 + P.fbm(x * freq + seed, seed * .37, 5))); g.lineTo(W, H); g.closePath(); g.fill(); }
  function tufo(g, x, y, h, cor, r, n = 9) { g.strokeStyle = cor; g.lineCap = 'round';
    for (let i = 0; i < n; i++) { const a = -Math.PI / 2 + (r() - .5) * 1.3, l = h * (.6 + r() * .5); g.lineWidth = 1.5 + r() * 2.5; g.beginPath(); g.moveTo(x, y); g.quadraticCurveTo(x + Math.cos(a) * l * .5, y + Math.sin(a) * l * .6, x + Math.cos(a) * l + (r() - .5) * 14, y + Math.sin(a) * l); g.stroke(); } }

  // ---------- a lavoura em perspectiva (verde de manhã ou madura no pôr do sol) ----------
  const HZ = 600, VP = [1010, 600];
  const lavoura = (O) => (() => {
    let ceu, terra, placa, built = false;
    const SOL = O.madura ? [700, 520] : [1320, 300];
    function build() {
      ceu = P.canvas(); let g = ceu.getContext('2d');
      g.fillStyle = grad(g, 0, 0, 0, 640, O.madura ? [[0, '#5a6a9a'], [.4, '#c09aa0'], [.75, '#f4b880'], [1, '#f6a860']] : [[0, '#5f8fcf'], [.5, '#a8c8e8'], [.85, '#e6eef0'], [1, '#f2eedc']]); g.fillRect(0, 0, W, 640);
      const halo = g.createRadialGradient(SOL[0], SOL[1], 10, SOL[0], SOL[1], 600); halo.addColorStop(0, O.madura ? 'rgba(255,236,190,.95)' : 'rgba(255,252,236,.9)'); halo.addColorStop(.18, O.madura ? 'rgba(255,206,140,.5)' : 'rgba(255,246,220,.35)'); halo.addColorStop(1, 'rgba(255,220,170,0)'); g.fillStyle = halo; g.fillRect(0, 0, W, 660);
      [[260, 170, 1.0, 1], [800, 120, 1.25, 2], [1420, 190, 1.05, 3], [1850, 140, 1.1, 4], [1060, 330, .6, 5]].forEach(([x, y, s, k]) => nuvem(g, x, y, s, (O.madura ? 1100 : 1000) + k, O.madura ? [255, 220, 180] : [255, 255, 250], O.madura ? [130, 110, 150] : [170, 182, 210]));
      ceu = pinc(ceu, O.madura ? 6001 : 6002, { cell: 7, len: 18, wid: 9, angle: (x, y) => .05 + P.noise(x * .004, y * .004) * .45 });
      terra = P.canvas(); g = terra.getContext('2d');
      serra(g, 560, 70, .0016, 61, O.madura ? '#8c86a4' : '#9fb0c8'); serra(g, 586, 40, .0026, 67, O.madura ? '#6f7466' : '#7f9a84');
      const im = g.getImageData(0, 0, W, H), d = im.data;
      for (let y = 560; y < H; y++) for (let x = 0; x < W; x++) {
        const hz = HZ - 8 * P.fbm(x * .003 + 67, 23.3, 5); if (y < hz) continue;
        const i = (y * W + x) * 4, k = (y - HZ) / (H - HZ), dy = Math.max(1, y - VP[1]), u = (x - VP[0]) / dy;           // u: coordenada da linha de plantio
        const linha = .5 + .5 * Math.cos(u * 70), n = P.fbm(x * .006, y * .015, 4);
        const folha = O.madura ? mix([196, 156, 64], [236, 196, 96], n * .5 + .5) : mix([70, 130, 48], [128, 176, 66], n * .5 + .5);
        const chao = O.madura ? [150, 96, 56] : [140, 86, 52];
        let c = mix(chao, folha, clamp(.35 + linha * .9 - (1 - k) * .1, 0, 1) * clamp(.55 + k, 0, 1) + (1 - k) * .35);
        c = mix(c, O.madura ? [236, 196, 120] : [176, 196, 150], (1 - k) * .45);                                                // perspectiva atmosférica
        c = mix(c, O.madura ? [255, 196, 120] : [255, 250, 220], clamp(1 - Math.hypot(x - SOL[0], (y - HZ) * 2.2) / 1300, 0, 1) * (O.madura ? .4 : .2));
        d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255;
      }
      g.putImageData(im, 0, 0);
      const r = rng(5); for (let i = 0; i < 90; i++) { const x = r() * W, y = HZ - 2 + r() * 10 - 8 * P.fbm(x * .003 + 67, 23.3, 5), s = 8 + r() * 18; if (x > 880 && x < 1120) continue;
        ell(g, x, y, s * 1.3, s, 0, rgba(O.madura ? mix([70, 70, 60], [110, 100, 80], r()) : mix([44, 74, 52], [80, 108, 70], r()), .95)); ell(g, x + (O.madura ? -1 : 1) * s * .4, y - s * .4, s * .6, s * .4, 0, O.madura ? 'rgba(255,200,140,.35)' : 'rgba(255,250,220,.3)'); }
      for (const [x, y] of [[880, 586], [1130, 588]]) { g.fillStyle = O.madura ? '#d8cfc0' : '#f4f0e6'; g.fillRect(x, y - 14, 34, 14); g.fillStyle = '#a4502e'; poly(g, [[x - 3, y - 14], [x + 17, y - 24], [x + 37, y - 14]]); g.fill(); }   // a sede ao longe
      g.fillStyle = grad(g, 0, 980, 0, H, [[0, 'rgba(30,40,20,0)'], [1, O.madura ? 'rgba(80,50,20,.6)' : 'rgba(26,40,18,.55)']]); g.fillRect(0, 980, W, 100);
      terra = pinc(terra, O.madura ? 6101 : 6102, { angle: (x, y) => (y < HZ ? 0 : Math.atan2(y - VP[1], x - VP[0]) + P.noise(x * .01, y * .01) * .3) });
      { const g = terra.getContext('2d'), rr = rng(19), Uk = k => k * 2 * Math.PI / 70;
        for (let k = -45; k <= 45; k++) {                                                    // entrelinhas de terra
          g.strokeStyle = O.madura ? 'rgba(110,64,34,.55)' : 'rgba(100,58,32,.6)'; g.lineWidth = 1.2; g.beginPath();
          g.lineWidth = 1 + 0; for (let y = 640; y <= H; y += 6) { g.lineWidth = .6 + (y - 600) * .012; const x = VP[0] + Uk(k + .5) * (y - VP[1]); y === 640 ? g.moveTo(x, y) : g.lineTo(x, y); } g.stroke(); }
        for (let k = -45; k <= 45; k++) for (let y = 640; y < H + 20; ) {                     // pés de soja ao longo de cada linha
          const s2 = (y - 596) * .03, x = VP[0] + Uk(k) * (y - VP[1]); if (x < 340 || x > 1600) { y += s2 * 1.1 + 1; continue; }
          for (let f = 0; f < 3; f++) { const a = -Math.PI / 2 + (f - 1) * .95 + (rr() - .5) * .4, cor = O.madura ? mix([170, 120, 44], [246, 206, 104], rr()) : mix([48, 104, 36], [150, 200, 78], rr());
            ell(g, x + Math.cos(a) * s2 * .8, y - s2 * .5 + Math.sin(a) * s2 * .7, s2 * .7, s2 * .42, a, rgba(cor, .96)); }
          ell(g, x - s2 * .2, y - s2 * .9, s2 * .35, s2 * .2, -.4, O.madura ? 'rgba(255,230,160,.5)' : 'rgba(230,255,190,.45)');
          y += s2 * 1.1 + 1; } }
      // a placa de madeira "ÁREA ARRENDADA", nítida (o foco)
      placa = P.canvas(); g = placa.getContext('2d');
      const PX = 1250, PY = 830;
      g.fillStyle = 'rgba(30,24,16,.35)'; poly(g, [[PX - 90, PY + 10], [PX + 140, PY + 30], [PX + 150, PY + 44], [PX - 80, PY + 22]]); g.fill();
      for (const dx of [-70, 70]) { g.fillStyle = '#5a4430'; g.fillRect(PX + dx - 7, PY - 190, 14, 200); g.fillStyle = O.madura ? 'rgba(255,200,140,.5)' : 'rgba(255,240,210,.5)'; g.fillRect(PX + dx + (O.madura ? -7 : 2), PY - 190, 5, 200); }
      g.save(); g.translate(PX, PY - 150); g.rotate(-.03); g.fillStyle = '#8a6a44'; g.fillRect(-120, -48, 240, 96); g.fillStyle = 'rgba(255,230,190,.25)'; g.fillRect(-120, -48, 240, 18);
      for (let k = 0; k < 4; k++) { g.strokeStyle = 'rgba(60,40,24,.4)'; g.lineWidth = 2; g.beginPath(); g.moveTo(-120, -24 + k * 24); g.lineTo(120, -24 + k * 24); g.stroke(); }
      g.fillStyle = '#f6efe0'; g.font = '900 34px Georgia, serif'; g.textAlign = 'center'; g.fillText('ÁREA', 0, -6); g.fillText('ARRENDADA', 0, 32); g.restore();
    }
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt);
      c.save(); c.translate(-t * 3, 0); c.scale(1.04, 1.04); c.drawImage(ceu, 0, 0); c.restore();
      c.drawImage(terra, 0, 0);
      // vento passando em ondas pela lavoura (brilho que corre pelas folhas)
      c.save(); c.globalCompositeOperation = 'screen'; for (let k = 0; k < 3; k++) { const y = 640 + ((t * 60 + k * 160) % 460), a = .08 * Math.sin(Math.PI * (y - 640) / 460);
        const gr = c.createLinearGradient(0, y - 40, 0, y + 40); gr.addColorStop(0, 'rgba(255,250,210,0)'); gr.addColorStop(.5, `rgba(255,250,210,${a})`); gr.addColorStop(1, 'rgba(255,250,210,0)'); c.fillStyle = gr; c.fillRect(0, y - 40, W, 80); } c.restore();
      c.drawImage(placa, 0, 0);
      c.save(); c.strokeStyle = 'rgba(40,40,50,.7)'; c.lineWidth = 2; for (let i = 0; i < 4; i++) { const x = 600 + ((t * 30 + i * 70) % 800), y = 300 + i * 14 + Math.sin(t * 2 + i) * 4, w = Math.sin(t * 8 + i) * 4; c.beginPath(); c.moveTo(x - 9, y - w); c.quadraticCurveTo(x - 4, y - 5, x, y); c.quadraticCurveTo(x + 4, y - 5, x + 9, y - w); c.stroke(); } c.restore();
      const rp = rng(41); c.save(); for (let i = 0; i < 40; i++) { const x = 500 + rp() * 1000 + Math.sin(t * .5 + i) * 16, y = 380 + ((rp() * 400 - t * (4 + rp() * 6)) % 400 + 400) % 400; c.fillStyle = O.madura ? `rgba(255,220,160,${.2 + .3 * rp()})` : `rgba(255,255,240,${.15 + .25 * rp()})`; c.fillRect(x, y, 2.5, 2.5); } c.restore();
      const vg = c.createRadialGradient(1000, 640, 320, 1000, 640, 900); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, O.madura ? 'rgba(40,20,20,.38)' : 'rgba(20,30,40,.28)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, O.madura ? 'canvas_apm' : 'canvas_apl');
    }
    return { draw };
  })();
  SCENES['ap_lavoura'] = lavoura({});
  SCENES['ap_madura'] = lavoura({ madura: true });

  // ---------- ap_plantio: o trator com a plantadeira cruzando o talhão ----------
  SCENES['ap_plantio'] = (() => {
    let ceu, terra, trator, built = false;
    const SOL = [1400, 470], HZp = 620;
    function build() {
      ceu = P.canvas(); let g = ceu.getContext('2d');
      g.fillStyle = grad(g, 0, 0, 0, 660, [[0, '#6a8cc0'], [.5, '#c8c8c4'], [.82, '#f6d49e'], [1, '#f6c486']]); g.fillRect(0, 0, W, 660);
      const halo = g.createRadialGradient(SOL[0], SOL[1], 10, SOL[0], SOL[1], 600); halo.addColorStop(0, 'rgba(255,246,220,.95)'); halo.addColorStop(.18, 'rgba(255,224,170,.5)'); halo.addColorStop(1, 'rgba(255,210,150,0)'); g.fillStyle = halo; g.fillRect(0, 0, W, 700);
      [[360, 170, 1.0, 1], [940, 120, 1.2, 2], [1560, 190, .9, 3]].forEach(([x, y, s, k]) => nuvem(g, x, y, s, 1200 + k, [255, 236, 200], [150, 150, 175]));
      ceu = pinc(ceu, 6301, { cell: 7, len: 18, wid: 9, angle: (x, y) => .05 + P.noise(x * .004, y * .004) * .45 });
      terra = P.canvas(); g = terra.getContext('2d');
      serra(g, 590, 70, .0017, 71, '#9a9cb4'); serra(g, 612, 44, .0027, 77, '#7a8a78');
      const im = g.getImageData(0, 0, W, H), d = im.data;
      for (let y = 580; y < H; y++) for (let x = 0; x < W; x++) { const hz = HZp - 8 * P.fbm(x * .003 + 77, 27.1, 5); if (y < hz) continue;
        const i = (y * W + x) * 4, k = (y - HZp) / (H - HZp), n = P.fbm(x * .006, y * .015, 4), sulco = .5 + .5 * Math.cos(y * (.05 + k * .25));
        let c = mix([168, 104, 62], [122, 70, 42], Math.pow(k, .6)); c = mix(c, [96, 56, 34], sulco * .25 * k); c = mix(c, [200, 150, 110], (1 - k) * .45 + n * .05);   // terra vermelha preparada
        if (y > 840 - 60 * P.fbm(x * .004, 1.1, 3)) c = mix(c, mix([80, 130, 50], [140, 180, 70], n * .5 + .5), .55 * clamp((y - 820) / 80, 0, 1));                  // a soja nascendo no primeiro plano
        c = mix(c, [255, 210, 140], clamp(1 - Math.hypot(x - SOL[0], (y - HZp) * 2.2) / 1300, 0, 1) * .38);
        d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255; }
      g.putImageData(im, 0, 0);
      const r = rng(5); for (let i = 0; i < 80; i++) { const x = r() * W, y = HZp - 2 + r() * 10 - 8 * P.fbm(x * .003 + 77, 27.1, 5), s = 8 + r() * 18; ell(g, x, y, s * 1.3, s, 0, rgba(mix([50, 72, 58], [86, 104, 76], r()), .95)); ell(g, x - s * .4, y - s * .4, s * .6, s * .4, 0, 'rgba(255,214,150,.3)'); }
      const rt = rng(9); for (let i = 0; i < 400; i++) { const y = 860 + Math.pow(rt(), .8) * 220, x = 380 + rt() * 1180; tufo(g, x, y, 6 + (y - 840) * .08, rgba(mix([60, 110, 40], [150, 190, 80], rt()), .85), rt, 5); }
      terra = pinc(terra, 6401, { angle: (x, y) => (y < HZp ? 0 : P.noise(x * .01, y * .01) * .3) });
      // o trator verde com a plantadeira (de perfil, a meia distância)
      trator = P.canvas(); g = trator.getContext('2d'); g.translate(400, 300); const S = .9;
      const R_ = (x, y, w, h, c) => { g.fillStyle = c; g.fillRect(x * S, y * S, w * S, h * S); };
      ell(g, 0, 60 * S, 320 * S, 14 * S, 0, 'rgba(40,24,16,.4)');
      g.fillStyle = grad(g, 0, -90 * S, 0, -20 * S, [[0, '#6ab060'], [.3, '#3f8a3f'], [1, '#22522a']]); g.beginPath(); g.roundRect(-44 * S, -92 * S, 156 * S, 74 * S, 16 * S); g.fill(); ell(g, -38 * S, -60 * S, 7 * S, 7 * S, 0, '#fff6d0'); g.strokeStyle = 'rgba(20,40,20,.6)'; g.lineWidth = 2; for (let k = 0; k < 4; k++) { g.beginPath(); g.moveTo(-30 * S, (-80 + k * 12) * S); g.lineTo(-6 * S, (-80 + k * 12) * S); g.stroke(); } R_(100, -150, 60, 130, '#2e6a30'); R_(104, -146, 52, 56, 'rgba(160,200,220,.85)');   // capô, cabine e vidro
      R_(96, -158, 70, 10, '#2a2a2a'); R_(-30, -130, 10, 40, '#2a2a2a');
      const roda = (x, y, rr) => { ell(g, x * S, y * S, rr * S, rr * S, 0, '#1c1a18'); ell(g, x * S, y * S, rr * .55 * S, rr * .55 * S, 0, '#d0b040'); ell(g, x * S, y * S, rr * .15 * S, rr * .15 * S, 0, '#3a3020'); };
      roda(140, 0, 62); roda(-20, 22, 38);
      R_(-320, -40, 250, 24, '#c8a030'); R_(-320, -40, 250, 6, '#f0d060'); for (let k = 0; k < 6; k++) { R_(-310 + k * 40, -16, 8, 50, '#4a4a4a'); ell(g, (-306 + k * 40) * S, 38 * S, 10 * S, 10 * S, 0, '#2a2a2a'); }   // plantadeira
      for (let k = 0; k < 4; k++) R_(-300 + k * 58, -76, 40, 36, '#d8b040');                                                         // caixas de semente
      g.strokeStyle = '#2a2a2a'; g.lineWidth = 5; g.beginPath(); g.moveTo(-70 * S, -28 * S); g.lineTo(-40 * S, -28 * S); g.stroke();
      trator = pinc(trator, 6501, { cell: 3, len: 6, wid: 4, passes: 2, base: false });
    }
    const TX = t => lerp(520, 1240, ez(clamp(t / 14.5, 0, 1))), TYp = 760;
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt), x = TX(t);
      c.save(); c.translate(-t * 2.5, 0); c.scale(1.03, 1.03); c.drawImage(ceu, 0, 0); c.restore();
      c.drawImage(terra, 0, 0);
      // as linhas recém-plantadas atrás da plantadeira (o rastro do trabalho)
      c.save(); c.strokeStyle = 'rgba(90,50,30,.55)'; c.lineWidth = 2; for (let k = 0; k < 6; k++) { const y = TYp + 30 + k * 4; c.beginPath(); c.moveTo(380, y); c.lineTo(x - 290, y); c.stroke(); } c.restore();
      // poeira dourada contra o sol
      c.save(); c.globalCompositeOperation = 'screen'; const rp = rng(13); for (let i = 0; i < 40; i++) { const dx = rp() * 400, a = clamp(1 - dx / 400, 0, 1); const gx = x - 300 - dx, gy = TYp + 10 - rp() * 80 - dx * .1; const gr = c.createRadialGradient(gx, gy, 2, gx, gy, 40 + dx * .2);
        gr.addColorStop(0, `rgba(255,220,160,${.18 * a})`); gr.addColorStop(1, 'rgba(255,220,160,0)'); c.fillStyle = gr; c.fillRect(gx - 120, gy - 120, 240, 240); } c.restore();
      c.drawImage(trator, x - 400, TYp - 300 + Math.sin(t * 9) * 1.2);
      // garças seguindo a plantadeira
      c.save(); c.fillStyle = 'rgba(250,250,245,.95)'; for (let i = 0; i < 4; i++) { const gx = x - 360 - i * 70 + Math.sin(t * 1.3 + i) * 10, gy = TYp + 20 - (i % 2) * 40 + Math.sin(t * 2 + i) * 6, w = Math.sin(t * 6 + i) * 8;
        c.beginPath(); c.moveTo(gx, gy); c.quadraticCurveTo(gx + 12, gy - 6 - w, gx + 24, gy - w); c.quadraticCurveTo(gx + 12, gy + 2, gx, gy); c.fill(); c.beginPath(); c.moveTo(gx, gy); c.quadraticCurveTo(gx - 12, gy - 6 - w, gx - 24, gy - w); c.quadraticCurveTo(gx - 12, gy + 2, gx, gy); c.fill(); } c.restore();
      const vg = c.createRadialGradient(1000, 660, 320, 1000, 660, 900); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(30,20,20,.34)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, 'canvas_app');
    }
    return { draw };
  })();

  // ---------- ap_mapa: a fazenda vista de cima; a perda na Justiça extingue o contrato ----------
  SCENES['ap_mapa'] = (() => {
    let base, built = false;
    const T = window.AP_MAPA || { perde: 2.0, extinto: 4.5, novo: 7.0 };
    const DIV = [[540, 150], [1260, 110], [1460, 380], [1420, 900], [980, 1000], [560, 880], [470, 520]];
    const ARR = [[980, 300], [1360, 300], [1400, 820], [980, 860]];                     // a área arrendada (a sua lavoura)
    const dentro = (pt, pol) => { let c = false; for (let i = 0, j = pol.length - 1; i < pol.length; j = i++) { const [xi, yi] = pol[i], [xj, yj] = pol[j]; if (((yi > pt[1]) !== (yj > pt[1])) && (pt[0] < (xj - xi) * (pt[1] - yi) / (yj - yi) + xi)) c = !c; } return c; };
    const alt = (x, y) => .16 * P.fbm(x * .005, y * .005, 3) + .4 * Math.exp(-(((x - 620) / 140) ** 2 + ((y - 760) / 120) ** 2));
    function build() {
      base = P.canvas(); const g = base.getContext('2d');
      const im = g.createImageData(W, H), d = im.data, Lx = -.55, Ly = -.6, Lz = .6;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) {
        const h = alt(x, y), hx = alt(x + 3, y) - h, hy = alt(x, y + 3) - h, nx = -hx * 70, ny = -hy * 70, nl = Math.hypot(nx, ny, 1), sh = clamp((nx * Lx + ny * Ly + Lz) / nl, 0, 1), n = P.fbm(x * .02, y * .02, 3);
        let c;
        if (dentro([x, y], ARR)) { c = [92, 150, 56]; if (Math.sin((x - y * .05) * .22) > .3) c = [140, 90, 56]; }           // soja em linhas
        else if (dentro([x, y], DIV)) c = mix([132, 160, 84], [170, 186, 104], clamp(n + .5, 0, 1));                          // pasto do dono
        else c = mix([150, 158, 120], [176, 176, 146], clamp(n + .5, 0, 1));
        if (h > .3) c = mix(c, [52, 80, 48], clamp((h - .3) * 6, 0, 1));
        c = mix(mix(c, [80, 70, 100], .28), mix(c, [255, 240, 200], .22), sh);
        const i = (y * W + x) * 4; d[i] = c[0]; d[i + 1] = c[1]; d[i + 2] = c[2]; d[i + 3] = 255;
      }
      g.putImageData(im, 0, 0);
      const r = rng(3); for (let i = 0; i < 40; i++) { const x = 500 + r() * 460, y = 180 + r() * 760; if (!dentro([x, y], DIV)) continue; const s2 = 8 + r() * 10; ell(g, x + 3, y + 3, s2, s2, 0, 'rgba(30,40,20,.35)'); ell(g, x, y, s2, s2, 0, rgba(mix([46, 78, 44], [90, 116, 62], r()), 1)); }
      g.strokeStyle = 'rgba(96,140,168,.98)'; g.lineWidth = 9; g.lineCap = 'round'; g.beginPath(); for (let y = 0; y <= H; y += 6) { const x = 380 + 40 * Math.sin(y * .01); y ? g.lineTo(x, y) : g.moveTo(x, y); } g.stroke();
      g.strokeStyle = 'rgba(150,118,84,.85)'; g.lineWidth = 8; g.beginPath(); g.moveTo(700, 300); g.bezierCurveTo(820, 400, 900, 500, 980, 560); g.stroke();
      base = pinc(base, 6601, { cell: 5, len: 10, wid: 6, angle: (x, y) => -.4 + P.noise(x * .006, y * .006) * .6 });
      { const g = base.getContext('2d'); g.save(); g.translate(700, 290); g.rotate(-.05); g.fillStyle = 'rgba(40,20,10,.35)'; g.fillRect(-36, -16, 80, 40); g.fillStyle = '#b8643a'; g.fillRect(-40, -22, 80, 38); g.fillStyle = 'rgba(255,220,180,.35)'; g.fillRect(-40, -22, 80, 16); g.restore();
        g.strokeStyle = 'rgba(60,36,20,.9)'; g.lineWidth = 4; poly(g, DIV); g.stroke(); g.setLineDash([10, 7]); g.strokeStyle = 'rgba(40,60,20,.9)'; g.lineWidth = 3; poly(g, ARR); g.stroke(); g.setLineDash([]); }
    }
    const rot = (c, txt, x, y, tam, cor, a = 1) => { if (a <= 0) return; c.save(); c.globalAlpha = a; c.font = `italic 700 ${tam}px Georgia, serif`; c.textAlign = 'center'; c.lineWidth = 7; c.strokeStyle = 'rgba(250,240,215,.92)'; c.strokeText(txt, x, y); c.fillStyle = cor; c.fillText(txt, x, y); c.restore(); };
    function draw(c, lt) {
      if (!built) { build(); built = true; }
      const t = Math.max(0, lt), up = ez(clamp((t - T.perde) / .8, 0, 1)), ue = ez(clamp((t - T.extinto) / .9, 0, 1)), un = ez(clamp((t - T.novo) / .8, 0, 1));
      c.drawImage(base, 0, 0);
      c.save(); c.globalCompositeOperation = 'multiply'; for (let i = 0; i < 2; i++) { const x = ((t * 22 + i * 900) % 2200) - 200, y = 380 + i * 380; const s2 = c.createRadialGradient(x, y, 10, x, y, 240); s2.addColorStop(0, 'rgba(70,80,110,.22)'); s2.addColorStop(1, 'rgba(70,80,110,0)'); c.fillStyle = s2; c.fillRect(0, 0, W, H); } c.restore();
      if (up > 0) { c.save(); c.strokeStyle = `rgba(200,30,20,${up})`; c.lineWidth = 8 + 4 * Math.sin(t * 6) * (1 - ue); poly(c, DIV); c.stroke(); c.restore(); }
      if (ue > 0) { c.save(); poly(c, ARR); c.clip(); c.fillStyle = `rgba(60,40,40,${.35 * ue})`; c.fillRect(0, 0, W, H); c.strokeStyle = `rgba(200,30,20,${.7 * ue})`; c.lineWidth = 4; for (let k = -40; k < 40; k++) { c.beginPath(); c.moveTo(980 + k * 22, 280); c.lineTo(980 + k * 22 + 420, 880); c.stroke(); } c.restore(); }
      rot(c, 'SEDE DO DONO', 700, 250, 28, '#4a2a14', clamp((t - .2) * 2, 0, 1) * (1 - un));
      rot(c, 'NOVO DONO', 700, 250, 32, '#8a1a10', un);
      rot(c, 'SUA LAVOURA', 1190, 520, 38, '#1e4a14', clamp((t - .4) * 2, 0, 1) * (1 - ue));
      rot(c, 'CONTRATO EXTINTO', 1190, 580, 38, '#8a1a10', ue);
      rot(c, 'PERDIDA NA JUSTIÇA', 960, 80, 36, '#8a1a10', up);
      c.save(); c.translate(1500, 990); c.globalAlpha = .9; c.fillStyle = '#5a3e26'; for (let k = 0; k < 4; k++) { c.beginPath(); c.moveTo(0, -30); c.lineTo(6, 0); c.lineTo(-6, 0); c.closePath(); c.fill(); c.rotate(Math.PI / 2); } c.font = 'italic 700 20px Georgia, serif'; c.textAlign = 'center'; c.fillText('N', 0, -36); c.restore();
      const vg = c.createRadialGradient(960, 560, 340, 960, 560, 880); vg.addColorStop(0, 'rgba(0,0,0,0)'); vg.addColorStop(1, 'rgba(40,24,10,.34)'); c.fillStyle = vg; c.fillRect(0, 0, W, H);
      tela(c, 'canvas_apa');
    }
    return { draw };
  })();
})();
