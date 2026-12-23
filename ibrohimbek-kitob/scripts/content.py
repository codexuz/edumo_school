# -*- coding: utf-8 -*-
"""Matn: «Ibrohimbek qo'rboshi (1889–1932)» tarixiy-biografik kitobi — old va orqa qismlar, ilovalar.

Boblar matni chapters/cNN.py fayllarida. Yozuv qoidasi: manba matnida oddiy ' belgisi ishlatiladi;
build.py uni o‘/g‘ uchun ‘ (U+2018), tutuq belgisi uchun ’ (U+2019) ga aylantiradi.
[n] — adabiyotlar ro'yxatidagi raqam, [Vn] — videomanba.
"""

TITLE = "Ibrohimbek qo'rboshi"
YEARS = "1889–1932"
SUBTITLE = "Hayoti, kurashi va tarixiy taqdiri"
KIND = "Tarixiy-biografik kitob"

ABSTRACT = (
    "Kitobda XX asr boshidagi Sharqiy Buxoro tarixining eng munozarali siymolaridan biri — laqay urug'idan chiqqan "
    "lashkarboshi Muhammad Ibrohimbek Chaqaboy o'g'lining (1889–1932) hayot yo'li uch qism va o'n uch bobda bayon "
    "qilinadi. Birinchi qismda Buxoro amirligi, Sharqiy Buxoro va laqaylar, Turkistondagi 1916–1920 yillar voqealari; "
    "ikkinchi qismda Ibrohimbekning yoshligi, 1921 yilgi qo'zg'olon, Anvar posho bilan munosabatlari, Afg'onistondagi "
    "muhojirlik va «laqay urushi», 1931 yilgi so'nggi yurish, asirlik, tergov va qatl; uchinchi qismda esa sovet, "
    "muhojir, g'arb, turk, o'zbek va tojik tarixshunosligidagi talqinlar, 2021 yilgi reabilitatsiya va madaniy xotira "
    "yoritiladi. Kitob o'zbek, rus, ingliz va turk tillaridagi ilmiy nashrlar, arxiv hujjatlariga asoslangan ishlar, "
    "ensiklopedik maqolalar, matbuot materiallari va videomanbalar asosida tayyorlandi. Ilovalarda xronologiya, "
    "hujjatlardan parchalar, manbalardagi farqlar jadvali, shaxslar, joy nomlari va atamalar ko'rsatkichlari hamda "
    "boblar bo'yicha savol-topshiriqlar berilgan."
)
KEYWORDS = ("Ibrohimbek, laqaylar, Sharqiy Buxoro, Buxoro amirligi, bosmachilik harakati, Said Olimxon, Anvar posho, "
            "Afg'oniston, muhojirlar, OGPU, qatag'on, reabilitatsiya, tarixshunoslik")
AUDIENCE = ("tarix fani o'qituvchilari, oliy ta'lim talabalari, akademik litsey va maktab o'quvchilari, o'lkashunoslar "
            "hamda O'rta Osiyo tarixiga qiziquvchi keng kitobxonlar ommasi")
IMPRINT = [
    "Ibrohimbek qo'rboshi (1889–1932): hayoti, kurashi va tarixiy taqdiri. Tarixiy-biografik kitob. — Toshkent, 2026.",
    "Kitob ochiq manbalar asosida ma'rifiy maqsadda tayyorlandi. Matndagi kvadrat qavs ichidagi raqamlar kitob "
    "oxiridagi adabiyotlar ro'yxatiga, [V1]–[V7] belgilari esa videomanbalarga ishora qiladi.",
    "Kitobda foydalanilgan barcha tasvirlar jamoat mulki yoki ochiq litsenziyali bo'lib, ularning manbalari "
    "«Rasmlar manbalari» bo'limida ko'rsatilgan. Xarita va diagrammalar ushbu nashr uchun chizildi.",
    "Lotin yozuvidagi o'zbek alifbosida. Rus, turk va ingliz tilidagi iqtiboslar o'zbek tiliga tarjima qilindi.",
]
BLURB = [
    "U amirlik qo'shinida oddiy qorovulbegi edi. O'n yil o'tib sovet qo'mondonlari uni «O'rta Osiyoning afsonaviy "
    "shaxsi» deb atadi. 1932 yilda esa sudsiz otib tashlandi va oradan 89 yil o'tib Oliy sud tomonidan oqlandi.",
    "Ushbu kitob Ibrohimbek qo'rboshining hayot yo'lini Buxoro amirligining so'nggi yillaridan Afg'onistondagi "
    "«laqay urushi»gacha, Kofarnihon bo'yidagi asirlikdan 2021 yilgi reabilitatsiyagacha kuzatib boradi. Har bir "
    "sana va raqam manbaga tayanadi; manbalar bir-biriga zid kelgan joylarda barcha variantlar ko'rsatiladi.",
]

# ---------------------------------------------------------------- SO'ZBOSHI
PREFACE = [
    ("p", "Ibrohimbek qo'rboshi haqida gapirish oson emas. Uning nomi bir asr davomida bir tomondan «bandit» va "
          "«xalq dushmani», ikkinchi tomondan «Laqaylik Robin Gud» va «Sharq Napoleoni» degan so'zlar bilan yonma-yon "
          "tilga olindi. Bugun u haqida YouTube'da yuzlab videolar, ijtimoiy tarmoqlarda minglab yozuvlar bor, ammo "
          "ularning ko'pchiligida fakt va afsona, hujjat va taxmin bir-biridan ajratilmaydi."),
    ("p", "Ushbu kitobning vazifasi — o'quvchiga Ibrohimbek haqida mavjud manbalar nima deyishini, ular qayerda "
          "bir-biriga mos kelishini va qayerda farq qilishini ko'rsatishdir. Kitob uni na ilohiylashtiradi, na "
          "qoralaydi. U o'quvchini voqealar markaziga olib kirib, xulosani unga qoldiradi."),
    ("h2", "Kitob qanday tuzilgan"),
    ("p", "Kitob uch qismdan iborat. <b>Birinchi qism</b> — «Davr va makon» — Ibrohimbek yashagan dunyoni "
          "tasvirlaydi: Buxoro amirligi va uning qulashi, Sharqiy Buxoroning tog'li bekliklari, laqaylarning kelib "
          "chiqishi va turmushi, 1916–1920 yillarda Turkistonni larzaga keltirgan voqealar. <b>Ikkinchi qism</b> — "
          "«Hayot yo'li» — Ibrohimbekning Ko'ktoshdagi bolaligidan Toshkentdagi qatlgacha bo'lgan yo'lini xronologik "
          "tartibda kuzatadi. <b>Uchinchi qism</b> — «Tarix va xotira» — u haqidagi turli talqinlarni, 2021 yilgi "
          "reabilitatsiyani va adabiyot hamda ommaviy madaniyatdagi aksini ko'rib chiqadi."),
    ("p", "Kitob oxirida yetti ilova berilgan: batafsil xronologiya, hujjat va guvohliklardan parchalar, manbalardagi "
          "farqlar jadvali, shaxslar, joy nomlari va atamalar ko'rsatkichlari hamda har bir bob bo'yicha savol va "
          "topshiriqlar. Ular kitobdan darslik yoki qo'llanma sifatida foydalanishni osonlashtiradi."),
    ("h2", "Kitobni qanday o'qish kerak"),
    ("list", [
        "<b>Havolalar.</b> Matndagi [1], [8], [21] kabi raqamlar kitob oxiridagi adabiyotlar ro'yxatiga ishora "
        "qiladi. Har bir muhim fakt kamida bitta manbaga tayanadi; munozarali ma'lumotlar uchun bir nechta manba "
        "ko'rsatiladi.",
        "<b>Hoshiyadagi yillar.</b> Sahifaning tashqi hoshiyasida xatboshida tilga olingan yil qizil rangda "
        "ko'rsatiladi. Bu voqealar ketma-ketligini kuzatishga yordam beradi.",
        "<b>Hujjat kartochkalari.</b> Tergov ko'rsatmalari, maktub va telegrammalardan olingan parchalar yozuv "
        "mashinkasi uslubidagi alohida kartochkalarda beriladi.",
        "<b>Farqlar.</b> Manbalar bir-biriga zid kelgan joylarda matn buni ochiq aytadi, barcha variantlarni "
        "keltiradi va qaysi biri hujjatlar bilan kuchliroq asoslanganini tushuntiradi.",
        "<b>Bob xulosalari.</b> Har bir bob oxirida beshta asosiy xulosa berilgan.",
    ]),
    ("p", "Kitob mavzuga qiziquvchi har bir kishi uchun mo'ljallangan, ammo u ayniqsa tarix o'qituvchilari, "
          "talabalar va o'quvchilarga foydali bo'lishi mumkin. Unda keltirilgan manbalar ro'yxati mavzuni "
          "chuqurroq o'rganmoqchi bo'lganlar uchun yo'l ko'rsatkich vazifasini bajaradi."),
]

