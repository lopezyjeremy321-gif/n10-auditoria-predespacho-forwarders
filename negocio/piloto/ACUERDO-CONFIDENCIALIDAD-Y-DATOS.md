# Acuerdo de confidencialidad y tratamiento de datos para el piloto (BORRADOR)

> Plantilla de trabajo, **no es asesoría legal**. Antes del primer cliente debe revisarla un abogado de la jurisdicción del cliente (EE. UU., México o República Dominicana). Jeremy debe aprobarla. No se firma ni se envía sin su OK.

**Partes:** [CLIENTE] («el Cliente») y Jeremy López / Jeiperd Solutions, República Dominicana («el Proveedor»). **Agente aduanal socio:** [AGENTE ADUANAL] (revisa excepciones; firma su propio acuerdo con el Cliente).

## 1. Objeto
El Proveedor procesará una muestra de documentos de comercio exterior del Cliente solo para medir la extracción y la conciliación descritas en el Plan de piloto. No hay otro uso.

## 2. Información confidencial
Todo documento, dato de partes, precio, proveedor, cliente final, volumen o ruta del Cliente. El Proveedor no la divulga, no la usa para entrenar modelos de terceros y no la publica, ni siquiera anonimizada, sin permiso escrito.

## 3. Tratamiento de datos
- **Rol:** el Cliente decide qué datos y para qué; el Proveedor solo los trata según sus instrucciones escritas.
- **Datos personales:** los documentos pueden contener nombres, firmas, teléfonos y correos de personas. Se tratan como datos personales según la ley aplicable (en RD, Ley 172-13; en México, la ley federal de protección de datos personales en posesión de particulares; en EE. UU., las leyes estatales que apliquen). El Cliente confirma que tiene base para compartirlos.
- **Ubicación:** en el entorno que elija el Cliente (preferente) o en un entorno dedicado del Proveedor en la región que se acuerde. Ver `../ARQUITECTURA-POR-CLIENTE.md`.
- **Cifrado:** en tránsito (TLS) y en reposo (disco cifrado y archivos cifrados por cliente).
- **Acceso:** solo el Proveedor y las personas que el Cliente nombre, con registro de accesos.
- **Subencargados:** ninguno sin aviso previo por escrito. Si se usa un servicio de OCR o de modelos en la nube, se nombra aquí: [NINGUNO / NOMBRE Y REGIÓN].
- **Retención y borrado:** los documentos se borran a más tardar 10 días después del informe final; el Proveedor entrega constancia escrita del borrado. El Cliente conserva sus registros de 5 años; el Proveedor no es su archivo.
- **Incidentes:** aviso al Cliente en 48 horas desde que el Proveedor tenga conocimiento.

## 4. Límites
El Proveedor no es agente aduanal, no certifica origen, no clasifica legalmente y no garantiza resultados ante ninguna autoridad. Las decisiones las toma el Cliente con su agente aduanal.

## 5. Duración
La confidencialidad dura 3 años desde el fin del piloto. [Ley aplicable y foro: a definir con el abogado.]

Firmas: ______________________ (Cliente) · ______________________ (Proveedor) · Fecha: __________
