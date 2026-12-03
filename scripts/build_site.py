"""Genera site/: /trade-documents/ (EN, también en /) y /es/documentos-comercio/ (ES, también en /es/), con la cabecera
«formulario» que muestra las cifras REALES de la prueba P7 (leídas de su verificacion/pipeline.json; copia en datos/p7.json),
cómo funciona, seguridad, piloto, precios, calculadora de ROI, asociaciones verificadas y documentos.
Uso: python scripts/build_site.py"""
from __future__ import annotations

import html
import json
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from calculadora.roi import POR_DEFECTO, calcular  # noqa: E402

SITE = ROOT / "site"
URL = "https://n10-auditoria-predespacho-forwarders.vercel.app"
REPO = "https://github.com/lopezyjeremy321-gif/n10-auditoria-predespacho-forwarders"
P7 = "https://pp07-auditoria-predespacho.vercel.app"
MAIL = "jeremy@jeiperdservices.com"
CAL = "https://cal.com/viralclip-studio/15min"
E = html.escape
P7_LOCAL = ROOT.parent / "pp07-auditoria-predespacho" / "verificacion" / "pipeline.json"
P7_COPIA = ROOT / "datos" / "p7.json"


def cifras_p7() -> dict:
    """Cifras de P7: del repo hermano si está al lado (y se refresca la copia), si no de la copia versionada."""
    if P7_LOCAL.exists():
        r = json.loads(P7_LOCAL.read_text(encoding="utf-8"))
        P7_COPIA.parent.mkdir(exist_ok=True)
        P7_COPIA.write_text(json.dumps(r, ensure_ascii=False, indent=1), encoding="utf-8")
    r = json.loads(P7_COPIA.read_text(encoding="utf-8"))
    ex, de = r["extraccion_eval"], r["deteccion"]
    return {"juegos": r["juegos"], "limpio": ex["limpio"]["precision"], "escaneado": ex["escaneado"]["precision"],
            "det_limpio": de["limpio"]["eval"]["pct"], "det_escaneado": de["escaneado"]["eval"]["pct"], "revision": r["revision"]["pct_enviados_a_revision"],
            "silenciosos": ex["escaneado"]["errores_silenciosos_pct"], "fp": de["escaneado"]["fp_juegos_limpios_pct"], "umbral": r["umbral_confianza_calibrado"]}


DOCS = [("piloto/PLAN-PILOTO.md", "30-day pilot plan and success metrics", "Plan de piloto de 30 días y métricas de éxito"),
        ("piloto/ACUERDO-CONFIDENCIALIDAD-Y-DATOS.md", "Confidentiality and data processing agreement (draft)", "Acuerdo de confidencialidad y tratamiento de datos (borrador)"),
        ("piloto/INFORME-FINAL-PLANTILLA.md", "Final pilot report template", "Plantilla del informe final del piloto"),
        ("ARQUITECTURA-POR-CLIENTE.md", "Per-client deployment architecture", "Arquitectura de despliegue por cliente"),
        ("ALIANZA-AGENTE-ADUANAL.md", "Customs broker partnership proposal", "Propuesta de alianza con un agente aduanal"),
        ("GUION-DESCUBRIMIENTO.md", "Discovery interview script", "Guion de entrevista de descubrimiento")]
ASOC = [("NCBFAA", "https://www.ncbfaa.org/", "U.S. national association of customs brokers and forwarders", "Asociación nacional de agentes aduanales y forwarders de EE. UU."),
        ("FCBF", "https://fcbf.com/", "Florida Customs Brokers & Forwarders Association", "Agentes aduanales y forwarders de Florida"),
        ("HCBFFA", "https://hcbffa.org/", "Houston Customs Brokers & Freight Forwarders Association", "Agentes aduanales y forwarders de Houston"),
        ("LLUSCBA", "https://www.lluscba.org/", "Laredo Licensed U.S. Customs Brokers Association", "Agentes aduanales licenciados de Laredo, TX"),
        ("ADOZONA", "https://adozona.org/", "Dominican Association of Free Zones", "Asociación Dominicana de Zonas Francas")]

