#!/usr/bin/env python3
"""Carrusel 'Resumen de la semana' del sábado 2 de enero de 2027 (pieza MP-20270102-IG) · 1080x1350.
Aprobado por Juan Camilo el 27-dic-2026. Portada de utilidad con la cifra al frente.
Motor de dibujo: render_resumen_20261212.py.

Uso: python video/render_resumen_20270102.py  -> site/redes/2027-01-02/resumen-20270102_N.jpg
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render_resumen_20261212 as base
from render_semana import RAIZ

ID = "resumen-20270102"
base.CORTE = "corte 26-dic-2026"

base.LAMINAS = [
    dict(kicker="LICITACIONES · CARIBE", pre="Para empezar 2027", big="3 contratos",
         label="que puedes ofertar en enero",
         body="Procesos públicos abiertos en SECOP II que cierran entre el 8 y el 21 de enero. Y 4 cifras de la semana. Desliza."),
    dict(kicker="ABIERTOS EN SECOP II", big="3 procesos", label="cierran del 8 al 21 de enero",
         body="Fonseca (La Guajira): malla vial urbana, $299,8 M, cierra el 13. Corozal (Sucre): redes de acueducto, "
              "$155,6 M, cierra el 8. Arjona (Bolívar): alimentación escolar 2027, $1.853,3 M, cierra el 21. "
              "Revisa adendas en SECOP II."),
    dict(kicker="RADAR · 19 AL 25 DIC", big="132 de 183", label="contratos directos en Atlántico",
         body="7 de cada 10. Magdalena firmó más que nadie, 429, y solo 47 fueron directos. En todo el Caribe, "
              "3 de cada 10. SECOP publica con rezago."),
    dict(kicker="CÓMO LEER SECOP · DICIEMBRE", big="2.521", label="contratos directos en dic. de 2025",
         body="Diciembre es el mes con menos contratos directos en el Caribe. Este diciembre, al 26, ya van 2.703. "
              "Compara diciembre con diciembre, no con noviembre."),
    dict(kicker="RANKING · PRÓRROGAS DESDE 2024", big="43,8 · 1,2", label="Baranoa · San Jacinto",
         body="De cada 100 contratos de la alcaldía, esos se alargaron después de firmados. Plato 40,5, Becerril 33,6. "
              "Promedio: 16. Una prórroga es legal; debe estar justificada."),
    dict(kicker="CONSEJO MIPYME", big="No compitas sola", label="consorcio o unión temporal",
         body="8 licitaciones de alimentación escolar suman casi $149.000 millones. Si un contrato es muy grande para "
              "ti, la Ley 80 permite ofertar con otras empresas."),
    dict(kicker="GUÁRDALO", cierre="Alertas gratis de tu sector: enlace en la bio",
         body="Compártelo con alguien que tenga empresa. Licitaciones abiertas y tu municipio en mareapublica.com."),
]


def main():
    data = json.load(open(os.path.join(RAIZ, "video", "datos", "data_20261226.json"), encoding="utf-8"))
    lic = {l[8]: l for l in data["lic"]}
    for uid, val, cierre in [("CO1.NTC.11398659", 299.8, "2027-01-13"), ("CO1.NTC.11392872", 155.6, "2027-01-08"),
                             ("CO1.NTC.11394660", 1853.3, "2027-01-21")]:
        assert abs(lic[uid][5] - val) < 0.05 and lic[uid][7] == cierre, lic[uid]
    out = os.path.join(RAIZ, "site", "redes", "2027-01-02")
    os.makedirs(out, exist_ok=True)
    for i, L in enumerate(base.LAMINAS):
        p = os.path.join(out, f"{ID}_{i + 1}.jpg")
        base.lamina(i, L).save(p, quality=92)
        print(p)


if __name__ == "__main__":
    main()
