#!/usr/bin/env python3
"""Marea Pública · Ranking: autoridades ambientales regionales del Caribe por % de contratos directos
(pieza MP-20261224-IG).

Guion aprobado por Juan Camilo el 20-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261219.json (bloque "E")
y se comprueban contra el guion aprobado.

Uso: python video/render_ranking_20261221.py [salida.mp4]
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

# (NIT, etiqueta, % aprobado)
RANKING = [("827000031", "Coralina", 95.2), ("806000327", "CSB", 91.2), ("802000339", "CRA", 89.9),
           ("823000050", "Carsucre", 88.6), ("800099287", "Corpamag", 88.3), ("892301483", "Corpocesar", 83.3),
           ("800254453", "Cardique", 71.0), ("892115314", "Corpoguajira", 69.7), ("891000627", "CVS", 39.6)]


def guion(data):
    assert data["meta"]["fecha"] == "2026-12-19"
    E = {r[0]: r for r in data["E"]}
    for nit, _, v in RANKING:
        r = E[nit]
        assert r[5] >= 30 and round(100 * r[7] / r[5], 1) == v, (nit, r[:9])
    assert round(100 * E["827000031"][9] / E["827000031"][5]) == 93
    assert round(100 * E["891000627"][9] / E["891000627"][5]) == 29
    escenas = [
        ("intro", "[curious] ¿Quién cuida el ambiente en tu departamento? Así contrata.",
         {"rango": "RANKING · DESDE 2024",
          "banda": {"arriba": ["Coralina: 95 de 100", "contratos directos"], "abajo": ["CVS: 40"]}}),
        ("lista", "Coralina, en San Andrés, firmó 95 de cada 100 contratos de forma directa. La CVS, en Córdoba, 40. "
                  "En el medio: la CRA del Atlántico, 90. Corpamag, 88. Corpocesar, 83. Cardique, 71.",
         {"titulo": "% de contratos directos",
          "sub": "Autoridades ambientales regionales, 2024 a dic. 2026",
          "filas": [(l, v) for _, l, v in RANKING], "hi": {"Coralina"}, "lo": {"CVS"},
          "nota": "Corporaciones autónomas regionales y Coralina"}),
        ("legal", "[calmly] La mayoría de esos contratos son con personas, para servicios profesionales y de apoyo. "
                  "Es legal. Pero contratar de forma directa deja menos espacio para comparar ofertas.",
         {"caso": "como la prestación de servicios."}),
        ("cierre", "[warmly] Envíaselo a alguien de San Andrés y busca tu corporación en mareapublica.com.",
         {"linea": "Envíaselo a alguien de San Andrés", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-24_ranking.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261219.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "san-andres-mar-1.mp4")

if __name__ == "__main__":
    rs.main()
