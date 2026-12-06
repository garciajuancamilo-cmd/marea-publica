#!/usr/bin/env python3
"""Marea Pública · Radar de la semana del 28 de noviembre al 4 de diciembre de 2026 (pieza MP-20261207-IG).

Guion aprobado por Juan Camilo el 6-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261205.json (bloque "sem")
y se comprueban contra el guion aprobado.

Uso: python video/render_radar_20261207.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
import escenas_20261207 as e3
from render_semana import SALT, MUTED, SEA, EMBER

CORTE = "Datos de SECOP II al 5-dic-2026"


def guion(data):
    s, deps = data["sem"], data["deps"]
    assert s["desde"] == "2026-11-28", "El guion aprobado es de la semana del 28 de noviembre al 4 de diciembre"
    tot = [x[0] for x in s["total"]]
    dirn = [x[0] for x in s["directa"]]
    i_bo, i_su = deps.index("Bolívar"), deps.index("Sucre")
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert (dirn[i_bo], tot[i_bo]) == (559, 625), (dirn[i_bo], tot[i_bo])
    assert (dirn[i_su], tot[i_su]) == (38, 74), (dirn[i_su], tot[i_su])
    assert (sum(dirn), sum(tot)) == (1206, 1498), (sum(dirn), sum(tot))
    filas = sorted(((rs.CORTO.get(d, d), 100 * dirn[i] / tot[i], "") for i, d in enumerate(deps) if tot[i] >= 30),
                   key=lambda r: -r[1])
    assert filas[0][0] == "Bolívar" and filas[-1][0] == "Sucre", filas
    escenas = [
        ("intro", "[seriously] Bolívar firmó 89 de cada 100 contratos de la semana por contratación directa. "
                  "El más alto del Caribe.",
         {"rango": "28 NOV – 4 DIC",
          "banda": {"arriba": ["Bolívar: 89", "de cada 100"], "abajo": ["contratos directos"]}}),
        ("cien", "Del 28 de noviembre al 4 de diciembre fueron 559 de 625.",
         {"n": 89, "grande": "559 de 625", "sub": "contratos directos en Bolívar"}),
        ("dos", "En la otra punta está Sucre: 38 de 74. Apenas la mitad.",
         {"titulo": "Bolívar y Sucre", "sub": "% de contratos directos en la semana",
          "barras": [("Bolívar", 100 * dirn[i_bo] / tot[i_bo], EMBER), ("Sucre", 100 * dirn[i_su] / tot[i_su], SEA)],
          "remate": "Sucre: apenas la mitad"}),
        ("barras", "En todo el Caribe, 8 de cada 10 contratos fueron directos.",
         {"titulo": "% de contratos directos", "sub": "28 de noviembre al 4 de diciembre", "filas": filas,
          "hi": {"Bolívar"}, "lo": {"Sucre"}, "nota": "Departamentos con 30 contratos o más en la semana"}),
        ("legal", "[calmly] La contratación directa es legal en varios casos. No es una falla por sí sola, "
                  "pero sí una señal para revisar. Y SECOP publica con rezago: la semana todavía puede crecer.", {}),
        ("cierre", "[warmly] ¿Cómo va tu municipio? Búscalo en mareapublica.com.",
         {"linea": "Envíaselo a alguien de Bolívar", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-07_radar.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261205.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "cartagena-murallas-1.mp4")

if __name__ == "__main__":
    rs.main()
