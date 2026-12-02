#!/usr/bin/env python3
"""Gera ai-kit/: versão em texto dos recursos da marca, para IAs que não instalam skills
nem baixam binários (ChatGPT, Gemini, Claude sem shell etc.).

  ai-kit/fonts-cdn.css     @font-face apontando para o CDN (jsDelivr) + variáveis de cor
  ai-kit/brand-kit.css     mesmas fontes embutidas em base64 (funciona offline / em sandbox)
  ai-kit/logos.md          logos como URL de CDN, data URI e SVG inline
  ai-kit/templates/*.html  templates da skill zenpay-social prontos para abrir no navegador

Uso: python3 scripts/build-ai-kit.py [diretório-de-saída]   (padrão: ai-kit)
"""
import base64
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "ai-kit"
CDN = "https://cdn.jsdelivr.net/gh/zenpaydigital/digital-assets@main"

FONTS = [  # família, peso, arquivo
    ("Roboto Slab", 600, "assets/fonts/web/roboto-slab-latin-600-normal.woff2"),
    ("Roboto Slab", 700, "assets/fonts/web/roboto-slab-latin-700-normal.woff2"),
    ("Nunito Sans", 400, "assets/fonts/web/nunito-sans-latin-400-normal.woff2"),
    ("Nunito Sans", 600, "assets/fonts/web/nunito-sans-latin-600-normal.woff2"),
    ("JetBrains Mono", 500, "assets/fonts/web/jetbrains-mono-latin-500-normal.woff2"),
]

LOGOS = [  # arquivo, descrição
    ("assets/logos/zenpay/zenpay-logo-horizontal.png", "ZenPay · logo principal (500×180, wordmark branco em retângulo azul). Topo dos posts em 200×72px."),
    ("assets/logos/zenpay/zenpay-wordmark-white-140x44.png", "ZenPay · wordmark branco, fundo transparente, para fundos escuros (só tamanhos pequenos)."),
    ("assets/logos/zenpay/zenpay-wordmark-blue-140x44.png", "ZenPay · wordmark azul, fundo transparente, para fundos claros (só tamanhos pequenos)."),
    ("assets/logos/zenpay/zenpay-symbol.svg", "ZenPay · símbolo Z em quadrado azul (avatar, ícone)."),
    ("assets/logos/autozen/autozen-logo.svg", "AutoZen · logo completo (escudo + AUTOZEN Automação). Só para peças do produto AutoZen."),
]

MIME = {".png": "image/png", ".svg": "image/svg+xml", ".woff2": "font/woff2", ".jpg": "image/jpeg"}
HEADER = "/* Gerado por scripts/build-ai-kit.py. Não edite à mão. */\n"


def data_uri(rel):
    p = ROOT / rel
    return f"data:{MIME[p.suffix]};base64,{base64.b64encode(p.read_bytes()).decode()}"


def color_vars():
    colors = json.loads((ROOT / "brand/tokens.json").read_text())["colors"]
    lines = [f"  --zp-{k}: {v['hex']};" for k, v in colors.items() if isinstance(v, dict)]
    return ":root {\n" + "\n".join(lines) + "\n}\n"


def font_faces(src):
    return "".join(
        f"@font-face{{font-family:'{fam}';font-weight:{w};font-style:normal;font-display:block;"
        f"src:url({src(path)}) format('woff2');}}\n"
        for fam, w, path in FONTS
    )


def build():
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "templates").mkdir(exist_ok=True)

    (OUT / "fonts-cdn.css").write_text(HEADER + font_faces(lambda p: f"{CDN}/{p}") + color_vars())
    (OUT / "brand-kit.css").write_text(HEADER + font_faces(data_uri) + color_vars())

    md = [
        "# Logos ZenPay e AutoZen em texto",
        "",
        "Gerado por `scripts/build-ai-kit.py`. Use **exatamente** estes arquivos; nunca redesenhe, recolora ou recrie um logo.",
        "",
        "- **URL de CDN**: use em HTML que o usuário vai abrir no navegador (`<img src=\"...\">`).",
        "- **Data URI**: use quando não houver internet (sandbox de código) ou para um arquivo 100% autocontido.",
        "- Para decodificar em Python: `base64.b64decode(data_uri.split(',', 1)[1])`.",
        "",
    ]
    for rel, desc in LOGOS:
        p = ROOT / rel
        md += [f"## `{p.name}`", "", desc, "", f"- CDN: {CDN}/{rel}", ""]
        if p.suffix == ".svg":
            md += ["SVG inline:", "", "```svg", p.read_text().strip(), "```", ""]
        md += ["Data URI:", "", "```text", data_uri(rel), "```", ""]
    (OUT / "logos.md").write_text("\n".join(md))

    logo_cdn = f"{CDN}/assets/logos/zenpay/zenpay-logo-horizontal.png"
    for t in sorted((ROOT / "skills/zenpay-social/templates").glob("*.html")):
        html = t.read_text()
        html = re.sub(r'<link[^>]*fonts\.googleapis[^>]*>', f'<link rel="stylesheet" href="{CDN}/ai-kit/fonts-cdn.css">', html)
        html = html.replace("../assets/logos/zenpay-wordmark.png", logo_cdn)
        html = html.replace("../assets/logos/zenpay-icon.jpg", f"{CDN}/assets/logos/zenpay/zenpay-symbol-500.png")
        (OUT / "templates" / t.name).write_text(html.replace("<!doctype html>", "<!doctype html>\n<!-- Gerado por scripts/build-ai-kit.py a partir de skills/zenpay-social/templates. Abra direto no navegador. -->", 1))


if __name__ == "__main__":
    build()