# ---------------------------------------------------------------- KIRISH
INTRO = [
    ("h2", "Mavzuning dolzarbligi"),
    ("p", "2021 yil 25 avgustda O'zbekiston Respublikasi Oliy sudi sovet davrida qatag'on qilingan 115 kishiga oid "
          "olti jinoyat ishini qayta ko'rib chiqib, ular orasida Ibrohimbek qo'rboshi va uning 15 nafar safdoshini "
          "oqladi [19][21]. Bu qaror tarixiy xotirada qariyb bir asr davomida «bosmachi», «bosqinchi» va «xalq "
          "dushmani» tamg'asi bilan qoralangan shaxsga bo'lgan munosabatni tubdan o'zgartirdi. Shundan so'ng "
          "Ibrohimbek siymosi matbuot, ilmiy anjumanlar, badiiy adabiyot va ijtimoiy tarmoqlarda keng muhokama "
          "qilina boshlandi."),
    ("p", "Biroq ommabop materiallarda faktlar ko'pincha afsonalar bilan aralashib ketadi: tug'ilgan va vafot etgan "
          "yillari, asirga olingan joyi, qo'shinining soni, Anvar posho bilan munosabatlari turli manbalarda turlicha "
          "beriladi. Shu sababli Ibrohimbek faoliyatini mavjud ilmiy manbalar asosida xolis, qiyosiy va "
          "hujjatlashtirilgan tarzda yoritish dolzarb vazifa hisoblanadi."),
    ("p", "Mavzuning ahamiyati faqat bir shaxs tarjimai holi bilan cheklanmaydi. Ibrohimbek hayoti orqali XX asr "
          "boshida O'rta Osiyoda yuz bergan katta o'zgarishlarni — Buxoro amirligining qulashini, sovet hokimiyatining "
          "o'rnatilishini, milliy-hududiy chegaralanishni, o'n minglab kishilarning Afg'onistonga hijrat qilishini va "
          "Afg'onistonning o'zidagi siyosiy inqirozni bir butun holda ko'rish mumkin."),
    ("h2", "Maqsad va vazifalar"),
    ("p", "Kitobning maqsadi — Ibrohimbek qo'rboshining hayoti va faoliyatini turli tillardagi manbalar asosida "
          "tizimli bayon etish hamda uning tarixiy roliga oid qarashlarni qiyosiy tahlil qilishdan iborat. "
          "Bu maqsadga erishish uchun quyidagi vazifalar qo'yildi:"),
    ("list", [
        "Buxoro amirligining so'nggi davri, Sharqiy Buxoroning ijtimoiy-siyosiy vaziyati va laqaylarning etnik tarixini yoritish;",
        "Ibrohimbekning kelib chiqishi, oilasi, unvonlari va harbiy yo'lini xronologik tartibda tiklash;",
        "Anvar posho, jadidlar, Buxoro amiri va Afg'oniston hukumatlari bilan munosabatlarini tahlil qilish;",
        "Afg'onistondagi muhojirlik yillari va «laqay urushi»ni afg'on ichki siyosati kontekstida ko'rib chiqish;",
        "1931 yilgi yurish, asirlik, tergov va qatl haqidagi ma'lumotlarni manbalar bo'yicha solishtirish;",
        "sovet, muhojir, g'arb, turk, o'zbek va tojik tarixshunosligidagi baholarni umumlashtirish;",
        "o'quvchilar uchun xronologiya, ko'rsatkichlar, atamalar lug'ati va savol-topshiriqlar tayyorlash.",
    ]),
    ("h2", "Manbalar"),
    ("p", "Ishda tarixiylik, xolislik, qiyosiy-tarixiy tahlil va manbashunoslik tanqidi usullaridan foydalanildi. "
          "Har bir muhim sana va raqam iloji boricha kamida ikki mustaqil manba bilan solishtirildi; manbalar "
          "bir-biriga zid kelgan hollarda barcha variantlar keltirilib, ularning muallifi ko'rsatildi (3-ilova). "
          "Manbalarni shartli ravishda olti guruhga ajratish mumkin:"),
    ("list", [
        "<b>Arxiv hujjatlari va ularga asoslangan tadqiqotlar.</b> Avvalo Ibrohimbekning 1931–1932 yillardagi tergov "
        "ishi (OGPU, ish №123469); unga tayangan holda Q. Rajabov, K. Abdullayev, P. Gusterin va A. Kartashov "
        "tadqiqotlar yozgan [1][8][11][12]. Turk tadqiqotchilari O. Yeshilot va B. O'zdemir sovet arxiv hujjatlarini "
        "ilmiy muomalaga kiritgan [14].",
        "<b>Xotiralar.</b> Amir Said Olimxonning «Buxoro xalqining hasrati tarixi» [7], Saidjon dodxoh va Mulla "
        "Nafisning xotiralari [8][41], sovet qo'mondoni Ya. Melkumovning «Туркестанцы» kitobi [36].",
        "<b>Sovet davri adabiyoti:</b> Ya. Nalskiyning uch jildlik asari va harbiy memuarlar; ularda Ibrohimbek "
        "faqat «bandit» sifatida tasvirlangan [17][18].",
        "<b>Muhojir va xorijiy tadqiqotlar:</b> «Yosh Turkiston» jurnali, B. Hayit, amerikalik tarixchi Uilyam "
        "Ritter, Marta Olkott, K. Nurjanov, turk olimi N. Xatunog'li [9][10][13][16][39][40].",
        "<b>Mustaqillik davri o'zbek va tojik tarixshunosligi:</b> Q. Rajabov, N. Nazarov, B. Irzayev, F. Boboyev, "
        "K. Abdullayev, S. Tavakkalxon [1–5][8][17][18][20].",
        "<b>Ensiklopediyalar, matbuot va videomateriallar:</b> o'zbek, rus va ingliz tillaridagi ensiklopedik "
        "maqolalar, Kun.uz, Oyina.uz, Ozodlik radiosi, «Diletant» va boshqalar [19–38][V1–V7].",
    ]),
    ("h2", "Manbashunoslik muammolari"),
    ("p", "Ibrohimbek haqidagi manbalarning deyarli har biri u yoki bu tomonning nuqtai nazarini aks ettiradi. "
          "Uning hayoti haqidagi eng batafsil ma'lumotlar asirlikda, OGPU tergovchilari oldida berilgan "
          "ko'rsatmalarda saqlangan; sovet harbiy hisobotlari raqamlarni bo'rttirishga moyil; muhojir mualliflar "
          "uni Anvar posho bilan munosabati orqali baholagan; mustaqillik davri asarlari esa ba'zan uni "
          "ideallashtiradi. Shu sababli kitobda har bir muhim ma'lumotning manbasi ko'rsatiladi va iloji boricha "
          "turli tomonlarning ma'lumotlari solishtiriladi."),
    ("p", "Yana bir qiyinchilik — sanalar. Hijriy va milodiy taqvimlar, eski va yangi uslub, shuningdek, keyingi "
          "mualliflarning bir-biridan ko'chirishi natijasida bir voqea uchun bir necha sana uchraydi. Masalan, "
          "Ibrohimbekning qatl etilgan yili manbalarda 1931 va 1932 deb ko'rsatiladi; bu masala XI bobda batafsil "
          "tahlil qilingan."),
    ("box", "Atama haqida eslatma",
     "Sovet hokimiyatiga qarshi qurolli harakat ishtirokchilari rus va sovet manbalarida «basmachi» (o'zbekcha "
     "«bosmachi» — «bosqinchi, talonchi») deb atalgan. K. Abdullayevning yozishicha, bu atama bolshevik "
     "targ'ibotchilari tomonidan ommalashtirilgan; harakat qatnashchilarining o'zlari esa o'zlarini "
     "«mujohid», «qo'rboshi yigitlari» deb ataganlar [8]. Kitobda «bosmachilik harakati» iborasi ilmiy "
     "adabiyotda qabul qilingan shartli atama sifatida ishlatiladi; bu masala III bobda alohida ko'rib chiqilgan."),
    ("box", "Ismlar va joy nomlari haqida",
     "Kitobda shaxs ismlari va joy nomlari asosan o'zbek tilidagi an'anaviy shaklda beriladi: Ibrohimbek "
     "(rus manbalarida Ибрагим-бек, turk manbalarida İbrahim Bey), Anvar posho (Enver Paşa), Ko'lob (Kulob), "
     "Qo'rg'ontepa (Bokhtar). Dushanbe 1929–1961 yillarda Stalinobod deb atalgan. Xorijiy mualliflarning ismlari "
     "matnda o'zbekcha, adabiyotlar ro'yxatida esa asl yozuvda keltiriladi."),
]

# ---------------------------------------------------------------- QISMLAR
PARTS = [
    dict(num=1, title="Davr va makon",
         desc="Buxoro amirligining so'nggi yarim asri, Sharqiy Buxoroning tog'li bekliklari va laqaylar, "
              "Turkistonni larzaga keltirgan 1916–1920 yillar.",
         epigraph="Qizillar keldi, qizil rang bu — qon rangi, bu yaxshilik alomati emas.",
         src="Tog'ay Murod, «Otamdan qolgan dalalar»",
         anchors=["c01", "c02", "c03"]),
    dict(num=2, title="Hayot yo'li",
         desc="Ko'ktoshlik to'qsaboning o'g'lidan «Islom lashkarboshisi»gacha, Kobuldagi muhojirlikdan Toshkentdagi "
              "qatlgacha: 1889–1932 yillar.",
         epigraph="Sovetlar zulmi ostiga tashlangan yurtimni ularning qo'lidan ozod qilish orzusida hayot-mamot "
                  "jangiga kirganman.",
         src="Ibrohimbekning tergov ko'rsatmasidan, 1931",
         anchors=["c04", "c05", "c06", "c07", "c08", "c09", "c10", "c11"]),
    dict(num=3, title="Tarix va xotira",
         desc="«Bandit»dan «milliy qahramon»gacha: tarixshunoslikdagi talqinlar, 2021 yilgi reabilitatsiya, "
              "adabiyot va ommaviy madaniyat.",
         epigraph="Kimga ko'ra xoin, kimga ko'ra qahramon?",
         src="N. Xatunog'li, 2022",
         anchors=["c12", "c13"]),
]

# ---------------------------------------------------------------- XULOSA
CONCLUSION = [
    ("p", "Muhammad Ibrohimbek Chaqaboy o'g'li (1889–1932) XX asr boshidagi O'rta Osiyo tarixining eng ko'p "
          "munozaralarga sabab bo'lgan siymolaridan biridir. Kitobda keltirilgan manbalar tahlili quyidagi "
          "xulosalarga olib keladi."),
    ("list", [
        "<b>Kelib chiqishi va mavqei.</b> Ibrohimbek laqaylarning eshonxo'ja urug'i boshlig'i, to'qsabo Chaqaboyning "
        "kenja o'g'li bo'lib, amirlik tizimida qorovulbegi unvoniga ega edi. Uning yetakchiligi urug' an'analari, "
        "shaxsiy jasorati, chavandozlik mahorati va harbiy iste'dodiga tayangan.",
        "<b>Kurash maqsadi.</b> Manbalar uning asosiy maqsadi Qizil Armiyani sobiq amirlik hududidan haydab chiqarish "
        "va Said Olimxon hokimiyatini tiklash bo'lganini ko'rsatadi. Shu sababli u jadidlar bilan murosasiz bo'lgan, "
        "Anvar posho bilan esa ziddiyatga borgan; bu ziddiyat harakat birligiga putur yetkazgan.",
        "<b>Yuksalish.</b> 1921 yil bahorida qaynotasining guruhida oddiy yigit bo'lgan Ibrohimbek o'sha yilning "
        "sentyabrida «Islom lashkarboshisi» etib saylandi va 1922–1926 yillarda Sharqiy Buxorodagi qo'rboshilarning "
        "amaldagi rahbari bo'ldi.",
        "<b>Tanazzul sabablari.</b> Qo'rboshilar o'rtasidagi raqobat, aholidan undirilgan majburiyatlar, sovet "
        "hokimiyatining amnistiya va diniy murosa siyosati hamda milliy-hududiy chegaralanish harakatning ijtimoiy "
        "tayanchini zaiflashtirdi; 1926 yilda u Afg'onistonga o'tishga majbur bo'ldi.",
        "<b>Afg'oniston davri.</b> 1926–1931 yillarda u o'n minglab muhojirlar jamoasining yetakchisi sifatida "
        "Afg'onistondagi ichki kurashlar girdobiga tushdi: Kalakoniy tomonida turdi, Nodirshoh hukumati, pushtun "
        "qabila lashkarlari va sovet reydlariga qarshi kurashdi.",
        "<b>Fojiali yakun.</b> 1931 yil 23 iyunda asirga olingan Ibrohimbek sudsiz, OGPU qarori bilan otib tashlandi. "
        "Hujjatlar asosida qatl sanasi 1932 yil 31 avgust deb hisoblanadi.",
        "<b>Tarixiy xotira.</b> 2021 yildagi reabilitatsiya sovet davri tamg'asini rasman bekor qildi. Ammo tarix fani "
        "uchun asosiy vazifa — uni na ilohiylashtirish, na qoralash, balki hujjatlar asosida o'z davri kontekstida "
        "o'rganishdir.",
    ]),
    ("p", "Ibrohimbek o'z davrining farzandi edi. U amirlik tizimida tarbiyalangan, urug' an'analariga sodiq, diniy "
          "e'tiqodli va harbiy jasoratli inson bo'lgan. Uning kurashi ko'pchilik uchun o'z yeri, dini va turmush "
          "tarzini himoya qilish edi; boshqalar uchun esa eski tuzumni tiklashga urinish. Bu ikki qarash bir-birini "
          "inkor etmaydi: ular bir tarixiy voqelikning turli tomonlarini ko'rsatadi."),
    ("p", "Kelgusi tadqiqotlar uchun O'zbekiston, Tojikiston, Rossiya, Afg'oniston va Britaniya arxivlaridagi "
          "hujjatlarni, ayniqsa tergov ishining to'liq matnini ilmiy muomalaga kiritish, laqaylarning og'zaki "
          "tarixini yozib olish va xorijiy tadqiqotlarni o'zbek tiliga tarjima qilish muhim ahamiyatga ega."),
]

