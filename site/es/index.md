---
title: "Auditoría pre-despacho de documentos para forwarders"
description: "Factura, lista de empaque, B/L y T-MEC cruzados antes de que firme su agente aduanal, en español o inglés. Piloto desde US$1.500. Agende una llamada."
url: "https://n10-auditoria-predespacho-forwarders.vercel.app/es/documentos-comercio/"
lang: "es"
updated: "2026-12-04"
---

## El problema

- Cerca del 8 % de los documentos de envío tiene errores (FreightWaves).
- Alguien de su equipo vuelve a teclear y comparar los mismos datos en tres o cuatro documentos, en dos idiomas, a menudo desde escaneos borrosos.
- Una diferencia descubierta en la frontera significa demoras, almacenaje, correcciones y, en México, multas que el art. 178 de la Ley Aduanera fija en 130-150 % de las contribuciones omitidas (fuente secundaria; confirme su caso con su agente aduanal).

[FreightWaves](https://www.freightwaves.com/news/how-shipping-document-automation-drives-profitability) · [Ley Aduanera art. 178 (fuente secundaria)](https://sdv.com.mx/compendio/ley-aduanera/articulo-178/)

## Cómo funciona

- Extracción: OCR (Tesseract, corre en local) y un esquema por tipo de documento; cada campo lleva su confianza.
- Conciliación: cantidades, pesos, bultos, valores, moneda, partes, descripciones y fracciones entre factura, lista de empaque, B/L y certificación T-MEC, con las tolerancias que fija su agente aduanal.
- Revisión T-MEC: los 9 elementos mínimos (Anexo 5-A) y el periodo general. Marca lo que falta; nunca certifica.
- Revisión humana: cola ordenada por riesgo; aprobar, corregir o escalar; cada decisión registrada (quién, cuándo, valor anterior). Exportación a CSV, JSON o archivo plano para el sistema de su agente.

**Solo con un agente aduanal socio.** Solo hago pilotos junto con un agente aduanal licenciado que fija las tolerancias, revisa las excepciones y conserva la firma. Si no tiene uno en el proceso, empezamos por ahí.

## Seguridad de los datos

- Un entorno aislado por cliente: el suyo (preferente) o una VM dedicada en la región que elija.
- El OCR y la extracción corren en local; ningún servicio de IA en la nube salvo que se nombre en el acuerdo.
- Cifrado en tránsito y en reposo, cuentas nominales y registro de cada cambio.
- Los documentos del piloto se borran a más tardar 10 días después del informe final, con constancia escrita.

## Piloto de 30 días

Entre 100 y 300 embarques ya despachados, métricas de éxito acordadas y firmadas el día 0 (precisión por campo en digitales y escaneados, discrepancias detectadas, campos dudosos revisados, tiempo ahorrado) y un informe final con las cifras medidas, también las que no se cumplan.

## Precios

### Piloto · 30 días

**US$1.500-3.000**

### Implementación

**US$3.000-10.000**

### Uso

**US$0,10-0,50 por documento o plan mensual por volumen**

### Soporte

**mensual**

Precios de apertura, a validar con los primeros clientes.

## ¿Le sale a cuenta?

Cambie los números. Los valores por defecto son estimaciones, salvo la tasa de error del 8 % (FreightWaves); el costo por error empieza en 0, así que por defecto solo cuenta la mano de obra. No se envía nada.

Horas ahorradas / horas actuales al mes—

Mano de obra ahorrada al mes—

Errores marcados / errores al mes—

Costo de errores evitado al mes—

Costo del servicio al mes—

Neto al mes—

El piloto se recupera en—

## Para quién

Forwarders y agentes aduanales medianos de Miami, Houston y Laredo; exportadores de México y de zonas francas de RD; cualquiera que maneje documentos de embarque mezclados en español e inglés.

## Asociaciones del sector (sitios públicos verificados)

- [NCBFAA](https://www.ncbfaa.org/): Asociación nacional de agentes aduanales y forwarders de EE. UU.
- [FCBF](https://fcbf.com/): Agentes aduanales y forwarders de Florida
- [HCBFFA](https://hcbffa.org/): Agentes aduanales y forwarders de Houston
- [LLUSCBA](https://www.lluscba.org/): Agentes aduanales licenciados de Laredo, TX
- [ADOZONA](https://adozona.org/): Asociación Dominicana de Zonas Francas

Se listan como contexto de mercado. Sin afiliación.

## Paquete de piloto y documentos

- [Plan de piloto de 30 días y métricas de éxito](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/piloto/PLAN-PILOTO.md)
- [Acuerdo de confidencialidad y tratamiento de datos (borrador)](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/piloto/ACUERDO-CONFIDENCIALIDAD-Y-DATOS.md)
- [Plantilla del informe final del piloto](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/piloto/INFORME-FINAL-PLANTILLA.md)
- [Arquitectura de despliegue por cliente](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/ARQUITECTURA-POR-CLIENTE.md)
- [Propuesta de alianza con un agente aduanal](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/ALIANZA-AGENTE-ADUANAL.md)
- [Guion de entrevista de descubrimiento](https://n10-auditoria-predespacho-forwarders.vercel.app/docs/GUION-DESCUBRIMIENTO.md)

## Preguntas

### ¿Sustituye a mi agente aduanal?

No. El sistema marca discrepancias; el agente decide, clasifica y firma.

### ¿Certifica el origen T-MEC?

No. Revisa que la certificación tenga los elementos mínimos y cuadre con la factura. Un módulo aparte de la demo evalúa reglas de origen de ejemplo, siempre a confirmar por un agente.

### ¿Qué pasa con nuestros documentos?

Quedan en un entorno aislado y cifrado, y se borran al final del piloto con constancia escrita.

### ¿Usa IA?

La demo usa OCR local y reglas deterministas, sin modelo de lenguaje. Si un cliente quiere un modelo para formatos raros, se nombra en el acuerdo y su salida pasa por la misma cola de revisión.

### ¿Cuánto cuesta una auditoría pre-despacho de documentos de embarque para un forwarder o agente aduanal?

El piloto de 30 días cuesta US$1.500-3.000, la implementación US$3.000-10.000 y el uso US$0,10-0,50 por documento o un plan mensual por volumen, más soporte mensual. Son precios de apertura, a validar con los primeros clientes.

### ¿Qué incluye el piloto de 30 días de auditoría documental y cuántos embarques tengo que enviar?

El piloto usa entre 100 y 300 embarques ya despachados, con métricas de éxito acordadas y firmadas el día 0. Termina con un informe final con las cifras reales, también las que no se cumplan.

### ¿Qué datos se cruzan entre la factura comercial, la lista de empaque, el B/L y la documentación T-MEC?

Cantidades, pesos, bultos, valores, moneda, partes, descripciones y fracciones, con las tolerancias que fija su agente aduanal. En la documentación T-MEC se revisan además los 9 elementos mínimos y el periodo general.

### ¿La auditoría puede leer documentos de embarque escaneados en español y en inglés?

Sí, lee documentos en español o inglés, en PDF o escaneados. En la demo pública P7 con embarques ficticios, la precisión por campo fue de 99,6 % en digitales y 96,9 % en escaneados, y el 100 % de los campos de baja confianza fue a revisión humana.

### ¿Necesito un agente aduanal licenciado para empezar un piloto de auditoría pre-despacho?

Sí. Solo hago pilotos junto con un agente aduanal licenciado que fija las tolerancias, revisa las excepciones y conserva la firma; si no tiene uno en el proceso, empezamos por ahí.

### ¿Las discrepancias marcadas se pueden exportar al sistema de mi agente aduanal?

Sí. Tras la cola de revisión ordenada por riesgo, donde cada campo se aprueba, corrige o escala y queda registrado, se exporta a CSV, JSON o archivo plano para el sistema de su agente.

### ¿Qué tengo que tener listo antes de empezar un piloto de 30 días de auditoría de documentos de embarque?

Un acuerdo de confidencialidad y tratamiento de datos firmado, un agente aduanal socio que acepte por escrito revisar excepciones, una muestra de 100 a 300 embarques ya despachados, un canal seguro de entrega y una persona de contacto con unas 2 horas por semana.

### ¿El piloto debe usar embarques ya despachados o embarques en curso?

Embarques históricos ya despachados, de preferencia con la corrección final conocida, para medir los resultados contra el valor real.

### ¿Puedo enviar por correo los documentos de embarque del piloto como adjuntos?

No. Los documentos llegan por una carpeta cifrada suya o por SFTP en su entorno, nunca como adjuntos de correo.

### ¿Qué pasa semana a semana en un piloto de 30 días de auditoría documental?

Semana 0: acuerdo, muestra y tolerancias con el agente. Semana 1: plantillas de sus 5 emisores más frecuentes y primera corrida con 50 juegos. Semanas 2 y 3: el resto de la muestra y medición de tiempos. Semana 4: informe final y borrado.

### ¿Qué métricas de éxito se acuerdan el día 0 del piloto?

Precisión por campo en documentos digitales y escaneados, discrepancias detectadas que confirmó el agente, campos dudosos enviados a revisión y tiempo ahorrado. Las falsas alarmas se informan con ejemplos.

### ¿Qué metas se proponen para la precisión por campo en el piloto?

El plan en borrador propone al menos 97 % en documentos digitales y 90 % en escaneados, 90 % de las discrepancias confirmadas detectadas y 100 % de campos dudosos revisados. Las metas finales se acuerdan y firman con usted.

### ¿Qué pasa si el piloto no llega a las metas que acordamos?

El informe final lo dice con las cifras reales, también las que no se cumplen, más lo que no funcionó, como campos manuscritos o sellos sobre el texto.

### ¿Qué contiene el informe final del piloto?

Un resumen de cinco líneas, el método, resultados por campo, discrepancias con falsas alarmas, lo que no funcionó, una recomendación de implementar, ampliar o no seguir con el ROI recalculado, y la constancia de borrado.

### ¿Cómo se mide el tiempo ahorrado durante el piloto de auditoría documental?

Se cronometran los minutos de digitación y cotejo en 20 juegos de documentos antes, y se comparan con los minutos de revisión en la cola.

### ¿El sistema transmite entradas a CBP o pedimentos a la aduana mexicana?

No. Nada se transmite a la aduana desde el sistema: ni entradas CBP 7501, ni pedimentos, ni DUA. Prepara la revisión; su agente hace el trámite.

### ¿La auditoría pre-despacho clasifica mis mercancías en la fracción arancelaria?

No, no hace clasificación arancelaria legal. Revisa que las fracciones coincidan entre documentos, y cualquier sugerencia de clasificación es solo apoyo que confirma su agente aduanal.

### ¿Cuáles son los 9 elementos mínimos de la certificación de origen del T-MEC?

Datos de quien firma la certificación y del exportador, productor e importador, descripción y fracción de la mercancía, criterio de origen, periodo general si se usa, y firma autorizada con fecha, según el Anexo 5-A. Su agente confirma cómo aplican.

### ¿Hay un formato oficial para la certificación de origen del T-MEC?

No, el T-MEC no exige un formato fijo; la certificación puede ir en la factura u otro documento si tiene los elementos mínimos. Por eso la auditoría revisa los elementos y no un diseño.

### ¿Qué es el periodo general de una certificación T-MEC y qué revisa la auditoría?

Permite que una sola certificación cubra varios embarques de mercancías idénticas durante un periodo de hasta 12 meses. La auditoría marca si falta el periodo o si un embarque queda fuera de él.

### ¿Quién fija las tolerancias de pesos y valores en el cruce de documentos?

Su agente aduanal, al inicio del piloto: cuánta diferencia de peso o de valor se acepta y cómo deben coincidir los nombres de las partes.

### ¿Cómo decide el sistema qué campos van a revisión humana?

Cada campo extraído recibe una puntuación de confianza. Los que quedan bajo el umbral, calibrado con los primeros 50 juegos, van a la cola de revisión junto con cada discrepancia.

### ¿Qué registra la cola de revisión cuando alguien corrige un campo?

Quién tomó la decisión, cuándo y el valor anterior, en cada aprobación, corrección o escalamiento.

### ¿Qué OCR usa la auditoría documental y envía mis archivos a la nube?

OCR Tesseract corriendo en local, con un esquema por tipo de documento. No se usa ningún servicio de IA ni de OCR en la nube salvo que se nombre en el acuerdo.

### ¿Dónde corre el software de auditoría documental para mi empresa?

En un entorno aislado por cliente: en su propio servidor o VM (preferido) o en una VM dedicada en la región que elija. Los documentos de dos clientes nunca comparten base, carpeta ni respaldo.

### ¿Cuándo se borran nuestros documentos de embarque después del piloto?

Dentro de los 10 días siguientes al informe final, con constancia escrita del borrado.

### ¿Quién guarda los registros de 5 años del T-MEC si ustedes procesan nuestros documentos?

Usted. Los registros que exige el T-MEC se conservan en su propio archivo; el proveedor no es su archivo.

### ¿Nuestros documentos de embarque se usan para entrenar modelos de IA?

No. Sus documentos no se usan para entrenar modelos de terceros ni se publican, ni siquiera anonimizados, sin permiso escrito.

### ¿Qué pasa si hay un incidente de seguridad con nuestros documentos?

Se le avisa en un máximo de 48 horas desde que el proveedor tenga conocimiento.

### Los documentos de embarque tienen nombres y firmas. ¿Cómo se tratan esos datos personales?

Se tratan como datos personales según la ley aplicable, por ejemplo la Ley 172-13 en República Dominicana o la ley mexicana de datos en posesión de particulares, y solo según sus instrucciones escritas. Esto no es asesoría legal.

### ¿Qué significa el 0,4 % de campos escaneados erróneos pero aceptados automáticamente en la demo P7?

Es la proporción de campos en escaneados que se leyeron mal pero pasaron con confianza suficiente para saltarse la revisión. Es la cifra a vigilar, porque esos errores no llegan a una persona.

### ¿Cuántos errores sembrados detectó la demo P7 en documentos escaneados?

En escaneados se detectó el 98,9 % de los errores sembrados a propósito en los 150 juegos ficticios. Su piloto lo mide con sus propios documentos.

### ¿Los embarques de la demo P7 son datos reales de clientes?

No. P7 es una demo pública hecha con 150 embarques ficticios; sus cifras salen de conjuntos de evaluación, no de un cliente.

### ¿Qué tan comunes son los errores en los documentos de embarque?

FreightWaves informa que cerca del 8 % de los documentos de embarque tienen errores. Su propia tasa es una de las cosas que mide el piloto.

### ¿Qué multas puede causar una discrepancia documental en la aduana mexicana?

Una fuente secundaria cita el art. 178 de la Ley Aduanera con multas del 130 % al 150 % de las contribuciones omitidas. Confirme su caso con su agente aduanal; esto no es asesoría legal.

### ¿Cómo calculo si una auditoría pre-despacho compensa para mi volumen?

Use la calculadora de la página: ponga documentos al mes, minutos por documento, costo por hora, tasa de error y precios, y le muestra horas ahorradas, neto mensual y recuperación del piloto. No se envía nada.

### ¿Por qué la calculadora de ROI empieza con el costo por error en cero?

Para que el resultado por defecto cuente solo el ahorro de mano de obra y no infle el caso. Si sabe cuánto le cuesta un error en almacenaje, demoras o multas, póngalo.

### ¿Para quién está pensada la auditoría documental pre-despacho?

Para forwarders y agentes aduanales medianos de Miami, Houston y Laredo, exportadores de México y de zonas francas dominicanas, y cualquiera que maneje documentos de embarque mezclados en inglés y español.

### ¿Tiene alguna afiliación con NCBFAA u otras asociaciones de agentes aduanales?

No. NCBFAA, FCBF, HCBFFA, LLUSCBA y ADOZONA aparecen en la página solo como contexto del mercado, sin afiliación.

### Soy agente aduanal con patente. ¿Cómo funcionaría una alianza en estos pilotos?

Usted fija las tolerancias, revisa las excepciones, conserva la firma y factura su revisión directamente al cliente a su tarifa. El cliente paga el piloto; en la página hay una propuesta para agentes.

### ¿La auditoría puede leer las facturas con las plantillas propias de mis proveedores?

Sí, es parte de la semana 1: se configuran plantillas para sus 5 emisores más frecuentes antes de la primera corrida. Los formatos raros o manuscritos se informan en el informe final con sus cifras.

### ¿Qué diferencia hay entre la lista de empaque y la factura comercial, y por qué cruzarlas?

La factura comercial dice qué se vendió, a qué valor y en qué moneda; la lista de empaque dice cómo va empacado, con bultos y pesos. Cantidades y descripciones deben coincidir, y si no, la aduana puede preguntar por qué.

### ¿Por qué comparar el conocimiento de embarque con la factura y la lista de empaque?

El B/L registra las partes, los bultos y los pesos que recibió el transportista. Si difieren de la factura o la lista de empaque, la discrepancia puede salir en la frontera como demora o corrección.

### ¿Cómo se paga la implementación después de un piloto que salió bien?

La implementación se cotiza entre US$3.000 y US$10.000, y luego el uso de US$0,10 a US$0,50 por documento o un plan mensual por volumen, más soporte mensual. Son precios de apertura a validar con los primeros clientes.

### ¿Vale la pena la auditoría si ya tenemos a alguien revisando documentos a mano?

Es justo el caso para el que está hecha: en lugar de volver a teclear y comparar los mismos datos en 3 o 4 documentos, esa persona revisa solo las discrepancias y los campos dudosos en una cola.

### ¿Qué falta en la demo que sí necesita un despliegue en producción?

Inicio de sesión con cuentas por persona, una base de datos con cifrado por cliente, respaldos probados y un registro de auditoría inalterable. La demo guarda los datos de revisión en el navegador.

### ¿Trabaja en español con clientes de México y República Dominicana?

Sí. El servicio, la página y los documentos están en español e inglés, y trabajo desde República Dominicana en UTC-4.

### ¿Puedo probar la demo de auditoría documental antes de agendar una llamada?

Sí. La demo pública P7 está enlazada desde la página, con su código y sus cifras reales sobre embarques ficticios.

### ¿La auditoría detecta si la moneda de la factura no coincide con la de otros documentos?

Sí. La moneda es uno de los campos que se cruzan junto con los valores, así que una moneda distinta entre documentos va a la cola de revisión.

### ¿Quién firma el acuerdo de confidencialidad y datos del piloto, y es definitivo?

Lo firman usted y el proveedor; el agente aduanal socio firma su propio acuerdo con usted. Es un borrador que debe revisar antes un abogado de su jurisdicción; no es asesoría legal.

## Contacto

[jeremy@jeiperdservices.com](mailto:jeremy@jeiperdservices.com) · [Agendar 15 minutos](https://cal.com/viralclip-studio/15min)
