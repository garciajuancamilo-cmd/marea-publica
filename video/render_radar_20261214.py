#!/usr/bin/env python3
"""Marea Pública · Radar del mes: noviembre de 2026 frente a noviembre de 2025 (pieza MP-20261214-IG).

Guion aprobado por Juan Camilo el 13-dic-2026. Motor de render_semana.py (voz de mujer).
Sustituye al radar semanal: el bloque "sem" del 6 al 12 de diciembre llegó en cero.
Las cifras se leen de la copia congelada video/datos/data_20261213.json (bloque "dm")
y se comprueban contra el guion aprobado.

Uso: python video/render_radar_20261214.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
import escenas_20261207 as e3
import escenas_20261214 as e4
from render_semana import SALT, MUTED, SEA, EMBER

CORTE = "Datos de SECOP II al 13-dic-2026"
NOV25, NOV26 = 22, 34  # índices de mes en dm (enero de 2024 = 0)


def guion(data):
    dm, deps = data["dm"], data["deps"]
    assert data["meta"]["fecha"] == "2026-12-13"
    v = {d: (dm[str(i)][NOV25], dm[str(i)][NOV26]) for i, d in enumerate(deps)}
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert v["Cesar"] == (242, 548), v["Cesar"]
    assert v["Córdoba"] == (320, 467), v["Córdoba"]
    assert v["San Andrés, Providencia y Santa Catalina"] == (1254, 276)
    tot = (sum(a for a, _ in v.values()), sum(b for _, b in v.values()))
    assert tot == (7785, 7667), tot
    filas = sorted(((rs.CORTO.get(d, d), a, b) for d, (a, b) in v.items()), key=lambda r: -r[2])
    escenas = [
        ("intro", "[seriously] Cesar firmó en noviembre más del doble de contratos directos que hace un año: "
                  "548, frente a 242 en noviembre de 2025.",
         {"rango": "RADAR · NOVIEMBRE",
          "banda": {"arriba": ["Cesar: 548", "contratos directos"], "abajo": ["el doble que en 2025"]}}),
        ("frases", "Córdoba también subió: de 320 a 467.",
         {"lineas": [("CÓRDOBA", 44, SEA), ("", 30, SALT), ("320", 120, MUTED), ("nov 2025", 52, MUTED),
                     ("", 30, SALT), ("467", 150, EMBER), ("nov 2026", 52, SALT)]}),
        ("pares", "En la otra punta, San Andrés: de 1.254 a 276.",
         {"titulo": "Contratos directos en noviembre", "sub": "por departamento", "filas": filas,
          "hi": {"Cesar", "Córdoba"}, "leyenda": ("nov 2025", "nov 2026"),
          "nota": "SECOP publica con rezago: noviembre puede crecer"}),
        ("frases", "Y en todo el Caribe, casi igual que el año pasado: 7.667 contratos directos.",
         {"lineas": [("CARIBE", 44, SEA), ("", 30, SALT), ("7.785", 120, MUTED), ("nov 2025", 52, MUTED),
                     ("", 30, SALT), ("7.667", 150, EMBER), ("nov 2026", 52, SALT)]}),
        ("legal", "[calmly] La contratación directa es legal en varios casos. Que suba no es una falla por sí sola, "
                  "pero sí una señal para mirar. Y SECOP publica con rezago: noviembre todavía puede crecer.", {}),
        ("cierre", "[warmly] ¿Cómo cerró noviembre tu municipio? Búscalo en mareapublica.com.",
         {"linea": "Envíaselo a alguien de Valledupar", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-14_radar.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261213.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.DIBUJA.update(e4.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "monteria-rio-1.mp4")

if __name__ == "__main__":
    rs.main()