# ---------------------------------------------------------------- ILOVALAR
APPX_TOC = [
    ("i1", "1-ilova. Xronologiya"),
    ("i2", "2-ilova. Hujjat va guvohliklardan parchalar"),
    ("i3", "3-ilova. Manbalardagi farqlar"),
    ("i4", "4-ilova. Shaxslar ko'rsatkichi"),
    ("i5", "5-ilova. Joy nomlari"),
    ("i6", "6-ilova. Atamalar lug'ati"),
    ("i7", "7-ilova. Savol va topshiriqlar"),
    ("adab", "Foydalanilgan adabiyotlar"),
    ("rasm", "Rasmlar manbalari"),
]

CHRONO = [
    ("1785", "Shohmurod mang'itlar sulolasi hokimiyatini o'rnatdi; Buxoro amirligi tarixining boshlanishi."),
    ("1868", "Buxoro-Rossiya urushi; Samarqand Rossiya tarkibiga qo'shildi."),
    ("1870", "Amir Chaqaboyga mirohur unvonini berdi (N. Xatunog'li)."),
    ("1870–1880", "Sharqiy Buxoro bekliklari amirlik tarkibiga uzil-kesil qo'shildi."),
    ("1873", "Buxoro amirligi Rossiya protektoratiga aylandi."),
    ("1880, 3 yanvar", "Bo'lajak amir Said Olimxon tug'ildi."),
    ("1885", "Amirlikda qullik rasman bekor qilindi."),
    ("1889", "Hisor bekligining Ko'ktosh qishlog'ida Ibrohim tug'ildi (ayrim manbalarda 1888)."),
    ("1894", "Chaqaboy to'qsabo unvonini oldi."),
    ("1910/1911", "Said Olimxon amir taxtiga o'tirdi."),
    ("1912", "Otasi Chaqaboy to'qsabo vafot etdi."),
    ("1916, 25 iyun", "Mardikorlikka olish farmoni; O'rta Osiyoda qo'zg'olon boshlandi."),
    ("1917, 27 noyabr", "Qo'qonda Turkiston muxtoriyati e'lon qilindi."),
    ("1918, fevral", "Turkiston muxtoriyati qonga botirildi; Farg'onada qurolli harakat boshlandi."),
    ("1918, mart", "Yosh buxoroliklar va Turkiston sovetlarining Buxoroga muvaffaqiyatsiz yurishi."),
    ("1919", "Hisor begi Ibrohimga qorovulbegi unvonini berdi."),
    ("1920, 28 avgust – 2 sentyabr", "Buxoro operatsiyasi; amirlik ag'darildi, amir Sharqiy Buxoroga chekindi."),
    ("1920, 10 sentyabr", "Amir Boysunga yetib keldi (B. Hayit)."),
    ("1920, 14 sentyabr", "Buxoro Xalq Sovet Respublikasi hukumati tuzildi."),
    ("1920, 26 noyabr", "Amir Dushanbega keldi."),
    ("1920, 21 dekabr", "«Hisor ekspeditsiyasi» Boysun va Shahrisabzni egalladi."),
    ("1921, 14 fevral", "20 ming kishilik qizil qo'shin Hisor vodiysida hujum boshladi."),
    ("1921, 3 mart", "Amir Said Olimxon Afg'onistonga o'tdi."),
    ("1921, bahor", "Sharqiy Buxoroda qo'zg'olon; laqaylar Abduqayum parvonachi boshchiligida qurol oldi."),
    ("1921, yoz", "Abduqayum yaralandi; Ibrohimbek uning o'rinbosari, Hisor begi etib saylandi."),
    ("1921, 12 avgust", "Kalta Chinor (Qang'urt) sulhi: Ota Xo'jayev va Davlatmandbiy kelishuvi."),
    ("1921, 17 sentyabr", "Qorasuv-quduq qurultoyi uni «Islom lashkarboshisi» etib sayladi."),
    ("1921, 21–22 sentyabr", "Dushanbe qamali boshlandi."),
    ("1921, 18 oktyabr", "Mazori Mavlono yaqinidagi jang."),
    ("1921, noyabr", "Anvar posho Buxoroga keldi."),
    ("1921, 30 noyabr", "Orol qishlog'ida Anvar posho soqchilari qurolsizlantirildi."),
    ("1921, 9–12 dekabr", "Dushanbeda Usmonxo'ja isyoni; 13 dekabrda Ibrohimbek uning otryadini pistirmaga tushirdi."),
    ("1921, 20 dekabr", "Ibrohimbekning Dushanbe garnizoniga maktubi (ultimatumi)."),
    ("1921, 31 dekabr / 1922, 15 yanvar", "Anvar posho ozod qilindi."),
    ("1922, 6 yanvar", "Muzokaralar tugab, janglar qayta boshlandi."),
    ("1922, aprel", "Kofirun qurultoyi Anvar poshoni bosh qo'mondon etib sayladi."),
    ("1922, may", "Anvar sovet sulh taklifini rad etib, ultimatum e'lon qildi."),
    ("1922, 2 / 13–14 iyul", "Qizil Armiya Hisor va Dushanbeni egalladi."),
    ("1922, 4 avgust", "Anvar posho Chegon yaqinida halok bo'ldi."),
    ("1922, 25 avgust", "Hoji Somi Sharqiy Buxoroga keldi."),
    ("1922, dekabr", "Hisor qurultoyi Ibrohimbekni qo'rboshilarning yetakchisi deb tan oldi."),
    ("1923, bahor", "Ibrohimbek kuchlarining eng yuqori cho'qqisi; Baljuvon va Ko'lob egallandi."),
    ("1923, iyun", "Hoji Somi Afg'onistonga ketdi."),
    ("1923, yoz", "Sovet qo'shinlari Baljuvon va Ko'lobni qaytarib oldi."),
    ("1924, 14 oktyabr", "Tojikiston ASSR tuzildi."),
    ("1924, 27 oktyabr", "O'zbekiston va Turkmaniston SSRlari tuzildi; Buxoro respublikasi tugatildi."),
    ("1925, mart – sentyabr", "13-o'qchi korpus hujumi; 48 qo'rboshi va 1423 jangchi o'ldirildi yoki asirga olindi."),
    ("1925, sentyabr", "Ibrohimbek ixtiyorida 23 qo'rboshi va 412 jangchi qoldi (U. Ritter)."),
    ("1926, 21/23 iyun", "Amudaryodan o'tib, Afg'onistonga chekindi."),
    ("1926, yoz oxiri", "Qal'ai Fotuda amir Olimxon bilan ilk shaxsiy uchrashuv."),
    ("1929, 14–18 yanvar", "Omonullaxon taxtdan voz kechdi; Habibulla Kalakoniy o'zini amir deb e'lon qildi."),
    ("1929, aprel", "Alimardon va Mamadali dodxohlar Ibrohimbekni shimolga olib ketdi; Fuzayl Maxsum Garmni egalladi."),
    ("1929, 15 aprel – iyun", "V. Primakov boshchiligidagi sovet ekspeditsiyasi Shimoliy Afg'onistonda."),
    ("1929, 29 avgust", "Dehdadi jangi: hazora lashkari tor-mor etildi."),
    ("1929, oktyabr", "Nodirshoh Kobulni egalladi; Tojikiston SSR tuzildi, Dushanbe Stalinobod deb nomlandi."),
    ("1929, 1–2 noyabr", "Habibulla Kalakoniy qatl etildi."),
    ("1929, noyabr", "Safarxon Qatag'on noib-hukumati etib tayinlandi; Anvarjon garovi."),
    ("1930, mart", "Qunduz yig'ini: Ibrohimbek qurolni topshirishdan bosh tortdi."),
    ("1930, 1 may", "Ibrohimbek qo'shini Mozori Sharif ostonasida."),
    ("1930, 24–25 may", "Qo'rboshilar qurultoyi sovet hududiga yurishni 3 iyulga belgiladi."),
    ("1930, iyun", "Ya. Melkumov reydi: Aliobod va Oqtepa yoqib yuborildi."),
    ("1930, iyun – oktyabr", "«Jangi laqay»: Qatag'on va Badaxshondagi to'qnashuvlar; Hazorbog' jangi."),
    ("1930, 14 oktyabr", "Kobulga Britaniyadan 10 ming miltiq va 10 ming funt sterling yetkazildi (K. Abdullayev)."),
    ("1930, 4 dekabr", "Shoh Mahmudxon shimolga yuborildi."),
    ("1931, 6 mart", "Toluqon yaqinida mag'lubiyat: 315 kishi halok bo'ldi."),
    ("1931, 16 mart", "Xonobodda 35 asir omma oldida qatl etildi."),
    ("1931, mart oxiri", "Kaptarali kengashi sovet hududiga o'tishga qaror qildi."),
    ("1931, 30 mart", "Chubek kechuvidan 400 ga yaqin yigit bilan sovet hududiga o'tdi."),
    ("1931, 10 aprel", "Gryaznov boshchiligidagi Tojik qo'shinlar guruhi hujumga o'tdi."),
    ("1931, 12 iyun", "Oqbosh tog'idagi jangda yaralandi (Q. Rajabov)."),
    ("1931, 19 iyun", "11 qo'rboshi asirga olindi."),
    ("1931, 22 iyun", "Abduqayum parvonachi hibsga olindi."),
    ("1931, 23 iyun", "Kofarnihon bo'yida, Xo'ja Bulbuloq yaqinida asirga olindi."),
    ("1931, 10–26 iyul", "OGPU maxsus bo'limida asosiy so'roqlar."),
    ("1931, dekabr", "Afg'onistonda Utanbek guruhlarining qarshiligi tugadi."),
    ("1932, 17 mart / 13 aprel", "OGPU organlari otuvga hukm qildi (sanalar manbaga qarab farqlanadi)."),
    ("1932, 10 avgust", "13 safdoshi Toshkentda otib tashlandi."),
    ("1932, 31 avgust", "Ibrohimbek Toshkentda otib o'ldirildi (ayrim manbalarda 1931 yil)."),
    ("1932, 10 sentyabr", "OGPU telegrammasi qatl haqida Moskvaga xabar berdi."),
    ("1996", "Anvar poshoning hoki Istanbulga ko'chirilib, qayta dafn etildi."),
    ("2009", "S. Tavakkalxonning «Muhammad Ibrohimbek» hujjatli qissasi Dushanbeda nashr etildi."),
    ("2020, 8 oktyabr", "Qatag'on qurbonlarini reabilitatsiya qilish bo'yicha ishchi guruh tuzildi."),
    ("2021, 25 avgust", "O'zbekiston Oliy sudi Ibrohimbek va 15 safdoshini oqladi."),
]

