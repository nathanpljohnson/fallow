import hashlib, json, struct, zlib
from pathlib import Path
R = Path(__file__).parent; src, dist = R / 'src', R / 'dist'; dist.mkdir(exist_ok=True)
rd = lambda n: (src / n).read_text()
html = rd('index.html').replace('/*CSS*/', rd('style.css')).replace('/*JS*/', '\n'.join(rd(n + '.js') for n in ['audio', 'gl', 'art', 'data', 'game', 'view', 'ui']))
(dist / 'index.html').write_text(html)
(dist / 'manifest.json').write_text(json.dumps({'name': 'Fallow', 'short_name': 'Fallow', 'start_url': './', 'display': 'standalone', 'background_color': '#1b1620', 'theme_color': '#1b1620', 'icons': [{'src': 'icon.png', 'sizes': '180x180', 'type': 'image/png'}]}))
ver = hashlib.sha256(html.encode()).hexdigest()[:10]
(dist / 'sw.js').write_text("const V='fallow-%s';\nself.addEventListener('install',e=>e.waitUntil(caches.open(V).then(c=>c.addAll(['./','index.html','manifest.json','icon.png'])).then(()=>self.skipWaiting())));\nself.addEventListener('activate',e=>e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(n=>n.startsWith('fallow-')&&n!==V).map(n=>caches.delete(n)))).then(()=>self.clients.claim())));\nself.addEventListener('fetch',e=>{if(e.request.method==='GET')e.respondWith(caches.match(e.request,{ignoreSearch:true}).then(r=>r||fetch(e.request)));});\n" % ver)
art = ['....l..l....', '...lgGgl....', '....lggl....', '.....gg.....', '...wwwwww...', '..wwwwwwww..', '..wwwwwwqw..', '..wwwwwqqw..', '..qwwwqqqq..', '...qqqqqq...', '....qqqq....', '.....qq.....']
pal = {'l': '#a7d46a', 'g': '#69b257', 'G': '#3b7a48', 'w': '#fdf4ea', 'q': '#e98fa6'}; hx = lambda c: tuple(int(c[i:i + 2], 16) for i in (1, 3, 5)); N, k = 180, 12
px = [[hx('#f0b56c') if y < 70 else hx('#8a5a3c') if (y // 10) % 2 else hx('#a06c48') for _ in range(N)] for y in range(N)]
for j, r in enumerate(art):
    for i, c in enumerate(r):
        if c != '.':
            for a in range(k):
                for b in range(k): px[18 + j * k + a][18 + i * k + b] = hx(pal[c])
raw = b''.join(b'\0' + bytes(v for p in r for v in p) for r in px); ch = lambda t, d: struct.pack('>I', len(d)) + t + d + struct.pack('>I', zlib.crc32(t + d))
(dist / 'icon.png').write_bytes(b'\x89PNG\r\n\x1a\n' + ch(b'IHDR', struct.pack('>IIBBBBB', N, N, 8, 2, 0, 0, 0)) + ch(b'IDAT', zlib.compress(raw)) + ch(b'IEND', b''))
print('built', len(html), 'bytes', ver)
