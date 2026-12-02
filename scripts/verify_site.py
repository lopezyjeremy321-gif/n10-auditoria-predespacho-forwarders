"""Verificación de N10: axe (WCAG 2.2 AA + buenas prácticas) en EN y ES, claro y oscuro; móvil 390 px sin scroll horizontal;
la calculadora de ROI USADA (se cambian valores y se compara con Python); las 6 casillas con las cifras de P7; documentos servidos.
Salida: verificacion/resultados.json y verificacion/sitio.json. Puerto 4601 (rango de este agente: 4600-4609)."""
import functools
import json
import re
import subprocess
import sys
import threading
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from axe_playwright_python.sync_playwright import Axe
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from calculadora.roi import calcular  # noqa: E402
from scripts.build_site import DOCS  # noqa: E402

TAGS = ["wcag2a", "wcag2aa", "wcag21a", "wcag21aa", "wcag22aa", "best-practice"]
PAGINAS = ("/trade-documents/", "/es/documentos-comercio/")
PUERTO = 4601


class Q(SimpleHTTPRequestHandler):
    def log_message(self, *a):
        pass

    def guess_type(self, path):
        return "text/javascript" if str(path).endswith(".js") else super().guess_type(path)


def usd(x):
    return int(round(x))


def main():
    s = ThreadingHTTPServer(("127.0.0.1", PUERTO), functools.partial(Q, directory=str(ROOT / "site")))
    threading.Thread(target=s.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{PUERTO}"
    out = {"axe": {}}
    axe = Axe()
    shots = ROOT / "docs" / "capturas"
    shots.mkdir(parents=True, exist_ok=True)
    errores = []
    with sync_playwright() as p:
        b = p.chromium.launch()
        for scheme in ("light", "dark"):
            ctx = b.new_context(color_scheme=scheme, viewport={"width": 1280, "height": 900})
            pg = ctx.new_page()
            for path in PAGINAS:
                pg.goto(base + path)
                pg.evaluate("document.querySelectorAll('details').forEach(d => d.open = true)")
                v = axe.run(pg, options={"runOnly": {"type": "tag", "values": TAGS}}).response["violations"]
                out["axe"][f"{path} {scheme}"] = [{"id": x["id"], "n": len(x["nodes"]), "target": x["nodes"][0]["target"]} for x in v]
            pg.goto(base + PAGINAS[1])
            pg.screenshot(path=str(shots / f"pagina-{'oscuro' if scheme == 'dark' else 'claro'}.png"), full_page=(scheme == "light"))
            if scheme == "light":
                pg.screenshot(path=str(ROOT / "web" / "og.png"), clip={"x": 0, "y": 0, "width": 1200, "height": 630})
            ctx.close()
        ctx = b.new_context(viewport={"width": 1280, "height": 900})
        pg = ctx.new_page()
        pg.on("pageerror", lambda e: errores.append(str(e)))
        pg.on("console", lambda m: errores.append(m.text) if m.type == "error" else None)
        pg.goto(base + PAGINAS[1])
        inicial = pg.inner_text("#o-neto")
        pg.fill("#i-documentos_mes", "2000")
        pg.fill("#i-minutos_documento", "8")
        pg.fill("#i-costo_error", "40")
        final = {k: pg.inner_text(f"#{k}") for k in ("o-mano", "o-costo", "o-neto", "o-piloto")}
        py = calcular(documentos_mes=2000, minutos_documento=8, costo_error=40)
        pg.locator("#roi").scroll_into_view_if_needed()
        pg.screenshot(path=str(shots / "calculadora.png"))
        casillas = pg.locator(".casilla").count()
        archivos = {}
        for f, *_ in DOCS:
            r = pg.request.get(f"{base}/docs/{f}")
            archivos[f] = r.status == 200 and len(r.body()) > 300
        ctx.close()
        m = b.new_context(viewport={"width": 390, "height": 844}, color_scheme="dark")
        pg = m.new_page()
        for path in PAGINAS:
            pg.goto(base + path)
            out[f"movil_sin_scroll_horizontal {path}"] = pg.evaluate("document.documentElement.scrollWidth <= innerWidth")
        pg.goto(base + PAGINAS[1])
        pg.screenshot(path=str(shots / "movil-oscuro.png"))
        b.close()
    s.shutdown()
    out["axe_total"] = sum(sum(x["n"] for x in v) for v in out["axe"].values())
    pruebas = subprocess.run([sys.executable, "-X", "utf8", "-m", "unittest", "discover", "-s", "tests", "-t", ".", "-v"], cwd=ROOT, capture_output=True, text=True)
    n = re.search(r"Ran (\d+) tests", pruebas.stderr)
    num = lambda t: int(re.sub(r"\D", "", t) or 0)
    res = {"fecha": "2026-12-02", "calculadora": {"inicial_neto": inicial, "caso": "2.000 documentos, 8 min, US$40 por error", "pagina": final, "python": py},
           "casillas_p7": casillas, "documentos": archivos, "axe_violaciones_total": out["axe_total"], "paginas_x_modos": len(out["axe"]), "errores_js": errores,
           "movil_sin_scroll_horizontal": all(v for k, v in out.items() if k.startswith("movil_")),
           "pruebas": {"ejecutadas": int(n.group(1)) if n else 0, "ok": pruebas.returncode == 0, "saltadas": pruebas.stderr.count("skipped")}}
    res["criterios"] = {
        "calculadora_igual_que_python": num(final["o-mano"]) == usd(py["ahorro_mano"]) and num(final["o-costo"]) == usd(py["costo_servicio"]) and num(final["o-neto"]) == usd(py["neto_mes"]),
        "calculadora_reacciona": inicial != final["o-neto"], "seis_casillas_p7": casillas == 6, "documentos_servidos": all(archivos.values()),
        "axe_0": out["axe_total"] == 0, "movil_ok": res["movil_sin_scroll_horizontal"], "sin_errores_js": not errores, "pruebas_ok": res["pruebas"]["ok"]}
    (ROOT / "verificacion" / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    (ROOT / "verificacion" / "sitio.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))
    print("axe:", {k: v for k, v in out["axe"].items() if v})


if __name__ == "__main__":
    main()