DOCS = [
    ("Amir Said Olimxon xotiralaridan (1921 yil mart)",
     "Kobulga borib, yordam va madad olish fikriga tushdim... Muhammad Ibrohimbek bilan Davlatmandbekka mening "
     "farmonim bilan ish ko'rishni va dushmanning yo'lini to'sishni buyurdim.",
     "Amir Sayyid Olimxon. Buxoro xalqining hasrati tarixi; N. Xatunog'li iqtibosi bo'yicha, qisqartirilgan [7][13]"),
    ("Davlatmandbiyning so'zlari (1921 yil avgust)",
     "Ruslar Buxoroni bosib olgan; agar rus qo'shinlari chiqib ketsa, qo'zg'olonchilar qurolni tashlaydi (mazmuni).",
     "Saidjon dodxoh xotiralari, «Yangi Turkiston», 1928; K. Abdullayev bo'yicha [8]"),
    ("Ibrohimbekning Ali Rizoga javobi (1921 yil dekabr)",
     "Ruslarni sizlar chaqirdingiz, o'zingiz haydab chiqaring; biz buni xohlamaymiz.",
     "K. Abdullayev bo'yicha, rus tilidan tarjima [8]"),
    ("Ibrohimbekning maktubi (1921 yil 20 dekabr)",
     "Sizlarga qarshi hech narsamiz yo'q, biz hokimiyatimizni ag'dargan jadidlarni uramiz.",
     "K. Abdullayev bo'yicha, rus tilidan tarjima [8]"),
    ("Amir Olimxonning Ibrohimbekka xati (1922)",
     "Agar mening buyrug'imga itoat qilmoqchi bo'lsang, Anvar poshoga itoat qilishing kerak.",
     "Ibrohimbekning tergov ko'rsatmasidagi bayon; N. Xatunog'li bo'yicha, turk tilidan tarjima [13]"),
    ("Fuzayl Maxsumning so'zlari (1922)",
     "Anvar poshodan Ibrohimbekning mehmoni bo'lmaslik haqida buyruq oldim.",
     "Ibrohimbekning tergov ko'rsatmasidagi bayon; N. Xatunog'li bo'yicha [13]"),
    ("Anvar poshoning Ibrohimbekka xati (1922 yil yozi)",
     "Ruslar bizga hujum qildi. Qochishga majbur bo'ldim. Denovga keldim. Iltimos, yordam ber.",
     "Ibrohimbekning tergov ko'rsatmasidagi bayon; N. Xatunog'li bo'yicha [13]"),
    ("Ibrohimbek Anvar posho haqida",
     "Anvar poshoni tanimaganim uchun hurmatini joyiga qo'ya olmaganman.",
     "Tergov ko'rsatmasidan; Kun.uz nashri bo'yicha [20]"),
    ("B. Hayitning bahosi (1997)",
     "Ibrohimbek bilan Anvar poshoning ajralishi ozodlik kurashining davomiga salbiy ta'sir qildi.",
     "B. Hayit, «Basmacılar»; N. Xatunog'li iqtibosi bo'yicha [13][40]"),
    ("Hisor va Baljuvondagi yo'qotishlar (1925–1926)",
     "Hisor va Baljuvon laqaylari oilalari bilan muhojirlikka ketdi... Yangibozorni ruslar egalladi (mazmunan bayon).",
     "Ibrohimbekning tergov ko'rsatmasidan; K. Abdullayev bo'yicha [8]"),
    ("Qunduz yig'inidagi javob (1930 yil mart)",
     "Mening qurolim Afg'onistonga qarshi qaratilmagan. U bizniki, biz uni jangda qo'lga kiritganmiz.",
     "K. Abdullayev va rus ensiklopedik maqolasi bo'yicha, rus tilidan tarjima [8][35]"),
    ("Kaptarali kengashining qarori (1931 yil mart)",
     "Sovet hududiga o'tamiz, u yoqda esa ko'ramiz, agar aholi yordam bersa, kurashni davom ettiramiz.",
     "Tergov ishi №123469, 36-varaq; Kun.uz nashri bo'yicha [19]"),
    ("Ibrohimbekning so'zlari (1931 yil bahori)",
     "Meni afg'onlar emas, bolsheviklar o'ldira qolsin.",
     "K. Abdullayev va Kun.uz bo'yicha [8][19]"),
    ("Tergov ko'rsatmasidan (1931)",
     "Sovetlar zulmi ostiga tashlangan yurtimni ularning qo'lidan ozod qilish orzusida hayot-mamot jangiga "
     "kirganman. Qizil askarlarga qarshi kurash hayotim mazmuni bo'ldi.",
     "Kun.uz nashri bo'yicha [20]"),
    ("OGPU telegrammasi (1932 yil 10 sentyabr)",
     "Ibrohimbek 1932 yil 31 avgustda Toshkentda otib o'ldirildi; yoshi 43 da (mazmuni).",
     "Q. Rajabov bo'yicha [1][21]"),
    ("O'zbekiston Oliy sudi qarori (2021 yil 25 avgust)",
     "Ishda sud majlisi bayonnomasi ham, hukm ham mavjud emas; faqat OGPU majlisi bayonnomasidan ko'chirma bor. "
     "Ibrohimbek va u bilan birga qatl etilgan 15 kishi Jinoyat-protsessual kodeksining 83-moddasiga asosan "
     "oqlandi (mazmuni).",
     "Kun.uz, 29.08.2021 [19]"),
]

DISAGREE = [
    ("Tug'ilgan yili", "1889 (Rajabov, Nazarov, Xatunog'li)", "1888 (Gusterin; Kartashov — muqobil sana)"),
    ("Said Olimxonning taxtga o'tirgani", "1910 yil (ayrim jadvallar)", "1911 yil 3 yanvar (tarjimai hol maqolasi)"),
    ("Protektorat boshlanishi", "1873 yilgi shartnoma", "1868 yilgi kelishuv (ayrim maqolalar)"),
    ("1919 yilgi unvon", "Hisor begi zakot yig'ishni topshirgan (Nazarov)", "amir qo'shiniga olingan (Irzayev)"),
    ("Amir bilan ilk uchrashuv", "1921 yil (amir xotiralaridan taxmin)", "1926 yil yozi, Kobul (Nazarov, Abdullayev)"),
    ("Dushanbe qamali boshlanishi", "21 sentyabr 1921 (Abdullayev)", "22 sentyabr 1921 (ru ens. maqolasi)"),
    ("Qamaldagi kuchlar", "4 mingga yaqin yigit (ru ens. maqolasi)", "20 mingga yaqin olomon (Abdullayev)"),
    ("Anvarning hibsda qolgan muddati", "bir oyga yaqin (Xatunog'li, ru ens.)", "uch oyga yaqin (Anvar haqidagi ru maqola)"),
    ("Anvar ozod qilingan sana", "1921 yil 31 dekabr", "1922 yil 15 yanvar (ikkalasi ham Xatunog'lida)"),
    ("Anvar va Ibrohimbek ajralishi", "Ibrohimbek xiyonat qilgan (B. Hayit)", "amir buyrug'iga sodiq qolgan (Ibrohimbek); xato, xiyonat emas (Xatunog'li)"),
    ("Anvarning halok bo'lishi", "o'q tekkan (Yovar Subhiy, Melkumov)", "qilich zarbasi (Agabekov)"),
    ("1923 yildagi kuchlar", "15 ming (Nazarov), 20 ming faqat Hisorda (Rajabov)", "5 ming jangchi, 200 qo'rboshi (Ritter)"),
    ("Afg'onistonga o'tish (1926)", "21 iyun (Rajabov, ru ens.)", "23 iyun, Beshkappa (Abdullayev)"),
    ("Afg'onistondagi nafaqa", "oyiga 1500 + 500 rupiya (Abdullayev)", "oyiga 550 Kobul rupiyasi (Boboyev)"),
    ("Primakov otryadi soni", "2 mingga yaqin (ru ens.)", "700–1000 kishi (en ens.)"),
    ("Kalakoniyning qatl sanasi", "1 noyabr 1929 (ensiklopediya)", "2 noyabr 1929 (Abdullayev)"),
    ("1930 yilgi reyd qurbonlari", "839–900 kishi (sovet manbalari)", "«bo'rttirilgan» (Abdullayev)"),
    ("1931 yilda o'tganlar soni", "400 ga yaqin — o'zi bilan (Gusterin, Rajabov)", "600–800 dan 1500 gacha — jami"),
    ("Asirlik joyi", "Kofarnihon, Xo'ja Bulbuloq (Kartashov)", "Bobotog' (Boboyev)"),
    ("Hukm sanasi", "1932 yil 17 mart (Kartashov)", "1932 yil 13 aprel (Rajabov)"),
    ("Qatl yili", "1932 yil 31 avgust (OGPU telegrammasi, Rajabov)", "1931 yil 31 avgust (Gusterin, Kun.uz)"),
    ("Xotinlari", "uch xotin: To'ymaxal, Bibixadicha, Meyhuvon (Xatunog'li)", "dastlabki ikkisi farzandsiz (Abdullayev)"),
]

