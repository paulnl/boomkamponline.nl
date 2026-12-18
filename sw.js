const CACHE_NAME = 'boomkamp-v3';
const ASSETS = [
  '/',
  '/index.html',
  '/main.js',
  '/content.json',
  '/llms.txt',
  '/images/banner-top01.webp',
  '/images/banner-top01-mobile.webp',
  '/images/paul.png',
  '/images/logo-full-dark.png',
  '/images/kieskunstgras_v1.webp',
  '/images/sandrabedruktLogo.webp',
  '/images/logo_schuco.webp',
  '/images/og-image.jpg'
];

self.addEventListener('install', event => {
  self.skipWaiting();
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => cache.addAll(ASSETS))
  );
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(keys => Promise.all(
      keys.filter(key => key !== CACHE_NAME).map(key => caches.delete(key))
    )).then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', event => {
  if (event.request.method !== 'GET') return;
  event.respondWith(
    caches.match(event.request).then(response => {
      return response || fetch(event.request);
    })
  );
});
