/* Instalação do PWA: botão no Android/computador e instruções no iPhone */
(function(){
  if ("serviceWorker" in navigator) addEventListener("load", () => navigator.serviceWorker.register("sw.js").catch(() => {}));
  const standalone = matchMedia("(display-mode: standalone)").matches || navigator.standalone;
  if (standalone) return;
  let dismissed = false; try { dismissed = localStorage.getItem("trinca-install-off") === "1"; } catch {}
  if (dismissed) return;
  const ios = /iphone|ipad|ipod/i.test(navigator.userAgent) || (navigator.platform === "MacIntel" && navigator.maxTouchPoints > 1);
  let deferred = null;
  const bar = document.createElement("div");
  bar.className = "install-bar"; bar.hidden = true;
  bar.innerHTML = '<div class="ib-txt"><b>Instale o Trinca Builder</b><span></span></div><button class="btn primary small ib-go">Instalar</button><button class="ib-x" aria-label="Fechar">×</button>';
  document.body.appendChild(bar);
  const txt = bar.querySelector("span"), go = bar.querySelector(".ib-go");
  bar.querySelector(".ib-x").onclick = () => { bar.hidden = true; try { localStorage.setItem("trinca-install-off", "1"); } catch {} };
  if (ios) {
    txt.textContent = "No Safari, toque em Compartilhar e depois em “Adicionar à Tela de Início”.";
    go.hidden = true; setTimeout(() => bar.hidden = false, 1500);
  }
  addEventListener("beforeinstallprompt", e => { e.preventDefault(); deferred = e; txt.textContent = "Abre em tela cheia e funciona sem internet."; bar.hidden = false; });
  go.onclick = async () => { if (!deferred) return; deferred.prompt(); await deferred.userChoice.catch(() => {}); deferred = null; bar.hidden = true; };
  addEventListener("appinstalled", () => bar.hidden = true);
})();
