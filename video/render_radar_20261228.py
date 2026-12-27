#!/usr/bin/env python3
"""Marea Pública · Radar de la semana del 19 al 25 de diciembre de 2026 (pieza MP-20261228-IG).

Guion aprobado por Juan Camilo el 27-dic-2026. Motor de render_semana.py (voz de mujer).
Cifras de la copia congelada video/datos/data_20261226.json (bloque "sem", solo conteos),
comprobadas contra el guion aprobado.

Uso: python video/render_radar_20261228.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
import escenas_20261207 as e3
import escenas_20261214 as e4
import escenas_20261221 as e5
import escenas_20261228 as e6
from render_semana import SALT, MUTED, SEA, EMBER

CORTE = "Datos de SECOP II al 26-dic-2026"


def guion(data):
    s, deps = data["sem"], data["deps"]
    assert data["meta"]["fecha"] == "2026-12-26" and s["desde"] == "2026-12-19" and s["hasta"] == "2026-12-26"
    tot = {d: s["total"][i][0] for i, d in enumerate(deps)}
    dirn = {d: s["directa"][i][0] for i, d in enumerate(deps)}
    assert (dirn["Atlántico"], tot["Atlántico"]) == (132, 183)
    assert (dirn["Magdalena"], tot["Magdalena"]) == (47, 429)
    assert (sum(dirn.values()), sum(tot.values())) == (251, 848)
    assert (sum(x[0] for x in s["directa_previa"]), sum(x[0] for x in s["total_previa"])) == (477, 1118)
    filas = sorted(((rs.CORTO.get(d, d), 100 * dirn[d] / tot[d]) for d in deps), key=lambda r: -r[1])
    escenas = [
        ("intro", "[seriously] 132 de 183. Así contrató el Atlántico la semana de Navidad: 7 de cada 10 "
                  "contratos fueron por contratación directa.",
         {"rango": "RADAR · 19 AL 25 DIC",
          "banda": {"arriba": ["Atlántico: 132 de 183", "contratos directos"], "abajo": ["7 de cada 10"]}}),
        ("lista", "Magdalena firmó más que nadie en el Caribe, 429, y solo 47 fueron directos: 1 de cada 10.",
         {"titulo": "% de contratos directos", "sub": "Contratos firmados del 19 al 25 de diciembre",
          "filas": filas, "hi": {"Atlántico"}, "lo": {"Magdalena"},
          "nota": "SECOP publica con rezago: la semana puede crecer"}),
        ("frases", "En toda la región, 3 de cada 10. La semana anterior, 4.",
         {"lineas": [("CARIBE", 44, SEA), ("", 30, SALT), ("4 de 10", 120, MUTED), ("12 al 18 dic", 52, MUTED),
                     ("", 30, SALT), ("3 de 10", 150, EMBER), ("19 al 25 dic", 52, SALT)]}),
        ("legal", "[calmly] La contratación directa es legal en varios casos. No es una falla por sí sola, "
                  "pero sí una señal para mirar. Y SECOP publica con rezago: esta semana todavía puede crecer.", {}),
        ("cierre", "[warmly] ¿Cómo cerró el año tu municipio? Búscalo en mareapublica.com.",
         {"linea": "Envíaselo a alguien de Barranquilla", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-28_radar.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261226.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS, e6.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "barranquilla-rio-1.mp4")

if __name__ == "__main__":
    rs.main()
