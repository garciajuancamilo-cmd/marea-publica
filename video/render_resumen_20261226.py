#!/usr/bin/env python3
"""Carrusel 'Resumen de la semana' del sábado 26 de diciembre de 2026 (pieza MP-20261226-IG) · 1080x1350.
Aprobado por Juan Camilo el 20-dic-2026. Gancho de utilidad primero (recomendación de la semana).
Motor de dibujo: render_resumen_20261212.py.

Uso: python video/render_resumen_20261226.py  -> site/redes/2026-12-26/resumen-20261226_N.jpg
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_resumen_20261212 as base
from render_semana import RAIZ

ID = "resumen-20261226"
base.CORTE = "corte 19-dic-2026"

base.LAMINAS = [
    dict(kicker="LICITACIONES · CARIBE", pre="Para empezar el año", big="3 contratos",
         label="que puedes ofertar en enero",
         body="Procesos públicos abiertos en SECOP II que cierran entre el 4 y el 8 de enero. Y 3 cifras de la semana. Desliza."),
    dict(kicker="1 · SANTA MARTA, MAGDALENA", big="$1.543,8 M", label="cierra el 4 de enero",
         body="Rama Judicial, seccional Santa Marta: aseo y mantenimiento básico de los despachos judiciales del "
              "Magdalena. Selección abreviada de menor cuantía SAMC 05 2026."),
    dict(kicker="2 · PLATO, MAGDALENA", big="$120,8 M", label="cierra el 5 de enero",
         body="Alcaldía de Plato: interventoría de la cancha múltiple y zona recreodeportiva del corregimiento de "
              "Apure. Concurso de méritos CM-MP-010-2026."),
    dict(kicker="3 · ASTREA, CESAR", big="$2.847 M", label="cierra el 8 de enero",
         body="Alcaldía de Astrea: pavimento en concreto rígido en el corregimiento de Arjona. Licitación pública "
              "LP-004-2026. Las fechas pueden cambiar por adenda: revísalas en SECOP II."),
    dict(kicker="RADAR · 12 AL 18 DIC", big="92 de 133", label="contratos directos en Atlántico",
         body="7 de cada 10. Magdalena firmó más que nadie, 291, y solo 78 fueron directos. En todo el Caribe, "
              "4 de cada 10. SECOP publica con rezago."),
    dict(kicker="CÓMO LEER SECOP · AUNAR ESFUERZOS", big="$10.724 M", label="en convenios en Córdoba",
         body="La Gobernación los firmó con Tierralta, Lorica y Canalete, para vías rurales afectadas por el frente frío. \"Aunar esfuerzos\" "
              "es un convenio entre entidades: directo por ley. Si el municipio contrata las obras, debe salir en SECOP II."),
    dict(kicker="RANKING · AUTORIDADES AMBIENTALES", big="95 · 40", label="Coralina · CVS",
         body="De cada 100 contratos desde 2024, esos fueron directos. CRA 90, Corpamag 88, Corpocesar 83, "
              "Cardique 71. La mayoría son con personas, para servicios: es legal, pero deja menos espacio para comparar."),
    dict(kicker="GUÁRDALO", cierre="Alertas gratis de tu sector: enlace en la bio",
         body="Compártelo con alguien que tenga empresa. Licitaciones abiertas y tu municipio en mareapublica.com."),
]


def main():
    data = json.load(open(os.path.join(RAIZ, "video", "datos", "data_20261219.json"), encoding="utf-8"))
    lic = {l[8]: l for l in data["lic"]}
    for uid, val, cierre in [("CO1.NTC.11370088", 1543.8, "2027-01-04"), ("CO1.NTC.11374951", 120.8, "2027-01-05"),
                             ("CO1.NTC.11347127", 2847.2, "2027-01-08")]:
        assert abs(lic[uid][5] - val) < 0.05 and lic[uid][7] == cierre, lic[uid]
    out = os.path.join(RAIZ, "site", "redes", "2026-12-26")
    os.makedirs(out, exist_ok=True)
    for i, L in enumerate(base.LAMINAS):
        p = os.path.join(out, f"{ID}_{i + 1}.jpg")
        base.lamina(i, L).save(p, quality=92)
        print(p)


if __name__ == "__main__":
    main()
