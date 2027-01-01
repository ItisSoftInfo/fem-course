/* Solutions step by step with live numbers (2026-12-29). The page lists its problems with STEPS([...]):
   g the names of the yellow boxes, f the calculation (a list of values), s how each value is written. */
"use strict";
function solve(A, b) {
  const n = A.length, M = A.map((r, i) => r.map(Number).concat(Number(b[i])));
  for (let c = 0; c < n; c++) {
    let p = c;
    for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
    if (Math.abs(M[p][c]) < 1e-14) return new Array(n).fill(NaN);
    [M[c], M[p]] = [M[p], M[c]];
    for (let r = 0; r < n; r++) if (r !== c) {
      const f = M[r][c] / M[c][c];
      M[r] = M[r].map((x, k) => x - f * M[c][k]);
    }
  }
  return M.map((r, i) => r[n] / r[i]);
}
const sqrt = Math.sqrt, abs = Math.abs, min = Math.min, max = Math.max, hypot = Math.hypot, atan2 = Math.atan2;
const deg = (a) => a * 180 / Math.PI, cosd = (a) => Math.cos(a * Math.PI / 180), sind = (a) => Math.sin(a * Math.PI / 180);
const iff = (c, a, b) => (c ? a : b);

function stepNumber(v, spec) {
  if (typeof v === "string") return v;
  if (!Number.isFinite(v)) return "?";
  const trim = (s) => (s.includes(".") ? s.replace(/0+$/, "").replace(/\.$/, "") : s);
  const fixed = (x, d) => (x * (1 + 1e-12)).toFixed(d);
  const a = Math.abs(v), m = /^(\d+)(f?)/.exec(spec || "");
  let t;
  if (m) { t = fixed(a, Number(m[1])); if (!m[2]) t = trim(t); }
  else if (a < 1e-11) t = "0";
  else if (a >= 1) t = trim(fixed(a, 3));
  else t = trim(fixed(a, Math.min(14, 3 - Math.floor(Math.log10(a)))));
  if (Number(t) === 0) return t;
  if (Number(t) >= 10000) {
    const [w, d] = t.split(".");
    t = w.replace(/\B(?=(\d{3})+$)/g, ",") + (d ? "." + d : "");
  }
  return (v < 0 ? "\u2212" : "") + t;
}
function stepShown(v, spec) {
  const f = spec.replace(/[pstwlo]|sgn|abs/g, "");
  if (spec.includes("o") && Math.abs(Math.abs(v) - 1) < 1e-12) return v < 0 ? "\u2212" : "";
  if (spec.includes("l")) return v > 1e-9 ? "longer" : v < -1e-9 ? "shorter" : "neither longer nor shorter";
  if (spec.includes("w")) return v > 1e-9 ? "tension" : v < -1e-9 ? "compression" : "no force";
  if (spec.includes("sgn")) return v < 0 && stepNumber(v, f).startsWith("\u2212") ? "\u2212" : "+";
  if (spec.includes("abs")) return stepNumber(Math.abs(v), f);
  const t = stepNumber(v, f);
  return spec.includes("p") && t.startsWith("\u2212") ? "(" + t + ")" : t;
}