PERSONS = [
    ("Abdulhafiz", "Mastchoh qo'rboshisi; 1921 yilgi qo'zg'olonda 2500 kishi bilan qatnashgan."),
    ("Abduqayum parvonachi Ulayev", "Laqay oqsoqoli, Ibrohimbekning qaynotasi va birinchi homiysi; 1932 yilda qatl etilgan."),
    ("Abdullayev Kamoliddin", "Tojikistonlik tarixchi, «Laqaylik Napoleon» tadqiqoti muallifi."),
    ("Ahmadbek (Mulla Ahmadbiy Saidov)", "Ibrohimbekning jiyani va kotibi; u bilan birga asirga olingan."),
    ("Ali Rizo", "Sobiq turk polkovnigi; 1921 yil dekabrida Usmonxo'ja bilan birga Dushanbeda isyon ko'targan."),
    ("Alimardon dodxoh Muhammedov", "Ibrohimbekning safdoshi; 1929 yilda uni Kobuldan shimolga olib ketgan; 1932 yilda qatl etilgan."),
    ("Anvar posho (1881–1922)", "Usmonli imperiyasining sobiq harbiy vaziri; 1921–1922 yillarda Sharqiy Buxoroda qo'rboshilarga boshchilik qilgan."),
    ("Boboyev Farhod", "O'zbek tadqiqotchisi, «Sarkardaning fojeiy qismati» maqolasi muallifi."),
    ("Chaqaboy to'qsabo (? – 1912)", "Ibrohimbekning otasi, Ko'ktosh laqaylarining boshlig'i."),
    ("Davlatmandbiy", "Baljuvon hokimi, 1921 yilgi qo'zg'olon tashkilotchilaridan; Kalta Chinor sulhini imzolagan."),
    ("Ergashev Baxtiyor", "«Ma'no» tadqiqot markazi rahbari; 2021 yilgi reabilitatsiyani tanqid qilgan."),
    ("Eshon Sulton", "Amirning Sharqiy Buxorodagi vakili, Darvoz hokimi; Hoji Somi tomonidan qatl etilgan."),
    ("Eshon Xalifa (Xalifa Qizil Oyoq)", "Naqshbandiya shayxi, turkmanlarning rahnamosi; 1931 yilda afg'on hukumati bilan yarashgan."),
    ("Fayzulla Xo'jayev (1896–1938)", "Buxoro Xalq Sovet Respublikasi Xalq nozirlari kengashi raisi."),
    ("Frunze Mixail (1885–1925)", "Turkiston fronti qo'mondoni; 1920 yilgi Buxoro operatsiyasi rahbari."),
    ("Fuzayl Maxsum", "Qorategin qo'rboshisi; 1929 yilda Garmga yurish qilgan."),
    ("Gryaznov I. K.", "O'rta Osiyo harbiy okrugi qo'mondoni o'rinbosari; 1931 yilgi operatsiya rahbari."),
    ("Gusterin Pavel", "Rossiyalik tarixchi; Ibrohimbek tergov ko'rsatmalari asosida kitob yozgan."),
    ("G'ulom Nabixon Charxi", "Omonullaxonning Moskvadagi elchisi; 1929 yilgi sovet-afg'on ekspeditsiyasi ishtirokchisi."),
    ("Habibulla Kalakoniy (1891–1929)", "1929 yilda Kobulni egallagan, «Bachai Saqo» laqabi bilan tanilgan hukmdor."),
    ("Haqqul Ibrohim", "O'zbek adabiyotshunosi; Cho'lponning «Baljivon» she'ri haqidagi maqola muallifi."),
    ("Cho'lpon Abdulhamid (1897–1938)", "O'zbek shoiri; Anvar posho halokatiga bag'ishlangan «Baljivon» she'ri muallifi."),
    ("Hayit Boymirza (1917–2006)", "Turkistonlik muhojir tarixchi, «Basmacılar» kitobi muallifi."),
    ("Hoji Somi (Salim posho)", "Turk zobiti; 1922–1923 yillarda «Turkiston Islom qo'shini» qo'mondoni."),
    ("Irzayev Baxtiyor", "O'zbek tarixchisi; Kun.uz'dagi suhbatlarda Ibrohimbek mavzusini yoritgan."),
    ("Kartashov A. A.", "Rossiyalik harbiy tarixchi, «Охота на Ибрагим-бека» maqolasi muallifi."),
    ("Ko'ganbek Kenjayev", "Qo'rboshi; 1930 yilda Rustoq yo'nalishida harakat qilgan; 1932 yilda qatl etilgan."),
    ("Kuybishev Valerian (1888–1935)", "1920 yilda Sovet Rossiyasining Buxorodagi vakili."),
    ("Madaminbek", "Farg'ona qo'rboshisi; 1920 yil martida sovet tomoniga o'tgan."),
    ("Melkumov Yakov (1885–1962)", "Sovet qo'mondoni («Yoqub to'ra»); 1922 yilgi janglar va 1930 yilgi reyd ishtirokchisi."),
    ("Muhammad Yoqubxon", "Omonullaxonning sobiq vaziri; 1930 yilda Mozori Sharif voliysi."),
    ("Mulla Niyoz parvonachi Hakimov", "Ibrohimbekning safdoshi; qamoqxona kasalxonasida vafot etgan."),
    ("Muqum Sultonov", "Ko'ngilli otryad komandiri; 1931 yil 23 iyunda Ibrohimbekni asirga olgan."),
    ("Nazarov Nazar", "«Muhammad Ibrohimbek Laqay» kitobi muallifi."),
    ("Nodirshoh (1883–1933)", "1929 yildan Afg'oniston qiroli; Ibrohimbekka qarshi qo'shin yuborgan."),
    ("Nurjanov Kirill", "Avstraliyalik tadqiqotchi; «Bandits, Warlords, National Heroes» maqolasi muallifi."),
    ("Omonullaxon (1892–1960)", "Afg'oniston amiri (1919) va qiroli (1926–1929); islohotchi hukmdor."),
    ("Ota Xo'jayev", "BXSR vakili; 1921 yil avgustida Kalta Chinor sulhini imzolagan."),
    ("Primakov Vitaliy (1897–1937)", "Sovet harbiy attashesi («Rog'ib bey»); 1929 yilgi Afg'oniston ekspeditsiyasi rahbari."),
    ("Rahimov Sobir (1902–1945)", "Keyinchalik sovet generali; 1931 yilgi operatsiyada qatnashgan."),
    ("Rajabov Qahramon", "O'zbek tarixchisi, «Ibrohimbek qo'rboshi» kitobi muallifi."),
    ("Ritter Uilyam", "Amerikalik tarixchi; Ibrohimbek va Fuzayl Maxsum haqida maqolalar yozgan."),
    ("Safarxon («Nozir Safar»)", "1929 yildan Qatag'on va Badaxshon noib-hukumati."),
    ("Said Olimxon (1880–1944)", "Buxoroning so'nggi amiri (1910/1911–1920); 1921 yildan Kobulda muhojirlikda yashagan."),
    ("Saidjon dodxoh", "Turkiyaga hijrat qilgan guvoh; 1928 yilda «Yangi Turkiston»da xotiralar e'lon qilgan."),
    ("Shoh Mahmudxon", "Afg'oniston harbiy vaziri, Nodirshohning akasi; 1930–1931 yillarda Qatag'onda qo'mondonlik qilgan."),
    ("Surayyo afandi", "Turk zobiti, Dushanbe militsiyasi boshlig'i; 1921 yilgi amnistiyada vositachi."),
    ("Tavakkalxon Sayyid", "Tojikistonlik yozuvchi, «Muhammad Ibrohimbek» hujjatli qissasi muallifi."),
    ("Tog'ay Murod (1948–2003)", "O'zbek yozuvchisi, «Otamdan qolgan dalalar» romani muallifi."),
    ("To'qay Sari", "Laqay qo'rboshisi; 1921 yilda Davlatmandbiydan yengilib, Ibrohimbekka qo'shilgan."),
    ("Usmonxo'ja Po'latxo'jayev", "BXSR rahbarlaridan, jadid; 1921 yil dekabrida Dushanbeda isyon ko'targan."),
    ("Utanbek", "Qo'ng'irot-do'rmon qo'rboshisi; 1931 yil dekabrigacha Afg'onistonda qarshilik ko'rsatgan."),
    ("Valishev A. N.", "OGPU vakili; 1931 yil iyunida Kofarnihon kechuvlarini to'sgan guruh rahbari."),
    ("Xatunog'li Nurettin", "Turk tarixchisi; «Hainlik ve Kahramanlık Gölgesinde» maqolasi muallifi."),
    ("Zaki Validiy To'g'on (1890–1970)", "Boshqird siyosatchisi va tarixchi; Turkiston milliy harakati yetakchilaridan."),
]

PLACES = [
    ("Aliobod", "Qatag'ondagi qishloq; 4 ming muhojir xonadoni (20 mingdan ortiq kishi) yashagan; 1930 yilda yoqib yuborilgan."),
    ("Baljuvon", "Sharqiy Buxorodagi beklik markazi; Davlatmandbiy qarorgohi."),
    ("Beshkappa", "Amudaryo kechuvi; Abdullayevga ko'ra, Ibrohimbek 1926 yilda shu yerdan o'tgan."),
    ("Bobotog'", "Surxondaryo va Tojikiston chegarasidagi tog' tizmasi; 1931 yilgi so'nggi janglar hududi."),
    ("Boysun", "Surxon vohasidagi shahar; 1920–1922 yillardagi janglar maydoni."),
    ("Chegon", "Baljuvon yaqinidagi qishloq; 1922 yil 4 avgustda Anvar posho shu yerda halok bo'lgan."),
    ("Chordara", "Qunduz yaqinidagi joy; 1929 yilgi kengash o'tgan."),
    ("Chubek", "Panj daryosidagi kechuv; 1931 yil 30 martda Ibrohimbek shu yerdan o'tgan."),
    ("Dang'ara", "Ko'lob yaqinidagi vodiy; Abduqayum parvonachi qarorgohi."),
    ("Darvoz (Qal'ai Xumb)", "Panj bo'yidagi tog'li beklik; Eshon Sulton hududi."),
    ("Dehdadi", "Mozori Sharif yaqinidagi joy; 1929 yil 29 avgustdagi jang maydoni."),
    ("Denov", "Surxon vohasidagi shahar."),
    ("Dushanbe (Stalinobod)", "1924 yildan Tojikiston ASSR, 1929 yildan Tojikiston SSR poytaxti; 1929–1961 yillarda Stalinobod."),
    ("Garm (Qorategin)", "Tog'li viloyat; Fuzayl Maxsum hududi; 1929 yilda qo'rboshilar egallagan."),
    ("Hazorbog'", "Qatag'ondagi joy; 1930 yil yozidagi jang maydoni."),
    ("Hisor", "Sharqiy Buxorodagi beklik va vodiy; Ibrohimbek 1921 yilda Hisor begi etib saylangan."),
    ("Jalolobod", "Afg'onistonning sharqidagi shahar; amir Olimxon qishni shu yerda o'tkazgan."),
    ("Kalta Chinor (Qang'urt)", "1921 yil 12 avgustdagi sulh imzolangan joy."),
    ("Kaptarali", "Shimoliy Afg'onistondagi qishloq; 1931 yil mart oxiridagi kengash joyi."),
    ("Kofarnihon", "Hisor vodiysidagi daryo; Ibrohimbek 1931 yilda shu daryo bo'yida asirga olingan."),
    ("Kofirun", "Boysun yaqinidagi joy; 1922 yil aprelidagi qurultoy joyi."),
    ("Ko'ktosh", "Hisor bekligidagi qishloq; Ibrohimbekning tug'ilgan joyi."),
    ("Ko'lob", "Sharqiy Buxorodagi beklik markazi."),
    ("Mastchoh", "Zarafshon yuqori oqimidagi tog'li hudud."),
    ("Mozori Sharif", "Shimoliy Afg'onistondagi shahar; 1929 va 1930 yillardagi voqealar markazi."),
    ("Oqbosh", "Tog'; 1931 yil 12 iyunda Ibrohimbek shu yerdagi jangda yaralangan."),
    ("Oqtepa", "Qatag'ondagi muhojir qishlog'i; 1930 yilda yoqib yuborilgan."),
    ("Orol", "Qishloq; 1921 yil 30 noyabrda Anvar posho shu yerda hibsga olingan."),
    ("Panjsher", "Kobul shimolidagi vodiy."),
    ("Patta-Hisor", "Amudaryo bo'yidagi afg'on chegara posti; 1929 yil 15 aprelda hujumga uchragan."),
    ("Qal'ai Fotu", "Kobul yaqinidagi qishloq; amir Olimxon qarorgohi; Ibrohimbek 1926–1929 yillarda shu yerda yashagan."),
    ("Qatag'on", "Shimoliy-sharqiy Afg'onistondagi viloyat; muhojirlarning asosiy joylashgan hududi."),
    ("Qorasuv-quduq", "Laqay vodiysidagi qishloq; 1921 yil 17 sentyabrdagi qurultoy joyi."),
    ("Qo'rg'ontepa", "Vaxsh vodiysidagi shahar (hozirgi Bokhtar)."),
    ("Qunduz", "Qatag'ondagi shahar; 1930 yildagi yig'in joyi."),
    ("Rustoq", "Shimoliy Afg'onistondagi joy; 1930 yilgi janglar hududi."),
    ("Sherobod", "Surxon vohasidagi shahar."),
    ("Shibirg'on", "Shimoliy Afg'onistondagi shahar; Eshon Xalifa qarorgohi."),
    ("Toluqon", "Qatag'ondagi shahar; 1931 yil 6 martdagi jang maydoni."),
    ("Vaxsh", "Tojikiston janubidagi daryo va vodiy."),
    ("Xo'ja Bulbuloq", "Kofarnihon bo'yidagi qishloq; asirlik joyi (Kartashov)."),
    ("Xonobod", "Qatag'ondagi shahar; noib-hukumat qarorgohi; 1931 yil 16 martdagi qatllar joyi."),
    ("Yangibozor", "Hisor vodiysidagi qishloq; Ibrohimbekning tayanch punktlaridan."),
]

