#!/usr/bin/env python3
"""Marea Pública · Licitaciones abiertas del martes 1 de diciembre de 2026 (pieza MP-20261201-IG).

Guion aprobado por Juan Camilo el 29-nov-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de site/data.json (bloque "lic") y se comprueban contra el guion aprobado.

Uso: python video/render_licitaciones_20261130.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2

CORTE = "Datos de SECOP II al 29-nov-2026"
# noticeUID, municipio, departamento, objeto corto, entidad corta, valor (millones), cierre
PROCESOS = [
    ("CO1.NTC.11275986", "Sincelejo", "Sucre", "Bicicletas para estudiantes de zonas rurales",
     "Gobernación de Sucre", 245.6, "2026-12-10"),
    ("CO1.NTC.11282971", "Montería", "Córdoba", "Reactivos para el laboratorio de salud pública",
     "Departamento de Córdoba", 243.8, "2026-12-10"),
    ("CO1.NTC.11281012", "Cartagena", "Bolívar", "Textos escolares de varias áreas",
     "Institución Educativa Las Gaviotas", 91.0, "2026-12-11"),
    ("CO1.NTC.11267813", "Barranquilla", "Atlántico", "Adecuación y dotación de una oficina de atención",
     "Institución Universitaria de Barranquilla", 62.8, "2026-12-11"),
]


def guion(data):
    lic, deps = data["lic"], data["deps"]
    assert data["meta"]["lic_fecha"] >= "2026-11-29", "Licitaciones del 29-nov-2026 o posteriores"
    aptos = [l for l in lic if str(l[7])[:10] >= "2026-12-04" and l[4] in ("S", "M") and l[5] and l[5] <= 500]
    por_uid = {l[8]: l for l in lic}
    for uid, mun, dep, _, _, val, cierre in PROCESOS:
        l = por_uid[uid]
        assert deps[l[1]] == dep and abs(l[5] - val) < 0.05 and str(l[7])[:10] == cierre, (uid, l)
    if data["meta"]["lic_fecha"] == "2026-11-29":
        assert len(aptos) == 45 and round(sum(l[5] for l in aptos)) == 11167, (len(aptos), sum(l[5] for l in aptos))
    n, v = 45, 11167

    t = [
        "Uno: la Gobernación de Sucre compra bicicletas para estudiantes rurales. 245 millones. Cierra el 10 de diciembre.",
        "Dos: el Departamento de Córdoba, reactivos para su laboratorio de salud pública. Casi 244 millones. Cierra el 10.",
        "Tres: la Institución Educativa Las Gaviotas, en Cartagena, textos escolares. 91 millones. Cierra el 11.",
        "Cuatro: la Institución Universitaria de Barranquilla adecúa una oficina. 63 millones. Cierra el 11.",
    ]
    escenas = [
        ("intro", "[confident] Cuatro contratos públicos que una MiPyme del Caribe puede ganar este mes.",
         {"rango": "LICITACIONES · 1 DIC",
          "banda": {"arriba": ["4 contratos", "para MiPymes"], "abajo": ["cierran en diciembre"]}}),
    ]
    for k, (pr, txt) in enumerate(zip(PROCESOS, t)):
        uid, mun, dep, obj, ent, val, cierre = pr
        escenas.append(("tarjeta", txt, {"k": k, "n": 4, "mun": mun, "dep": dep, "obj": obj, "ent": ent,
                                         "val": val, "cierre": cierre}))
    escenas += [
        ("total", "[short pause] Son 4 de 45 procesos abiertos a la medida de una MiPyme.",
         {"n": n, "valor": v, "desde": "CIERRAN DESDE EL 4 DE DICIEMBRE"}),
        ("aviso", "Revisa el cronograma: en algunos hay que manifestar interés antes.", {}),
        ("alertas", "[warmly] Alertas gratis de tu sector: enlace en la bio.", {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-01_licitaciones.json


rs.guion = guion
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "taller-mipyme-1.mp4")

if __name__ == "__main__":
    rs.main()
