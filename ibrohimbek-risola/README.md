# Ibrohimbek qo‘rboshi (1889–1932): hayoti, kurashi va tarixiy taqdiri

Ilmiy-ommabop risola (o‘zbek tilida, lotin yozuvi), A4, 31 sahifa: muqova, annotatsiya, mundarija, kirish, 7 bob, xulosa, 5 ilova, adabiyotlar va rasmlar manbalari.

- `scripts/content.py` — butun matn, xronologiya, manbalardagi farqlar, shaxslar, atamalar, savollar, adabiyotlar va videolar ro‘yxati.
- `scripts/build.py` — HTML (sxematik xarita va 1931 yilgi OGPU ma’lumotlari diagrammasi SVG’da, YouTube videolari uchun QR-kodlar).
- `scripts/render.js` — Playwright orqali A4 sahifalash (mundarija sahifa raqamlari avtomatik to‘ldiriladi).
- `assets/img/` — Wikimedia Commons’dan olingan jamoat mulki / CC BY-SA tasvirlar (litsenziyalar risolaning «Rasmlar manbalari» bo‘limida).

Qurish: `pip install qrcode pypdf pillow && ./build.sh` → `dist/Ibrohimbek_qorboshi_ilmiy_risola.pdf`
