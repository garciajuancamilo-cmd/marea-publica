#!/usr/bin/env python3
"""Marea Pública · Consejo MiPyme: busca por código UNSPSC, no por palabra (pieza MP-20261218-IG).

Guion aprobado por Juan Camilo el 13-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de la copia congelada video/datos/data_20261213.json (bloque "lic")
y se comprueban contra el guion aprobado.

Uso: python video/render_consejo_20261214.py [salida.mp4]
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


def guion(data):
    assert data["meta"]["lic_fecha"] == "2026-12-13"
    fam = [l for l in data["lic"] if str(l[10]).startswith("7210") and l[4] != "R"]
    con = [l for l in fam if "mantenimiento" in l[3].lower()]
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert len(fam) == 13 and len(con) == 4 and round(sum(l[5] for l in fam)) == 19128, (len(fam), len(con))
    l = {x[8]: x for x in data["lic"]}["CO1.NTC.11294474"]
    assert abs(l[5] - 849.0) < 0.05 and l[7] == "2026-12-24" and l[2] == "Plato" and l[4] == "L", l
    tildes = {"Construccion": "Construcción", "Adecuacion": "Adecuación"}
    items = [(tildes.get(w, w), "mantenimiento" in x[3].lower())
             for x in fam for w in [x[3].split()[0].capitalize().rstrip(",")]]
    escenas = [
        ("intro", "[seriously] Si buscas 'mantenimiento' en SECOP, te pierdes 9 de cada 13 contratos de tu sector.",
         {"rango": "CONSEJO MIPYME",
          "banda": {"arriba": ["Buscas", "'mantenimiento'"], "abajo": ["y te pierdes 9 de 13"]}}),
        ("palabras", "Al 13 de diciembre había 13 procesos abiertos en el Caribe con el mismo código de "
                     "mantenimiento de construcciones. Solo 4 decían 'mantenimiento'. "
                     "Los otros: adecuación, mejoramiento, reconstrucción.",
         {"titulo": "13 procesos, el mismo código", "items": items, "grande": "Solo 4",
          "sub": "dicen 'mantenimiento'"}),
        ("codigo", "[calmly] Consejo MiPyme: busca por código UNSPSC, no por palabra. Es el número de 8 dígitos "
                   "que clasifica lo que compra el Estado. El tuyo está en tu RUP.",
         {"partes": [("72", "segmento"), ("10", "familia"), ("15", "clase"), ("00", "producto")],
          "pie": ["Busca por código,", "no por palabra", "El tuyo está en tu RUP"]}),
        ("tarjeta", "Ejemplo: Plato reconstruye su corredor turístico de la carrera 14. 849 millones. "
                    "Cierra el 24 de diciembre.",
         {"k": 0, "n": 0, "kicker": "EJEMPLO ABIERTO · LP-MP-008-2026", "mun": "Plato", "dep": "Magdalena",
          "obj": "Corredor turístico de la carrera 14", "ent": "Alcaldía de Plato", "val": 849.0,
          "cierre": "2026-12-24"}),
        ("alertas", "[warmly] Guárdalo. Y si quieres que te avisemos por sector, inscríbete en las alertas gratis.",
         {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-18_consejo.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261213.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.DIBUJA.update(e4.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "portatil-datos-1.mp4")

if __name__ == "__main__":
    rs.main()
