#!/usr/bin/env python3
"""Marea Pública · Ranking: contralorías del Caribe por % de contratos directos (pieza MP-20261217-IG).

Guion aprobado por Juan Camilo el 13-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261213.json (bloque "E")
y se comprueban contra el guion aprobado. Se excluye la Contraloría General de la República
(nacional); Soledad y Valledupar figuran como orden nacional en SECOP pero son municipales.

Uso: python video/render_ranking_20261214.py [salida.mp4]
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

# (NIT, etiqueta, % aprobado)
RANKING = [("800194000", "Cartagena", 95.9), ("8001997416", "Soledad", 93.9), ("891702569", "Santa Marta", 93.8),
           ("892300310", "Valledupar", 92.1), ("901052783", "Sincelejo", 82.0), ("800188052", "San Andrés", 71.4),
           ("892300534", "Cesar", 61.3), ("890480306", "Bolívar", 51.5), ("892115012", "La Guajira", 41.5),
           ("892280017", "Sucre", 31.5), ("800193833", "Córdoba", 31.1), ("891780092", "Magdalena", 29.6),
           ("8901030374", "Atlántico", 15.6)]


def guion(data):
    E = {r[0]: r for r in data["E"]}
    # Comprobación: todas las contralorías territoriales con 30+ contratos y sus cifras aprobadas
    terr = {r[0] for r in data["E"] if "contralor" in r[1].lower() and r[5] >= 30
            and "republica" not in r[1].lower() and "fondo" not in r[1].lower()}
    assert terr == {n for n, _, _ in RANKING}, terr ^ {n for n, _, _ in RANKING}
    for nit, _, v in RANKING:
        r = E[nit]
        assert round(100 * r[7] / r[5], 1) == v, (nit, r[:9])
    assert (E["800194000"][5], E["800194000"][7], E["800194000"][9]) == (219, 210, 200)
    assert (E["8901030374"][5], E["8901030374"][7]) == (45, 7)
    escenas = [
        ("intro", "[curious] La Contraloría de Cartagena firmó 96 de cada 100 contratos de forma directa. "
                  "La del Atlántico, 16.",
         {"rango": "RANKING · DESDE 2024",
          "banda": {"arriba": ["Contraloría de", "Cartagena: 96"], "abajo": ["Atlántico: 16"]}}),
        ("frases", "Revisamos las 13 contralorías territoriales del Caribe con al menos 30 contratos desde 2024.",
         {"y": 470, "lineas": [("RANKING", 44, SEA), ("", 30, SALT), ("13", 160, EMBER), ("contralorías", 90, SALT),
                               ("territoriales", 90, SALT), ("con 30+ contratos", 60, MUTED), ("desde 2024", 60, MUTED)]}),
        ("lista", "Arriba, las de ciudad: Cartagena, Soledad, Santa Marta y Valledupar, todas por encima de 90. "
                  "Abajo, las departamentales: Córdoba 31, Magdalena 30, Atlántico 16.",
         {"titulo": "% de contratos directos", "sub": "Contralorías del Caribe, enero de 2024 a diciembre de 2026",
          "filas": [(l, v) for _, l, v in RANKING], "hi": {"Cartagena", "Soledad", "Santa Marta", "Valledupar"},
          "lo": {"Atlántico"}, "nota": "Ciudades: distritales y municipales. Las demás, departamentales"}),
        ("legal", "[calmly] Hay una explicación legal: casi todos sus contratos son de prestación de servicios con "
                  "personas, y la ley permite firmarlos de forma directa. Aun así, es un dato para mirar.",
         {"caso": "como la prestación de servicios."}),
        ("cierre", "[warmly] ¿Dónde queda la contraloría de tu ciudad? Compártelo con alguien de Cartagena.",
         {"linea": "Compártelo con alguien de Cartagena", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-17_ranking.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261213.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.DIBUJA.update(e4.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "cartagena-murallas-1.mp4")

if __name__ == "__main__":
    rs.main()
