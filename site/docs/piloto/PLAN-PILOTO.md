# Plan de piloto de 30 días · Auditoría pre-despacho con aprobación humana (BORRADOR)

> Borrador de Jeremy López (Jeiperd Solutions). Precios **[inferencia]**: Jeremy debe aprobarlos. No se firma ni se envía sin su OK.
> El piloto solo se ofrece **junto con un agente aduanal socio** que revisa las excepciones y conserva la firma. El servicio no certifica origen, no clasifica legalmente y no sustituye al agente aduanal licenciado.

## 1. Qué es
Durante 30 días el sistema lee los documentos de una muestra de embarques del cliente (factura comercial, lista de empaque, conocimiento de embarque y, si aplica, la certificación de origen T-MEC), los concilia entre sí y pone cada discrepancia o lectura dudosa en una cola de revisión. Una persona del cliente o del agente aduanal socio aprueba, corrige o escala cada caso. Nada se transmite a la aduana desde el sistema.

## 2. Requisitos antes de empezar
- [ ] Acuerdo de confidencialidad y tratamiento de datos firmado (`ACUERDO-CONFIDENCIALIDAD-Y-DATOS.md`).
- [ ] Agente aduanal socio identificado, con su conformidad por escrito para revisar excepciones.
- [ ] Muestra acordada: entre 100 y 300 juegos de documentos ya despachados (históricos), preferiblemente con la corrección final conocida.
- [ ] Canal de entrega seguro (carpeta cifrada del cliente o SFTP del entorno del cliente; nunca correo con adjuntos).
- [ ] Persona de contacto del cliente con 2 horas por semana.

## 3. Métricas de éxito (se acuerdan y se firman el día 0)
| Métrica | Cómo se mide | Meta propuesta (a acordar) |
|---|---|---|
| Precisión por campo | Campos extraídos iguales al valor final corregido / campos revisados, separada en documentos digitales y escaneados | Digitales ≥ 97 %, escaneados ≥ 90 % |
| Errores reales detectados | Discrepancias que el agente confirmó y el sistema marcó / discrepancias que el agente confirmó | ≥ 90 % |
| Campos dudosos a revisión | Campos con confianza baja que llegaron a la cola / campos con confianza baja | 100 % |
| Juegos sin intervención | Juegos sin excepciones ni campos dudosos / juegos procesados | Se mide; no hay meta el primer mes |
| Tiempo ahorrado | Minutos de digitación y cotejo antes (medidos en 20 juegos) vs. minutos de revisión en la cola | Se mide y se informa |
| Falsas alarmas | Excepciones que el agente marcó como no-error / excepciones | Se informa con ejemplos |

La prueba técnica pública (P7, datos 100 % ficticios) publica sus cifras reales, incluidas las que no llegan a la meta: https://pp07-auditoria-predespacho.vercel.app

## 4. Calendario
| Semana | Qué pasa |
|---|---|
| 0 | Firma del acuerdo, entrega de la muestra, configuración de tolerancias con el agente aduanal (pesos, valores, nombres de partes) |
| 1 | Plantillas de los 5 emisores más frecuentes del cliente; primera corrida sobre 50 juegos; calibración del umbral de confianza con esos 50 |
| 2-3 | Corrida sobre el resto de la muestra; revisión en la cola; medición de tiempos |
| 4 | Informe final (`INFORME-FINAL-PLANTILLA.md`), reunión de resultados y propuesta de implementación o cierre. Borrado de los documentos y constancia de borrado por escrito |

## 5. Precio del piloto **[inferencia]**
- US$1.500 (hasta 150 juegos, 1 tipo de ruta) a US$3.000 (hasta 300 juegos, rutas T-MEC con certificación).
- 50 % al firmar, 50 % al entregar el informe. Pago por Creem cuando Jeremy cree el producto.
- Si las metas firmadas no se cumplen, el informe lo dice con las cifras reales; no hay cifras maquilladas.

## 6. Qué NO incluye
- Clasificación arancelaria legal, dictamen o certificación de origen.
- Transmisión de pedimentos, entradas (CBP 7501) o DUA.
- Procesar documentos reales antes de tener el acuerdo firmado.
