#!/usr/bin/env python3
"""Gera www/index.html (app Android) a partir de web/trinca.html (versão do Claude).

Troca as fontes do Google por fontes locais (www/fonts) e acrescenta o
esqueleto HTML que o claude.ai adiciona sozinho ao publicar.
"""
import re
from pathlib import Path

root = Path(__file__).resolve().parent.parent
body = (root / "web" / "trinca.html").read_text(encoding="utf-8")
body = re.sub(r'<link rel="preconnect"[^>]*>\n?', "", body)
body = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^"]*">',
              '<link rel="stylesheet" href="fonts/fonts.css">', body)
head = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0A0C0F">
<style>:root{color-scheme:light;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0;font:14px system-ui,-apple-system,"Segoe UI",sans-serif}img{max-width:100%}[hidden]{display:none!important}</style>
</head><body>
"""
(root / "www" / "index.html").write_text(head + body + "\n</body></html>\n", encoding="utf-8")
print("www/index.html gerado")
