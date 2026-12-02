# Guion de entrevista de descubrimiento (30 minutos)

> Objetivo: entender si hay un problema que valga un piloto, no vender. Si no hay agente aduanal socio disponible para ese cliente, no se ofrece piloto.

## Apertura (2 min)
«Gracias por el tiempo. Hago software que revisa que la factura, la lista de empaque, el conocimiento de embarque y la certificación de origen cuadren entre sí antes de que el agente aduanal firme. No soy agente aduanal ni clasifico. Hoy quiero entender cómo lo hacen ustedes; si no encaja, se lo digo.»

## 1. Documentos y volumen (8 min)
1. ¿Qué documentos reciben por embarque? ¿Factura, lista de empaque, B/L, carta porte, certificación T-MEC, otros?
2. ¿Cuántos embarques o juegos de documentos procesan al mes? ¿Cómo varía por temporada?
3. ¿En qué idioma llegan? ¿Qué parte llega en PDF digital y qué parte escaneada o en foto?
4. ¿Cuántos proveedores o emisores distintos? ¿Los 5 más frecuentes cubren qué parte del volumen?

## 2. Proceso actual (8 min)
5. ¿Quién digita o coteja los datos? ¿Cuántas personas y cuántos minutos por juego?
6. ¿En qué sistema terminan los datos (sistema del agente, ERP, Excel)? ¿Cómo se cargan?
7. ¿Qué revisan hoy antes de firmar? ¿Tienen una lista de verificación?
8. Para T-MEC: ¿quién llena la certificación? ¿Guardan la lista de materiales y la evidencia 5 años? ¿Dónde?

## 3. Errores y costo (7 min)
9. ¿Qué errores ven más? (cantidades, pesos, bultos, fracción, consignatario, moneda, valores, certificación incompleta)
10. El último error que llegó a la aduana: ¿qué pasó y cuánto costó (demora, almacenaje, corrección, multa)?
11. ¿Cuántos de esos detectan hoy antes de firmar? ¿Cómo los detectan?

## 4. Decisión y datos (4 min)
12. ¿Quién decide una prueba así y con qué presupuesto?
13. ¿Qué exigencias de seguridad tienen para compartir documentos (NDA, dónde se alojan, borrado)?
14. ¿Trabajan con un agente aduanal que estaría dispuesto a revisar las excepciones durante el piloto?

## Cierre (1 min)
«Con esto puedo calcular si el piloto les sale a cuenta (le enseño la calculadora con sus números). Si sí, le mando un plan de piloto con las métricas para que las acordemos antes de tocar un solo documento.»

## Registro
Anotar en `CRM.csv`: volumen, % escaneado, minutos por juego, errores típicos, agente aduanal disponible (sí/no), próximo paso.
