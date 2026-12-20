#!/usr/bin/env python3
"""Marea Pública · Radar de la semana del 12 al 18 de diciembre de 2026 (pieza MP-20261221-IG).

Guion aprobado por Juan Camilo el 20-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261219.json (bloque "sem", solo conteos:
el valor directo del Atlántico incluye un convenio) y se comprueban contra el guion aprobado.

Uso: python video/render_radar_20261221.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
import escenas_20261207 as e3
import escenas_20261214 as e4
import escenas_20261221 as e5
from render_semana import SALT, MUTED, SEA, EMBER

CORTE = "Datos de SECOP II al 19-dic-2026"


def guion(data):
    s, deps = data["sem"], data["deps"]
    assert data["meta"]["fecha"] == "2026-12-19" and s["desde"] == "2026-12-12" and s["hasta"] == "2026-12-19"
    tot = {d: s["total"][i][0] for i, d in enumerate(deps)}
    dirn = {d: s["directa"][i][0] for i, d in enumerate(deps)}
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert (dirn["Atlántico"], tot["Atlántico"]) == (92, 133)
    assert (dirn["Magdalena"], tot["Magdalena"]) == (78, 291)
    assert (sum(dirn.values()), sum(tot.values())) == (288, 683)
    assert (sum(x[0] for x in s["directa_previa"]), sum(x[0] for x in s["total_previa"])) == (845, 1352)
    filas = sorted(((rs.CORTO.get(d, d), 100 * dirn[d] / tot[d]) for d in deps), key=lambda r: -r[1])
    escenas = [
        ("intro", "[seriously] ¿Vives en el Atlántico? Del 12 al 18 de diciembre, tu departamento firmó 133 "
                  "contratos públicos. 92 fueron por contratación directa: 7 de cada 10.",
         {"rango": "RADAR · 12 AL 18 DIC",
          "banda": {"arriba": ["Atlántico: 7 de 10", "contratos directos"], "abajo": ["92 de 133"]}}),
        ("lista", "Magdalena firmó más que nadie, 291, y solo 78 fueron directos: menos de 3 de cada 10.",
         {"titulo": "% de contratos directos", "sub": "Contratos firmados del 12 al 18 de diciembre",
          "filas": filas, "hi": {"Atlántico"}, "lo": {"Magdalena"},
          "nota": "SECOP publica con rezago: la semana puede crecer"}),
        ("frases", "En todo el Caribe, 4 de cada 10. La semana anterior eran 6.",
         {"lineas": [("CARIBE", 44, SEA), ("", 30, SALT), ("6 de 10", 120, MUTED), ("5 al 11 dic", 52, MUTED),
                     ("", 30, SALT), ("4 de 10", 150, EMBER), ("12 al 18 dic", 52, SALT)]}),
        ("legal", "[calmly] La contratación directa es legal en varios casos. No es una falla por sí sola, "
                  "pero sí una señal para mirar. Y SECOP publica con rezago: esta semana todavía puede crecer.", {}),
        ("cierre", "[warmly] ¿Cómo va tu municipio? Búscalo en mareapublica.com.",
         {"linea": "Envíaselo a alguien de Barranquilla", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-21_radar.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261219.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "barranquilla-rio-1.mp4")

if __name__ == "__main__":
    rs.main()
