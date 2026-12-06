"""Escenas propias de los videos de la semana del 7 al 11 de diciembre de 2026.

Se suman a las comunes de escenas_20261123.py, a las de escenas_20261130.py y al motor de render_semana.py.
"""
import escenas_20261123 as ec
from render_semana import (W, NIGHT, NIGHT2, SALT, MUTED, SEA, EMBER, ease, mezcla, texto_c,
                           F_DISP, F_BODY, F_MONO)


def escena_ficha_doc(d, p, prm):
    """Ficha de ejemplo con el campo 'Tipo de documento del proveedor' (cédula y luego NIT)."""
    a = ease(p * 2.5)
    x0, x1, y0 = 110, W - 110, 300
    d.rounded_rectangle((x0, y0, x1, y0 + 640), 32, fill=mezcla(NIGHT, NIGHT2, a),
                        outline=mezcla(NIGHT, SEA, a * 0.6), width=3)
    d.text((x0 + 50, y0 + 40), "CONTRATO · SECOP II", font=F_MONO(32), fill=mezcla(NIGHT, SEA, a))
    nit = p > 0.55
    campos = [("Entidad", "Alcaldía de ……"), ("Contratista", "……"),
              ("Tipo de documento", "NIT" if nit else "Cédula de ciudadanía")]
    for i, (k, v) in enumerate(campos):
        b = ease(p * 2.8 - 0.2 - i * 0.12)
        y = y0 + 120 + i * 140
        ultimo = i == len(campos) - 1
        if ultimo:
            c = ease((p - 0.3) * 3)
            d.rounded_rectangle((x0 + 30, y - 16, x1 - 30, y + 110), 20,
                                outline=mezcla(NIGHT, EMBER if nit else SEA, c), width=5)
        d.text((x0 + 60, y), k, font=F_BODY(32, 500), fill=mezcla(NIGHT, MUTED, b))
        d.text((x0 + 60, y + 40), v, font=F_DISP(50, 750),
               fill=mezcla(NIGHT, (EMBER if nit else SEA) if ultimo else SALT, b))
    c = ease((p - 0.3) * 3)
    texto_c(d, 1000, "NIT = casi siempre una empresa" if nit else "Cédula = una persona natural",
            F_DISP(56, 750), mezcla(NIGHT, EMBER if nit else SEA, c))
    texto_c(d, 1090, "Ficha de ejemplo, sin datos reales", F_BODY(28, 400), mezcla(NIGHT, MUTED, c))


PROPIAS = {"ficha_doc": escena_ficha_doc}
