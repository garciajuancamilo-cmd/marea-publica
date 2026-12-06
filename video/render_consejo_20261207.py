#!/usr/bin/env python3
"""Marea Pública · Consejo MiPyme: tecnología y observaciones (pieza MP-20261211-IG).

Guion aprobado por Juan Camilo el 6-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de la copia congelada video/datos/data_20261205.json (bloque "comp.seg y lic")
y se comprueban contra el guion aprobado.

Uso: python video/render_consejo_20261207.py [salida.mp4]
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
    assert data["meta"]["lic_fecha"] == "2026-12-05"
    t, u = data["comp"]["seg"]["43"]
    assert (t, u) == (630, 232), (t, u)
    l = {x[8]: x for x in data["lic"]}["CO1.NTC.11306204"]
    assert abs(l[5] - 180.0) < 0.05 and l[7] == "2026-12-14" and l[2] == "Sincelejo", l
    escenas = [
        ("intro", "[confident] Si vendes computadores en el Caribe: 37 de cada 100 procesos públicos de tecnología "
                  "llegaron con una sola oferta.",
         {"rango": "CONSEJO MIPYME",
          "banda": {"arriba": ["37 de cada 100", "en tecnología"], "abajo": ["con una sola oferta"]}}),
        ("tarjeta", "Hay uno abierto en Sincelejo. Carsucre, la corporación autónoma regional, compra computadores, "
                    "impresoras, escáneres y licencias. 180 millones. Cierra el 14 de diciembre.",
         {"k": 0, "n": 0, "kicker": "EJEMPLO ABIERTO · SAMS-001-2026", "mun": "Sincelejo", "dep": "Sucre",
          "obj": "Computadores, impresoras y licencias", "ent": "Carsucre", "val": 180.0,
          "cierre": "2026-12-14"}),
        ("pasos", "[short pause] El consejo: en cada proceso, lee la ficha técnica el día que sale y usa la etapa de "
                  "observaciones. Si una especificación deja por fuera equipos equivalentes, pide por escrito que la "
                  "aclaren. Una pregunta a tiempo te puede abrir la puerta.",
         {"titulo": "El consejo", "pasos": ["Lee la ficha técnica", "Usa las observaciones", "Pregunta por escrito"]}),
        ("alertas", "[warmly] Alertas gratis de tu sector: enlace en la bio.", {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-11_consejo.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261205.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "portatil-datos-1.mp4")

if __name__ == "__main__":
    rs.main()
