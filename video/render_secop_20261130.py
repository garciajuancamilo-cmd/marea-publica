#!/usr/bin/env python3
"""Marea Pública · Cómo leer SECOP: el campo "días adicionados" (pieza MP-20261202-IG).

Guion aprobado por Juan Camilo el 29-nov-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de site/data.json (bloque "E": contratos con días adicionados, entidades con
15 o más contratos) y se comprueban contra el guion aprobado.

Uso: python video/render_secop_20261130.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
from render_semana import SALT, MUTED, EMBER

CORTE = "Datos de SECOP II al 29-nov-2026"


def guion(data):
    deps = data["deps"]
    F = [r for r in data["E"] if len(r) > 10]
    n = {i: sum(r[5] for r in F if r[2] == i) for i in range(len(deps))}
    s = {i: sum(r[10] for r in F if r[2] == i) for i in range(len(deps))}
    pct = {rs.CORTO.get(deps[i], deps[i]): 100 * s[i] / n[i] for i in n}
    caribe = 100 * sum(s.values()) / sum(n.values())
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert round(caribe) == 15 and round(pct["La Guajira"]) == 20, (pct, caribe)
    assert round(pct["Magdalena"]) == 12 and round(pct["San Andrés"]) == 12, pct
    assert max(pct, key=pct.get) == "La Guajira"
    filas = sorted(((k, v, "") for k, v in pct.items()), key=lambda r: -r[1])
    escenas = [
        ("intro", "[curious] En La Guajira, 1 de cada 5 contratos públicos se alargó después de firmado.",
         {"rango": "CÓMO LEER SECOP",
          "banda": {"arriba": ["La Guajira:", "1 de cada 5"], "abajo": ["contratos se alargó"]}}),
        ("ficha_dias", "Eso se ve en SECOP II, en un campo que se llama \"días adicionados\". [short pause] "
                       "Si dice cero, el contrato terminó en el plazo pactado. Si tiene un número, hubo una prórroga.", {}),
        ("barras", "Desde 2024, en el Caribe pasa en 15 de cada 100 contratos. En La Guajira, 20. "
                   "En Magdalena y San Andrés, 12.",
         {"titulo": "% de contratos con días adicionados", "sub": "desde enero de 2024",
          "filas": filas, "hi": {"La Guajira"}, "lo": {"Magdalena", "San Andrés"},
          "nota": "Entidades con 15 contratos o más"}),
        ("frases", "[calmly] Una prórroga es legal y a veces necesaria: lluvias, materiales que no llegan, "
                   "cambios en la obra. Pero debe estar justificada en un documento de modificación.",
         {"lineas": [("La prórroga", 100, SALT), ("es legal", 100, SALT), ("", 40, SALT),
                     ("Lluvias, materiales,", 64, MUTED), ("cambios en la obra", 64, MUTED), ("", 40, SALT),
                     ("Pero debe estar", 90, EMBER), ("justificada", 110, EMBER)]}),
        ("cierre", "[warmly] Guárdalo para cuando revises un contrato de tu municipio.",
         {"linea": "Guárdalo para revisar tu municipio", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-02_secop.json


rs.guion = guion
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "documentos-1.mp4")

if __name__ == "__main__":
    rs.main()
