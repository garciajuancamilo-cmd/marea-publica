#!/usr/bin/env python3
"""Marea Pública · Cómo leer SECOP: cédula o NIT (pieza MP-20261209-IG).

Guion aprobado por Juan Camilo el 6-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261205.json (bloque "E")
y se comprueban contra el guion aprobado.

Uso: python video/render_secop_20261207.py [salida.mp4]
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
    F = [r for r in data["E"] if len(r) > 9 and r[4] != "N"]
    pn, n = sum(r[9] for r in F), sum(r[5] for r in F)
    ctg = [r for r in F if r[1].startswith("Alcaldía del Distrito Turístico y Cultural de Cart")]
    assert len(ctg) == 1
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert (pn, n) == (282683, 315156), (pn, n)
    assert (ctg[0][9], ctg[0][5]) == (30072, 31357), ctg[0][:10]
    escenas = [
        ("intro", "[curious] Nueve de cada diez contratos públicos del Caribe se firman con una persona, "
                  "no con una empresa. En la Alcaldía de Cartagena, 96 de cada 100.",
         {"rango": "CÓMO LEER SECOP",
          "banda": {"arriba": ["9 de cada 10", "contratos"], "abajo": ["con personas,", "no empresas"]}}),
        ("ficha_doc", "Cómo leerlo en SECOP: mira el tipo de documento del contratista. Si dice cédula de ciudadanía, "
                      "es una persona natural. Si dice NIT, casi siempre es una empresa.", {}),
        ("dos", "La mayoría de los contratos con personas son de servicios profesionales y de apoyo a la gestión, "
                "que la ley permite firmar de forma directa.",
         {"titulo": "Con personas", "sub": "% de los contratos desde 2024",
          "barras": [("Caribe", 100 * pn / n, SEA), ("Cartagena", 100 * ctg[0][9] / ctg[0][5], EMBER)],
          "remate": "Servicios profesionales y de apoyo"}),
        ("frases", "[calmly] Por eso, cuando veas miles de contratos directos, revisa primero ese dato: "
                   "te ayuda a separar los servicios personales de las compras y las obras.",
         {"lineas": [("¿Cédula o NIT?", 100, SALT), ("", 40, SALT), ("Separa los servicios", 70, MUTED),
                     ("personales de las", 70, MUTED), ("compras y las obras", 70, MUTED), ("", 40, SALT),
                     ("Míralo primero", 100, EMBER)]}),
        ("cierre", "[warmly] Guárdalo para cuando revises tu municipio en mareapublica.com.",
         {"linea": "Guárdalo para revisar tu municipio", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-09_secop.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261205.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "documentos-1.mp4")

if __name__ == "__main__":
    rs.main()
