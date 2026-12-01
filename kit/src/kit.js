/* cryothum-style motion kit. Pure functions of timeline time: every helper adds tweens to the scene's
   paused timeline `tl`, so any frame renders on its own. Rules from STYLE_BIBLE §5. */
var K = (function () {
  var S = {}; // per-scene proxies for counters

  function el(sel) { return typeof sel === "string" ? document.querySelector(sel) : sel; }

  // Fit a pill's rounded rect to its text (measured once at build, before any tween).
  function pillFit(sel, padX) {
    var g = el(sel), t = g.querySelector("text"), r = g.querySelector("rect");
    var b = t.getBBox(), h = +r.getAttribute("height"), px = padX == null ? h * 0.55 : padX;
    r.setAttribute("width", b.width + px * 2);
    r.setAttribute("x", -(b.width + px * 2) / 2);
    r.setAttribute("rx", h / 2);
    r.setAttribute("y", -h / 2);
  }

  // Arrival: scale 0.85 -> 1 + fade, small overshoot only when `impact` (pills, stamps, hero reveals).
  function pop(tl, sel, t, o) {
    o = o || {};
    // Never animate an element that carries its own transform="translate(..)": wrap it and animate the inner <g>.
    var a = { opacity: 0, scale: o.from || 0.85, transformOrigin: o.origin || "50% 50%" };
    var b = { opacity: 1, scale: 1, duration: o.dur || 0.3, ease: o.impact ? "back.out(1.7)" : "expo.out" };
    if (o.dy) { a.y = o.dy; b.y = 0; }
    tl.fromTo(sel, a, b, t);
  }
  function out(tl, sel, t, o) {
    o = o || {};
    tl.to(sel, { opacity: 0, scale: o.to || 0.92, duration: o.dur || 0.16, ease: "power3.in", transformOrigin: "50% 50%" }, t);
  }
  // Label/value fade with a 6 px lift (micro labels).
  function rise(tl, sel, t, o) {
    o = o || {};
    tl.fromTo(sel, { opacity: 0, y: 6 }, { opacity: 1, y: 0, duration: o.dur || 0.25, ease: "power3.out" }, t);
  }
  // Drop in from above with a slight tilt (cards, blocks), landing on expo.out.
  function drop(tl, sel, t, o) {
    o = o || {};
    tl.fromTo(sel, { opacity: 0, y: -(o.h || 260), rotation: o.rot == null ? -8 : o.rot, transformOrigin: "50% 50%" },
      { opacity: 1, y: 0, rotation: 0, duration: o.dur || 0.34, ease: "power3.out" }, t);
  }
  // Stamp: big X / check slams down 1.6 -> 1 with a short white flash on the target.
  function stamp(tl, sel, t, o) {
    o = o || {};
    tl.fromTo(sel, { opacity: 0, scale: 1.7, transformOrigin: "50% 50%" },
      { opacity: 1, scale: 1, duration: 0.18, ease: "power4.out" }, t);
    if (o.flash) tl.fromTo(o.flash, { opacity: 0.0 }, { opacity: 0.9, duration: 0.05, yoyo: true, repeat: 1, ease: "none" }, t + 0.04);
  }
  // Hero hop: up, squash on landing.
  function hop(tl, sel, t, o) {
    o = o || {};
    var h = o.h || 34;
    tl.fromTo(sel, { y: 0 }, { y: -h, duration: 0.16, ease: "power2.out", immediateRender: false }, t)
      .fromTo(sel, { y: -h }, { y: 0, duration: 0.18, ease: "power2.in", immediateRender: false }, t + 0.16)
      .fromTo(sel, { scaleY: 0.9, scaleX: 1.06, transformOrigin: "50% 100%" },
        { scaleY: 1, scaleX: 1, duration: 0.22, ease: "back.out(2)" }, t + 0.34);
  }
  // Numbers. fmt: "$" money with commas, "n" plain, or a function.
  function format(v, fmt) {
    if (typeof fmt === "function") return fmt(v);
    var n = Math.round(v), s = Math.abs(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
    if (fmt === "$") return (n < 0 ? "-$" : "$") + s;
    return (n < 0 ? "-" : "") + s;
  }
  function counter(id, sel, start, fmt, prefix) {
    var node = el(sel), p = { v: start };
    S[id] = { p: p, node: node, fmt: fmt, prefix: prefix || "" };
    node.textContent = (prefix || "") + format(start, fmt);
    return S[id];
  }
  function render(c) { c.node.textContent = c.prefix + format(c.p.v, c.fmt); }
  // Smooth roll (money). ease "power1.in" reads as compounding.
  function roll(tl, id, t, to, dur, ease) {
    var c = S[id];
    tl.to(c.p, { v: to, duration: dur, ease: ease || "none", onUpdate: function () { render(c); } }, t);
  }
  // Discrete step with a bump + brightness flash on the number.
  function step(tl, id, t, to, bumpSel) {
    var c = S[id];
    tl.to(c.p, { v: to, duration: 0.001, ease: "none", onUpdate: function () { render(c); } }, t);
    if (bumpSel) tl.fromTo(bumpSel, { scale: 1.18, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.22, ease: "power3.out" }, t);
  }
  // Swap the text inside a pill: old text blurs out, rect re-fits, new text lands.
  function swapPill(tl, pillSel, oldSel, newSel, t) {
    tl.to(oldSel, { opacity: 0, duration: 0.12, ease: "power2.in" }, t)
      .fromTo(newSel, { opacity: 0, y: 8 }, { opacity: 1, y: 0, duration: 0.2, ease: "expo.out" }, t + 0.1);
    var g = el(pillSel), r = g.querySelector("rect"), n = el(newSel), b = n.getBBox(), h = +r.getAttribute("height");
    var w = b.width + h * 1.1;
    tl.to(r, { attr: { width: w, x: -w / 2 }, duration: 0.3, ease: "expo.out" }, t + 0.06)
      .fromTo(pillSel, { scale: 1.08, transformOrigin: "50% 50%" }, { scale: 1, duration: 0.3, ease: "back.out(2)" }, t + 0.1);
  }
  // Camera. `cam` is a <g> holding the whole world; x/y in world px, s = zoom, around the frame centre.
  function camSet(tl, cam, t, x, y, s) {
    tl.set(cam, { x: 960 - x * s, y: 540 - y * s, scale: s, svgOrigin: "0 0" }, t);
  }
  function camMove(tl, cam, t, dur, x, y, s, ease) {
    tl.to(cam, { x: 960 - x * s, y: 540 - y * s, scale: s, svgOrigin: "0 0", duration: dur, ease: ease || "power2.inOut" }, t);
  }
  // Whip pan: fast both-ways ease; motion blur comes from data-motion-blur on the root.
  // Pass blurSel = the feGaussianBlur inside the KP_whip filter wrapped around the world: it smears
  // horizontally, peaking at the fastest frame (mid-move), then sharpens as the camera lands.
  function whip(tl, cam, t, x, y, s, blurSel, dur) {
    dur = dur || 0.36;
    camMove(tl, cam, t, dur, x, y, s, "power3.inOut");
    if (blurSel) {
      tl.fromTo(blurSel, { attr: { stdDeviation: "0 0" } }, { attr: { stdDeviation: "42 0" }, duration: dur / 2, ease: "power2.in", immediateRender: false }, t)
        .fromTo(blurSel, { attr: { stdDeviation: "42 0" } }, { attr: { stdDeviation: "0 0" }, duration: dur / 2, ease: "power2.out", immediateRender: false }, t + dur / 2);
    }
  }
  // Scene seams: every scene enters from the right with a decaying smear and leaves to the left with a rising
  // smear, so consecutive scenes read as one continuous whip pan (STYLE_BIBLE §1: no hard cuts).
  function enter(tl, cam, blurSel, x, y, s) {
    camSet(tl, cam, 0, x + 520 / s, y, s);
    camMove(tl, cam, 0, 0.24, x, y, s, "power3.out");
    tl.fromTo(blurSel, { attr: { stdDeviation: "40 0" } }, { attr: { stdDeviation: "0 0" }, duration: 0.22, ease: "power2.out" }, 0);
  }
  function exit(tl, cam, blurSel, tEnd, x, y, s) {
    var d = 0.17;
    tl.to(cam, { x: 960 - (x - 520 / s) * s, y: 540 - y * s, scale: s, svgOrigin: "0 0", duration: d, ease: "power3.in" }, tEnd - d);
    tl.fromTo(blurSel, { attr: { stdDeviation: "0 0" } }, { attr: { stdDeviation: "40 0" }, duration: d, ease: "power2.in", immediateRender: false }, tEnd - d);
  }
  // ---------- life layer (STYLE_BIBLE §5: never a still frame) ----------
  // Breathing + sway on a figure's idle wrapper (<id>-idle): two sine loops with different periods read as alive.
  function idle(tl, sel, len, o) {
    o = o || {};
    var amp = o.amp == null ? 0.028 : o.amp, p = o.period || 1.7, ph = o.phase || 0;
    var n = Math.max(1, Math.ceil(len / p));
    tl.fromTo(sel, { scaleY: 1, scaleX: 1, transformOrigin: "50% 100%" },
      { scaleY: 1 + amp, scaleX: 1 - amp * 0.5, transformOrigin: "50% 100%", duration: p / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, ph);
    var q = p * 1.37, m = Math.max(1, Math.ceil(len / q));
    tl.fromTo(sel, { rotation: -(o.sway || 1.6) }, { rotation: o.sway || 1.6, transformOrigin: "50% 100%", duration: q / 2, ease: "sine.inOut", yoyo: true, repeat: m * 2 - 1 }, ph * 0.5);
  }
  // Dust motes: every child of `sel` rises slowly and twinkles; positions are fixed in the markup, speeds from a seeded LCG.
  function motes(tl, sel, len, seed) {
    var kids = el(sel).children, s = seed || 7;
    function rnd() { s = (s * 1664525 + 1013904223) % 4294967296; return s / 4294967296; }
    for (var i = 0; i < kids.length; i++) {
      var sp = 8 + rnd() * 22, dx = (rnd() - 0.5) * 40, tw = 1.1 + rnd() * 1.8, n = Math.max(1, Math.ceil(len / tw));
      tl.fromTo(kids[i], { x: 0, y: 0 }, { x: dx, y: -sp * len, duration: len, ease: "none" }, 0);
      tl.fromTo(kids[i], { opacity: 0.15 + rnd() * 0.2 }, { opacity: 0.55 + rnd() * 0.35, duration: tw / 2, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, rnd() * 0.8);
    }
  }
  // Spotlight life: the dashed floor ring keeps turning, the beam breathes.
  function spotLife(tl, id, len) {
    var ring = el(id + "-ring"), beam = el(id + "-beam");
    if (ring) tl.fromTo(ring, { attr: { "stroke-dashoffset": 0 } }, { attr: { "stroke-dashoffset": -17 * Math.ceil(len * 1.6) }, duration: len, ease: "none" }, 0);
    if (beam) { var n = Math.max(1, Math.ceil(len / 2.6));
      tl.fromTo(beam, { opacity: 0.8 }, { opacity: 1, duration: 1.3, ease: "sine.inOut", yoyo: true, repeat: n * 2 - 1 }, 0); }
  }
  // Draw-on: strokes trace themselves (icons, cards, jars carry pathLength="1"); `sel` may match several elements.
  function draw(tl, sel, t, dur, o) {
    o = o || {};
    tl.set(sel, { opacity: 1 }, t);
    tl.fromTo(sel, { attr: { "stroke-dasharray": "1 1", "stroke-dashoffset": o.reverse ? -1 : 1 } },
      { attr: { "stroke-dashoffset": 0 }, duration: dur || 0.6, ease: o.ease || "power2.inOut" }, t);
  }
  // Ripple ring at an impact (a pre-placed <circle class="ring">).
  function ring(tl, sel, t, o) {
    o = o || {};
    tl.fromTo(sel, { scale: 0.3, opacity: 0.85, transformOrigin: "50% 50%" },
      { scale: o.to || 2.0, opacity: 0, transformOrigin: "50% 50%", duration: o.dur || 0.6, ease: "power2.out", immediateRender: false }, t);
  }
  // Camera punch on a key word: a quick 3% zoom that settles (on the punch wrapper, so it stacks with camera moves).
  function punch(tl, sel, t, amt) {
    var a = 1 + (amt || 0.03);
    tl.fromTo(sel, { scale: 1, svgOrigin: "960 540" }, { scale: a, svgOrigin: "960 540", duration: 0.1, ease: "power2.out", immediateRender: false }, t)
      .fromTo(sel, { scale: a, svgOrigin: "960 540" }, { scale: 1, svgOrigin: "960 540", duration: 0.45, ease: "power2.out", immediateRender: false }, t + 0.1);
  }
  // Arm gesture: rotate an arm group to `deg` and back after `hold` seconds.
  function gesture(tl, sel, t, deg, hold, from) {
    tl.fromTo(sel, { rotation: from || 0, svgOrigin: "0 -64" }, { rotation: deg, svgOrigin: "0 -64", duration: 0.22, ease: "back.out(2)", immediateRender: false }, t);
    if (hold) tl.fromTo(sel, { rotation: deg, svgOrigin: "0 -64" }, { rotation: from || 0, svgOrigin: "0 -64", duration: 0.3, ease: "power2.inOut", immediateRender: false }, t + 0.22 + hold);
  }
  // Move an element through points [[x,y],...] at constant speed (e.g. a marker riding a line as it draws).
  function ride(tl, sel, t, dur, pts) {
    var L = [0], tot = 0;
    for (var i = 1; i < pts.length; i++) { tot += Math.hypot(pts[i][0] - pts[i - 1][0], pts[i][1] - pts[i - 1][1]); L.push(tot); }
    tl.set(sel, { x: pts[0][0], y: pts[0][1] }, t);
    for (var j = 1; j < pts.length; j++)
      tl.to(sel, { x: pts[j][0], y: pts[j][1], duration: dur * (L[j] - L[j - 1]) / tot, ease: "none" }, t + dur * L[j - 1] / tot);
  }
  // Background life: bokeh drift as finite sine yoyos covering `len` seconds (no repeat:-1).
  function drift(tl, sel, len, dx, dy, period) {
    var n = Math.ceil(len / period);
    tl.fromTo(sel, { x: -dx / 2, y: -dy / 2 }, { x: dx / 2, y: dy / 2, duration: period, ease: "sine.inOut", yoyo: true, repeat: n }, 0);
  }
  // A burst of coins rising from (x,y): each child of `sel` flies up on its own arc and fades.
  function burst(tl, sel, t) {
    var kids = el(sel).children;
    for (var i = 0; i < kids.length; i++) {
      var a = (-90 + (i - (kids.length - 1) / 2) * 28) * Math.PI / 180, d = 120 + (i % 2) * 50;
      tl.fromTo(kids[i], { x: 0, y: 0, opacity: 0, scale: 0.6, transformOrigin: "50% 50%" },
        { x: Math.cos(a) * d, y: Math.sin(a) * d, opacity: 1, scale: 1, duration: 0.42, ease: "power2.out" }, t + i * 0.03)
        .to(kids[i], { opacity: 0, duration: 0.2, ease: "power1.in" }, t + 0.32 + i * 0.03);
    }
  }
  return { pillFit: pillFit, pop: pop, out: out, rise: rise, drop: drop, stamp: stamp, hop: hop, counter: counter,
    roll: roll, step: step, swapPill: swapPill, camSet: camSet, camMove: camMove, whip: whip, drift: drift, burst: burst,
    enter: enter, exit: exit, idle: idle, motes: motes, spotLife: spotLife, draw: draw, ring: ring, punch: punch,
    gesture: gesture, ride: ride,
    format: format };
})();
