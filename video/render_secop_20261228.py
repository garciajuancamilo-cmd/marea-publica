#!/usr/bin/env python3
"""Marea Pública · Cómo leer SECOP del miércoles 30 de diciembre de 2026 (pieza MP-20261230-IG).

Guion aprobado por Juan Camilo el 27-dic-2026. Motor de render_semana.py (voz de mujer).
Cifras de la copia congelada video/datos/data_20261226.json (bloque "dm": contratos directos por mes,
sumados en los 8 departamentos), comprobadas contra el guion.

Uso: python video/render_secop_20261228.py [salida.mp4]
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
    assert data["meta"]["fecha"] == "2026-12-26"
    dm = data["dm"]
    tm = [sum(dm[k][i] for k in dm) for i in range(len(dm["0"]))]
    a2025 = tm[12:24]
    assert a2025[11] == 2521 and sum(a2025) == 90054 and a2025[11] == min(a2025)
    assert tm[11] == 2974 and tm[11] == min(tm[0:12]) and tm[35] == 2703
    assert a2025[1] == 16436 and a2025[1] == max(a2025)
    escenas = [
        ("intro", "[curious] Diciembre es el mes en que menos contratos directos se firman en el Caribe. "
                  "En 2025 fueron 2.521: menos de 3 de cada 100 del año.",
         {"rango": "CÓMO LEER SECOP",
          "banda": {"arriba": ["Diciembre: el mes", "con menos directos"], "abajo": ["2.521 en 2025"]}}),
        ("linea_meses", "Este diciembre, con datos al 26, ya van 2.703.",
         {"titulo": "Contratos directos por mes", "sub": "Caribe, enero a diciembre de 2025",
          "serie": a2025, "pico": 1, "texto_pico": "Feb: 16.436", "valle": 11, "texto_valle": "Dic: 2.521",
          "etiquetas": {0: "ene", 6: "jul", 11: "dic"}}),
        ("frases", "[calmly] Una explicación probable: muchos contratos de servicios terminan con el año, "
                   "y los nuevos se firman en enero.",
         {"lineas": [("DICIEMBRE 2026", 44, SEA), ("", 30, SALT), ("2.703", 150, EMBER),
                     ("al 26 de diciembre", 52, SALT), ("", 30, SALT), ("Diciembre 2025: 2.521", 56, MUTED)]}),
        ("frases", "Cómo leer SECOP: compara diciembre con diciembre, no con noviembre. Y recuerda que SECOP "
                   "publica con rezago: la cifra todavía puede crecer.",
         {"lineas": [("CÓMO LEER SECOP", 44, SEA), ("", 30, SALT), ("Compara", 96, SALT),
                     ("diciembre", 120, EMBER), ("con diciembre", 96, SALT), ("", 30, SALT),
                     ("SECOP publica con rezago", 48, MUTED)]}),
        ("cierre", "[warmly] Guárdalo para cuando revises tu municipio en mareapublica.com.",
         {"linea": "Guárdalo para revisar tu municipio", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-30_secop.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261226.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS, e6.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "documentos-1.mp4")

if __name__ == "__main__":
    rs.main()
