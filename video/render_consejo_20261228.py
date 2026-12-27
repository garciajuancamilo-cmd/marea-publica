#!/usr/bin/env python3
"""Marea Pública · Consejo MiPyme del viernes 1 de enero de 2027 (pieza MP-20270101-IG): consorcio o unión temporal.

Guion aprobado por Juan Camilo el 27-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Cifras de la copia congelada video/datos/data_20261226.json (bloque "lic"), comprobadas contra el guion.
Base legal: Ley 80 de 1993, artículo 7.

Uso: python video/render_consejo_20261228.py [salida.mp4]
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


def guion(data):
    assert data["meta"]["lic_fecha"] == "2026-12-26"
    lic = data["lic"]
    pae = [r for r in lic if re.search(r"alimentaci.n escolar|\bpae\b|complemento", r[3].lower())
           and "interventor" not in r[3].lower()]
    assert len(pae) == 8 and abs(sum(r[5] for r in pae) - 148951.8) < 0.5
    u = {l[8]: l for l in lic if l[8]}
    mon, arj = u["CO1.NTC.11386822"], u["CO1.NTC.11394660"]
    assert mon[2] == "Montería" and mon[5] == 36270.3 and mon[7] == "2027-01-19"
    assert arj[2] == "Arjona" and arj[5] == 1853.3 and arj[7] == "2027-01-21" and arj[4] == "L"
    escenas = [
        ("intro", "[excited] 8 licitaciones de alimentación escolar están abiertas en el Caribe para 2027. "
                  "Suman casi 149.000 millones.",
         {"rango": "CONSEJO MIPYME",
          "banda": {"arriba": ["8 licitaciones", "del PAE 2027"], "abajo": ["casi $149.000 M"]}}),
        ("frases", "Solo la de Montería es de 36.270 millones. Muy grande para una MiPyme sola.",
         {"lineas": [("MONTERÍA · PAE 2027", 44, SEA), ("", 30, SALT), ("$36.270 M", 130, EMBER),
                      ("", 30, SALT), ("Muy grande", 90, SALT), ("para una MiPyme sola", 64, MUTED)]}),
        ("frases", "[calmly] Consejo MiPyme: no compitas sola. La ley permite ofertar en consorcio o en unión "
                   "temporal, sumando la experiencia y la capacidad de varias empresas.",
         {"lineas": [("CONSEJO MIPYME", 44, SEA), ("", 30, SALT), ("No compitas", 96, SALT), ("sola", 120, EMBER),
                     ("", 30, SALT), ("Consorcio o", 70, SALT), ("unión temporal", 70, SALT),
                     ("Ley 80 de 1993, art. 7", 40, MUTED)]}),
        ("frases", "En el consorcio, todas responden por todo. En la unión temporal, las sanciones se reparten "
                   "según la participación de cada una. Déjenlo por escrito y revisen qué pide el pliego.",
         {"lineas": [("Consorcio", 90, EMBER), ("todas responden por todo", 54, SALT), ("", 40, SALT),
                     ("Unión temporal", 90, SEA), ("sanciones según", 54, SALT), ("la participación", 54, SALT),
                     ("", 40, SALT), ("Por escrito, y lee el pliego", 44, MUTED)]}),
        ("tarjeta", "Ejemplo: Arjona, Bolívar, alimentación escolar 2027. 1.853 millones. Cierra el 21 de enero.",
         {"k": 0, "n": 0, "kicker": "EJEMPLO ABIERTO · LICITACIÓN PÚBLICA", "mun": "Arjona", "dep": "Bolívar",
          "obj": "Programa de alimentación escolar 2027", "ent": "Alcaldía de Arjona", "val": 1853.3,
          "cierre": "2027-01-21"}),
        ("alertas", "[warmly] Envíaselo a tu futuro socio. Alertas gratis de tu sector: enlace en la bio.",
         {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2027-01-01_consejo.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261226.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS, e6.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "taller-mipyme-1.mp4")

if __name__ == "__main__":
    rs.main()
