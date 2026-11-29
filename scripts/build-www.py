#!/usr/bin/env python3
"""Gera o app Android em www/ a partir de web/trinca.html (versão do Claude).

- www/app.html: o app completo, com fontes locais e um carimbo de versão (trinca-build).
- www/index.html: carregador. Abre a versão mais nova entre a embutida (app.html)
  e a baixada do GitHub Pages (guardada no aparelho). Assim o APK se atualiza
  sozinho sem mudar de endereço e sem perder os dados.
"""
import re, time
from pathlib import Path

root = Path(__file__).resolve().parent.parent
body = (root / "web" / "trinca.html").read_text(encoding="utf-8")
body = re.sub(r'<link rel="preconnect"[^>]*>\n?', "", body)
body = re.sub(r'<link rel="stylesheet" href="https://fonts.googleapis.com[^"]*">',
              '<link rel="stylesheet" href="fonts/fonts.css">', body)
build = str(int(time.time()))
import json
fb_cfg = json.loads((root / "firebase-config.json").read_text(encoding="utf-8"))
fb_boot = """<script>
window.TRINCA_FB = %s;
window.trincaFbReady = (async () => {
  const load = src => new Promise((res, rej) => { const s = document.createElement("script"); s.src = src; s.onload = res; s.onerror = rej; document.head.appendChild(s); });
  for (const f of ["firebase-app-compat.js", "firebase-auth-compat.js", "firebase-firestore-compat.js"]) {
    try { await load("vendor/" + f); } catch { await load("https://luansanchez-del.github.io/Trinca-app/vendor/" + f); }
  }
  return window.firebase;
})().catch(() => null);
</script>
""" % json.dumps(fb_cfg)
head = f"""<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0A0C0F">
<meta name="trinca-build" content="{build}">
<style>:root{{color-scheme:dark;padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}}body{{margin:0;font:14px system-ui,-apple-system,"Segoe UI",sans-serif;background:#0A0C0F}}img{{max-width:100%}}[hidden]{{display:none!important}}</style>
</head><body>
""".replace("</head>", fb_boot + "</head>")
(root / "www" / "app.html").write_text(head + body + "\n</body></html>\n", encoding="utf-8")

loader = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="theme-color" content="#0A0C0F">
<style>html,body{margin:0;height:100%;background:#0A0C0F}</style>
</head><body>
<script>
(async () => {
  const buildOf = h => +((h || "").match(/name="trinca-build" content="(\\d+)"/) || [])[1] || 0;
  let local = "", cached = "";
  try { local = await (await fetch("app.html", { cache: "no-store" })).text(); } catch {}
  try { cached = localStorage.getItem("trinca-remote-html") || ""; } catch {}
  const html = buildOf(cached) > buildOf(local) ? cached : local;
  if (!html) { document.body.innerHTML = '<p style="color:#fff;font:16px sans-serif;padding:24px">Não foi possível abrir o app. Reinstale o Trinca Builder.</p>'; return; }
  document.open(); document.write(html); document.close();
})();
</script>
</body></html>
"""
(root / "www" / "index.html").write_text(loader, encoding="utf-8")
print(f"www/app.html e www/index.html gerados (versão {build})")
