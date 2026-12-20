#!/usr/bin/env python3
"""Marea Pública · Cómo leer SECOP: "aunar esfuerzos" (convenios de Córdoba) (pieza MP-20261223-IG).

Guion aprobado por Juan Camilo el 20-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261219.json (sem.top_directos)
y se comprueban contra el guion aprobado.

Uso: python video/render_secop_20261221.py [salida.mp4]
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
CONVENIOS = [("CO1.PCCNTR.10277353", "Tierralta", 4728.0), ("CO1.PCCNTR.10276785", "Lorica", 4229.4),
             ("CO1.PCCNTR.10277846", "Canalete", 1766.5)]


def guion(data):
    assert data["meta"]["fecha"] == "2026-12-19"
    top = {t["id"]: t for t in data["sem"]["top_directos"]}
    for cid, mun, val in CONVENIOS:
        t = top[cid]
        assert t["nit_entidad"] and "cordoba" in t["entidad"].lower() and t["fecha"] == "2026-12-14", t
        assert abs(t["valor_millones"] - val) < 0.05 and t["objeto"].lower().startswith("aunar esfuerzos"), t
    assert round(sum(v for _, _, v in CONVENIOS), 1) == 10723.9
    escenas = [
        ("intro", "[curious] Si tienes empresa de obras en Córdoba, mira esto. El 14 de diciembre, la Gobernación "
                  "firmó tres convenios con Tierralta, Lorica y Canalete por 10.724 millones.",
         {"rango": "CÓMO LEER SECOP",
          "banda": {"arriba": ["$10.724 millones", "a 3 municipios"], "abajo": ["en Córdoba"]}}),
        ("montos", "Son para arreglar vías rurales que dañó el frente frío.",
         {"titulo": "Convenios del 14 de diciembre", "sub": "Gobernación de Córdoba · vías rurales",
          "filas": [(m, v) for _, m, v in CONVENIOS], "total": "$10.724 M",
          "nota": "Para vías afectadas por el frente frío"}),
        ("ficha_objeto", "Cómo leer SECOP: cuando el objeto dice \"aunar esfuerzos\", es un convenio entre "
                         "entidades. Por ley se firma de forma directa. No es una compra ni falta de competencia.", {}),
        ("frases", "[calmly] Lo que sigue es lo que importa: si el municipio contrata las obras, ese proceso debe "
                   "salir en SECOP II.",
         {"lineas": [("LO QUE SIGUE", 44, SEA), ("", 30, SALT), ("Si el municipio", 76, SALT),
                     ("contrata las obras,", 76, SALT), ("el proceso debe salir", 76, EMBER),
                     ("en SECOP II", 76, EMBER)]}),
        ("cierre", "[warmly] Guárdalo y sigue a tu municipio en mareapublica.com.",
         {"linea": "Envíaselo a alguien de Montería", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-23_secop.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261219.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "via-construccion-1.mp4")

if __name__ == "__main__":
    rs.main()
