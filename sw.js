/* Service worker: guarda o app para funcionar offline. Versão c2c1595558 */
const CACHE = "trinca-c2c1595558";
const FILES = ["./", "fonts/054cc2e125.woff2", "fonts/07c3c732a9.woff2", "fonts/0c1b7ebd82.woff2", "fonts/1020c1bc28.woff2", "fonts/17ef8a066a.woff2", "fonts/44e2801078.woff2", "fonts/4a2043af1d.woff2", "fonts/60204daa91.woff2", "fonts/7abf448294.woff2", "fonts/acf24d767f.woff2", "fonts/cb0840154f.woff2", "fonts/ced6a51bc8.woff2", "fonts/e05ecec046.woff2", "fonts/eb4f372776.woff2", "fonts/edff7eef48.woff2", "fonts/f7790b039d.woff2", "fonts/fonts.css", "icons/apple-touch-icon.png", "icons/icon-192.png", "icons/icon-512.png", "icons/maskable-512.png", "index.html", "install.css", "install.js", "manifest.webmanifest"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FILES)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  const u = new URL(e.request.url);
  if (e.request.method !== "GET" || u.origin !== location.origin) return;
  if (e.request.mode === "navigate") {
    e.respondWith(fetch(e.request).then(r => { const c = r.clone(); caches.open(CACHE).then(x => x.put("./", c)); return r; }).catch(() => caches.match("./")));
    return;
  }
  e.respondWith(caches.match(e.request).then(r => r || fetch(e.request)));
});
