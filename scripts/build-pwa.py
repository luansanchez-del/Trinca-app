#!/usr/bin/env python3
"""Gera a versão web instalável (PWA) em pwa/ a partir de www/app.html (rode build-www.py antes).

Também publica app-android.html, que o APK baixa para se atualizar sozinho.

Publicada no GitHub Pages pelo branch gh-pages. Funciona no iPhone, Android e computador.
"""
import json, re, shutil, hashlib
from pathlib import Path

root = Path(__file__).resolve().parent.parent
out = root / "pwa"
if out.exists():
    shutil.rmtree(out)
out.mkdir()
shutil.copytree(root / "www" / "fonts", out / "fonts")
shutil.copytree(root / "www" / "vendor", out / "vendor")
shutil.copytree(root / "pwa-src" / "icons", out / "icons")

html = (root / "www" / "app.html").read_text(encoding="utf-8")
# cópia usada pelo APK para se atualizar sozinho
shutil.copy(root / "www" / "app.html", out / "app-android.html")
head_extra = """<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" type="image/png" sizes="192x192" href="icons/icon-192.png">
<link rel="apple-touch-icon" href="icons/apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<meta name="apple-mobile-web-app-title" content="Trinca">
<meta name="description" content="Treino, dieta e incentivo: feche os três lados do dia.">
<title>Trinca Builder</title>
<link rel="stylesheet" href="install.css">
"""
html = html.replace("</head>", head_extra + "</head>", 1)
html = html.replace("</body>", '<script src="install.js"></script>\n</body>', 1)
(out / "index.html").write_text(html, encoding="utf-8")
shutil.copy(root / "pwa-src" / "install.js", out / "install.js")
shutil.copy(root / "pwa-src" / "install.css", out / "install.css")

manifest = {
    "name": "Trinca Builder", "short_name": "Trinca",
    "description": "Treino, dieta e incentivo: feche os três lados do dia.",
    "lang": "pt-BR", "start_url": "./", "scope": "./", "display": "standalone", "orientation": "portrait",
    "background_color": "#0A0C0F", "theme_color": "#0A0C0F",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "icons/maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
(out / "manifest.webmanifest").write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")

files = sorted(str(p.relative_to(out)).replace("\\", "/") for p in out.rglob("*") if p.is_file())
version = hashlib.sha1("".join((out / f).read_bytes().hex()[:2000] for f in files).encode()).hexdigest()[:10]
sw = f"""/* Service worker: guarda o app para funcionar offline. Versão {version} */
const CACHE = "trinca-{version}";
const FILES = {json.dumps(["./"] + files)};
self.addEventListener("install", e => {{ e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); }});
self.addEventListener("activate", e => {{ e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); }});
self.addEventListener("fetch", e => {{
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  if (e.request.mode === "navigate") {{
    e.respondWith(fetch(e.request).then(r => {{ const c = r.clone(); caches.open(CACHE).then(x => x.put("./", c)); return r; }}).catch(() => caches.match("./")));
    return;
  }}
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
}});
"""
(out / "sw.js").write_text(sw, encoding="utf-8")
(out / ".nojekyll").write_text("")
print(f"pwa/ gerado ({len(files)} arquivos, versão {version})")
