#!/usr/bin/env python3
"""Marea Pública · Consejo MiPyme: guarda la referencia del proceso (pieza MP-20261225-IG).

Guion aprobado por Juan Camilo el 20-dic-2026. Motor de render_semana.py (voz de hombre, música MiPymes).
Las cifras se leen de las copias congeladas video/datos/data_20261213.json y data_20261219.json
(bloque "lic") y se comprueban contra el guion aprobado.

Uso: python video/render_consejo_20261221.py [salida.mp4]
"""
import json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_semana as rs
import escenas_20261123 as ec
import escenas_20261130 as e2
import escenas_20261207 as e3
import escenas_20261214 as e4
import escenas_20261221 as e5
from render_semana import SALT, MUTED, SEA, EMBER

CORTE = "Datos de SECOP II al 19-dic-2026"


def guion(data):
    assert data["meta"]["lic_fecha"] == "2026-12-19"
    antes = json.load(open(os.path.join(rs.RAIZ, "video", "datos", "data_20261213.json"), encoding="utf-8"))
    viejo = {l[8]: l for l in antes["lic"]}["CO1.NTC.11294474"]
    ahora = {l[8]: l for l in data["lic"]}
    nuevo, astrea = ahora["CO1.NTC.11372083"], ahora["CO1.NTC.11347127"]
    # Comprobación: mismo proceso de Plato, dos números, una referencia
    assert viejo[9].startswith("LP-MP-008-2026") and nuevo[9].startswith("LP-MP-008-2026")
    assert viejo[6] == "2026-11-27" and nuevo[6] == "2026-12-15" and viejo[5] == nuevo[5] == 849.0
    assert "CO1.NTC.11294474" not in ahora
    assert astrea[2] == "Astrea" and astrea[9] == "LP-004-2026" and astrea[5] == 2847.2 and astrea[7] == "2027-01-08"
    escenas = [
        ("intro", "[seriously] Si un proceso de SECOP desaparece, no lo des por perdido.",
         {"rango": "CONSEJO MIPYME",
          "banda": {"arriba": ["¿Desapareció", "de SECOP?"], "abajo": ["No lo des por perdido"]}}),
        ("referencia", "En Plato, Magdalena, una licitación de 849 millones salió el 27 de noviembre. "
                       "El 15 de diciembre volvió a publicarse con otro número.",
         {"mun": "Plato · $849 M", "ref": "LP-MP-008-2026",
          "pubs": [("27 de noviembre", "CO1.NTC.11294474"), ("15 de diciembre", "CO1.NTC.11372083")]}),
        ("frases", "[calmly] Consejo MiPyme: guarda la referencia, el código que pone la entidad, como LP-004-2026. "
                   "Si el proceso se reabre, la referencia te lleva a él.",
         {"lineas": [("CONSEJO MIPYME", 44, SEA), ("", 30, SALT), ("Guarda la", 90, SALT),
                     ("referencia", 110, EMBER), ("además del enlace", 60, SALT), ("", 30, SALT),
                     ("Ej.: LP-004-2026", 56, MUTED)]}),
        ("tarjeta", "Ejemplo abierto: Astrea, Cesar. Pavimento en Arjona, 2.847 millones. Cierra el 8 de enero.",
         {"k": 0, "n": 0, "kicker": "EJEMPLO ABIERTO · LP-004-2026", "mun": "Astrea", "dep": "Cesar",
          "obj": "Pavimento en concreto rígido en Arjona", "ent": "Alcaldía de Astrea", "val": 2847.2,
          "cierre": "2027-01-08"}),
        ("alertas", "[warmly] Guárdalo para tu próxima oferta. Alertas gratis de tu sector: enlace en la bio.",
         {"corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-25_consejo.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261219.json")
rs.VOZ = rs.VOZ_HOMBRE
rs.PERFIL = "mipymes"
for m in (ec.COMUNES, e2.PROPIAS, e3.PROPIAS, e4.PROPIAS, e5.PROPIAS):
    rs.DIBUJA.update(m)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "documentos-1.mp4")

if __name__ == "__main__":
    rs.main()