T = {
    "en": {"path": "/trade-documents/", "other": "/es/documentos-comercio/", "ol": "Español", "title": "Pre-clearance document audit for forwarders and customs brokers",
           "desc": "Commercial invoice, packing list, bill of lading and USMCA certification cross-checked before your broker files. English and Spanish, digital or scanned, every doubtful field reviewed by a person.",
           "skip": "Skip to content", "tag": "N10 · Pre-clearance audit", "form": "Proof P7 · 150 fictitious shipments · measured",
           "h1": "Catch the mismatches between invoice, packing list and B/L before your broker signs.",
           "hero": "I read your shipment documents in English or Spanish, PDF or scan, cross-check them against each other and the USMCA minimum data elements, and send every mismatch or doubtful field to a person. I don't classify or certify origin: your licensed customs broker does.",
           "cta": "Run your numbers", "cta2": "Book 15 minutes",
           "boxes": [("juegos", "document sets", "{v}"), ("limpio", "field accuracy, digital", "{v} %"), ("escaneado", "field accuracy, scanned", "{v} %"),
                     ("det_escaneado", "seeded errors caught (scans)", "{v} %"), ("revision", "low-confidence fields sent to review", "{v} %"), ("silenciosos", "scanned fields wrong but auto-accepted", "{v} %")],
           "form_n": "Numbers from the public P7 demo (evaluation sets, fictitious data). Your pilot measures them on your documents.",
           "prob_h": "The problem", "prob": ["About 8% of shipping documents contain errors (FreightWaves).", "Someone on your team retypes and compares the same data across three or four documents, in two languages, often from blurry scans.",
                                             "A mismatch found at the border means delays, storage, corrections and, in Mexico, fines that Customs Law art. 178 sets at 130-150% of the omitted taxes (secondary source; confirm your case with your broker).",
                                             "Vendor case: billing days dropped from 9 to 3 with document automation (Hyperscience) [vendor figure, not independently verified]."],
           "how_h": "How it works", "how": ["Extraction: OCR (Tesseract, runs locally) and a per-document schema; every field gets a confidence score.",
                                             "Reconciliation: quantities, weights, packages, values, currency, parties, descriptions and HS codes across invoice, packing list, B/L and USMCA certification, with tolerances your broker sets.",
                                             "USMCA check: the 9 minimum data elements (Annex 5-A) and the blanket period. Flags gaps; never certifies.",
                                             "Human review: a risk-ordered queue; approve, correct or escalate; every decision logged (who, when, previous value). Export to CSV, JSON or a flat file for your broker's system."],
           "socio_h": "Only with a partner customs broker", "socio": "I only run pilots together with a licensed customs broker who sets the tolerances, reviews the exceptions and keeps the signature. If you don't have one in the loop, we start there.",
           "seg_h": "Data security", "seg": ["One isolated environment per client: yours (preferred) or a dedicated VM in the region you choose.", "OCR and extraction run locally; no cloud AI service unless named in the agreement.",
                                             "Encrypted in transit and at rest, named accounts, a log of every change.", "Pilot documents deleted within 10 days of the final report, with written confirmation."],
           "pil_h": "30-day pilot", "pil": "100-300 of your past shipments, success metrics agreed and signed on day 0 (field accuracy for digital and scanned, mismatches caught, low-confidence fields reviewed, time saved), and a final report with the real numbers, including the ones that miss.",
           "price_h": "Prices", "prices": [("Pilot · 30 days", "US$1,500-3,000"), ("Implementation", "US$3,000-10,000"), ("Usage", "US$0.10-0.50 per document or a monthly volume plan"), ("Support", "monthly")],
           "price_n": "Opening prices to be validated with the first clients.",
           "roi_h": "Does it pay off for you?", "roi_p": "Change the numbers. Defaults are estimates except the 8% error rate (FreightWaves); the cost per error starts at 0 so the default only counts labor. Nothing is sent.",
           "f": {"documentos_mes": "Documents per month", "minutos_documento": "Minutes to type and check one document", "costo_hora": "Loaded cost per hour (USD)",
                 "reduccion_pct": "Share of that time no longer done by hand (%)", "tasa_error_pct": "Documents with an error (%)", "deteccion_pct": "Share of those errors flagged before filing (%)",
                 "costo_error": "Average cost of an error that reaches Customs (USD)", "precio_documento": "Price per document (USD)", "mensualidad": "Monthly support (USD)", "piloto": "Pilot price (USD)"},
           "o": {"o-horas": "Hours saved / hours today per month", "o-mano": "Labor saved per month", "o-errores": "Errors flagged / errors per month", "o-ahorro-err": "Error cost avoided per month",
                 "o-costo": "Service cost per month", "o-neto": "Net per month", "o-piloto": "Pilot pays back in"},
           "txt": {"meses": "{m} months", "no_recupera": "does not pay back with these numbers"},
           "who_h": "Who it is for", "who": "Mid-size forwarders and customs brokers in Miami, Houston and Laredo; exporters in Mexico and Dominican free zones; anyone handling mixed English/Spanish shipment documents.",
           "asoc_h": "Industry associations (verified public sites)", "asoc_n": "Listed for market context. No affiliation.",
           "docs_h": "Pilot package and documents", "faq_h": "Questions",
           "faq": [("Do you replace my customs broker?", "No. The system flags discrepancies; the broker decides, classifies and signs."),
                   ("Do you certify USMCA origin?", "No. It checks that the certification has the minimum data elements and matches the invoice. A separate demo module evaluates example origin rules, always to be confirmed by a broker."),
                   ("What happens to our documents?", "They stay in an isolated environment, are encrypted, and are deleted at the end of the pilot with written confirmation."),
                   ("Does it use AI?", "The demo uses local OCR plus deterministic rules, no language model. If a client wants a model for unusual layouts, it is named in the agreement and its output still goes through the same review queue.")],
           "foot": "Jeremy López · Jeiperd Solutions · Dominican Republic (UTC-4)", "proof": "See the P7 demo"},
    "es": {"path": "/es/documentos-comercio/", "other": "/trade-documents/", "ol": "English", "title": "Auditoría pre-despacho de documentos para forwarders y agentes aduanales",
           "desc": "Factura comercial, lista de empaque, conocimiento de embarque y certificación T-MEC cruzados antes de que su agente aduanal firme. Español e inglés, digitales o escaneados, cada dato dudoso revisado por una persona.",
           "skip": "Saltar al contenido", "tag": "N10 · Auditoría pre-despacho", "form": "Prueba P7 · 150 embarques ficticios · medido",
           "h1": "Encuentre las diferencias entre factura, lista de empaque y conocimiento de embarque antes de que su agente aduanal firme.",
           "hero": "Leo los documentos de sus embarques en español o inglés, en PDF o escaneados, los cruzo entre sí y con los elementos mínimos del T-MEC, y mando cada discrepancia o dato dudoso a una persona. No clasifico ni certifico origen: eso lo hace su agente aduanal licenciado.",
           "cta": "Haga sus números", "cta2": "Agendar 15 minutos",
           "boxes": [("juegos", "juegos de documentos", "{v}"), ("limpio", "precisión por campo, digitales", "{v} %"), ("escaneado", "precisión por campo, escaneados", "{v} %"),
                     ("det_escaneado", "errores sembrados detectados (escaneados)", "{v} %"), ("revision", "campos de baja confianza enviados a revisión", "{v} %"), ("silenciosos", "campos escaneados mal leídos y aceptados solos", "{v} %")],
           "form_n": "Cifras de la demo pública P7 (juegos de evaluación, datos ficticios). Su piloto las mide con sus documentos.",
           "prob_h": "El problema", "prob": ["Cerca del 8 % de los documentos de envío tiene errores (FreightWaves).", "Alguien de su equipo vuelve a teclear y comparar los mismos datos en tres o cuatro documentos, en dos idiomas, a menudo desde escaneos borrosos.",
                                             "Una diferencia descubierta en la frontera significa demoras, almacenaje, correcciones y, en México, multas que el art. 178 de la Ley Aduanera fija en 130-150 % de las contribuciones omitidas (fuente secundaria; confirme su caso con su agente aduanal).",
                                             "Caso de proveedor: los días de facturación bajaron de 9 a 3 con automatización documental (Hyperscience) [cifra del proveedor, no verificada de forma independiente]."],
           "how_h": "Cómo funciona", "how": ["Extracción: OCR (Tesseract, corre en local) y un esquema por tipo de documento; cada campo lleva su confianza.",
                                              "Conciliación: cantidades, pesos, bultos, valores, moneda, partes, descripciones y fracciones entre factura, lista de empaque, B/L y certificación T-MEC, con las tolerancias que fija su agente aduanal.",
                                              "Revisión T-MEC: los 9 elementos mínimos (Anexo 5-A) y el periodo general. Marca lo que falta; nunca certifica.",
                                              "Revisión humana: cola ordenada por riesgo; aprobar, corregir o escalar; cada decisión registrada (quién, cuándo, valor anterior). Exportación a CSV, JSON o archivo plano para el sistema de su agente."],
           "socio_h": "Solo con un agente aduanal socio", "socio": "Solo hago pilotos junto con un agente aduanal licenciado que fija las tolerancias, revisa las excepciones y conserva la firma. Si no tiene uno en el proceso, empezamos por ahí.",
           "seg_h": "Seguridad de los datos", "seg": ["Un entorno aislado por cliente: el suyo (preferente) o una VM dedicada en la región que elija.", "El OCR y la extracción corren en local; ningún servicio de IA en la nube salvo que se nombre en el acuerdo.",
                                                     "Cifrado en tránsito y en reposo, cuentas nominales y registro de cada cambio.", "Los documentos del piloto se borran a más tardar 10 días después del informe final, con constancia escrita."],
           "pil_h": "Piloto de 30 días", "pil": "Entre 100 y 300 embarques ya despachados, métricas de éxito acordadas y firmadas el día 0 (precisión por campo en digitales y escaneados, discrepancias detectadas, campos dudosos revisados, tiempo ahorrado) y un informe final con las cifras reales, también las que no se cumplan.",
           "price_h": "Precios", "prices": [("Piloto · 30 días", "US$1.500-3.000"), ("Implementación", "US$3.000-10.000"), ("Uso", "US$0,10-0,50 por documento o plan mensual por volumen"), ("Soporte", "mensual")],
           "price_n": "Precios de apertura, a validar con los primeros clientes.",
           "roi_h": "¿Le sale a cuenta?", "roi_p": "Cambie los números. Los valores por defecto son estimaciones, salvo la tasa de error del 8 % (FreightWaves); el costo por error empieza en 0, así que por defecto solo cuenta la mano de obra. No se envía nada.",
           "f": {"documentos_mes": "Documentos al mes", "minutos_documento": "Minutos para teclear y cotejar un documento", "costo_hora": "Costo por hora con cargas (USD)",
                 "reduccion_pct": "Parte de ese tiempo que deja de hacerse a mano (%)", "tasa_error_pct": "Documentos con algún error (%)", "deteccion_pct": "Parte de esos errores marcados antes de firmar (%)",
                 "costo_error": "Costo medio de un error que llega a la aduana (USD)", "precio_documento": "Precio por documento (USD)", "mensualidad": "Soporte mensual (USD)", "piloto": "Precio del piloto (USD)"},
           "o": {"o-horas": "Horas ahorradas / horas actuales al mes", "o-mano": "Mano de obra ahorrada al mes", "o-errores": "Errores marcados / errores al mes", "o-ahorro-err": "Costo de errores evitado al mes",
                 "o-costo": "Costo del servicio al mes", "o-neto": "Neto al mes", "o-piloto": "El piloto se recupera en"},
           "txt": {"meses": "{m} meses", "no_recupera": "no se recupera con estos números"},
           "who_h": "Para quién", "who": "Forwarders y agentes aduanales medianos de Miami, Houston y Laredo; exportadores de México y de zonas francas de RD; cualquiera que maneje documentos de embarque mezclados en español e inglés.",
           "asoc_h": "Asociaciones del sector (sitios públicos verificados)", "asoc_n": "Se listan como contexto de mercado. Sin afiliación.",
           "docs_h": "Paquete de piloto y documentos", "faq_h": "Preguntas",
           "faq": [("¿Sustituye a mi agente aduanal?", "No. El sistema marca discrepancias; el agente decide, clasifica y firma."),
                   ("¿Certifica el origen T-MEC?", "No. Revisa que la certificación tenga los elementos mínimos y cuadre con la factura. Un módulo aparte de la demo evalúa reglas de origen de ejemplo, siempre a confirmar por un agente."),
                   ("¿Qué pasa con nuestros documentos?", "Quedan en un entorno aislado y cifrado, y se borran al final del piloto con constancia escrita."),
                   ("¿Usa IA?", "La demo usa OCR local y reglas deterministas, sin modelo de lenguaje. Si un cliente quiere un modelo para formatos raros, se nombra en el acuerdo y su salida pasa por la misma cola de revisión.")],
           "foot": "Jeremy López · Jeiperd Solutions · República Dominicana (UTC-4)", "proof": "Ver la demo P7"},
}


