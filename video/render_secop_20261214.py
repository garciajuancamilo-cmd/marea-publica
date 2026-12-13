#!/usr/bin/env python3
"""Marea Pública · Cómo leer SECOP: la fecha de firma y la Ley de Garantías (pieza MP-20261216-IG).

Guion aprobado por Juan Camilo el 13-dic-2026. Motor de render_semana.py (voz de mujer).
Las cifras se leen de la copia congelada video/datos/data_20261213.json (bloque "dm")
y se comprueban contra el guion aprobado.

Uso: python video/render_secop_20261214.py [salida.mp4]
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


def guion(data):
    dm, deps = data["dm"], data["deps"]
    assert data["meta"]["fecha"] == "2026-12-13"
    caribe = [sum(dm[str(i)][k] for i in range(len(deps))) for k in range(35)]  # ene-2024 a nov-2026
    # Comprobación: las cifras del guion aprobado deben salir de los datos
    assert caribe[24] == 60240 and caribe[25] == 904 and caribe[12] == 7732, (caribe[24], caribe[25], caribe[12])
    escenas = [
        ("intro", "[curious] En enero de 2026, el Caribe firmó 60.240 contratos directos. En febrero, apenas 904.",
         {"rango": "CÓMO LEER SECOP",
          "banda": {"arriba": ["Enero: 60.240", "Febrero: 904"], "abajo": ["contratos directos"]}}),
        ("linea", "En enero de 2025 habían sido 7.732. ¿Qué pasó?",
         {"titulo": "Contratos directos por mes", "sub": "Caribe, enero de 2024 a noviembre de 2026",
          "serie": caribe, "pico": 24, "texto_pico": "60.240", "valle": 25, "texto_valle": "904",
          "etiquetas": {0: "2024", 12: "2025", 24: "2026"}}),
        ("frases", "[calmly] La Ley de Garantías. Antes de las elecciones presidenciales, la ley suspende la "
                   "contratación directa durante cuatro meses. Por eso muchas entidades firmaron en enero los "
                   "contratos de todo el semestre. Es legal.",
         {"lineas": [("LEY DE GARANTÍAS", 44, SEA), ("", 30, SALT), ("4 meses", 120, EMBER),
                      ("sin contratación directa", 60, SALT), ("antes de la elección", 60, SALT),
                      ("presidencial", 60, SALT), ("", 40, SALT), ("Es legal.", 90, SALT)]}),
        ("ficha_fecha", "Cómo leerlo en SECOP: mira la fecha de firma y el plazo. "
                        "Un contrato firmado en enero puede cubrir varios meses.", {}),
        ("cierre", "[warmly] Guárdalo: en 2027 hay elecciones regionales y la ley vuelve a poner límites. "
                   "Mira tu municipio en mareapublica.com.",
         {"linea": "Guárdalo para enero de 2027", "corte": CORTE}),
    ]
    return escenas, ""  # el caption aprobado va en bot/cola/2026-12-16_secop.json

rs.guion = guion
rs.DATOS = os.path.join(rs.RAIZ, "video", "datos", "data_20261213.json")
rs.VOZ = rs.VOZ_MUJER
rs.PERFIL = "veeduria"
rs.DIBUJA.update(ec.COMUNES)
rs.DIBUJA.update(e2.PROPIAS)
rs.DIBUJA.update(e3.PROPIAS)
rs.DIBUJA.update(e4.PROPIAS)
rs.elegir_toma = lambda perfil: os.path.join(rs.RAIZ, "video", "tomas", "temas", "documentos-1.mp4")

if __name__ == "__main__":
    rs.main()