GLOSSARY = [
    ("Amir", "Buxoro davlati hukmdorining unvoni (mang'itlar davrida)."),
    ("Amnistiya", "Jazodan to'liq yoki qisman ozod qilish; sovet hokimiyati qo'rboshilarga qayta-qayta e'lon qilgan."),
    ("Ark", "Buxorodagi qal'a, amirlar qarorgohi."),
    ("ASSR / SSR", "Avtonom / ittifoqdosh sovet sotsialistik respublikasi."),
    ("Bek, beklik", "Viloyat hokimi va u boshqargan ma'muriy hudud."),
    ("Biy", "Urug' oqsoqoli, amaldor unvoni."),
    ("Bosmachilik harakati", "1916/1918–1930-yillarda Turkistonda sovet hokimiyatiga qarshi qurolli harakat (sovet atamasi)."),
    ("BXSR", "Buxoro Xalq Sovet Respublikasi (1920–1924)."),
    ("Devonbegi", "Yuqori martabali amaldor unvoni."),
    ("Dodxoh", "Arzga javob beruvchi amaldor, keyinchalik faxriy unvon."),
    ("Eshon", "So'fiylik tariqati rahnamosi, piri."),
    ("Hayit (Qurbon hayiti)", "Islomdagi ikki asosiy bayramdan biri."),
    ("Hazora", "Afg'onistondagi xalq, asosan shia mazhabida."),
    ("Hijrat", "Ona yurtni tark etib, boshqa joyga ko'chish."),
    ("Hijriy taqvim", "Musulmon oy taqvimi; milodiy sanaga aylantirishda bir-ikki kunlik farq bo'lishi mumkin."),
    ("Ijtimoiy qaroqchi", "E. Hobsbaum atamasi: davlat nazdida qonunbuzar, o'z jamoasi nazdida himoyachi bo'lgan shaxs."),
    ("Inqilobiy qo'mita", "Sovet hokimiyatining favqulodda mahalliy boshqaruv organi."),
    ("Jadidlar", "XIX asr oxiri – XX asr boshidagi islohotchi ma'rifatparvarlar harakati vakillari."),
    ("Jihod", "Islomda din yo'lidagi kurash; qo'rboshilar o'z kurashini shunday atagan."),
    ("Jirga", "Afg'on qabilalari va jamoalarining kengashi."),
    ("Kechuv", "Daryoni kechib o'tish joyi."),
    ("Ko'ngilli otryad", "Mahalliy aholidan tuzilgan, qo'rboshilarga qarshi kurashgan qurolli guruh."),
    ("Lashkar", "Qo'shin; Afg'onistonda qabila qurolli kuchlari."),
    ("Lashkarboshi", "Qo'shin qo'mondoni, bosh qo'mondon."),
    ("Mang'itlar", "1785–1920 yillarda Buxoroni boshqargan sulola va o'zbek urug'i."),
    ("Maxsum", "Diniy ilm egasi, eshon yoki mulla avlodi."),
    ("Mirohur", "Dastlab amir otxonasi boshlig'i, keyinchalik faxriy unvon."),
    ("Milliy-hududiy chegaralanish", "1924–1925 yillarda O'rta Osiyoda yangi milliy respublikalarning tuzilishi."),
    ("Muhojir", "O'z yurtini tark etib, boshqa mamlakatda yashovchi kishi."),
    ("Mujohid", "Jihod qiluvchi; qo'rboshilar yigitlarining o'zlarini atagan nomi."),
    ("Musodara", "Mol-mulk yoki oziq-ovqatni majburan tortib olish."),
    ("Muxtoriyat", "Avtonomiya; 1917–1918 yillardagi Turkiston muxtoriyati."),
    ("Navro'z", "Bahorgi tengkunlik bayrami (21–22 mart)."),
    ("Noib-hukumat", "Afg'onistonda viloyat hokimi."),
    ("OGPU", "Birlashgan davlat siyosiy boshqarmasi (1923–1934) — SSSR maxfiy politsiyasi."),
    ("Oqsoqol", "Qishloq yoki urug'ning hurmatli boshlig'i."),
    ("Panturkizm", "Turkiy xalqlarni siyosiy birlashtirish g'oyasi."),
    ("Parvonachi", "Amir farmonlarini yetkazuvchi oliy amaldor unvoni."),
    ("Protektorat", "Bir davlatning ikkinchisi ustidan tashqi siyosat va mudofaa ustidan nazorati."),
    ("Pushtunlar", "Afg'onistonning eng yirik xalqi; qabilalarga bo'lingan."),
    ("Qatag'on", "1) Siyosiy ta'qib va jazolash; 2) Shimoliy Afg'onistondagi viloyat nomi."),
    ("Qizil Armiya", "Sovet Rossiyasi va SSSR qurolli kuchlari (1918–1946)."),
    ("Qorovulbegi", "Quyi-o'rta darajali amaldorlik unvoni (Abdullayev uni kapitanga tenglashtiradi)."),
    ("Qo'rboshi", "Qurolli guruh boshlig'i."),
    ("Qurultoy", "Qo'rboshilar, urug' boshliqlari yig'ini, kengashi."),
    ("Raisi tanzimiya", "Afg'onistonda viloyat ma'muriyati boshlig'i."),
    ("Reabilitatsiya", "Asossiz ayblangan shaxsning yaxshi nomini huquqiy jihatdan tiklash."),
    ("Sarkarda", "Qo'shin boshlig'i; ingliz adabiyotida «warlord» — mintaqaviy qurolli hokim."),
    ("Shariat", "Islom huquqi."),
    ("Tarixshunoslik", "Muayyan mavzu bo'yicha yozilgan tarixiy asarlar majmui va ularning tahlili."),
    ("Tergov", "Jinoyat ishi bo'yicha dalillarni to'plash va so'roq o'tkazish jarayoni."),
    ("To'pchiboshi", "Artilleriya boshlig'i."),
    ("To'qsabo", "Harbiy-ma'muriy unvon (Irzayev uni polkovnikka tenglashtiradi)."),
    ("Uchlik (troyka)", "Sudsiz hukm chiqaruvchi uch kishilik OGPU/NKVD organi."),
    ("Urug'", "Umumiy ajdodga ega deb hisoblanuvchi qarindosh oilalar guruhi."),
    ("Vaqf", "Diniy yoki xayriya maqsadiga atab qo'yilgan mulk."),
    ("Voliy", "Afg'onistonda viloyat hokimi."),
    ("Yosh buxoroliklar", "Buxorodagi jadidlar siyosiy partiyasi."),
    ("Zakot", "Musulmonlardan yig'iladigan diniy soliq."),
]

