/* Omom PWA Service Worker
 * - 页面导航：网络优先，离线回退到缓存页面或首页
 * - index.json：网络优先，保证搜索索引及时更新
 * - 同源静态资源：缓存优先（Hugo 指纹文件适合长期缓存）
 */
var CACHE = "omom-v1";
var CORE = [
  "/",
  "/index.json",
  "/manifest.webmanifest",
  "/icons/pwa/icon-192.png",
  "/icons/pwa/icon-512.png"
];

self.addEventListener("install", function (event) {
  event.waitUntil(
    caches.open(CACHE).then(function (cache) {
      return Promise.all(CORE.map(function (url) {
        return fetch(new Request(url, { cache: "reload" })).then(function (res) {
          if (res && res.ok) return cache.put(url, res);
        }).catch(function () {});
      }));
    }).then(function () {
      return self.skipWaiting();
    })
  );
});

self.addEventListener("activate", function (event) {
  event.waitUntil(
    caches.keys().then(function (keys) {
      return Promise.all(keys.map(function (key) {
        if (key !== CACHE) return caches.delete(key);
      }));
    }).then(function () {
      return self.clients.claim();
    })
  );
});

function putInCache(request, response) {
  if (!response || !response.ok || response.type !== "basic") return;
  caches.open(CACHE).then(function (cache) { cache.put(request, response); }).catch(function () {});
}

function offlineFallback() {
  return caches.match("/").then(function (res) {
    if (res) return res;
    return new Response(
      '<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>离线</title><body style="font-family:system-ui,sans-serif;padding:48px 24px;text-align:center;color:#1f2937"><h1>当前离线</h1><p>网络恢复后刷新页面即可继续浏览。</p></body>',
      { status: 200, headers: { "Content-Type": "text/html; charset=utf-8" } }
    );
  });
}

self.addEventListener("fetch", function (event) {
  var request = event.request;
  if (request.method !== "GET") return;
  var url = new URL(request.url);
  if (url.origin !== self.location.origin) return;
  if (url.pathname.endsWith("/sw.js")) return;

  if (request.mode === "navigate") {
    event.respondWith(
      fetch(request).then(function (res) {
        putInCache(request, res.clone());
        return res;
      }).catch(function () {
        return caches.match(request).then(function (cached) {
          return cached || offlineFallback();
        });
      })
    );
    return;
  }

  if (url.pathname === "/index.json") {
    event.respondWith(
      fetch(request).then(function (res) {
        putInCache(request, res.clone());
        return res;
      }).catch(function () {
        return caches.match(request).then(function (cached) {
          return cached || new Response("[]", { headers: { "Content-Type": "application/json" } });
        });
      })
    );
    return;
  }

  event.respondWith(
    caches.match(request).then(function (cached) {
      if (cached) return cached;
      return fetch(request).then(function (res) {
        putInCache(request, res.clone());
        return res;
      });
    })
  );
});
