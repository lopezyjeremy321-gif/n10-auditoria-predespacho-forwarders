# DECISIONES · N10

| Fecha | Decisión | Por qué |
|---|---|---|
| 2026-12-02 | Producto = **«Auditoría pre-despacho con aprobación humana»** (PP7 + PP20), no «IDP genérico». Slug `n10-auditoria-predespacho-forwarders`. | Lista auditada: N10 «Auditoría pre-despacho para forwarders y agentes aduanales», AJUSTADO (fusión), prueba P7. |
| 2026-12-02 | **Solo se vende con un agente aduanal socio; oleada 3.** El primer paso comercial es buscar al socio (LLUSCBA, FCBF), no vender. | Ajuste de la lista auditada (observación de Muse aceptada). Está en la página, el plan de piloto, la prospección y el CRM (etapas `socio_*`). |
| 2026-12-02 | Piloto **US$1.500-3.000** (30 días), implementación US$3.000-10.000, uso US$0,10-0,50 por documento, soporte mensual. **[inferencia]** | Rangos del prompt y de la lista auditada; no hay precios públicos por documento. **Jeremy debe aprobarlo.** |
| 2026-12-02 | Calculadora de ROI con valores por defecto **[inferencia]**: 800 documentos/mes, 6 min por documento, US$18/h, 60 % de reducción, 80 % de detección, US$0,30 por documento, US$300/mes, piloto US$2.000. **Costo por error = 0 por defecto.** | Solo la tasa de error del 8 % viene de una fuente (FreightWaves, citada en el prompt). Con costo por error 0 la calculadora no infla el ahorro; el cliente pone su costo real. **Jeremy debe aprobar los valores.** |
| 2026-12-02 | Pago 50 % al firmar y 50 % al entregar el informe del piloto. **[inferencia]** | Propuesta mía. **Jeremy debe aprobarlo.** |
| 2026-12-02 | Reparto o referidos con el agente aduanal socio: «a negociar». **[inferencia]** | No hay datos; no se inventa un porcentaje. |
| 2026-12-02 | Las cifras de la cabecera se leen de `../pp07-auditoria-predespacho/verificacion/pipeline.json` (copia versionada en `datos/p7.json`); un test comprueba que la página muestra las mismas. | Nada de cifras escritas a mano que se desactualicen. |
| 2026-12-02 | Asociaciones: solo las que se abrieron en su sitio oficial el 2026-12-02 (NCBFAA, FCBF, HCBFFA, LLUSCBA, ADOZONA, NASBITE). CAAAREM no se enlaza (su sitio dio error de TLS) y la asociación dominicana de agentes de aduanas no se cita (sin sitio oficial encontrado). | Regla del brief: no inventar. La de Laredo se llama LLUSCBA, no LLCBA. |
| 2026-12-02 | Multas: art. 178 de la Ley Aduanera, 130-150 % de las contribuciones omitidas, citado como **fuente secundaria** (sdv.com.mx); nunca «hasta 300 %». | La página oficial (diputados.gob.mx) no cargó; el prompt prohíbe el 300 %. |
| 2026-12-02 | Caso «días de facturación de 9 a 3» marcado como cifra de proveedor no verificada; tamaño de mercado IDP no se usa. | El prompt los marca como poco fiables. |
| 2026-12-02 | `CRM.csv` empieza vacío. | No se inventan prospectos; se llena desde directorios públicos con OK de Jeremy. |
| 2026-12-02 | Fuentes: Literata 700, Rethink Sans 400/700, Kode Mono 400 (OFL-1.1, Fontsource 5 vía jsDelivr). | Combinación no usada en otros proyectos. |
| 2026-12-02 | Verificación con el Python de `n02-accesibilidad-ecommerce/.venv` (playwright + axe), puerto 4601. | Lo indica el brief; no hace falta otro entorno. |
