# Ibrohimbek qo‘rboshi (1889–1932): hayoti, kurashi va tarixiy taqdiri

Tarixiy-biografik kitob (o‘zbek tilida, lotin yozuvi), B5 (176×250 mm), 198 sahifa.

Tuzilishi: muqova, shmutstitul, frontispis, titul, annotatsiya, mundarija, so‘zboshi, kirish;
1-qism «Davr va makon» (I–III boblar), 2-qism «Hayot yo‘li» (IV–XI boblar), 3-qism «Tarix va xotira» (XII–XIII boblar);
xulosa; 7 ilova (xronologiya, hujjatlardan parchalar, manbalardagi farqlar, shaxslar, joy nomlari, atamalar, savol-topshiriqlar);
izohli adabiyotlar ro‘yxati (43 manba + 7 video), rasmlar manbalari.

- `scripts/content.py` — old va orqa qismlar, qismlar, xulosa, ilovalar, adabiyotlar, videolar, rasmlar ro‘yxati.
- `scripts/chapters/c01.py … c13.py` — boblar matni (bloklar: sarlavha, xatboshi, iqtibos/hujjat, jadval, rasm, diagramma).
- `scripts/build.py` — HTML yig‘ish (xarita va diagrammalar SVG, YouTube uchun QR-kodlar, hoshiyadagi yillar).
- `scripts/kitob.css`, `scripts/motif.py` — dizayn: laqay kashtasi palitrasi, Alegreya shriftlari, naqsh motivlari.
- `scripts/render.js` — Playwright orqali sahifalash; qism va boblar o‘ng sahifadan boshlanadi; mundarija raqamlari avtomatik.
- `assets/img/` — Wikimedia Commons’dagi jamoat mulki / CC BY-SA tasvirlar (litsenziyalar kitobning «Rasmlar manbalari» bo‘limida).

Qurish: `pip install qrcode pypdf pillow && ./build.sh` → `dist/Ibrohimbek_qorboshi_kitob.pdf`
