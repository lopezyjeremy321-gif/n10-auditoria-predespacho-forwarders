# Arquitectura de despliegue por cliente (BORRADOR)

Principio: **cada cliente tiene su propio entorno**. Nunca se mezclan documentos de dos clientes en la misma base, carpeta, cola o copia de seguridad.

```
 Cliente (forwarder / agente aduanal)
   │  carpeta cifrada o SFTP del propio cliente (entrada)          ┌──────────────────────────────┐
   ▼                                                               │ Entorno dedicado del cliente │
 [Ingesta] ─► [OCR local: Tesseract] ─► [Extracción por esquema] ─►│ SQLite/Postgres cifrado      │
                                         │                         │ cola de revisión             │
                                         ▼                         │ registro de decisiones       │
                              [Conciliación + reglas T-MEC demo]   └──────────────────────────────┘
                                         │
                                         ▼
                      [Pantalla de revisión] ─► persona del cliente / agente aduanal socio
                                         │        (aprobar · corregir · escalar)
                                         ▼
                      [Exportación CSV / JSON / archivo plano para el sistema del agente]
```

## Opciones de alojamiento (el cliente elige)
| Opción | Dónde corre | Para quién |
|---|---|---|
| A. En casa del cliente (preferida) | Un servidor o VM del cliente (Windows o Linux). El proveedor accede por la VPN del cliente, con cuenta nominal y registro | Agentes aduanales y forwarders con TI propia |
| B. Entorno dedicado del proveedor | Una VM por cliente en la región que se acuerde (EE. UU. o México), disco cifrado, sin otros clientes | Forwarders pequeños sin TI |
| C. Solo lectura de muestras (piloto) | Portátil del proveedor con disco cifrado, desconectado de servicios en la nube durante el procesamiento | Piloto de 30 días con documentos históricos |

## Controles
- **Aislamiento:** una base de datos, una clave de cifrado y una carpeta por cliente; ninguna consulta cruza clientes.
- **Cifrado:** TLS en tránsito; en reposo, disco cifrado (BitLocker/LUKS) y respaldos cifrados con la clave del cliente.
- **Sin servicios externos por defecto:** el OCR (Tesseract) y la extracción corren en local. Si un cliente quiere un OCR o un modelo en la nube, se nombra el servicio y la región en el acuerdo antes de usarlo.
- **Accesos:** cuentas nominales, sin cuentas compartidas, registro de quién vio o cambió cada campo (la pantalla de revisión guarda quién, cuándo y el valor anterior).
- **Retención:** los documentos del piloto se borran a más tardar 10 días después del informe; en producción, la retención la fija el cliente. Los registros de 5 años que exige el T-MEC (art. 5.8) los conserva el cliente en su archivo, no el proveedor.
- **Borrado:** borrado de la carpeta, la base y los respaldos del cliente, con constancia escrita.
- **Ubicación de datos:** se documenta en el acuerdo (país y proveedor de la VM).
- **Separación de funciones:** el sistema marca discrepancias; la decisión y la firma son del agente aduanal.

## Lo que falta para producción (no está en la demo)
Autenticación con cuentas por persona (la demo usa localStorage del navegador), base de datos con cifrado por cliente, copias de seguridad probadas y un registro de auditoría inalterable. Ver `PENDIENTES.md`.