function STEPS(problems) {
  const start = [];
  document.querySelectorAll("section.prob").forEach((sec) => {
    const P = problems[Number(sec.dataset.p)];
    const boxes = P.g.map((n) => sec.querySelector('input[data-g="' + n + '"]'));
    const outs = Array.from(sec.querySelectorAll("[data-x]"));
    const bad = sec.querySelector(".bad");
    const first = boxes.map((b) => b.value);
    const read = (b) => {
      const t = b.value.trim().replace("\u2212", "-").replace(/,(?=\d*$)/, ".");
      const v = t === "" ? NaN : Number(t);
      b.classList.toggle("bad", !Number.isFinite(v));
      return v;
    };
    const run = () => {
      const x = boxes.map(read);
      if (x.some((v) => !Number.isFinite(v))) { bad.hidden = false; return; }
      let v;
      try { v = P.f.apply(null, x); } catch (e) { v = P.s.map(() => NaN); }
      bad.hidden = v.every((q) => typeof q === "string" || Number.isFinite(q));
      outs.forEach((el) => {
        const i = Number(el.dataset.x), s = P.s[i];
        el.textContent = stepShown(v[i], s);
        if (v[i] === "yes" || v[i] === "no") { el.classList.toggle("c-g", v[i] === "yes"); el.classList.toggle("c-r", v[i] === "no"); }
        if (s.replace(/[a-z]{3,}/g, "").includes("t") && el.tagName.toLowerCase() !== "mo") {
          el.classList.remove("c-r", "c-b", "c-y");
          el.classList.add(v[i] > 1e-9 ? "c-r" : v[i] < -1e-9 ? "c-b" : "c-y");
        }
      });
    };
    boxes.forEach((b) => b.addEventListener("input", run));
    start.push(() => { boxes.forEach((b, i) => { b.value = first[i]; }); run(); });
    run();
  });
  document.querySelectorAll("[data-reset]").forEach((b) => b.addEventListener("click", () => start.forEach((f) => f())));
}
if (typeof module !== "undefined") module.exports = { stepShown };

/* Everything in full, no scroll bars (user, 2026-12-30). fem_site.py puts this part at the end of sheet.js and steps.js.
   What is wider than its card first gets more room (a wide table may stand out of the column on a wide screen), then
   narrower cells, then a line break between two parts of an equation, and only then a smaller size. */
(function (root) {
  "use strict";
  if (typeof document === "undefined") return;
  const BOX = ".r, .block, .pic, .fig, .calc-wrap";
  const over = (e) => {
    const s = root.getComputedStyle(e), have = e.clientWidth;
    let need = e.scrollWidth > have ? e.scrollWidth + parseFloat(s.paddingRight) : have;
    const t = e.querySelector(":scope > table");            // a table may already stand on the edge of its card
    if (t) need = Math.max(need, t.offsetWidth + parseFloat(s.paddingLeft) + parseFloat(s.paddingRight));
    return [have, need];
  };
  const zoomOf = (e) => { const [h, n] = over(e); return n > h ? h / n : 1; };
  function fit() {
    if (document.getElementById("bar")) return;             // a picture of the page for a slide has its own size
    const page = document.documentElement.clientWidth;
    document.querySelectorAll(BOX).forEach((e) => {
      e.style.zoom = ""; e.style.marginLeft = ""; e.style.marginRight = "";
      e.classList.remove("tight", "wrap");
      if (!e.clientWidth || zoomOf(e) === 1) return;
      const widen = () => {                                 // a wide table: out of the column, as far as the screen goes
        const [h, n] = over(e), room = Math.max(0, Math.min(n - h + 2, page - 32 - e.offsetWidth)) / 2;
        if (e.classList.contains("block") && room > 0) { e.style.marginLeft = -room + "px"; e.style.marginRight = -room + "px"; }
      };
      widen();
      if (zoomOf(e) < 1) {
        e.classList.add("tight"); e.style.marginLeft = ""; e.style.marginRight = "";
        widen();
      }
      if (e.classList.contains("flow") && zoomOf(e) < 0.8) e.classList.add("wrap");
      let z = 1;
      for (let k = 0; k < 6; k++) {
        const f = zoomOf(e);
        if (f === 1) break;
        z *= f * 0.995;
        e.style.zoom = z;
      }
    });
  }
  let waiting = 0;
  const later = () => { if (!waiting) waiting = root.requestAnimationFrame(() => { waiting = 0; fit(); }); };
  root.addEventListener("load", () => {
    fit();
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(later);
    root.addEventListener("resize", later);
    ["input", "change", "click", "toggle"].forEach((t) => document.addEventListener(t, later, true));
  });
})(typeof window !== "undefined" ? window : globalThis);
