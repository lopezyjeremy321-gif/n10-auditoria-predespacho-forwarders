"""Calculadora de ROI de la auditoría pre-despacho (fuente única: la página incrusta estos valores por defecto y web/roi.js
repite la fórmula; un test compara las dos con node).

Ahorro = horas de digitación y cotejo que deja de hacer el equipo × costo por hora
       + errores que se detectan antes de firmar × costo medio de cada error.
Costo  = precio por documento × documentos + mensualidad.
Todo lo que no viene del cliente es INFERENCIA y se muestra como tal en la página."""
from __future__ import annotations

import math

# Valores por defecto. [inferencia] salvo la tasa de error (≈8 %, FreightWaves, citada en el prompt).
POR_DEFECTO = {
    "documentos_mes": 800,       # documentos (factura, empaque, B/L, certificación) al mes
    "minutos_documento": 6,      # digitar y cotejar un documento a mano [inferencia]
    "costo_hora": 18,            # costo cargado por hora del capturista, USD [inferencia]
    "reduccion_pct": 60,         # parte del tiempo que deja de hacerse a mano [inferencia; se mide en el piloto]
    "tasa_error_pct": 8,         # documentos con algún error (FreightWaves ~8 %)
    "deteccion_pct": 80,         # parte de esos errores que la auditoría marca antes de firmar [inferencia; se mide en el piloto]
    "costo_error": 0,            # costo medio de un error que llega a la aduana: 0 por defecto (conservador); el cliente pone el suyo
    "precio_documento": 0.30,    # USD por documento [inferencia, rango 0,10-0,50]
    "mensualidad": 300,          # USD/mes de soporte [inferencia]
    "piloto": 2000,              # USD, piloto de 30 días [inferencia, rango 1.500-3.000]
}


def _r2(x: float) -> float:
    """Redondeo a 2 decimales igual que Math.round en JS."""
    return math.floor(x * 100 + 0.5) / 100


def calcular(**kw) -> dict:
    c = {**POR_DEFECTO, **{k: v for k, v in kw.items() if v is not None}}
    docs = max(0.0, float(c["documentos_mes"]))
    horas = docs * max(0.0, float(c["minutos_documento"])) / 60
    red = min(100.0, max(0.0, float(c["reduccion_pct"]))) / 100
    horas_ahorradas = horas * red
    ahorro_mano = horas_ahorradas * max(0.0, float(c["costo_hora"]))
    errores = docs * min(100.0, max(0.0, float(c["tasa_error_pct"]))) / 100
    evitados = errores * min(100.0, max(0.0, float(c["deteccion_pct"]))) / 100
    ahorro_err = evitados * max(0.0, float(c["costo_error"]))
    costo = docs * max(0.0, float(c["precio_documento"])) + max(0.0, float(c["mensualidad"]))
    neto = ahorro_mano + ahorro_err - costo
    piloto = max(0.0, float(c["piloto"]))
    return {"horas_actuales": _r2(horas), "horas_ahorradas": _r2(horas_ahorradas), "ahorro_mano": _r2(ahorro_mano), "errores_mes": _r2(errores),
            "errores_detectados": _r2(evitados), "ahorro_errores": _r2(ahorro_err), "costo_servicio": _r2(costo), "neto_mes": _r2(neto),
            "meses_recuperar_piloto": _r2(piloto / neto) if neto > 0 else None}
