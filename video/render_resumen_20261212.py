#!/usr/bin/env python3
"""Carrusel 'Resumen de la semana' del sábado 12 de diciembre de 2026 (pieza MP-20261212-IG) · 1080x1350.
Aprobado por Juan Camilo el 6-dic-2026. Motor de dibujo: render_resumen.py.

Uso: python video/render_resumen_20261212.py  -> site/redes/2026-12-12/resumen-20261212_N.jpg
"""
import math, os, sys
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from render_semana import RAIZ, NIGHT, NIGHT2, SALT, MUTED, SEA, EMBER, F_DISP, F_BODY, F_MONO

W, H, M = 1080, 1350, 80
ID = "resumen-20261212"
CORTE = "corte 5-dic-2026"

LAMINAS = [
    dict(kicker="RESUMEN DE LA SEMANA · CARIBE", pre="Bolívar 89 · Sucre 51", big="de cada 100",
         label="contratos de la semana, directos",
         body="Eso firmaron por contratación directa del 28 de noviembre al 4 de diciembre. Y hay 4 cifras más. Desliza."),
    dict(kicker="RADAR · 28 NOV AL 4 DIC", big="559 de 625", label="contratos directos en Bolívar",
         body="El porcentaje más alto del Caribe. En la otra punta, Sucre: 38 de 74. En todo el Caribe, "
              "1.206 de 1.498: 8 de cada 10. SECOP publica con rezago."),
    dict(kicker="CÓMO LEER SECOP · CÉDULA O NIT", big="9 de 10", label="contratos son con personas",
         body="Desde 2024, en las entidades territoriales del Caribe; en la Alcaldía de Cartagena, 96 de cada 100. "
              "Mira el tipo de documento del contratista: cédula es una persona, NIT casi siempre una empresa."),
    dict(kicker="RANKING · OFERENTE ÚNICO · ALCALDÍAS", big="88,5 % · 20,1 %", label="Planeta Rica · Cartagena",
         body="Procesos competitivos con una sola oferta desde 2024 (30 o más procesos). Más: Planeta Rica 88,5, "
              "La Jagua de Ibirico 82,6, Valledupar 81,2. Menos: Cartagena 20,1, Barranquilla 22,4, Luruaco 36,4. "
              "Caribe: 41,7."),
    dict(kicker="CONSEJO MIPYME · TECNOLOGÍA", big="37 de 100", label="procesos con una sola oferta",
         body="En compras de tecnología del Caribe desde 2024. Lee la ficha técnica el día que sale y usa las "
              "observaciones: si una especificación deja por fuera equipos equivalentes, pide por escrito que la aclaren."),
    dict(kicker="LICITACIONES · CARIBE", big="31", label="procesos para MiPymes",
         body="De mínima cuantía y selección abreviada hasta $500 millones, por $8.832 millones, que cerraban del "
              "11 de diciembre en adelante (al 5 de diciembre). Alertas gratis de tu sector: mareapublica.com/alertas"),
    dict(kicker="TE LEEMOS", cierre="¿Qué revisamos la próxima semana?",
         body="La contratación directa y el oferente único son legales en varios casos: no son una falla, son señales "
              "para revisar. Guárdalo y envíaselo a alguien de tu municipio."),
]


def mezcla(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def envolver(d, texto, f, ancho):
    lineas, act = [], ""
    for p in texto.split():
        prueba = (act + " " + p).strip()
        if d.textlength(prueba, font=f) <= ancho:
            act = prueba
        else:
            lineas.append(act)
            act = p
    if act:
        lineas.append(act)
    return lineas


def ajustar(d, texto, tam, ancho, peso=850):
    while tam > 60 and d.textlength(texto, font=F_DISP(tam, peso)) > ancho:
        tam -= 4
    return F_DISP(tam, peso)


def espaciado(d, xy, s, f, fill, sep=4):
    x, y = xy
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill)
        x += d.textlength(ch, font=f) + sep


def lamina(i, L):
    im = Image.new("RGB", (W, H))
    d = ImageDraw.Draw(im)
    for y in range(H):
        d.line((0, y, W, y), fill=mezcla(NIGHT2, NIGHT, y / H))
    # olas al pie
    for k in range(4):
        base = 1200 + k * 36
        pts = [(x, base + 9 * math.sin(x / 95 + k * 1.3)) for x in range(0, W + 10, 10)]
        d.line(pts, fill=mezcla(NIGHT, SEA, 0.18), width=2)
    # cabecera
    d.rounded_rectangle((M, 66, M + 36, 102), 8, fill=EMBER)
    espaciado(d, (M + 52, 66), "MAREA PÚBLICA", F_MONO(32), SALT, 3)
    n = f"{i + 1}/{len(LAMINAS)}"
    f = F_MONO(30)
    d.text((W - M - d.textlength(n, font=f), 68), n, font=f, fill=SEA)
    # cuerpo
    ancho = W - 2 * M
    bloques = []  # (alto, fn)
    fk = F_MONO(30)
    bloques.append((60, lambda y: espaciado(d, (M, y), L["kicker"], fk, SEA, 4)))
    if "cierre" in L:
        fc = F_DISP(92, 800)
        ls = envolver(d, L["cierre"], fc, ancho)
        for ln in ls:
            bloques.append((108, lambda y, ln=ln: d.text((M, y), ln, font=fc, fill=SALT)))
        bloques.append((40, lambda y: None))
    else:
        if L.get("pre"):
            fp = F_DISP(72, 800)
            bloques.append((92, lambda y: d.text((M, y), L["pre"], font=fp, fill=SALT)))
        fb = ajustar(d, L["big"], 210, ancho)
        alto_big = int(fb.size * 1.08)
        bloques.append((alto_big, lambda y: d.text((M - 6, y), L["big"], font=fb, fill=EMBER)))
        fl = ajustar(d, L["label"], 70, ancho, 800)
        bloques.append((int(fl.size * 1.85), lambda y: d.text((M, y), L["label"], font=fl, fill=SALT)))
    fbody = F_BODY(42, 400)
    for ln in envolver(d, L["body"], fbody, ancho):
        bloques.append((58, lambda y, ln=ln: d.text((M, y), ln, font=fbody, fill=mezcla(MUTED, SALT, 0.45))))
    total = sum(a for a, _ in bloques)
    y = max(180, (H - total) // 2 - 30)
    for a, fn in bloques:
        fn(y)
        y += a
    # pie
    fp = F_MONO(26)
    d.text((M, 1258), f"Fuente: SECOP II · {CORTE}", font=fp, fill=MUTED)
    s = "mareapublica.com"
    d.text((W - M - d.textlength(s, font=fp), 1258), s, font=fp, fill=MUTED)
    return im


def main():
    out = os.path.join(RAIZ, "site", "redes", "2026-12-12")
    os.makedirs(out, exist_ok=True)
    for i, L in enumerate(LAMINAS):
        p = os.path.join(out, f"{ID}_{i + 1}.jpg")
        lamina(i, L).save(p, quality=92)
        print(p)


if __name__ == "__main__":
    main()
