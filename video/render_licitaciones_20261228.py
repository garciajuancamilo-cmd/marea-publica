#!/usr/bin/env python3
"""Marea Pública · Licitaciones abiertas del martes 29 de diciembre de 2026 (pieza MP-20261229-IG).

Guion aprobado por Juan Camilo el 27-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Cifras de la copia congelada video/datos/data_20261226.json (bloque "lic"), comprobadas contra el guion.
Todos cierran 6 días o más después de publicar.

Uso: python video/render_licitaciones_20261228.py [salida.mp4]
"""
import os, sys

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

# noticeUID, municipio, departamento, objeto corto, entidad corta, valor (millones), cierre, modalidad
PROCESOS = [
    ("CO1.NTC.11398659", "Fonseca", "La Guajira", "Mantenimiento de la malla vial urbana",
     "Alcaldía de Fonseca", 299.8, "2027-01-13", "S"),
    ("CO1.NTC.11392872", "Corozal", "Sucre", "Reposición de redes de acueducto",
     "Alcaldía de Corozal", 155.6, "2027-01-08", "S"),
    ("CO1.NTC.11395691", "Valledupar", "Cesar", "Plan institucional de gestión ambiental",
     "Gobernación del Cesar", 228.6, "2027-01-08", "S"),
    ("CO1.NTC.11372977", "Montería", "Córdoba", "Análisis de la calidad del agua y los alimentos",
     "Alcaldía de Montería · Secretaría de Salud", 223.4, "2027-01-04", "S"),
]


def guion(data):
    lic, deps = data["lic"], data["deps"]
    assert data["meta"]["lic_fecha"] == "2026-12-26", "Licitaciones del 26-dic-2026"
    por_uid = {l[8]: l for l in lic}
    for uid, mun, dep, _, _, val, cierre, mod in PROCESOS:
        l = por_uid[uid]
        assert deps[l[1]] == dep and abs(l[5] - val) < 0.05 and str(l[7])[:10] == cierre and l[4] == mod, (uid, l)
    t = [
        "Fonseca, La Guajira: mantenimiento de la malla vial urbana. 299 millones. Cierra el 13 de enero.",
        "Corozal, Sucre: reposición de redes de acueducto. 155 millones. Cierra el 8 de enero.",
        "Gobernación del Cesar: plan de gestión ambiental. 228 millones. Cierra el 8 de enero.",
        "Montería: análisis de la calidad del agua y los alimentos. 223 millones. Cierra el 4 de enero.",
    ]
    escenas = [
        ("intro", "[excited] 4 contratos públicos de menos de 300 millones que una MiPyme del Caribe puede "
                  "ganar en enero.",
         {"rango": "LICITACIONES · 29 DIC",
          "banda": {"arriba": ["4 contratos", "de menos de $300 M"], "abajo": ["para ganar en enero"]}}),
    ]
    for k, (pr, txt) in enumerate(zip(PROCESOS, t)):
        uid, mun, dep, obj, ent, val, cierre, _ = pr
        escenas.append(("tarjeta", txt, {"k": k, "n": 4, "mun": mun, "dep": dep, "obj": obj,
                                         "ent": ent, "val": val, "cierre": cierre}))
    escenas += [
        ("frases", "[calmly] Las fechas pueden cambiar por adenda: revisa el pliego en SECOP II antes de ofertar.",
         {"lineas": [("El pliego está", 64, MUTED), ("abierto en SECOP II", 80, EMBER), ("", 40, SALT),
                     ("Las fechas pueden", 60, SALT), ("cambiar por adenda", 60, SALT), ("", 40, SALT),
                     ("Revísalas antes de ofertar", 44, MUTED)]}),
        ("alertas", "[warmly] Guárdalo y envíaselo a alguien que tenga empresa. Alertas gratis de tu sector: "
                    "enlace en la bio.", {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-29_licitaciones.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261226.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS, e6.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "via-construccion-1.mp4")

if __name__ == "__main__":
    rs.main()
