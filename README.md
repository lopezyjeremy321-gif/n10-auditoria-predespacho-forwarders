# N10 · Auditoría pre-despacho para forwarders y agentes aduanales

> **¿Lo quieres hecho en tu negocio?** Este repositorio es la demo de un servicio de Jeiperd Solutions:
> [Todos los servicios](https://jeiperd-servicios.vercel.app/es/todos-los-servicios/) · [English](https://jeiperd-servicios.vercel.app/all-services/)

Negocio de Jeremy López (Jeiperd Solutions) sobre la prueba técnica **P7** ([demo](https://pp07-auditoria-predespacho.vercel.app/es/) · [código](https://github.com/lopezyjeremy321-gif/pp07-auditoria-predespacho)): leer y cruzar factura comercial, lista de empaque, conocimiento de embarque y certificación T-MEC antes de que el agente aduanal firme, con cada dato dudoso revisado por una persona. **No certifica origen, no clasifica, no sustituye al agente aduanal.**

Página: https://n10-auditoria-predespacho-forwarders.vercel.app/es/documentos-comercio/ · English: https://n10-auditoria-predespacho-forwarders.vercel.app/trade-documents/

> **Ajuste de la lista auditada:** oleada 3 y **solo se vende con un agente aduanal socio**. Piloto US$1.500-3.000 **[inferencia: Jeremy debe aprobarlo]**.

![Página](docs/capturas/pagina-claro.png)

## Qué hay
| Pieza | Archivo |
|---|---|
| Página EN/ES con las cifras reales de P7 en la cabecera (99,6 % limpios, 96,9 % escaneados, 98,9 % de errores sembrados detectados en escaneados, 100 % de campos dudosos a revisión) | `scripts/build_site.py` |
| Calculadora de ROI (Python = JS, con test) | `calculadora/roi.py`, `web/roi.js` |
| Paquete de piloto: plan con métricas de éxito, acuerdo de confidencialidad y tratamiento de datos, plantilla de informe final | `negocio/piloto/` |
| Arquitectura de despliegue por cliente (aislamiento, cifrado, retención y borrado, ubicación) | `negocio/ARQUITECTURA-POR-CLIENTE.md` |
| Guion de descubrimiento | `negocio/GUION-DESCUBRIMIENTO.md` |
| Propuesta de alianza con un agente aduanal | `negocio/ALIANZA-AGENTE-ADUANAL.md` |
| Prospección en borrador (Miami, Houston, Laredo, Santo Domingo, México) y textos de Upwork/Contra | `negocio/PROSPECCION.md`, `negocio/TEXTOS-PLATAFORMAS.md` |
| Asociaciones verificadas en sus sitios (NCBFAA, FCBF, HCBFFA, LLUSCBA, ADOZONA, NASBITE) | `negocio/ASOCIACIONES.md` |
| CRM (vacío, sin prospectos inventados) y KPI: 2 pilotos pagados a 90 días; archivar a los 120 si no hay ninguno | `negocio/CRM.csv`, `negocio/METRICAS.md` |

## Verificación (`verificacion/resultados.json`)
axe **0 violaciones** (EN y ES, claro y oscuro); móvil 390 px sin scroll horizontal; calculadora usada en el navegador e igual a Python; 6 casillas con las cifras de P7; documentos servidos; 7 pruebas.

## Cómo correrlo
```
python scripts/build_site.py          # lee ../pp07-auditoria-predespacho/verificacion/pipeline.json si está al lado
python -m unittest discover -s tests -t .
python scripts/verify_site.py         # playwright + axe
```

Nada se envía, publica ni firma sin la aprobación de Jeremy: ver [PENDIENTES](PENDIENTES.md) y [DECISIONES](DECISIONES.md).

Autor: Jeremy López · Jeiperd Solutions · English: [README.en.md](README.en.md) · Licencia MIT
