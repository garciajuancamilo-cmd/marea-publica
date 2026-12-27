#!/usr/bin/env python3
"""Marea Pública · Ranking del jueves 31 de diciembre de 2026 (pieza MP-20261231-IG): prórrogas por alcaldía.

Guion aprobado por Juan Camilo el 27-dic-2026. Motor de render_semana.py (voz de mujer).
Cifras de la copia congelada video/datos/data_20261226.json (bloque "E": contratos con días adicionados),
alcaldías territoriales con al menos 200 contratos desde enero de 2024, comprobadas contra el guion.

Uso: python video/render_ranking_20261228.py [salida.mp4]
"""
import os, re, sys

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

MAS = [("Baranoa", "Atlántico", 297, 678), ("Plato", "Magdalena", 237, 585), ("Becerril", "Cesar", 305, 909)]
MENOS = [("San Jacinto", "Bolívar", 9, 768), ("Simití", "Bolívar", 4, 234), ("Luruaco", "Atlántico", 16, 859)]


def guion(data):
    assert data["meta"]["fecha"] == "2026-12-26"
    E = [r for r in data["E"] if len(r) > 7 and r[4] == "T" and r[5] >= 200
         and re.search(r"alcald|municipio|distrito", r[1].lower())]
    E.sort(key=lambda r: -r[10] / r[5])
    assert len(E) == 51
    assert [(r[10], r[5]) for r in E[:3]] == [(a, b) for _, _, a, b in MAS]
    assert [(r[10], r[5]) for r in E[::-1][:3]] == [(a, b) for _, _, a, b in MENOS]
    assert round(100 * sum(r[10] for r in E) / sum(r[5] for r in E)) == 16
    ctg = next(r for r in E if "Cartagena" in r[1]); assert (ctg[10], ctg[5]) == (8477, 31377)
    pc = lambda a, b: round(100 * a / b, 1)
    escenas = [
        ("intro", "[seriously] En Baranoa, 44 de cada 100 contratos de la alcaldía se alargaron después de "
                  "firmados. En San Jacinto, 1.",
         {"rango": "RANKING · DESDE 2024",
          "banda": {"arriba": ["Baranoa: 44 de 100", "se prorrogaron"], "abajo": ["San Jacinto: 1"]}}),
        ("podio", "Es el ranking de las alcaldías del Caribe con al menos 200 contratos desde 2024. "
                  "Más prórrogas: Baranoa, Plato y Becerril.",
         {"titulo": "Más prórrogas", "sub": "% de contratos con días adicionados",
          "filas": [(m, d, pc(a, b)) for m, d, a, b in MAS], "col": EMBER,
          "nota": "Alcaldías con 200 contratos o más, 2024 a dic. 2026"}),
        ("podio", "Menos: San Jacinto, Simití y Luruaco.",
         {"titulo": "Menos prórrogas", "sub": "% de contratos con días adicionados",
          "filas": [(m, d, pc(a, b)) for m, d, a, b in MENOS], "col": SEA,
          "nota": "Alcaldías con 200 contratos o más, 2024 a dic. 2026"}),
        ("frases", "El promedio es 16 de cada 100. Cartagena está en 27.",
         {"lineas": [("PROMEDIO · 51 ALCALDÍAS", 44, SEA), ("", 30, SALT), ("16 de 100", 130, SALT),
                     ("", 30, SALT), ("Cartagena", 80, MUTED), ("27 de 100", 110, EMBER)]}),
        ("frases", "[calmly] Una prórroga es legal y a veces necesaria: lluvias, materiales, cambios en la obra. "
                   "Lo que se espera es que cada una esté justificada en el expediente.",
         {"lineas": [("Es legal", 110, SALT), ("y a veces necesaria", 70, MUTED), ("", 40, SALT),
                     ("Cada prórroga", 80, SALT), ("debe estar justificada", 70, EMBER),
                     ("en el expediente", 70, EMBER)]}),
        ("cierre", "[warmly] ¿Dónde quedó tu municipio? Búscalo en mareapublica.com.",
         {"linea": "Envíaselo a alguien de Baranoa", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-31_ranking.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261226.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS, e6.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "cartagena-murallas-1.mp4")

if __name__ == "__main__":
    rs.main()
