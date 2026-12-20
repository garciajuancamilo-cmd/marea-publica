#!/usr/bin/env python3
"""Marea Pública · Licitaciones abiertas del martes 22 de diciembre de 2026 (pieza MP-20261222-IG).

Guion aprobado por Juan Camilo el 20-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de la copia congelada video/datos/data_20261219.json (bloque "lic")
y se comprueban contra el guion aprobado. Todos cierran 7 días o más después de publicar.

Uso: python video/render_licitaciones_20261221.py [salida.mp4]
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

# noticeUID, municipio, departamento, objeto corto, entidad corta, valor (millones), cierre, modalidad
PROCESOS = [
    ("CO1.NTC.11359068", "Cereté", "Córdoba", "Logística del Reinado del Algodón 2027",
     "Alcaldía de Cereté", 400.0, "2026-12-29", "S"),
    ("CO1.NTC.11370088", "Santa Marta", "Magdalena", "Aseo de los despachos judiciales",
     "Rama Judicial · seccional Santa Marta", 1543.8, "2027-01-04", "S"),
    ("CO1.NTC.11374951", "Plato", "Magdalena", "Interventoría de la cancha de Apure",
     "Alcaldía de Plato", 120.8, "2027-01-05", "C"),
]


def guion(data):
    lic, deps = data["lic"], data["deps"]
    assert data["meta"]["lic_fecha"] == "2026-12-19", "Licitaciones del 19-dic-2026"
    por_uid = {l[8]: l for l in lic}
    for uid, mun, dep, _, _, val, cierre, mod in PROCESOS:
        l = por_uid[uid]
        assert deps[l[1]] == dep and abs(l[5] - val) < 0.05 and str(l[7])[:10] == cierre and l[4] == mod, (uid, l)
    t = [
        "Cereté, Córdoba: la logística del Reinado del Algodón 2027. 400 millones. Cierra el 29 de diciembre.",
        "Santa Marta: aseo de los despachos judiciales del Magdalena. 1.543 millones. Cierra el 4 de enero.",
        "Plato, Magdalena: interventoría de una cancha en Apure. 120 millones. Cierra el 5 de enero.",
    ]
    escenas = [
        ("intro", "[excited] ¿Tienes empresa en el Caribe? Estos 3 contratos públicos siguen abiertos "
                  "después de Navidad.",
         {"rango": "LICITACIONES · 22 DIC",
          "banda": {"arriba": ["3 contratos", "después de Navidad"], "abajo": ["para MiPymes"]}}),
    ]
    for k, (pr, txt) in enumerate(zip(PROCESOS, t)):
        uid, mun, dep, obj, ent, val, cierre, _ = pr
        escenas.append(("tarjeta", txt, {"k": k, "n": 3, "mun": mun, "dep": dep, "obj": obj,
                                         "ent": ent, "val": val, "cierre": cierre}))
    escenas += [
        ("frases", "[calmly] Las fechas pueden cambiar por adenda: revisa el pliego en SECOP II antes de ofertar.",
         {"lineas": [("El pliego está", 64, MUTED), ("abierto en SECOP II", 80, EMBER), ("", 40, SALT),
                     ("Las fechas pueden", 60, SALT), ("cambiar por adenda", 60, SALT), ("", 40, SALT),
                     ("Revísalas antes de ofertar", 44, MUTED)]}),
        ("alertas", "[warmly] Guárdalo y envíaselo a alguien que tenga empresa. Alertas gratis de tu sector: "
                    "enlace en la bio.", {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-22_licitaciones.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261219.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "taller-mipyme-1.mp4")

if __name__ == "__main__":
    rs.main()
