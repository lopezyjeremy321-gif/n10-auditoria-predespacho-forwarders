// Calculadora de ROI: misma fórmula que calculadora/roi.py (un test compara las dos con node). No envía nada.
"use strict";
const ROI = {
  r2(x) { return Math.floor(x * 100 + 0.5) / 100; },
  calcular(base, kw) {
    const c = { ...base };
    for (const [k, v] of Object.entries(kw || {})) if (v !== null && v !== undefined && v !== "") c[k] = v;
    const n = (x) => { const y = Number(x); return Number.isFinite(y) ? y : 0; };
    const lim = (x) => Math.min(100, Math.max(0, n(x)));
    const docs = Math.max(0, n(c.documentos_mes));
    const horas = (docs * Math.max(0, n(c.minutos_documento))) / 60;
    const horasAhorradas = horas * (lim(c.reduccion_pct) / 100);
    const ahorroMano = horasAhorradas * Math.max(0, n(c.costo_hora));
    const errores = (docs * lim(c.tasa_error_pct)) / 100;
    const evitados = (errores * lim(c.deteccion_pct)) / 100;
    const ahorroErr = evitados * Math.max(0, n(c.costo_error));
    const costo = docs * Math.max(0, n(c.precio_documento)) + Math.max(0, n(c.mensualidad));
    const neto = ahorroMano + ahorroErr - costo;
    const piloto = Math.max(0, n(c.piloto));
    return { horas_actuales: ROI.r2(horas), horas_ahorradas: ROI.r2(horasAhorradas), ahorro_mano: ROI.r2(ahorroMano), errores_mes: ROI.r2(errores),
      errores_detectados: ROI.r2(evitados), ahorro_errores: ROI.r2(ahorroErr), costo_servicio: ROI.r2(costo), neto_mes: ROI.r2(neto),
      meses_recuperar_piloto: neto > 0 ? ROI.r2(piloto / neto) : null };
  },
};
if (typeof module !== "undefined") module.exports = ROI;

if (typeof document !== "undefined" && document.getElementById("roi")) {
  const f = document.getElementById("roi");
  const D = JSON.parse(document.getElementById("datos-roi").textContent);
  const es = document.documentElement.lang === "es";
  const loc = es ? "es-ES" : "en-US";
  const usd = (x) => "US$" + x.toLocaleString(loc, { minimumFractionDigits: 0, maximumFractionDigits: 0, useGrouping: "always" });
  const num = (x) => x.toLocaleString(loc, { maximumFractionDigits: 1, useGrouping: "always" });
  const pintar = () => {
    const kw = {};
    for (const el of f.querySelectorAll("input")) kw[el.name] = el.value;
    const r = ROI.calcular(D.base, kw);
    const set = (id, t) => { document.getElementById(id).textContent = t; };
    set("o-horas", `${num(r.horas_ahorradas)} h / ${num(r.horas_actuales)} h`);
    set("o-mano", usd(r.ahorro_mano));
    set("o-errores", `${num(r.errores_detectados)} / ${num(r.errores_mes)}`);
    set("o-ahorro-err", usd(r.ahorro_errores));
    set("o-costo", usd(r.costo_servicio));
    set("o-neto", usd(r.neto_mes));
    set("o-piloto", r.meses_recuperar_piloto === null ? D.textos.no_recupera : D.textos.meses.replace("{m}", num(r.meses_recuperar_piloto)));
    document.getElementById("o-neto").className = r.neto_mes >= 0 ? "pos" : "neg";
  };
  f.addEventListener("input", pintar);
  f.addEventListener("submit", (e) => e.preventDefault());
  pintar();
}
