#!/usr/bin/env python3
"""Marea Pública · Ranking: alcaldías con más y menos oferente único (pieza MP-20261210-IG).

Guion aprobado por Juan Camilo el 6-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261205.json (bloque "comp")
y se comprueban contra el guion aprobado.

Uso: python video/render_ranking_20261207.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
import escenas_20261207 as e3
from render_semana import SALT, MUTED, SEA, EMBER

CORTE = "Datos de SECOP II al 5-dic-2026"

# (nombre en E que empieza por, lugar, departamento, % aprobado)
MAS = [("Municipio de Planeta Rica", "Planeta Rica", "Córdoba", 88.5),
       ("Alcaldia Municipal de la Jagua de Ibirico", "La Jagua", "de Ibirico, Cesar", 82.6),
       ("Alcaldia Municipal de Valledupar", "Valledupar", "Cesar", 81.2)]
MENOS = [("Alcaldía del Distrito Turístico y Cultural de Cart", "Cartagena", "Bolívar", 20.1),
         ("Distrito Especial Industrial y Portuario de Barran", "Barranquilla", "Atlántico", 22.4),
         ("Alcaldía Municipal de Luruaco", "Luruaco", "Atlántico", 36.4)]


def guion(data):
    E = {r[0]: r for r in data["E"]}
    ent = data["comp"]["ent"]
    def pct(prefijo):
        ks = [k for k, (t, u) in ent.items() if k in E and E[k][1].startswith(prefijo) and t >= 30]
        assert len(ks) == 1, (prefijo, ks)
        t, u = ent[ks[0]]
        return 100 * u / t
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    for pre, _, _, v in MAS + MENOS:
        assert round(pct(pre), 1) == v, (pre, pct(pre))
    c = data["comp"]
    assert round(100 * c["uno"] / c["tot"], 1) == 41.7
    escenas = [
        ("intro", "[seriously] En Planeta Rica, casi 9 de cada 10 procesos abiertos a competencia recibieron "
                  "una sola oferta. En Cartagena, 2.",
         {"rango": "RANKING · DESDE 2024",
          "banda": {"arriba": ["Planeta Rica: 89", "Cartagena: 20"], "abajo": ["de cada 100:", "una sola oferta"]}}),
        ("frases", "Es el ranking de alcaldías del Caribe con al menos 30 procesos competitivos adjudicados desde 2024.",
         {"y": 470, "lineas": [("RANKING", 44, SEA), ("", 30, SALT), ("Oferente", 100, SALT), ("único", 100, SALT),
                               ("Alcaldías con 30+", 76, EMBER), ("procesos competitivos", 64, MUTED),
                               ("desde 2024", 64, MUTED)]}),
        ("podio", "Más oferente único: Planeta Rica, en Córdoba, 89. La Jagua de Ibirico, en Cesar, 83. Valledupar, 81.",
         {"titulo": "Más oferente único", "sub": "% de procesos con una sola oferta",
          "filas": [(l, d, v) for _, l, d, v in MAS], "col": EMBER,
          "nota": "Valledupar: 32 procesos competitivos"}),
        ("podio", "Menos: Cartagena, 20. Barranquilla, 22. Luruaco, en el Atlántico, 36. En todo el Caribe, 42.",
         {"titulo": "Menos oferente único", "sub": "% de procesos con una sola oferta",
          "filas": [(l, d, v) for _, l, d, v in MENOS], "col": SEA, "nota": "Caribe: 41,7 %"}),
        ("frases", "[calmly] Una sola oferta puede deberse a mercados pequeños, pocas empresas cerca o requisitos "
                   "exigentes. No es una falla por sí sola, pero sí una señal para revisar. "
                   "Y para una MiPyme, una oportunidad.",
         {"lineas": [("Mercados pequeños,", 70, MUTED), ("pocas empresas cerca,", 70, MUTED),
                     ("requisitos exigentes", 70, MUTED), ("", 40, SALT), ("No es una falla.", 84, SALT),
                     ("Es una señal", 100, EMBER), ("para revisar", 100, EMBER)]}),
        ("cierre", "[warmly] ¿Dónde queda tu municipio? Búscalo en mareapublica.com.",
         {"linea": "¿Dónde queda tu municipio?", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-10_ranking.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261205.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "ciudades", "monteria-rio-1.mp4")

if __name__ == "__main__":
    rs.main()