def head(lang, title, desc, path):
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title><meta name="description" content="{E(desc)}"><link rel="canonical" href="{URL}{path}">
<meta property="og:title" content="{E(title)}"><meta property="og:description" content="{E(desc)}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#14213d"><link rel="icon" href="/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/site.css">"""


def fmt(v, es):
    return f"{v:g}".replace(".", ",") if es and isinstance(v, float) else str(v)


def page(lang: str) -> str:
    t, es = T[lang], lang == "es"
    c = cifras_p7()
    cajas = "".join(f'<div class="casilla"><span class="n">{i + 1}</span><b>{E(f.format(v=fmt(c[k], es)))}</b><span>{E(n)}</span></div>' for i, (k, n, f) in enumerate(t["boxes"]))
    campos = "".join(f'<label for="i-{k}">{E(t["f"][k])}</label><input id="i-{k}" name="{k}" type="number" min="0" step="any" value="{v}" inputmode="decimal">'
                     for k, v in POR_DEFECTO.items())
    salida = "".join(f'<div><dt>{E(n)}</dt><dd id="{k}">—</dd></div>' for k, n in t["o"].items())
    datos = {"base": POR_DEFECTO, "textos": t["txt"]}
    lista = lambda xs: "".join(f"<li>{E(x)}</li>" for x in xs)
    precios = "".join(f"<div class='plan'><h3>{E(a)}</h3><p><b>{E(b)}</b></p></div>" for a, b in t["prices"])
    asoc = "".join(f'<li><a href="{u}">{n}</a>: {E(en if not es else es_)}</li>' for n, u, en, es_ in ASOC)
    docs = "".join(f'<li><a href="/docs/{f}">{E(es_n if es else en_n)}</a></li>' for f, en_n, es_n in DOCS)
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in t["faq"])
    ld = {"@context": "https://schema.org", "@type": "Service", "name": t["title"], "description": t["desc"], "provider": {"@type": "Person", "name": "Jeremy López", "email": MAIL}}
    return head(lang, t["title"], t["desc"], t["path"]) + f"""<link rel="alternate" hreflang="en" href="{URL}/trade-documents/"><link rel="alternate" hreflang="es" href="{URL}/es/documentos-comercio/">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script></head>
