#!/usr/bin/env python3
"""Marea Pública · Radar de la semana del 22 al 29 de noviembre de 2026 (pieza MP-20261130-IG).

Guion aprobado por Juan Camilo el 29-nov-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de site/data.json (bloque "sem") y se comprueban contra el guion aprobado.

Uso: python video/render_radar_20261130.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
from render_semana import SEA, EMBER

CORTE = "Datos de SECOP II al 29-nov-2026"


def guion(data):
    s, deps = data["sem"], data["deps"]
    assert s["desde"] == "2026-11-22", "El guion aprobado es de la semana del 22 al 29 de noviembre"
    tot = [x[0] for x in s["total"]]
    dirn = [x[0] for x in s["directa"]]
    totp = [x[0] for x in s["total_previa"]]
    dirp = [x[0] for x in s["directa_previa"]]
    vt = sum(x[1] for x in s["total"])
    vd = sum(x[1] for x in s["directa"])
    i_co, i_bo, i_ce = deps.index("Córdoba"), deps.index("Bolívar"), deps.index("Cesar")
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert (dirn[i_co], tot[i_co]) == (91, 110), (dirn[i_co], tot[i_co])
    assert round(100 * dirp[i_co] / totp[i_co]) == 60
    assert round(100 * s["directa"][i_co][1] / s["total"][i_co][1]) == 10
    assert round(100 * dirn[i_bo] / tot[i_bo]) == 83 and round(100 * dirn[i_ce] / tot[i_ce]) == 59
    assert round(100 * sum(dirn) / sum(tot)) == 78 and round(100 * vd / vt) == 25

    filas = sorted(((rs.CORTO.get(d, d), 100 * dirn[i] / tot[i], "") for i, d in enumerate(deps) if tot[i] >= 30),
                   key=lambda r: -r[1])
    assert filas[-1][0] == "Cesar"
    escenas = [
        ("intro", "[seriously] Córdoba pasó de 60 a 83 de cada 100 contratos directos en solo una semana.",
         {"rango": "22 NOV – 29 NOV",
          "banda": {"arriba": ["Córdoba: 60 → 83", "de cada 100"], "abajo": ["contratos directos"]}}),
        ("cien", "Del 22 al 29 de noviembre firmó 91 de sus 110 contratos por contratación directa.",
         {"n": 83, "grande": "91 de 110", "sub": "contratos directos en Córdoba"}),
        ("dos", "[short pause] Pero esos contratos suman apenas 10 de cada 100 pesos: son, sobre todo, contratos pequeños.",
         {"titulo": "Córdoba", "sub": "contratación directa de la semana",
          "barras": [("de los contratos", 100 * dirn[i_co] / tot[i_co], EMBER),
                     ("del valor", 100 * s["directa"][i_co][1] / s["total"][i_co][1], SEA)],
          "remate": "Muchos contratos pequeños"}),
        ("barras", "En todo el Caribe, 78 de cada 100 contratos fueron directos, y solo 25 de cada 100 pesos. "
                   "Bolívar llegó a 83. Cesar fue el más bajo: 59.",
         {"titulo": "% de contratos directos", "sub": "22 al 29 de noviembre", "filas": filas,
          "hi": {"Córdoba", "Bolívar"}, "lo": {"Cesar"},
          "nota": "Departamentos con 30 contratos o más en la semana"}),
        ("legal", "[calmly] La contratación directa es legal en varios casos. No es una falla por sí sola, "
                  "pero sí una señal para revisar. Y ojo: SECOP publica con rezago.", {}),
        ("cierre", "[warmly] Busca tu municipio en mareapublica.com y envíaselo a alguien de Córdoba.",
         {"linea": "Envíaselo a alguien de Córdoba", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-11-30_radar.json


rs.guion = guion
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "monteria-rio-1.mp4")

if __name__ == "__main__":
    rs.main()
