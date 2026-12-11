/* IELTS Word Bank service worker (WORKFLOW §142): keeps the page itself so the app opens offline.
   Data JSON and audio are kept by the page in IndexedDB; this worker only passes them through. */
const V = "wb-shell-ba9ebc232b2e";
const SHELL = ["./", "index.html", "manifest.webmanifest", "icon-180.png", "icon-192.png", "icon-512.png", "fonts/fonts.css", "fonts/atkinson-hyperlegible-latin-400-italic.woff2", "fonts/atkinson-hyperlegible-latin-400-normal.woff2", "fonts/atkinson-hyperlegible-latin-700-normal.woff2", "fonts/familjen-grotesk-latin-600-normal.woff2", "fonts/familjen-grotesk-latin-700-normal.woff2", "fonts/jetbrains-mono-latin-400-normal.woff2", "fonts/jetbrains-mono-latin-600-normal.woff2", "fonts/noto-sans-latin-400-normal.woff2", "fonts/noto-sans-latin-500-normal.woff2"];
self.addEventListener("install", e => { e.waitUntil(caches.open(V).then(c => c.addAll(SHELL)).then(() => self.skipWaiting())) });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith("wb-shell-") && k !== V).map(k => caches.delete(k)))).then(() => self.clients.claim())) });
const page = req => new Promise(res => {
  let done = false; const fin = r => { if (!done && r) { done = true; res(r) } };
  const cached = () => caches.match("index.html", { ignoreSearch: true });
  /* network first (new versions show up), but never wait more than 3 s: then the kept copy */
  const t = setTimeout(() => cached().then(fin), 3000);
  fetch(req).then(r => {
    if (r && r.ok && r.type === "basic") { const c = r.clone(); caches.open(V).then(x => x.put("index.html", c)); clearTimeout(t); fin(r) }
    else cached().then(k => fin(k || r))
  }).catch(() => cached().then(k => fin(k || Response.error())));
});
self.addEventListener("fetch", e => {
  const req = e.request; if (req.method !== "GET") return;
  const u = new URL(req.url); if (u.origin !== location.origin) return;
  if (req.mode === "navigate" || /\/(index\.html)?$/.test(u.pathname)) { e.respondWith(page(req)); return }
  const name = u.pathname.split("/").pop();
  if (SHELL.some(p => p.split("/").pop() === name) && !/\.json$/.test(name)) {
    e.respondWith(caches.match(req, { ignoreSearch: true }).then(r => r || fetch(req)));
  }
});
