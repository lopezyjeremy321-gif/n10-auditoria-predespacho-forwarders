"""Pruebas de N10: contraste, calculadora de ROI (Python = JS con node), cifras de P7 en la página iguales a su pipeline,
página sin estilos ni scripts en línea (CSP), palabras prohibidas y correos privados."""
import json
import re
import shutil
import subprocess
import unittest
from pathlib import Path

from calculadora.roi import POR_DEFECTO, calcular

ROOT = Path(__file__).resolve().parent.parent


def _lum(h):
    h = h.lstrip("#")
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def ratio(a, b):
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


PARES = {"texto": ("#161a22", "#f5f6f8"), "texto tarjeta": ("#161a22", "#ffffff"), "apagado": ("#4d5361", "#f5f6f8"), "apagado tarjeta": ("#4d5361", "#ffffff"), "acento": ("#0b6e4f", "#ffffff"),
         "peligro": ("#9e1f1f", "#ffffff"), "enlace": ("#2f4f8f", "#f5f6f8"), "enlace tarjeta": ("#2f4f8f", "#ffffff"), "héroe": ("#f4f1e8", "#14213d"), "héroe apagado": ("#c3cbe0", "#14213d"),
         "botón": ("#14213d", "#f5b942"), "casilla": ("#14213d", "#fbf7ee"), "casilla número": ("#9e1f1f", "#fbf7ee"), "casilla texto": ("#3d4454", "#fbf7ee"), "casilla enlace": ("#2f4f8f", "#fbf7ee"),
         "oscuro texto": ("#eceae4", "#0b0f17"), "oscuro tarjeta": ("#eceae4", "#121826"), "oscuro apagado": ("#c2c8d6", "#121826"), "oscuro acento": ("#6fd9b0", "#121826"),
         "oscuro peligro": ("#ff9d9d", "#121826"), "oscuro enlace": ("#a9c3ff", "#0b0f17"), "oscuro enlace tarjeta": ("#a9c3ff", "#121826"), "oscuro héroe": ("#f4f1e8", "#080c14"),
         "oscuro héroe apagado": ("#c3cbe0", "#080c14")}
PROHIBIDAS = re.compile(r"\b(certificad[oa]s?|garantizad[oa]s?|certified|guaranteed)\b", re.I)
PRIVADOS = ("luisfeliz073", "lopezyjeremy321@gmail")


class Contraste(unittest.TestCase):
    def test_tokens(self):
        malos = {k: round(ratio(a, b), 2) for k, (a, b) in PARES.items() if ratio(a, b) < 4.5}
        self.assertFalse(malos, malos)


class Roi(unittest.TestCase):
    CASOS = [{}, {"documentos_mes": 2000}, {"documentos_mes": 50, "mensualidad": 500}, {"minutos_documento": 0}, {"reduccion_pct": 150, "deteccion_pct": -10},
             {"documentos_mes": 1234, "minutos_documento": 7.5, "costo_hora": 22.5, "precio_documento": 0.1, "costo_error": 0}, {"documentos_mes": "abc"}, {"piloto": 3000, "documentos_mes": 300}]

    def test_js_igual_que_python(self):
        node = shutil.which("node")
        if not node:
            self.skipTest("node no instalado")
        js = (f"const R=require({json.dumps(str(ROOT / 'web' / 'roi.js'))});const b={json.dumps(POR_DEFECTO)};"
              f"console.log(JSON.stringify({json.dumps(self.CASOS)}.map(k=>R.calcular(b,k))))")
        out = json.loads(subprocess.run([node, "-"], input=js, capture_output=True, text=True, check=True, encoding="utf-8").stdout)
        py = []
        for k in self.CASOS:
            k2 = {x: (0 if isinstance(v, str) else v) for x, v in k.items()}
            py.append(calcular(**k2))
        self.assertEqual(out, py)

    def test_formula(self):
        r = calcular()
        self.assertEqual(r["horas_actuales"], 80.0)          # 800 docs x 6 min
        self.assertEqual(r["horas_ahorradas"], 48.0)         # 60 %
        self.assertEqual(r["ahorro_mano"], 864.0)            # 48 h x 18
        self.assertEqual(r["errores_mes"], 64.0)             # 8 %
        self.assertEqual(r["errores_detectados"], 51.2)      # 80 %
        self.assertEqual(r["ahorro_errores"], 0.0)           # costo por error 0 por defecto
        self.assertEqual(calcular(costo_error=50)["ahorro_errores"], 2560.0)
        self.assertEqual(r["costo_servicio"], 540.0)         # 800 x 0,30 + 300
        self.assertEqual(r["neto_mes"], 324.0)
        self.assertEqual(r["meses_recuperar_piloto"], 6.17)
        self.assertIsNone(calcular(documentos_mes=10, costo_error=0)["meses_recuperar_piloto"])


class Pagina(unittest.TestCase):
    def setUp(self):
        if not (ROOT / "site" / "trade-documents" / "index.html").exists():
            self.skipTest("falta build_site")

    def test_cifras_p7(self):
        p7 = json.loads((ROOT / "datos" / "p7.json").read_text(encoding="utf-8"))
        en = (ROOT / "site" / "trade-documents" / "index.html").read_text(encoding="utf-8")
        es = (ROOT / "site" / "es" / "documentos-comercio" / "index.html").read_text(encoding="utf-8")
        for v in (p7["extraccion_eval"]["limpio"]["precision"], p7["extraccion_eval"]["escaneado"]["precision"], p7["deteccion"]["escaneado"]["eval"]["pct"]):
            self.assertIn(f"<b>{v:g} %</b>", en)
            self.assertIn(f"<b>{f'{v:g}'.replace('.', ',')} %</b>", es)

    def test_sin_inline(self):
        for h in (ROOT / "site").rglob("*.html"):
            t = h.read_text(encoding="utf-8")
            self.assertNotIn("style=", t, h)
            for m in re.finditer(r"<script([^>]*)>", t):
                self.assertTrue("src=" in m.group(1) or "application/json" in m.group(1) or "application/ld+json" in m.group(1), (h, m.group(0)))


class Textos(unittest.TestCase):
    def archivos(self):
        for base in ("negocio", "web", "scripts", "calculadora"):
            for p in (ROOT / base).rglob("*"):
                if p.suffix in (".md", ".csv", ".py", ".js", ".html", ".css"):
                    yield p
        yield from (ROOT / x for x in ("README.md", "README.en.md", "AGENTS.md", "DECISIONES.md", "PENDIENTES.md") if (ROOT / x).exists())
        if (ROOT / "site").exists():
            yield from (ROOT / "site").rglob("*.html")

    def test_sin_palabras_prohibidas(self):
        malos = [(p.name, m.group(0)) for p in self.archivos() for m in PROHIBIDAS.finditer(p.read_text(encoding="utf-8"))]
        self.assertFalse(malos, malos)

    def test_sin_correos_privados(self):
        for p in self.archivos():
            t = p.read_text(encoding="utf-8").lower()
            for x in PRIVADOS:
                self.assertNotIn(x, t, p.name)


if __name__ == "__main__":
    unittest.main()
