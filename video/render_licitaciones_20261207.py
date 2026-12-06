#!/usr/bin/env python3
"""Marea Pública · Licitaciones abiertas del martes 8 de diciembre de 2026 (pieza MP-20261208-IG).

Guion aprobado por Juan Camilo el 6-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de la copia congelada video/datos/data_20261205.json (bloque "lic")
y se comprueban contra el guion aprobado.

Uso: python video/render_licitaciones_20261207.py [salida.mp4]
"""
import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
import escenas_20261207 as e3
from render_semana import SALT, MUTED, SEA, EMBER

CORTE = "Datos de SECOP II al 5-dic-2026"

# noticeUID, municipio, departamento, objeto corto, entidad corta, valor (millones), cierre
PROCESOS = [
    ("CO1.NTC.11303971", "Luruaco", "Atlántico", "Mobiliario para colegios públicos",
     "Alcaldía de Luruaco", 350.0, "2026-12-14"),
    ("CO1.NTC.11289435", "San Andrés", "San Andrés, Providencia y Santa Catalina", "Pólizas de seguro para sus bienes",
     "Coralina", 100.4, "2026-12-14"),
    ("CO1.NTC.11281340", "Magangué", "Bolívar", "Dos camionetas pick up 4x4",
     "CSB · Corporación Autónoma Regional", 350.0, "2026-12-16"),
    ("CO1.NTC.11306295", "Santa Rosa", "Bolívar", "Mantenimiento del centro de integración ciudadana",
     "Alcaldía de Santa Rosa", 490.0, "2026-12-16"),
]


def guion(data):
    lic, deps = data["lic"], data["deps"]
    assert data["meta"]["lic_fecha"] == "2026-12-05", "Licitaciones del 5-dic-2026"
    aptos = [l for l in lic if str(l[7])[:10] >= "2026-12-11" and l[4] in ("S", "M") and l[5] and l[5] <= 500]
    por_uid = {l[8]: l for l in lic}
    for uid, mun, dep, _, _, val, cierre in PROCESOS:
        l = por_uid[uid]
        assert deps[l[1]] == dep and abs(l[5] - val) < 0.05 and str(l[7])[:10] == cierre, (uid, l)
    assert len(aptos) == 31 and round(sum(l[5] for l in aptos)) == 8832, (len(aptos), sum(l[5] for l in aptos))
    t = [
        "Luruaco, en el Atlántico: mobiliario para colegios públicos. 350 millones. Cierra el 14 de diciembre.",
        "Coralina, en San Andrés: pólizas de seguro. 100 millones. Cierra el 14.",
        "La CSB, en Magangué: dos camionetas cuatro por cuatro. 350 millones. Cierra el 16.",
        "Santa Rosa, en Bolívar: mantenimiento de un centro de integración ciudadana. 490 millones. Cierra el 16.",
    ]
    escenas = [
        ("intro", "[confident] Cuatro contratos públicos que una MiPyme del Caribe puede ganar antes de Navidad.",
         {"rango": "LICITACIONES · 8 DIC",
          "banda": {"arriba": ["$1.290 millones", "en 4 contratos"], "abajo": ["para MiPymes"]}}),
    ]
    for k, (pr, txt) in enumerate(zip(PROCESOS, t)):
        uid, mun, dep, obj, ent, val, cierre = pr
        escenas.append(("tarjeta", txt, {"k": k, "n": 4, "mun": mun, "dep": rs.CORTO.get(dep, dep), "obj": obj,
                                         "ent": ent, "val": val, "cierre": cierre}))
    escenas += [
        ("aviso", "[short pause] Ojo: en la selección abreviada de menor cuantía primero se manifiesta interés, "
                  "y ese plazo vence antes del cierre.", {}),
        ("alertas", "[warmly] Alertas gratis de tu sector: enlace en la bio.", {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-08_licitaciones.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261205.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "taller-mipyme-1.mp4")

if __name__ == "__main__":
    rs.main()
