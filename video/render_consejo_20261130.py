#!/usr/bin/env python3
"""Marea Pública · Consejo MiPyme: busca donde nadie está mirando (pieza MP-20261204-IG).

Guion aprobado por Juan Camilo el 29-nov-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de site/data.json (bloque "lic": visualizaciones) y se comprueban contra el guion aprobado.
Las visualizaciones citadas son las del 29-nov-2026 (se dicen con esa fecha).

Uso: python video/render_consejo_20261130.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
from render_semana import SALT, MUTED, EMBER, SEA

CORTE = "Datos de SECOP II al 29-nov-2026"
UID = "CO1.NTC.11280421"


def guion(data):
    lic, deps = data["lic"], data["deps"]
    l = {x[8]: x for x in lic}[UID]
    assert deps[l[1]] == "Bolívar" and abs(l[5] - 151.3) < 0.05 and l[7] == "2026-12-14", l
    if data["meta"]["lic_fecha"] == "2026-11-29":
        aptos = [x for x in lic if str(x[7])[:10] >= "2026-12-04" and x[4] in ("S", "M") and x[5] and x[5] <= 500]
        assert len(aptos) == 45 and sum(1 for x in aptos if x[15] <= 5) == 28 and l[15] == 2
    escenas = [
        ("intro", "[confident] En Cartagena hay un contrato público de 151 millones que, al 29 de noviembre, "
                  "solo se había visto 2 veces en SECOP.",
         {"rango": "CONSEJO MIPYME",
          "banda": {"arriba": ["$151 millones", "2 visitas"], "abajo": ["en Cartagena"]}}),
        ("visitas", "Es el mantenimiento de los vehículos del EPA Cartagena, la autoridad ambiental. "
                    "Cierra el 14 de diciembre.",
         {"valor": 151.3, "visitas": 2, "ent": "EPA Cartagena · mantenimiento de vehículos",
          "cierre": "2026-12-14"}),
        ("puntos", "[short pause] Y no es el único: de 45 procesos abiertos para MiPymes en el Caribe, "
                   "28 tienen 5 visitas o menos.",
         {"total": 45, "k": 28, "grande": "28 de 45", "sub": "con 5 visualizaciones o menos"}),
        ("pasos", "El consejo: revisa SECOP cada semana, no solo cuando te avisan. Quien llega primero tiene tiempo "
                  "para preguntar, ajustar precios y armar los papeles.",
         {"titulo": "Revisa cada semana", "pasos": ["Haz preguntas a tiempo", "Ajusta tu precio",
                                                   "Arma los papeles"]}),
        ("aviso", "Ojo: este proceso pide manifestar interés antes del cierre.", {}),
        ("alertas", "[warmly] Alertas gratis de tu sector: enlace en la bio.", {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-04_consejo.json


rs.guion = guion
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "cartagena-murallas-1.mp4")

if __name__ == "__main__":
    rs.main()
