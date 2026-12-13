#!/usr/bin/env python3
"""Marea Pública · Licitaciones abiertas del martes 15 de diciembre de 2026 (pieza MP-20261215-IG).

Guion aprobado por Juan Camilo el 13-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de la copia congelada video/datos/data_20261213.json (bloque "lic")
y se comprueban contra el guion aprobado.

Uso: python video/render_licitaciones_20261214.py [salida.mp4]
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

# noticeUID, municipio, departamento, objeto corto, entidad corta, valor (millones), cierre
PROCESOS = [
    ("CO1.NTC.11309639", "Soledad", "Atlántico", "Adecuación del bloque A de su campus",
     "Institución Universitaria de Barranquilla", 480.3, "2026-12-18"),
    ("CO1.NTC.11319732", "La Paz", "Cesar", "Póliza de seguros para sus bienes",
     "Alcaldía de La Paz", 100.0, "2026-12-18"),
    ("CO1.NTC.11343429", "Soledad", "Atlántico", "Escenario deportivo de Villa Angelita",
     "Alcaldía de Soledad", 967.7, "2026-12-23"),
]


def guion(data):
    lic, deps = data["lic"], data["deps"]
    assert data["meta"]["lic_fecha"] == "2026-12-13", "Licitaciones del 13-dic-2026"
    por_uid = {l[8]: l for l in lic}
    for uid, mun, dep, _, _, val, cierre in PROCESOS:
        l = por_uid[uid]
        assert deps[l[1]] == dep and abs(l[5] - val) < 0.05 and str(l[7])[:10] == cierre and l[4] == "S", (uid, l)
    t = [
        "Uno: la Institución Universitaria de Barranquilla adecúa el bloque A de su campus en Soledad. "
        "480 millones. Cierra el 18 de diciembre.",
        "Dos: la Alcaldía de La Paz, en el Cesar, contrata la póliza de seguros de sus bienes. "
        "100 millones. Cierra el 18.",
        "Tres: Soledad mantiene el escenario deportivo del barrio Villa Angelita. 967 millones. Cierra el 23.",
    ]
    escenas = [
        ("intro", "[excited] 3 contratos públicos del Caribe a la medida de una MiPyme, "
                  "y todavía hay tiempo antes de Navidad.",
         {"rango": "LICITACIONES · 15 DIC",
          "banda": {"arriba": ["3 contratos", "abiertos"], "abajo": ["para MiPymes"]}}),
    ]
    for k, (pr, txt) in enumerate(zip(PROCESOS, t)):
        uid, mun, dep, obj, ent, val, cierre = pr
        escenas.append(("tarjeta", txt, {"k": k, "n": 3, "mun": mun, "dep": rs.CORTO.get(dep, dep), "obj": obj,
                                         "ent": ent, "val": val, "cierre": cierre}))
    escenas += [
        ("frases", "[calmly] Las tres son selección abreviada de menor cuantía: el pliego está abierto en SECOP II.",
         {"lineas": [("Selección abreviada", 80, SALT), ("de menor cuantía", 80, SALT), ("", 40, SALT),
                     ("El pliego está", 64, MUTED), ("abierto en SECOP II", 64, EMBER), ("", 40, SALT),
                     ("Las fechas pueden cambiar", 44, MUTED), ("por adenda", 44, MUTED)]}),
        ("alertas", "[warmly] Guárdalo y envíaselo a alguien que tenga empresa. ¿Quieres las de tu sector? "
                    "Inscríbete en las alertas gratis.", {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-15_licitaciones.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261213.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.DIBUJA.update(e4.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "via-construccion-1.mp4")

if __name__ == "__main__":
    rs.main()