QUESTIONS = [
    ("I. Buxoro amirligi: so'nggi yarim asr", [
        "Mang'itlar sulolasi Buxoroda qachon va qanday hokimiyatga keldi?",
        "Rossiya protektorati amirlikning ichki va tashqi siyosatiga qanday ta'sir ko'rsatdi?",
        "Yosh buxoroliklar va amir o'rtasidagi ziddiyatning sabablarini tushuntiring.",
        "1920 yilgi Buxoro operatsiyasining asosiy bosqichlarini sanab bering.",
    ]),
    ("II. Sharqiy Buxoro va laqaylar", [
        "Sharqiy Buxoroning geografik va siyosiy o'ziga xosligi nimada edi?",
        "Laqaylarning kelib chiqishi haqidagi qaysi qarashlarni bilasiz?",
        "Laqaylar soni haqidagi turli raqamlarni nima uchun bevosita taqqoslab bo'lmaydi?",
    ]),
    ("III. Turkiston inqilob va urush girdobida", [
        "1916 yilgi qo'zg'olonning sabablari va oqibatlari nimada?",
        "Turkiston muxtoriyatining tugatilishi qurolli harakatning boshlanishiga qanday ta'sir qildi?",
        "«Bosmachi» atamasining kelib chiqishi va unga munosabatni tushuntiring.",
    ]),
    ("IV. Ko'ktoshlik to'qsaboning o'g'li", [
        "Ibrohimbekning tug'ilgan yili haqidagi ma'lumotlarni solishtiring.",
        "Uning otasi Chaqaboyning amirlik tizimidagi mavqei qanday edi?",
        "Unvonlar jadvalidan foydalanib, Ibrohimbekning 1919–1922 yillardagi martabasi qanday o'sganini ko'rsating.",
    ]),
    ("V. Qo'zg'olon va «Islom lashkarboshisi»", [
        "Amir va Ibrohimbek 1921 yilda uchrashgan-uchrashmaganligi masalasida qaysi dalillar bor?",
        "Kalta Chinor sulhi nima uchun uzoqqa cho'zilmadi?",
        "Ibrohimbekning 1921 yil 20 dekabrdagi maktubini tahlil qiling: u kimlarni dushman deb biladi?",
        "Dushanbe qamalidagi kuchlar haqidagi ikki raqam o'rtasidagi farqni qanday izohlash mumkin?",
    ]),
    ("VI. Anvar posho bilan", [
        "Ibrohimbek Anvar poshoga nima uchun ishonmagan?",
        "Ibrohimbekning tergovdagi hikoyasi va B. Hayitning bahosini solishtiring.",
        "Anvar poshoning halok bo'lishi haqidagi rivoyatlardan qaysi biri ishonchliroq va nega?",
    ]),
    ("VII. Sharqiy Buxoro qo'rboshilarining yetakchisi", [
        "1923 yil bahoridagi kuchlar haqidagi raqamlar nima uchun bir-biridan keskin farq qiladi?",
        "Milliy-hududiy chegaralanish qo'rboshilar harakatiga qanday ta'sir ko'rsatdi?",
        "1922–1926 yillarda harakat zaiflashuvining asosiy sabablarini sanab bering.",
    ]),
    ("VIII. Muhojirlik: Kobul va Qatag'on", [
        "Afg'on hukumati Ibrohimbekni nima uchun Qal'ai Fotudan chiqarmagan?",
        "Omonullaxon, Kalakoniy va Nodirshoh davrlarida muhojirlarning ahvoli qanday o'zgardi?",
        "Primakov ekspeditsiyasining maqsadi nima edi?",
    ]),
    ("IX. «Jangi laqay»", [
        "Qunduz yig'inidagi Ibrohimbek javobining mazmunini izohlang.",
        "Melkumov reydi natijalari haqidagi raqamlarga qanday tanqidiy yondashish kerak?",
        "Turkman ittifoqchilarining ajralib ketishi muhojirlar taqdiriga qanday ta'sir qildi?",
        "Kaptarali kengashining qarorini va uning sabablarini tushuntiring.",
    ]),
    ("X. So'nggi yurish va asirlik", [
        "1931 yilgi yurishda Ibrohimbek nimaga umid qilgan va bu umid nima uchun oqlanmadi?",
        "OGPU statistikasida «taslim bo'lganlar» soni nima uchun ko'p?",
        "Asirlik tafsilotlari haqidagi turli ma'lumotlarni jadval asosida solishtiring.",
    ]),
    ("XI. Tergov, hukm va qatl", [
        "Tergov ko'rsatmasi qanday manba turi va undan foydalanishda nimalarga e'tibor berish kerak?",
        "Qatl yili 1931 yoki 1932 ekanligi haqidagi dalillarni sanab bering.",
        "OGPU «uchligi» qanday organ edi va uning qarorlari nima uchun keyinchalik noqonuniy deb topildi?",
    ]),
    ("XII. Tarixshunoslik: besh xil talqin", [
        "Besh xil talqinning har birini bir jumla bilan ifodalang.",
        "K. Abdullayev nima uchun Hobsbaumning «ijtimoiy qaroqchi» tushunchasiga murojaat qiladi?",
        "Talqinlarning farq qilishining asosiy sabablari nimada?",
    ]),
    ("XIII. Reabilitatsiya, xotira va madaniyat", [
        "2021 yilgi reabilitatsiya qarorining huquqiy asosi nima edi? Tarixiy va huquqiy baho o'rtasidagi farqni tushuntiring.",
        "YouTube'dagi videolardan birini tanlab, undagi faktlarni ushbu kitobdagi manbalar bilan solishtiring.",
        "Ibrohimbek haqida 300 so'zli ilmiy-ommabop maqola yozing: kamida uchta manbaga havola bering.",
    ]),
]

REFS = [
    "Rajabov Q. Ibrohimbek qo'rboshi. — Toshkent: O'zR FA Tarix instituti. (academy.uz)",
    "Rajabov Q. Mustaqil Turkiston fikri uchun mujodalalar (1917–1935). — Toshkent, 2000.",
    "Rajabov Q. Buxoroga qizil armiya bosqini va unga qarshi kurash. — Toshkent: Ma'naviyat, 2002.",
    "Rajabov Q. Ibrohimbek qo'rboshi: jasorat va matonat // O'zbekiston adabiyoti va san'ati. — 2021. — №39.",
    "Nazarov N. Muhammad Ibrohimbek Laqay. 2-nashr. — Toshkent, 2006.",
    "O'zbekiston tarixi. O'zbekiston sovet mustamlakachiligi davrida. 2-kitob / Mas'ul muharrir M. Jo'rayev. — Toshkent: Sharq, 2000.",
    "Amir Sayyid Olimxon. Buxoro xalqining hasrati tarixi. — Toshkent: Fan, 1991.",
    "Abdullaev K. История в лицах. «Наполеон из Локая». Части I–II // kamolkhon.com, 2009.",
    "Ritter W. S. The Final Phase in the Liquidation of Anti-Soviet Resistance in Tadzhikistan: Ibrahim Bek and the Basmachi, 1924–31 // Soviet Studies. — 1985. — Vol. 37, No. 4. — P. 484–493.",
    "Ritter W. S. Revolt in the Mountains: Fuzail Maksum and the Occupation of Garm, Spring 1929 // Journal of Contemporary History. — 1990. — Vol. 25, No. 4. — P. 547–580.",
    "Густерин П. История Ибрагим-бека. Басмачество одного курбаши с его слов. — LAP Lambert, 2014.",
    "Карташов А. А. Охота на Ибрагим-бека. Конец басмачества в Туркестане // Военно-исторический журнал. — 2022. — №11. — С. 64–71.",
    "Hatunoğlu N. Hainlik ve Kahramanlık Gölgesinde...: Molla İbrahim Beg (Lakay) // Dokuz Eylül Üniversitesi Sosyal Bilimler Enstitüsü Dergisi. — 2022. — 24(2). — S. 521–550.",
    "Yeşilot O., Özdemir B. Sovyet Arşiv Belgeleri Işığında Basmacı Hareketi // Belleten. — 2021. — 85(302). — S. 279–309.",
    "Кармышева Б. Х. Очерки этнической истории южных районов Таджикистана и Узбекистана. — М.: Наука, 1976.",
    "Olcott M. B. The Basmachi or Freemen's Revolt in Turkestan, 1918–24 // Soviet Studies. — 1981. — Vol. 33, No. 3.",
    "Tavakkalxon S. Muhammad Ibrohimbek. Hujjatli qissa. — Dushanbe, 2009.",
    "Boboyev F. Sarkardaning fojeiy qismati // Tafakkur. — 2015. — №2; oyina.uz/uz/article/426 (2022).",
    "Yusupov S. Oliy sud Ibrohimbek qo'rboshini oqladi. «Laqaylik Robin Gud» tarixi // Kun.uz. — 29.08.2021.",
    "Niyozov J. «Laqaydan chiqqan Bonapart». Sho'rolarga qarshi 10 yildan ziyod jang qilgan Ibrohimbek Chaqaboyev nega jadidlarni yoqtirmagan? (B. Irzayev bilan suhbat) // Kun.uz. — 16.10.2021.",
    "Ибрагим-бек // Википедия (ru.wikipedia.org); Ibrahim Bek // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Basmachi movement // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Tog'ay Murod. Otamdan qolgan dalalar. Roman. — Toshkent: Sharq, 1994.",
    "Emirate of Bukhara // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Sayyid Mir Muhammad Alim Khan // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Bukhara operation (1920); Bukharan People's Soviet Republic // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Central Asian revolt of 1916 // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Turkestan Autonomy // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Enver Pasha // Wikipedia (en.wikipedia.org); Энвер-паша // Википедия (ru.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Habibullah Kalakani; Mohammad Nadir Shah; Amanullah Khan // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "National delimitation in the Soviet Union; Tajik Autonomous Soviet Socialist Republic // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Faizal Maksum // Wikipedia (en.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Восточная Бухара // Википедия (ru.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Локайцы // Википедия (ru.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Афганский поход Красной армии (1929); Афганский поход Красной армии (1930) // Википедия (ru.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Мелькумов Я. А. // Википедия (ru.wikipedia.org); Мелькумов Я. А. Туркестанцы. — М.: Воениздат, 1960.",
    "Басмачество // Википедия (ru.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Ibrohimbek // Vikipediya (uz.wikipedia.org). Murojaat sanasi: 23.12.2026.",
    "Nourzhanov K. Bandits, Warlords, National Heroes: Interpretations of the Basmachi Movement in Tajikistan // Central Asian Survey. — 2015. — 34(2). — P. 177–189. (N. Hatunoğlu orqali)",
    "Hayit B. Basmacılar: Türkistan Milli Mücadele Tarihi (1917–1934). — Ankara: Türk Kültürünü Araştırma Enstitüsü, 1997. (N. Hatunoğlu orqali)",
    "Bademci A. Sarıklı Basmacı. — İstanbul: Ötüken, 2010. (Mulla Nafis xotiralari; N. Hatunoğlu orqali)",
    "Baljuvoniy M. Tarixi nofe'iy. — Dushanbe, 1994. (K. Abdullaev orqali)",
    "Haqqul I. «Qutulish» yulduzi yo'qlikka kirmas... (Cho'lponning «Baljivon» she'ri haqida) // Buxoro haqiqati. — 1995. — 27 dekabr; kh-davron.uz, 03.08.2017.",
]

VIDEOS = [
    ("V1", "-nbjVqOdwaw", "Басмачи против советской власти: дело Ибрагимбека Чакабоева", "Дилетант",
     "2021, 54 daq. Tarixchi Aleksey Kuznetsov va Sergey Buntman suhbati; 2021 yilgi reabilitatsiya munosabati bilan."),
    ("V2", "7gNkP14zAHw", "Ибрагимбек Лакай — басмачи №1. Биография", "Express Analysis",
     "Rus tilidagi biografik sharh."),
    ("V3", "XKic8ujbNFw", "Laqaylar: Tojikistondagi Ibrohimbek qo'rboshi avlodlarining o'tmishi va buguni", "Ozodlik Radiosi",
     "2023, 50 daq. Tojikistondagi laqaylar hayoti, urf-odatlari va Ibrohimbek xotirasi haqida hujjatli film."),
    ("V4", "rwe8fsWf7UY", "Ruslarni titratgan Islom lashkarboshisi Ibrohimbek", "Sirli Tarix",
     "O'zbek tilidagi ommabop tarixiy video."),
    ("V5", "vFma7w1kMTE", "В Узбекистане суд реабилитировал лидера басмачества Ибрагим-бека", "Алиф ТВ",
     "2021 yilgi Oliy sud qarori haqida axborot lavhasi."),
    ("V6", "nzwXsuWt63g", "Ibrahim Bek: The Basmachi Leader Who Refused to Surrender to the Soviets", "Echoes of the Steppe",
     "Ingliz tilidagi ommabop hujjatli video."),
    ("V7", "s8Dy-tbrtBA", "DOXXIM — Sharq Napoleoni", "IKROMANIYA",
     "Ibrohimbekka bag'ishlangan qo'shiq (badiiy asar, tarixiy manba emas)."),
]

