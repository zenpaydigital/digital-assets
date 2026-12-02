#!/usr/bin/env python3
"""Renderiza posts e carrosséis da ZenPay em PNG 1080×1350 só com Pillow (sem navegador, sem internet).

Feito para o sandbox de código do ChatGPT e de outras IAs, mas funciona em qualquer máquina:

    python3 render_post.py exemplo-carrossel.json saida/

O JSON descreve os slides (ver exemplo-carrossel.json e LEIA-ME.md). Layouts:
Campos comuns: layout, rotulo (texto no topo à direita) ou selo (pílula âmbar), titulo, apoio,
rodape_esq (padrão @zenpay.digital), rodape_dir, pagina (automática em carrossel), seta (true = chevron).
Use só letras, números e pontuação comum: emoji e setas Unicode não existem nas fontes da marca.

    capa      degradê azul, título grande, linha de apoio, bloco de código opcional
    claro     fundo claro, título e grade de cards
    escuro    fundo escuro, título e grade de cards
    duvida    fundo azul, pergunta e card de resposta ("Sim." / "Não.")
    chamada   degradê azul, título, passos numerados e endereço em destaque

Fontes e logos são procurados ao lado deste arquivo (fonts/, logos/) ou no repositório
zenpaydigital/digital-assets (assets/fonts/ttf, assets/logos/zenpay).
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
S = 2  # renderiza em 2x e reduz, para bordas suaves
W, H = 1080, 1350
PAD_X, PAD_TOP, PAD_BOTTOM = 88, 88, 80

C = {
    "blue": "#0071BC", "blue_deep": "#04396A", "amber": "#DCA11D", "surface": "#F4FAFF",
    "white": "#FFFFFF", "ink900": "#1A1F2C", "ink800": "#1E2330", "ink700": "#252B36",
    "ink600": "#3F4756", "grey500": "#A2ACBD", "grey400": "#C2C9D5",
}


# ---------------------------------------------------------------- recursos
def find(*candidates):
    for c in candidates:
        if c.exists():
            return c
    raise FileNotFoundError("Não encontrei: " + " | ".join(str(c) for c in candidates))


def font_path(name):
    return find(HERE / "fonts" / name, HERE.parent / "assets/fonts/ttf" / name)


FONT_FILES = {
    "slab700": "RobotoSlab-Bold.ttf", "slab600": "RobotoSlab-SemiBold.ttf",
    "sans400": "NunitoSans-Regular.ttf", "sans600": "NunitoSans-SemiBold.ttf",
    "mono500": "JetBrainsMono-Medium.ttf",
}
_cache = {}


def font(kind, size):
    key = (kind, size)
    if key not in _cache:
        _cache[key] = ImageFont.truetype(str(font_path(FONT_FILES[kind])), int(size * S))
    return _cache[key]


def logo():
    p = find(HERE / "logos/zenpay-logo-horizontal.png", HERE.parent / "assets/logos/zenpay/zenpay-logo-horizontal.png")
    return Image.open(p).convert("RGBA")


# ---------------------------------------------------------------- texto
def text_width(txt, f, ls=0.0):
    return f.getlength(txt) + ls * S * max(len(txt) - 1, 0)


def wrap(txt, f, max_w, ls=0.0):
    lines = []
    for para in str(txt).split("\n"):
        cur = ""
        for word in para.split():
            test = (cur + " " + word).strip()
            if cur and text_width(test, f, ls) > max_w * S:
                lines.append(cur)
                cur = word
            else:
                cur = test
        lines.append(cur)
    return lines


def draw_line(d, xy, txt, f, fill, ls=0.0):
    x, y = xy
    if not ls:
        d.text((x * S, y * S), txt, font=f, fill=fill)
        return
    cx = x * S
    for ch in txt:
        d.text((cx, y * S), ch, font=f, fill=fill)
        cx += f.getlength(ch) + ls * S


class Block:
    """Parágrafo já quebrado em linhas, com altura conhecida (em px de 1x)."""

    def __init__(self, txt, kind, size, lh, max_w, color, ls_em=0.0, min_size=None, max_lines=None):
        self.color, self.lh = color, lh
        while True:
            self.f = font(kind, size)
            self.ls = ls_em * size
            self.lines = wrap(txt, self.f, max_w, self.ls)
            too_wide = any(text_width(l, self.f, self.ls) > max_w * S for l in self.lines)
            if not min_size or size <= min_size or (not too_wide and (not max_lines or len(self.lines) <= max_lines)):
                break
            size -= 4
        self.size = size
        self.h = round(len(self.lines) * size * lh) if txt else 0

    def draw(self, d, x, y, align="left", box_w=None):
        for i, line in enumerate(self.lines):
            lx = x
            if align == "right" and box_w:
                lx = x + box_w - text_width(line, self.f, self.ls) / S
            # centraliza a linha na altura de linha (como no CSS)
            ty = y + i * self.size * self.lh + (self.size * self.lh - self.size * 1.18) / 2
            draw_line(d, (lx, ty), line, self.f, self.color, self.ls)


# ---------------------------------------------------------------- fundos
def solid(color):
    return Image.new("RGBA", (W * S, H * S), color)


def gradient_bg(glow=True):
    w, h = W * S, H * S
    mask = Image.linear_gradient("L").resize((w * 2, h * 2)).rotate(15, resample=Image.BICUBIC)
    mask = mask.crop((w // 2, h // 2, w // 2 + w, h // 2 + h))
    bg = Image.composite(Image.new("RGBA", (w, h), C["blue"]), Image.new("RGBA", (w, h), C["blue_deep"]), mask)
    if glow:  # brilho âmbar no canto inferior direito
        rx, ry = 900 * S, 500 * S
        rad = Image.radial_gradient("L").resize((rx * 2, ry * 2))
        alpha = rad.point(lambda v: int(max(0.0, 1 - (v / 128) / 0.7) * 0.55 * 255))
        amber = Image.new("RGBA", (rx * 2, ry * 2), C["amber"])
        bg.paste(amber, (w - rx, h - ry), alpha)
    return bg


# ---------------------------------------------------------------- partes comuns
def header(img, d, s, light_bg):
    lg = logo()
    lw = 200 * S
    lh = round(lg.height * lw / lg.width)
    img.alpha_composite(lg.resize((lw, lh), Image.LANCZOS), (PAD_X * S, int((PAD_TOP + (80 - lh / S) / 2) * S)))
    right = PAD_X + (W - 2 * PAD_X)
    if s.get("selo"):
        f = font("sans600", 28)
        tw = text_width(s["selo"], f) / S
        x0, y0 = right - tw - 48, PAD_TOP + 40 - 26
        d.rounded_rectangle([x0 * S, y0 * S, right * S, (y0 + 52) * S], radius=26 * S, fill=C["amber"])
        draw_line(d, (x0 + 24, y0 + 9), s["selo"], f, C["ink900"])
    elif s.get("rotulo"):
        f = font("sans600", 28)
        tw = text_width(s["rotulo"], f) / S
        draw_line(d, (right - tw, PAD_TOP + 40 - 18), s["rotulo"], f, C["ink600"] if light_bg else C["surface"])
    return PAD_TOP + 80


def footer(d, s, color):
    f = font("sans400", 24)
    y = H - PAD_BOTTOM - 30
    left = s.get("rodape_esq", "@zenpay.digital")
    right = s.get("pagina") or s.get("rodape_dir", "")
    if s.get("codigo") and not s.get("pagina") and not s.get("rodape_dir"):
        right = "Exemplo ilustrativo"
    draw_line(d, (PAD_X, y), left, f, color)
    if s.get("seta"):  # chevron "deslize", desenhado (setas Unicode não existem nas fontes da marca)
        x = PAD_X + text_width(left, f) / S + 28
        d.line([(x * S, (y + 4) * S), ((x + 12) * S, (y + 16) * S), (x * S, (y + 28) * S)], fill=color, width=3 * S, joint="curve")
    if right:
        draw_line(d, (W - PAD_X - text_width(right, f) / S, y), right, f, color)
    return y - 10


CARD_STYLES = {
    "claro": [(C["blue"], C["white"], C["surface"]), (C["ink700"], C["surface"], C["grey400"]),
              (C["amber"], C["ink900"], C["ink900"]), (C["grey400"], C["ink900"], C["ink700"])],
    "escuro": [(C["blue"], C["white"], C["surface"]), (C["surface"], C["ink900"], C["ink600"]),
               (C["amber"], C["ink900"], C["ink900"]), (C["grey400"], C["ink900"], C["ink700"])],
}


def cards(d, items, style, top, bottom):
    n = len(items)
    cols = 1 if n <= 2 else 2
    rows = (n + cols - 1) // cols
    gap, inner = 24, W - 2 * PAD_X
    cw = (inner - gap * (cols - 1)) / cols
    ch = (bottom - top - gap * (rows - 1)) / rows
    for i, it in enumerate(items):
        bg, tc, xc = CARD_STYLES[style][i % 4]
        x = PAD_X + (i % cols) * (cw + gap)
        y = top + (i // cols) * (ch + gap)
        d.rounded_rectangle([x * S, y * S, (x + cw) * S, (y + ch) * S], radius=24 * S, fill=bg)
        t = Block(it.get("titulo", ""), "slab700", 38, 1.15, cw - 72, tc, min_size=28, max_lines=2)
        b = Block(it.get("texto", ""), "sans400", 27, 1.4, cw - 72, xc)
        t.draw(d, x + 36, y + 36)
        b.draw(d, x + 36, y + 36 + t.h + 12)


# ---------------------------------------------------------------- layouts
def render(s):
    layout = s.get("layout", "claro")
    inner = W - 2 * PAD_X
    light = layout == "claro"
    img = {"capa": lambda: gradient_bg(), "chamada": lambda: gradient_bg(), "duvida": lambda: solid(C["blue"]),
           "escuro": lambda: solid(C["ink700"]), "claro": lambda: solid(C["surface"])}[layout]()
    d = ImageDraw.Draw(img)
    top = header(img, d, s, light)
    foot_color = C["ink600"] if light else (C["grey500"] if layout == "escuro" else C["surface"])
    bottom = footer(d, s, foot_color)

    if layout in ("capa", "chamada"):
        title = Block(s.get("titulo", ""), "slab700", 128 if layout == "capa" else 100, 1.04, inner, C["surface"], -0.02, 72, 5)
        apoio = Block(s.get("apoio", ""), "sans400", 36, 1.4, inner - 60, C["surface"])
        parts = [title, apoio]
        extra_h = 0
        if s.get("codigo"):
            extra_h = 176
        if s.get("passos"):
            extra_h = len(s["passos"]) * 72
        if s.get("destaque"):
            extra_h += 112
        gaps = 40 if apoio.h else 0
        total = title.h + gaps + apoio.h + (64 + extra_h if extra_h else 0)
        y = top + (bottom - top - total) / 2 + 20
        title.draw(d, PAD_X, y)
        y += title.h + gaps
        apoio.draw(d, PAD_X, y)
        y += apoio.h + 64
        if s.get("codigo"):
            c = s["codigo"]
            d.rounded_rectangle([PAD_X * S, y * S, (W - PAD_X) * S, (y + 176) * S], radius=24 * S, fill=C["surface"])
            fm = font("mono500", 26)
            verb, _, rest = c.get("linha1", "").partition(" ")
            draw_line(d, (PAD_X + 40, y + 42), verb, fm, C["blue"])
            draw_line(d, (PAD_X + 40 + (text_width(verb + " ", fm)) / S, y + 42), rest, fm, C["ink800"])
            draw_line(d, (PAD_X + 40, y + 104), c.get("linha2", ""), fm, C["ink800"])
            if c.get("selo"):
                f = font("sans600", 22)
                tw = text_width(c["selo"], f) / S
                x1 = W - PAD_X - 40
                d.rounded_rectangle([(x1 - tw - 36) * S, (y + 36) * S, x1 * S, (y + 80) * S], radius=22 * S, fill=C["amber"])
                draw_line(d, (x1 - tw - 18, y + 43), c["selo"], f, C["ink900"])
        for i, passo in enumerate(s.get("passos", [])):
            d.ellipse([PAD_X * S, (y + 4) * S, (PAD_X + 48) * S, (y + 52) * S], fill=C["amber"])
            fn = font("slab700", 26)
            draw_line(d, (PAD_X + 24 - text_width(str(i + 1), fn) / S / 2, y + 10), str(i + 1), fn, C["ink900"])
            draw_line(d, (PAD_X + 72, y + 8), passo, font("sans400", 32), C["surface"])
            y += 72
        if s.get("destaque"):
            y += 24
            f = font("slab700", 44)
            tw = text_width(s["destaque"], f) / S
            d.rounded_rectangle([PAD_X * S, y * S, (PAD_X + tw + 72) * S, (y + 88) * S], radius=44 * S, fill=C["surface"])
            draw_line(d, (PAD_X + 36, y + 16), s["destaque"], f, C["blue"])

    elif layout in ("claro", "escuro"):
        tcolor = C["ink800"] if light else C["surface"]
        title = Block(s.get("titulo", ""), "slab700", 100, 1.05, inner, tcolor, -0.02, 64, 3)
        y = top + 56
        title.draw(d, PAD_X, y)
        y += title.h + 48
        apoio = Block(s.get("apoio", ""), "sans400", 32, 1.4, inner, C["ink600"] if light else C["grey400"])
        if apoio.h:
            apoio.draw(d, PAD_X, y - 16)
            y += apoio.h + 32
        if s.get("cards"):
            cards(d, s["cards"], layout, y, bottom - 36)

    elif layout == "duvida":
        title = Block(s.get("titulo", ""), "slab700", 100, 1.05, inner, C["white"], -0.02, 64, 5)
        r = s.get("resposta", {})
        ini = Block(r.get("inicio", ""), "slab700", 60, 1.1, inner - 96, C["blue"])
        txt = Block(r.get("texto", ""), "sans400", 33, 1.45, inner - 96, C["ink600"])
        card_h = 96 + ini.h + 20 + txt.h
        free = bottom - top - title.h - card_h
        gap = free / 3
        y = top + gap
        title.draw(d, PAD_X, y)
        y += title.h + gap
        d.rounded_rectangle([PAD_X * S, y * S, (W - PAD_X) * S, (y + card_h) * S], radius=28 * S, fill=C["surface"])
        ini.draw(d, PAD_X + 48, y + 48)
        txt.draw(d, PAD_X + 48, y + 48 + ini.h + 20)

    return img.resize((W, H), Image.LANCZOS).convert("RGB")


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
    out = Path(sys.argv[2])
    out.mkdir(parents=True, exist_ok=True)
    name = spec.get("nome", "zenpay-post")
    slides = spec["slides"]
    for i, s in enumerate(slides, 1):
        if len(slides) > 1 and "pagina" not in s:
            s["pagina"] = f"{i}/{len(slides)}"
        p = out / (f"{name}-{i}.png" if len(slides) > 1 else f"{name}.png")
        render(s).save(p, optimize=True)
        print("ok", p)


if __name__ == "__main__":
    main()