<body><a class="skip" href="#main">{t["skip"]}</a>
<header class="hallmark"><div class="bar"><span class="tag">{t["tag"]}</span><a href="{t["other"]}" hreflang="{"es" if lang == "en" else "en"}" lang="{"es" if lang == "en" else "en"}">{t["ol"]}</a></div>
<div class="hero"><div><h1>{E(t["h1"])}</h1><p>{E(t["hero"])}</p><p class="acciones"><a class="cta" href="#roi-h">{t["cta"]}</a><a class="cta sec" href="{CAL}">{t["cta2"]}</a></p></div>
<div class="formulario" role="group" aria-labelledby="form-t"><p id="form-t" class="form-t">{E(t["form"])}</p><div class="casillas">{cajas}</div><p class="form-n">{E(t["form_n"])} <a href="{P7}{"/es/" if es else "/"}">{t["proof"]}</a></p></div></div></header>
<main id="main" class="wrap">
<section aria-labelledby="h-prob"><h2 id="h-prob">{t["prob_h"]}</h2><ul class="note">{lista(t["prob"])}</ul>
<p class="fuentes"><a href="https://www.freightwaves.com/news/how-shipping-document-automation-drives-profitability">FreightWaves</a> · <a href="https://sdv.com.mx/compendio/ley-aduanera/articulo-178/">{"Ley Aduanera art. 178 (fuente secundaria)" if es else "Mexican Customs Law art. 178 (secondary source)"}</a></p></section>
<section aria-labelledby="h-how"><h2 id="h-how">{t["how_h"]}</h2><ol class="pasos">{lista(t["how"])}</ol><p class="aviso"><strong>{E(t["socio_h"])}.</strong> {E(t["socio"])}</p></section>
<section aria-labelledby="h-seg"><h2 id="h-seg">{t["seg_h"]}</h2><ul class="note">{lista(t["seg"])}</ul></section>
<section aria-labelledby="h-pil"><h2 id="h-pil">{t["pil_h"]}</h2><p class="lead">{E(t["pil"])}</p></section>
<section aria-labelledby="h-price"><h2 id="h-price">{t["price_h"]}</h2><div class="planes">{precios}</div><p>{E(t["price_n"])}</p></section>
<section aria-labelledby="roi-h"><h2 id="roi-h">{t["roi_h"]}</h2><p class="lead">{E(t["roi_p"])}</p>
<div class="cfg"><form id="roi" class="form-cfg">{campos}</form><dl class="cfg-out" aria-live="polite">{salida}</dl></div>
<script type="application/json" id="datos-roi">{json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")}</script></section>
<section aria-labelledby="h-who"><h2 id="h-who">{t["who_h"]}</h2><p class="lead">{E(t["who"])}</p></section>
<section aria-labelledby="h-asoc"><h2 id="h-asoc">{t["asoc_h"]}</h2><ul>{asoc}</ul><p class="lead">{E(t["asoc_n"])}</p></section>
<section aria-labelledby="h-docs"><h2 id="h-docs">{t["docs_h"]}</h2><ul>{docs}</ul></section>
<section aria-labelledby="h-faq"><h2 id="h-faq">{t["faq_h"]}</h2>{faq}</section>
<section id="contacto" aria-labelledby="h-c"><h2 id="h-c">{"Contacto" if es else "Contact"}</h2><p><a href="mailto:{MAIL}">{MAIL}</a> · <a href="{CAL}">{t["cta2"]}</a></p></section>
</main><footer class="wrap"><p>{t["foot"]} · <a href="{REPO}">GitHub</a></p></footer><script src="/roi.js"></script></body></html>"""


def main():
    if SITE.exists():
        shutil.rmtree(SITE)
    for d in ("es/documentos-comercio", "trade-documents", "docs/piloto"):
        (SITE / d).mkdir(parents=True, exist_ok=True)
    shutil.copytree(ROOT / "web" / "fonts", SITE / "fonts")
    for f in ("site.css", "roi.js", "favicon.svg", "vercel.json"):
        shutil.copy(ROOT / "web" / f, SITE / f)
    if (ROOT / "web" / "og.png").exists():
        shutil.copy(ROOT / "web" / "og.png", SITE / "og.png")
    for f, *_ in DOCS:
        shutil.copy(ROOT / "negocio" / f, SITE / "docs" / f)
    for lang, rutas in (("en", ("", "trade-documents")), ("es", ("es", "es/documentos-comercio"))):
        for r in rutas:
            (SITE / r / "index.html").write_text(page(lang), encoding="utf-8")
    (SITE / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n", encoding="utf-8")
    (SITE / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
                                      + "".join(f"<url><loc>{URL}{p}</loc></url>" for p in ("/trade-documents/", "/es/documentos-comercio/")) + "</urlset>\n", encoding="utf-8")
    print("site/ listo:", sum(1 for _ in SITE.rglob("*") if _.is_file()), "archivos;", "ROI por defecto:", calcular())


if __name__ == "__main__":
    main()
    import seo  # SEO: og/twitter/JSON-LD que falten (scripts/seo.py)
    print("SEO completado en", seo.completar(ROOT), "páginas")