IMAGES = [
    ("Muqova; XIII bob", "Ibragimbek.jpg", "Wikimedia Commons; manba: fergananews.com", "PD-anon-70-EU / jamoat mulki"),
    ("I bob", "Bokhara1909.jpg (Ark darvozasi)", "S. M. Prokudin-Gorskiy, AQSh Kongressi kutubxonasi", "Jamoat mulki"),
    ("I bob", "Prokudin-Gorskii-19-v2 (cropped).png (amir Olimxon)", "S. M. Prokudin-Gorskiy, 1911", "Jamoat mulki (PD-old-80)"),
    ("I bob", "Mikhail Frunze Sophia Frunze 1917.jpg", "Muallif noma'lum", "PD-Russia"),
    ("I bob", "Youth Fayzulla Xo'jayev.jpg", "Muallif noma'lum", "PD-Uzbekistan"),
    ("I bob", "Fires in Bukhara 1920.jpg", "A. V. Gulyan (Rilskiy)", "PD-Russia-expired; AQShda jamoat mulki"),
    ("II bob", "Gorskii 04653u.jpg", "S. M. Prokudin-Gorskiy, AQSh Kongressi kutubxonasi", "Jamoat mulki"),
    ("III bob", "Negotiations with basmachs Fergana, 1921.jpg", "Wikimedia Commons", "AQShda jamoat mulki (PD-1923)"),
    ("IV bob", "Sentry at the palace, and old cannons. Bukhara 1904 (Sergey Prokudin-Gorsky).jpg", "S. M. Prokudin-Gorskiy", "Jamoat mulki"),
    ("VI bob", "Enver Pasha 1911.jpg; Enver Pasha … New York Herald Tribune 2 Nov 1922 (cropped).jpg", "N. Perscheid; New York Herald Tribune", "Jamoat mulki"),
    ("VII bob", "Защитный жилет басмача.jpg", "Asħab, Wikimedia Commons", "CC BY-SA 4.0"),
    ("VIII bob", "King Amanullah Khan.jpg", "Muallif noma'lum", "PD-Afghanistan"),
    ("VIII bob", "Habibullāh Kalakāni Portrait.jpg", "Muallif noma'lum, 1929", "PD-Afghanistan"),
    ("VIII bob", "Nadir Khan of Afghanistan.jpg", "Muallif noma'lum", "PD-old"),
    ("X bob", "Ибрагим-бек в заключении.jpg; Ибрагим-бек на суде.jpg", "Wikimedia Commons; muallif noma'lum", "PD-anon-70-EU / jamoat mulki"),
    ("Xarita va diagrammalar", "Sxematik xarita va diagrammalar", "Ushbu nashr uchun chizilgan", "—"),
]
PERSONS.sort(key=lambda r: r[0].replace("Ch", "C~").replace("G'", "G~").replace("O'", "O~"))

# Izohli adabiyotlar: har bir manba nima va kitobda qanday ishlatilgan
REF_NOTES = {
    1: "Ibrohimbek haqidagi asosiy o'zbek tilidagi monografiya. OGPU hujjatlari, jumladan 1932 yil 10 sentyabrdagi telegramma va safdoshlar ro'yxatini keltiradi; qatl sanasini 1932 yil deb belgilashda asosiy dalil manbai.",
    2: "1917–1935 yillardagi milliy ozodlik harakatiga oid umumiy tadqiqot; Ibrohimbek faoliyatini keng kontekstda ko'rsatadi.",
    3: "1920 yilgi Buxoro operatsiyasi va unga qarshi qurolli kurash haqidagi monografiya.",
    4: "2021 yilgi reabilitatsiyadan keyin yozilgan maqola; muallif Ibrohimbekka «O'zbekiston Qahramoni» unvonini berish taklifini ilgari surgan.",
    5: "Mahalliy og'zaki ma'lumotlarga tayangan biografik kitob. Ibrohimbekning yoshligi, 1923 yilgi kuchlari va laqay qishloqlariga qarshi jazo choralari haqida ma'lumot beradi; K. Abdullayev uni millatchilik ruhidagi asar deb baholaydi.",
    6: "Sovet davri O'zbekiston tarixiga oid jamoaviy akademik nashr; milliy-hududiy chegaralanish oqibatlari haqidagi baholar uchun foydalanildi.",
    7: "Amir Said Olimxonning xotiralari. 1921 yil martida Afg'onistonga ketishi va Ibrohimbekka bergan topshirig'i haqidagi so'zlar shu asardan (N. Xatunog'li iqtibosi orqali).",
    8: "Kitobdagi eng ko'p havola qilingan manba. Sovet arxivlari, Ibrohimbek tergovi, muhojirlar xotiralari va xalq og'zaki ijodini birlashtiradi; 1921 yilgi qo'zg'olon, Kalta Chinor sulhi, Afg'onistondagi muhojirlik va «laqay urushi» haqida batafsil ma'lumot beradi.",
    9: "Ingliz tilidagi asosiy ilmiy maqola: 1924–1931 yillardagi qarshilikning so'nggi bosqichi, Ibrohimbek kuchlari va tayanch aholisi haqidagi raqamlar.",
    10: "Fuzayl Maxsumning 1929 yil bahoridagi Garm yurishi haqidagi maxsus tadqiqot.",
    11: "Ibrohimbekning 1931 yilgi tergov ko'rsatmalari asosida yozilgan kitob; voqealarni qo'rboshining o'z hikoyasi orqali beradi. Qatl sanasini 1931 yil deb ko'rsatadi.",
    12: "Rus harbiy-tarixiy jurnalidagi maqola: 1931 yilgi sovet operatsiyasi va asirlik tafsilotlari (sana, soat, joy, qo'lga oluvchilar).",
    13: "Turk tilidagi keng qamrovli maqola. Amirning chekinishi, Anvar posho bilan munosabatlar, Ülkü (1996) e'lon qilgan tergov ko'rsatmalari va B. Hayitning baholarini tahlil qiladi; «Kimga ko'ra xoin, kimga ko'ra qahramon?» savoli shu asardan.",
    14: "Sovet arxiv hujjatlari asosida bosmachilik harakatini o'rgangan turk tadqiqoti; Ibrohimbekning nufuzi haqidagi ichki sovet baholarini keltiradi.",
    15: "Janubiy Tojikiston va O'zbekiston xalqlarining etnik tarixiga oid klassik etnografik asar; laqaylar haqidagi ma'lumotlar manbai.",
    16: "Bosmachilik harakatining ijtimoiy ildizlariga oid ingliz tilidagi maqola.",
    17: "Laqay keksalarining og'zaki xotiralariga tayangan hujjatli qissa; Ibrohimbekning xalq nigohidagi qiyofasini saqlagan.",
    18: "Ibrohimbek taqdiri haqidagi maqola; S. Tavakkalxon qissasi va Tog'ay Murod romanidan iqtiboslar, Afg'onistondagi nafaqa va asirlik joyi haqidagi muqobil ma'lumotlar manbai.",
    19: "2021 yilgi Oliy sud qarori haqidagi xabar va tarixiy sharh. Tergov ishi raqami (№123469), Kaptarali kengashi qarori va reabilitatsiya tafsilotlari shu yerdan.",
    20: "Tarixchi B. Irzayev bilan suhbat: Ibrohimbekning jadidlarga munosabati, laqablarining kelib chiqishi va tergov ko'rsatmalaridan iqtiboslar.",
    21: "Ibrohimbek haqidagi rus va ingliz tilidagi ensiklopedik maqolalar. Ko'plab arxiv ma'lumotlarini (Kartashov, Rajabov, Dovudiy) jamlagan; faktlarni tekshirish va solishtirish uchun ishlatildi.",
    22: "Bosmachilik harakati haqidagi ingliz tilidagi umumiy maqola: atamaning kelib chiqishi, Farg'ona va Sharqiy Buxorodagi voqealar, 1929 yilgi yurishlar.",
    23: "Surxon vohasidagi qo'rboshilar davrini xalq nigohi orqali aks ettirgan roman; 1-qism epigrafi shu asardan.",
    24: "Buxoro amirligi tarixi, aholisi, protektorat maqomi va qo'shini haqidagi ensiklopedik ma'lumotlar.",
    25: "Amir Said Olimxonning tarjimai holi: tug'ilgan sanasi, taxtga o'tirishi va muhojirlik yillari.",
    26: "1920 yilgi Buxoro operatsiyasi va Buxoro Xalq Sovet Respublikasi haqidagi ensiklopedik maqolalar: sanalar, kuchlar, rahbarlar ro'yxati.",
    27: "1916 yilgi O'rta Osiyo qo'zg'oloni haqidagi ensiklopedik maqola.",
    28: "Turkiston muxtoriyati (1917–1918) haqidagi ensiklopedik maqola.",
    29: "Anvar poshoning tarjimai holi: Moskvaga kelishi, Buxorodagi faoliyati va halokati haqidagi turli rivoyatlar.",
    30: "Afg'oniston hukmdorlari — Omonullaxon, Habibulla Kalakoniy va Nodirshoh haqidagi ensiklopedik maqolalar; 1929 yilgi inqiroz xronologiyasi.",
    31: "O'rta Osiyodagi milliy-hududiy chegaralanish va Tojikiston ASSR tuzilishi haqidagi ensiklopedik maqolalar.",
    32: "Fuzayl Maxsumning tarjimai holi va keyingi taqdiri.",
    33: "Sharqiy Buxoroning geografiyasi, bekliklari va 1920-yillardagi voqealari haqidagi rus tilidagi maqola.",
    34: "Laqaylarning etnik tarixi, urug' tuzilishi, soni va joylashuvi haqidagi rus tilidagi maqola.",
    35: "Qizil Armiyaning 1929 va 1930 yillardagi Afg'oniston yurishlari: Primakov ekspeditsiyasi va Melkumov reydi tafsilotlari.",
    36: "Ya. Melkumovning tarjimai holi va uning «Туркестанцы» memuarlari: Anvar posho halokati va 1930 yilgi reydning sovet qo'mondoni nigohidagi bayoni.",
    37: "Bosmachilik harakatiga oid rus tilidagi umumiy maqola: bosqichlar va yakuniy raqamlar.",
    38: "Ibrohimbek haqidagi o'zbek tilidagi ensiklopedik maqola.",
    39: "Tojikistondagi bosmachilik talqinlarini tahlil qilgan ingliz tilidagi maqola (N. Xatunog'li orqali foydalanildi).",
    40: "Turkistonlik muhojir tarixchining milliy kurash tarixi; Ibrohimbekni Anvar poshoga xiyonatda ayblovchi asosiy asar (N. Xatunog'li orqali).",
    41: "Mulla Nafis xotiralari asosidagi kitob; Ibrohimbekka nisbatan tanqidiy nuqtai nazar manbai (N. Xatunog'li orqali).",
    42: "Sharqiy Buxoro tarixiga oid mahalliy tarixiy asar (K. Abdullayev orqali).",
    43: "Cho'lponning «Baljivon» she'ri va Anvar posho halokati haqidagi adabiyotshunoslik maqolasi; Ibrohimbekka nisbatan tanqidiy bahoni o'z ichiga oladi.",
}
