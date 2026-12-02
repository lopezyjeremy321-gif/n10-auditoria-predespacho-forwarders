# AGENTS.md · N10 Auditoría pre-despacho para forwarders y agentes aduanales

Negocio sobre la prueba técnica P7 (`pp07-auditoria-predespacho`). **Oleada 3; solo con un agente aduanal socio.**

| Qué | Dónde / comando |
|---|---|
| Calculadora de ROI (fuente única; `web/roi.js` repite la fórmula y un test compara con node) | `calculadora/roi.py` |
| Página /trade-documents/ y /es/documentos-comercio/ | `python scripts/build_site.py` → `site/` (Vercel `n10-auditoria-predespacho-forwarders`, Root Directory `site`). Lee las cifras de P7 de `../pp07-auditoria-predespacho/verificacion/pipeline.json` (o de `datos/p7.json`) |
| Verificación | `python scripts/verify_site.py` → `verificacion/resultados.json` (puerto 4601) |
| Pruebas | `python -m unittest discover -s tests -t .` |
| Negocio: piloto, arquitectura, guion, prospección, asociaciones, alianza, CRM | `negocio/` |

Python: `D:\ClaudeBrain\proyectos\n02-accesibilidad-ecommerce\.venv\Scripts\python.exe` con `PLAYWRIGHT_BROWSERS_PATH=D:/ClaudeBrain/cache/ms-playwright`.

## Reglas
- **Prohibido sin aprobación de Jeremy:** enviar, publicar, firmar, recibir documentos reales sin contrato.
- No prometer cumplimiento, cero multas ni resultados ante la aduana. No decir que se certifica origen o se clasifica.
- No citar «hasta 300 %». Las cifras de mercado solo con fuente abierta.
- Si cambian las cifras de P7, volver a correr `build_site.py`: el test `test_cifras_p7` lo comprueba.
