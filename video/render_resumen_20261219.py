#!/usr/bin/env python3
"""Carrusel 'Resumen de la semana' del sábado 19 de diciembre de 2026 (pieza MP-20261219-IG) · 1080x1350.
Aprobado por Juan Camilo el 13-dic-2026. Prueba de la semana: portada con lista accionable y plazo.
Motor de dibujo: render_resumen_20261212.py.

Uso: python video/render_resumen_20261219.py  -> site/redes/2026-12-19/resumen-20261219_N.jpg
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_resumen_20261212 as base
from render_semana import RAIZ

ID = "resumen-20261219"
base.CORTE = "corte 13-dic-2026"

base.LAMINAS = [
    dict(kicker="LICITACIONES · CARIBE", pre="Semana de Navidad", big="3 contratos",
         label="que todavía puedes ofertar",
         body="Procesos públicos abiertos en SECOP II que cierran entre el 23 de diciembre y el 5 de enero. Desliza."),
    dict(kicker="1 · SOLEDAD, ATLÁNTICO", big="$967,7 M", label="cierra el 23 de diciembre",
         body="Alcaldía de Soledad: mantenimiento del escenario deportivo del barrio Villa Angelita. "
              "Selección abreviada SG-SA-2026-C007."),
    dict(kicker="2 · PLATO, MAGDALENA", big="$849 M", label="cierra el 24 de diciembre",
         body="Alcaldía de Plato: reconstrucción y adecuación del corredor turístico y cultural de la carrera 14. "
              "Licitación pública LP-MP-008-2026."),
    dict(kicker="3 · RIOHACHA, LA GUAJIRA", big="$3.533,9 M", label="cierra el 5 de enero",
         body="Gobernación de La Guajira: interventoría de la construcción de una variante vial. "
              "Concurso de méritos CMA-010-2026. Las fechas pueden cambiar por adenda: revísalas en SECOP II."),
    dict(kicker="CIFRAS DE LA SEMANA · 1", big="548 · 60.240", label="Cesar, nov. · Caribe, enero",
         body="Cesar firmó en noviembre 548 contratos directos; un año antes, 242. En enero de 2026 el Caribe firmó "
              "60.240 contratos directos y en febrero 904, por la Ley de Garantías. Es legal."),
    dict(kicker="CIFRAS DE LA SEMANA · 2 · CONTRALORÍAS", big="96 · 16", label="Cartagena · Atlántico",
         body="De cada 100 contratos de la Contraloría de Cartagena, 96 fueron directos; en la del Atlántico, 16. "
              "Casi todos son prestación de servicios con personas, que la ley permite firmar de forma directa."),
    dict(kicker="GUÁRDALO", cierre="Alertas gratis de tu sector: enlace en la bio",
         body="Compártelo con alguien que tenga empresa. Licitaciones abiertas y tu municipio en mareapublica.com."),
]


def main():
    data = json.load(open(os.path.join(RAIZ, "video", "datos", "data_20261213.json"), encoding="utf-8"))
    lic = {l[8]: l for l in data["lic"]}
    for uid, val, cierre in [("CO1.NTC.11343429", 967.7, "2026-12-23"), ("CO1.NTC.11294474", 849.0, "2026-12-24"),
                             ("CO1.NTC.11280908", 3533.9, "2027-01-05")]:
        assert abs(lic[uid][5] - val) < 0.05 and lic[uid][7] == cierre, lic[uid]
    out = os.path.join(RAIZ, "site", "redes", "2026-12-19")
    os.makedirs(out, exist_ok=True)
    for i, L in enumerate(base.LAMINAS):
        p = os.path.join(out, f"{ID}_{i + 1}.jpg")
        base.lamina(i, L).save(p, quality=92)
        print(p)


if __name__ == "__main__":
    main()
