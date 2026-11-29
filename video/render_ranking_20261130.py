#!/usr/bin/env python3
"""Marea Pública · Ranking: alcaldías no capitales del Caribe por % del valor en contratación directa
(pieza MP-20261203-IG).

Guion aprobado por Juan Camilo el 29-nov-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de site/data.json (bloque "E") y se comprueban contra el guion aprobado.

Uso: python video/render_ranking_20261130.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
from render_semana import SALT, MUTED, EMBER, SEA

CORTE = "Datos de SECOP II al 29-nov-2026"
# (nombre en E que contiene, lugar, departamento, % aprobado)
MAS = [("Uribia", "Uribia", "La Guajira", 80.2), ("Hatonuevo", "Hatonuevo", "La Guajira", 79.6),
       ("Simiti", "Simití", "Bolívar", 76.7)]
MENOS = [("Becerril", "Becerril", "Cesar", 6.8), ("Fonseca", "Fonseca", "La Guajira", 16.0),
         ("Astrea", "Astrea", "Cesar", 17.8)]


def guion(data):
    E = [r for r in data["E"] if len(r) > 8 and r[4] != "N" and r[5] >= 200]
    def pct(clave):
        rows = [r for r in E if clave.lower() in r[1].lower() and
                ("alcald" in r[1].lower() or "municipio" in r[1].lower())]
        assert len(rows) == 1, (clave, [r[1] for r in rows])
        r = rows[0]
        return 100 * r[8] / r[6]
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    for clave, _, _, v in MAS + MENOS:
        assert round(pct(clave), 1) == v, (clave, pct(clave))
    escenas = [
        ("intro", "[seriously] Uribia contrata 80 de cada 100 pesos de forma directa. Becerril, apenas 7.",
         {"rango": "ENE 2024 – NOV 2026",
          "banda": {"arriba": ["Uribia: 80", "Becerril: 7"], "abajo": ["de cada 100 pesos"]}}),
        ("frases", "Es el ranking de alcaldías del Caribe, sin contar las capitales, con más de 200 contratos desde 2024.",
         {"y": 470, "lineas": [("RANKING", 44, SEA), ("", 30, SALT), ("Alcaldías", 100, SALT),
                               ("sin capitales", 100, SALT), ("200+ contratos", 80, EMBER),
                               ("desde 2024", 70, MUTED)]}),
        ("podio", "Más directa: Uribia, en La Guajira, 80. Hatonuevo, casi 80. Simití, en Bolívar, 77.",
         {"titulo": "Más directa", "sub": "% del valor contratado de forma directa",
          "filas": [(l, d, v) for _, l, d, v in MAS], "col": EMBER}),
        ("podio", "Menos directa: Becerril, en Cesar, 7. Fonseca, 16. Astrea, 18.",
         {"titulo": "Menos directa", "sub": "% del valor contratado de forma directa",
          "filas": [(l, d, v) for _, l, d, v in MENOS], "col": SEA,
          "nota": "Sin Puerto Colombia ni Santo Tomás: registros con inconsistencias"}),
        ("frases", "[calmly] Entre los contratos directos más grandes de Uribia hay convenios con autoridades indígenas "
                   "para la canasta educativa, que la norma permite contratar así.",
         {"lineas": [("Uribia:", 90, SALT), ("convenios con", 80, SALT), ("autoridades indígenas", 80, SALT),
                     ("", 40, SALT), ("canasta educativa,", 64, MUTED), ("directa por norma", 64, MUTED)]}),
        ("legal", "La contratación directa no es una falla por sí sola, pero sí una señal para revisar.", {}),
        ("cierre", "[warmly] ¿Dónde queda tu municipio? Búscalo en mareapublica.com.",
         {"linea": "¿Dónde queda tu municipio?", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-03_ranking.json


rs.guion = guion
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "marca", "olas-1.mp4")

if __name__ == "__main__":
    rs.main()
