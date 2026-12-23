# -*- coding: utf-8 -*-
"""Matn: «Ibrohimbek qo'rboshi (1889–1932)» ilmiy-ommabop risolasi.

Yozuv qoidasi: manba matnida oddiy ' belgisi ishlatiladi; build.py uni o‘/g‘ uchun ‘ (U+2018),
tutuq belgisi uchun ’ (U+2019) ga aylantiradi. [n] — adabiyotlar ro'yxatidagi raqam.
"""

TITLE = "Ibrohimbek qo'rboshi"
YEARS = "1889–1932"
SUBTITLE = "Hayoti, kurashi va tarixiy taqdiri"
KIND = "Ilmiy-ommabop risola"

ABSTRACT = (
    "Risolada XX asr boshidagi Sharqiy Buxoro tarixining eng munozarali siymolaridan biri — laqay urug'idan chiqqan "
    "lashkarboshi Muhammad Ibrohimbek Chaqaboy o'g'lining (1889–1932) hayot yo'li, harbiy-siyosiy faoliyati, "
    "Afg'onistondagi muhojirlik yillari, 1931 yildagi so'nggi yurishi, asirga olinishi va qatl etilishi, shuningdek, "
    "uning shaxsiga oid sovet, muhojir, xorijiy va mustaqillik davri tarixshunosligidagi baholar qiyosiy tahlil qilinadi. "
    "Tadqiqot o'zbek, rus, ingliz va turk tillaridagi ilmiy nashrlar, arxiv hujjatlariga asoslangan ishlar, "
    "ensiklopedik maqolalar, ommaviy axborot vositalari materiallari hamda YouTube'dagi hujjatli va "
    "ma'rifiy videolar asosida tayyorlandi. Manbalardagi sana va raqamlar farqlari alohida jadvalda ko'rsatildi."
)
KEYWORDS = ("Ibrohimbek, laqaylar, Sharqiy Buxoro, bosmachilik harakati, Said Olimxon, Anvar posho, "
            "Afg'oniston, OGPU, qatag'on, reabilitatsiya, tarixshunoslik")

# ---------------------------------------------------------------- KIRISH
INTRO = [
    ("h2", "Mavzuning dolzarbligi"),
    ("p", "2021 yil 25 avgustda O'zbekiston Respublikasi Oliy sudi sovet davrida qatag'on qilingan 115 kishiga oid "
          "olti jinoyat ishini qayta ko'rib chiqib, ular orasida Ibrohimbek qo'rboshi va uning 15 nafar safdoshini "
          "oqladi [19][21]. Bu qaror tarixiy xotirada qariyb bir asr davomida «bosmachi», «bosqinchi» va «xalq "
          "dushmani» tamg'asi bilan qoralangan shaxsga bo'lgan munosabatni tubdan o'zgartirdi. Shundan so'ng "
          "Ibrohimbek siymosi matbuot, ilmiy anjumanlar, badiiy adabiyot va ijtimoiy tarmoqlarda keng muhokama "
          "qilina boshlandi: YouTube'dagi u haqidagi videolar yuz minglab, ayrimlari esa millionlab marta ko'rilgan."),
    ("p", "Biroq ommabop materiallarda faktlar ko'pincha afsonalar bilan aralashib ketadi: tug'ilgan va vafot etgan "
          "yillari, asirga olingan joyi, qo'shinining soni, Anvar posho bilan munosabatlari turli manbalarda turlicha "
          "beriladi. Shu sababli Ibrohimbek faoliyatini mavjud ilmiy manbalar asosida xolis, qiyosiy va "
          "hujjatlashtirilgan tarzda yoritish dolzarb vazifa hisoblanadi."),
    ("h2", "Maqsad va vazifalar"),
    ("p", "Risolaning maqsadi — Ibrohimbek qo'rboshining hayoti va faoliyatini turli tillardagi manbalar asosida "
          "tizimli bayon etish hamda uning tarixiy roliga oid qarashlarni qiyosiy tahlil qilishdan iborat. "
          "Bu maqsadga erishish uchun quyidagi vazifalar qo'yildi:"),
    ("list", [
        "Sharqiy Buxoroning 1920–1931 yillardagi ijtimoiy-siyosiy vaziyatini va laqaylarning etnik tarixini qisqacha yoritish;",
        "Ibrohimbekning kelib chiqishi, oilasi, unvonlari va harbiy yo'lini xronologik tartibda tiklash;",
        "Anvar posho, jadidlar, Buxoro amiri va Afg'oniston hukumati bilan munosabatlarini tahlil qilish;",
        "1931 yilgi yurish, asirlik, tergov va qatl haqidagi ma'lumotlarni manbalar bo'yicha solishtirish;",
        "sovet, muhojir, xorijiy va mustaqillik davri tarixshunosligidagi baholarni umumlashtirish;",
        "o'quvchilar uchun xronologiya, atamalar lug'ati, shaxslar ko'rsatkichi va savol-topshiriqlar tayyorlash.",
    ]),
    ("h2", "Tadqiqot metodlari va manbalar"),
    ("p", "Ishda tarixiylik, xolislik, qiyosiy-tarixiy tahlil va manbashunoslik tanqidi usullaridan foydalanildi. "
          "Har bir muhim sana va raqam kamida ikki mustaqil manba bilan solishtirildi; manbalar bir-biriga zid "
          "kelgan hollarda barcha variantlar keltirilib, ularning muallifi ko'rsatildi (2-ilova)."),
    ("p", "Manbalarni shartli ravishda besh guruhga ajratish mumkin:"),
    ("list", [
        "<b>Arxiv hujjatlari.</b> Avvalo Ibrohimbekning 1931–1932 yillardagi tergov ishi (OGPU, ish №123469); unga "
        "tayangan holda Q. Rajabov, K. Abdullayev, P. Gusterin va A. Kartashov tadqiqotlar yozgan [1][8][11][12].",
        "<b>Sovet davri adabiyoti va harbiy memuarlar</b> (masalan, Ya. Nalskiyning uch jildlik «Sharqiy Buxoro "
        "tog'larida» asari): ularda Ibrohimbek faqat «bandit» sifatida tasvirlangan [18].",
        "<b>Muhojir va xorijiy tadqiqotlar:</b> «Yosh Turkiston» jurnali, Zaki Validiy To'g'on qarashlari, amerikalik "
        "tarixchi Uilyam Ritter, Marta Olkott, turk olimlari N. Xatunog'li, O. Yeshilot va B. O'zdemir maqolalari "
        "[9][13][14][16].",
        "<b>Mustaqillik davri o'zbek tarixshunosligi:</b> Q. Rajabov, N. Nazarov, B. Irzayev ishlari [1–5][20].",
        "<b>Ommaviy axborot vositalari va videomateriallar:</b> Kun.uz, Oyina.uz, Ozodlik radiosi, «Diletant» va "
        "boshqalar [19][20][V1–V7].",
    ]),
    ("box", "Atama haqida eslatma",
     "Sovet hokimiyatiga qarshi qurolli harakat ishtirokchilari rus va sovet manbalarida «basmachi» (o'zbekcha "
     "«bosmachi» — «bosqinchi, talonchi») deb atalgan. K. Abdullayevning yozishicha, bu atama bolshevik "
     "targ'ibotchilari tomonidan ommalashtirilgan; harakat qatnashchilarining o'zlari esa o'zlarini "
     "«mujohid», «qo'rboshi yigitlari» deb ataganlar [8]. Risolada «bosmachilik harakati» iborasi ilmiy "
     "adabiyotda qabul qilingan shartli atama sifatida, qo'shtirnoqsiz ishlatiladi."),
]

# ---------------------------------------------------------------- I BOB
CH1 = [
    ("h2", "1.1. Buxoro amirligi va Sharqiy Buxoro"),
    ("p", "XX asr boshida Buxoro amirligi Rossiya imperiyasining protektorati bo'lib, uning sharqiy qismi — Hisor, "
          "Ko'lob, Baljuvon, Qo'rg'ontepa, Qorategin va Darvoz bekliklari tarixiy adabiyotda «Sharqiy Buxoro» deb "
          "ataladi. Bu hudud hozirgi Tojikistonning markaziy va janubiy viloyatlari hamda O'zbekistonning "
          "Surxondaryo viloyati bilan qisman mos keladi. Tog'li, yo'llari kam, aholisi asosan dehqonchilik va "
          "chorvachilik bilan shug'ullangan bu o'lkada amir hokimiyati mahalliy beklar, oqsoqollar va urug' "
          "boshliqlari orqali amalga oshirilgan."),
    ("svg", "map", "1-rasm. Sharqiy Buxoro va Shimoliy Afg'oniston: Ibrohimbek faoliyati bilan bog'liq asosiy joylar "
            "(muallif tuzgan sxematik xarita; daryolar va manzillar taxminiy, hozirgi davlat chegaralari ko'rsatilmagan)."),
    ("p", "Sharqiy Buxoro aholisining qariyb uchdan ikki qismini tojiklar tashkil etgan; ular bilan yonma-yon "
          "yarim ko'chmanchi o'zbek urug'lari — qo'ng'irot, yuz, laqay, qatag'on, marka, do'rmon va boshqalar "
          "yashagan. K. Abdullayevning ta'kidlashicha, tojik dehqonlari bilan o'zbek urug'lari o'rtasida yer va "
          "suv uchun ziddiyatlar bo'lgan, bu esa keyinchalik bosmachilik harakatining ichki munosabatlariga ham "
          "ta'sir qilgan [8]."),
    ("fig", [("gorskii_official.jpg", 62)],
     "2-rasm. Buxoro amaldori. S. M. Prokudin-Gorskiy surati, 1905–1915 yillar.",
     "Manba: AQSh Kongressi kutubxonasi (ppmsc.04653), Wikimedia Commons; jamoat mulki."),
    ("h2", "1.2. Laqaylar: kelib chiqishi va urug' tuzilishi"),
    ("p", "Laqaylar — o'zbek xalqi tarkibidagi qadimiy urug'lardan biri. Etnograf B. X. Karmisheva va "
          "K. Abdullayev ma'lumotlariga ko'ra, laqaylar, qo'ng'irot, yuz, qatag'on, marka, do'rmon, kesamir kabi "
          "urug'lar bilan birga Dashti Qipchoq ko'chmanchilarining avlodlari bo'lib, XVI asr boshida Shayboniyxon "
          "bilan Movarounnahrga kelgan [8][15]. Laqaylar to'rt asosiy bo'linmaga ajralgan: <b>eshonxo'ja</b> "
          "(isoxo'ja), <b>badrakli</b>, <b>bayram</b> va <b>to'rtuvul</b>. Ibrohimbek ana shu eshonxo'ja "
          "bo'linmasidan chiqqan [21]."),
    ("p", "XX asr boshida laqaylar Sharqiy Buxorodagi o'zbek urug'lari orasida qo'ng'irot va yuzlardan keyin "
          "uchinchi o'rinda turgan. 1924 yilgi hisob-kitoblarga ko'ra, Hisor va Baljuvonda 25 400 nafar laqay "
          "yashagan; taxminan shuncha laqay 1920-yillar boshida Afg'onistonga ko'chib ketgan [8][9]. Bu davrda "
          "laqaylar ko'chmanchilikdan o'troq hayotga o'tish bosqichida edilar: chorvachilik, ko'pkari va kurash "
          "ular turmushida muhim o'rin tutgan."),
    ("p", "Bugungi kunda ham laqaylar o'z shevasi, kashtachilik san'ati va urf-odatlarini saqlab kelmoqda. "
          "Ozodlik radiosining 2023 yilgi hujjatli filmida norasmiy ma'lumotlarga tayanib, Tojikistonda "
          "300–400 ming atrofida laqay yashashi aytiladi; film mualliflari Muhammad Ibrohimbekni laqaylarning "
          "«milliy qahramoni» deb ataydi [V3]."),
    ("h2", "1.3. 1920 yilgi Buxoro inqilobi va qurolli qarshilikning boshlanishi"),
    ("p", "1920 yil 2 sentyabrda Qizil Armiya va yosh buxoroliklar (jadidlar) birgalikdagi harakati natijasida "
          "Buxoro amirligi ag'darildi; 14 sentyabrda Buxoro Xalq Sovet Respublikasi e'lon qilindi [8][21]. "
          "So'nggi amir Said Olimxon avval Sharqiy Buxoroga — Dushanbega chekindi, 1921 yil bahorida esa "
          "Afg'onistonga o'tib ketdi va umrining oxirigacha Kobulda muhojirlikda yashadi [20][21]."),
    ("p", "Amirning sharqqa chekinishi bilan Sharqiy Buxoro yangi hokimiyatga qarshi qurolli kurash maydoniga "
          "aylandi. Bu kurash Turkistondagi kengroq harakatning bir qismi edi: 1918 yil fevralida Qo'qon "
          "muxtoriyatining qonga botirilishidan so'ng Farg'ona vodiysida boshlangan qarshilik 1920-yillarda "
          "Buxoro va Xorazmga ham yoyildi [16][22]. Marta Olkott bu harakatni Turkistonning siyosiy "
          "uyg'onishida muhim rol o'ynagan hodisa sifatida baholaydi [16]."),
    ("fig", [("negotiations_1921.jpg", 100)],
     "3-rasm. Farg'onada qo'rboshilar bilan muzokara, 1921 yil. Fotosurat davr muhitini ko'rsatadi: "
     "sovet hokimiyati qurolli kurash bilan bir qatorda muzokara va amnistiya siyosatini ham qo'llagan.",
     "Manba: Wikimedia Commons («Negotiations with basmachs Fergana, 1921»), AQShda jamoat mulki."),
]

# ---------------------------------------------------------------- II BOB
CH2 = [
    ("card", None),
    ("h2", "2.1. Tug'ilishi va oilasi"),
    ("p", "Muhammad Ibrohimbek 1889 yilda Buxoro amirligining Hisor bekligiga qarashli Ko'ktosh qishlog'ida "
          "(hozirgi Tojikiston, Rudakiy tumani, Dushanbe yaqinida) tug'ilgan [5][8][21]. Ayrim manbalarda, jumladan "
          "OGPU hujjatlariga tayangan P. Gusterinda 1888 yil ko'rsatiladi; A. Kartashov ham «boshqa "
          "ma'lumotlarga ko'ra 1888» deb izoh beradi [11][12]."),
    ("p", "Otasi Chaqaboy Ko'ktosh qishlog'ining oqsoqoli va laqaylarning eshonxo'ja urug'i boshlig'i bo'lgan. "
          "Rus Vikipediyasida keltirilgan ma'lumotga ko'ra, amir 1870 yilda unga mirohur, 1894 yilda esa "
          "to'qsabo unvonini bergan; u Ko'ktoshda katta yer egasi bo'lib, 1912 yilda vafot etgan [21]. "
          "Tarixchi B. Irzayevning izohlashicha, to'qsabo amirlik qo'shinidagi polkovnikka teng harbiy unvon "
          "bo'lgan [20]."),
    ("p", "Ibrohimbek tergovda bergan ko'rsatmasida otasining to'rt xotini, olti o'g'il va olti qizi bo'lganini, "
          "o'zi esa oiladagi eng kenja o'g'il ekanini aytgan [19][21]. Uning so'zlari Kun.uz nashrida shunday "
          "keltiriladi:"),
    ("quote", "Men bir to'qsaboning kenja farzandi edim.", "Ibrohimbekning tergovdagi ko'rsatmasidan [20]"),
    ("p", "N. Nazarovning yozishicha, Chaqaboyning farzandlaridan faqat kenjasi — Ibrohimgina voyaga yetgan, "
          "qolganlari yoshligida vafot etgan [5][18]. Turk tarixchisi N. Xatunog'li ham shunga yaqin fikrni "
          "bildiradi [13]."),
    ("h2", "2.2. Ta'limi va yoshlik yillari"),
    ("p", "Ibrohimbek qishloq maktabida, so'ngra madrasada, jumladan Hisor madrasasida o'qigan [5][21]. "
          "Biroq uning o'zi tergovda maktabda bir yarim yilcha o'qiganini, bir oz o'qiy olishini, ammo yozishni "
          "o'rganmaganini aytgan [19][21]. Bu holat uning keyingi faoliyatida kotiblar — xususan mulla Abdurahim "
          "va jiyani Ahmadbek — muhim o'rin tutganini tushuntiradi [17][21]."),
    ("p", "Yoshligida u mohir chavandoz, kurashchi va ko'pkari ustasi sifatida tanilgan [8][20]. 1912 yilda otasi "
          "vafot etgach, 23 yoshli Ibrohim qarzdorlar ta'qibidan qochib, qariyb o'n yil davomida turli joylarda "
          "yashagan. Ayrim manbalarda uni yoshligida ot o'g'risi bo'lgan, deb yoziladi; K. Abdullayev bu "
          "ma'lumotni hudud sharoitida ehtimoldan holi emas, deb hisoblaydi, ammo uni qat'iy dalillanmagan "
          "ma'lumot sifatida keltiradi [8]."),
    ("h2", "2.3. Amir xizmatida: qorovulbegi unvoni"),
    ("p", "1919 yilda Hisor begi Ibrohimga <b>qorovulbegi</b> unvonini berib, unga Ko'ktosh laqaylaridan zakot "
          "yig'ishni topshirgan [5][18][21]. B. Irzayev esa u shu yili amir qo'shiniga olinib, qorovulbegi "
          "unvonini olganini ta'kidlaydi [20]. Shunday qilib, inqilob arafasida Ibrohimbek amirlik ma'muriy-harbiy "
          "tizimida quyi darajadagi, ammo o'z urug'i orasida obro'li mansabdor edi."),
    ("h2", "2.4. Oilaviy hayoti"),
    ("p", "Manbalarga ko'ra, Ibrohimbek uch marta uylangan. Birinchi xotini To'ymaxal farzand ko'rmagan. "
          "Ikkinchi xotini Bibixadicha laqaylarning nufuzli oqsoqoli <b>Abduqayum parvonachi</b>ning qizi bo'lib, "
          "undan G'ulomhaydar ismli o'g'il ko'rgan. 1930 yilda Afg'onistonda Meyhuvon ismli ayolga uylangan [13][21]. "
          "K. Abdullayev esa dastlabki ikki xotini farzandsiz bo'lganini, uchinchi xotini bilan 1921 yilda "
          "turmush qurganini yozadi [8]. Qaynotasi Abduqayum parvonachi Ibrohimbekning butun kurash yo'lida "
          "eng yaqin maslahatchisi bo'lib qoldi va 1932 yilda u bilan birga qatl etildi [21]."),
    ("box", "Unvon va lavozimlar lug'ati",
     "<b>To'qsabo</b> — Buxoro amirligida harbiy-ma'muriy unvon (B. Irzayev uni polkovnikka tenglashtiradi). "
     "<b>Mirohur</b> — dastlab amir otxonasi boshlig'i, keyinchalik faxriy unvon. "
     "<b>Qorovulbegi</b> — quyi-o'rta darajali amaldorlik unvoni. "
     "<b>Devonbegi</b> — yuqori martabali amaldor unvoni. "
     "<b>To'pchiboshi</b> — to'pchilar (artilleriya) boshlig'i. "
     "<b>Lashkarboshi</b> — qo'shin qo'mondoni. "
     "<b>Parvonachi</b> — amir farmonlarini yetkazuvchi oliy amaldor unvoni. "
     "<b>Qo'rboshi</b> — qurolli guruh boshlig'i (so'zma-so'z «qo'rg'on boshlig'i»)."),
]

# ---------------------------------------------------------------- III BOB
CH3 = [
    ("h2", "3.1. 1921 yil: qo'zg'olon va «Islom lashkarboshisi» unvoni"),
    ("p", "1921 yil bahorida, Qizil Armiya va Usmonxo'ja Po'latxo'jayev boshchiligidagi jadid qismlari tazyiqi "
          "ostida amir Afg'onistonga ketgach, uning vakili Eshon Sulton va Baljuvon hokimi Davlatmandbiy "
          "laqaylarni qurolga chaqirdi [21]. Abduqayum parvonachi, Baratbek va To'qay Sari boshchiligida uchta "
          "laqay guruhi tuzildi; Ibrohimbek dastlab qaynotasining guruhida oddiy yigit sifatida jang qildi [21]."),
    ("p", "Qo'rg'ontepa, Ko'lob, Hisor va Vaxsh bo'ylarida bo'lgan janglardan so'ng Abduqayum parvonachi "
          "Qoratov yaqinida og'ir yaralandi va 1921 yil yozida Ibrohimbekni o'z o'rinbosari etib tayinladi. "
          "Hisor aholisi uni bek etib sayladi [19][21]. 1921 yil 17 sentyabrda Laqay vodiysidagi Qorasuv-quduq "
          "degan joyda o'tgan qo'rboshilar qurultoyi unga <b>«Islom lashkarboshisi»</b> unvonini berib, Sharqiy "
          "Buxoro qo'zg'olonchilarining rahbari deb tan oldi [6][13][21]. Q. Rajabovning ma'lumotiga ko'ra, "
          "tez orada uning qo'l ostida 10 mingdan ortiq kishi to'plandi va Ko'lob, Baljuvon, Qorategin, Darvoz va "
          "Hisorning katta qismi qizil qismlardan tozalandi [1][21]."),
    ("h3", "Dushanbe qamali"),
    ("p", "1921 yil 22 sentyabrda Ibrohimbek 4 mingga yaqin yigit bilan Dushanbeni qamal qildi [21]. Kun.uz "
          "ma'lumotiga ko'ra, shaharni Qizil Armiya 7-o'qchi polkining ikki bo'linmasi himoya qilgan; uzoq qamal "
          "ochlik va kasalliklarga sabab bo'lgan. Buxoro Xalq Respublikasi rahbari Usmonxo'ja va RSFSR konsuli "
          "Nagorniy kelib sulh tuzishga majbur bo'lishgan, qizil qismlar shaharni vaqtincha tark etgan [19]. "
          "20 dekabrda Ibrohimbek Dushanbe garnizoniga ultimatum yuborgan [21]. K. Abdullayev shu sanadagi "
          "boshqa bir xatni keltiradi, unda qo'rboshi ruslarga shunday murojaat qiladi:"),
    ("quote", "Sizlarga qarshi hech narsamiz yo'q, biz hokimiyatimizni ag'dargan jadidlarni uramiz.",
     "Ibrohimbekning 1921 yil 20 dekabrdagi maktubidan (rus tilidan tarjima) [8]"),
    ("p", "Bu xat Ibrohimbek dunyoqarashining muhim jihatini ochib beradi: u o'z kurashini avvalo amir "
          "hokimiyatini ag'dargan jadidlarga qarshi qaratilgan, deb bilgan. Abdullayevning yozishicha, dekabr "
          "oyida turk zobiti Ali Rizo undan Qizil Armiyaga qarshi yordam so'raganida, Ibrohimbek: «Ruslarni "
          "sizlar chaqirdingiz, o'zingiz haydab chiqaring» degan mazmunda javob bergan [8]."),
    ("h2", "3.2. Anvar posho bilan ziddiyat"),
    ("p", "1921 yil noyabrida Usmonli imperiyasining sobiq harbiy vaziri Anvar posho Sharqiy Buxoroga keldi. "
          "U turkiy xalqlarni birlashtirish (panturkizm) g'oyasi bilan bosmachilik harakatiga boshchilik qilmoqchi "
          "edi. Ibrohimbek uni jadidlar va bolsheviklar bilan aloqador shaxs deb gumon qildi [13][21]."),
    ("fig", [("enver_1911.jpg", 38), ("map_enver_1922.jpg", 58)],
     "5-rasm. Chapda: Anvar posho (1881–1922), N. Perscheid surati, 1911 yil. O'ngda: «Anvar posho va uning O'rta "
     "Osiyodagi hududi» — New York Herald Tribune gazetasidagi xarita, 1922 yil 2 noyabr.",
     "Manba: Wikimedia Commons; ikkala tasvir AQShda jamoat mulki (1931 yilgacha nashr etilgan)."),
    ("p", "1921 yil 30 noyabrda Ibrohimbek yigitlari Orol qishlog'ida Anvar posho to'xtagan uyni o'rab olib, "
          "uning soqchilarini qurolsizlantirdi. Anvar taxminan bir oy nazorat ostida saqlandi va Eshon Sulton "
          "aralashuvi bilan 1921 yil 31 dekabrda yoki 1922 yil 15 yanvarda ozod qilindi [13][21]. Ibrohimbek "
          "tergovda buni Anvarning shaxsini aniqlash va amirdan ko'rsatma olish zarurati bilan izohlagan [13]. "
          "Kun.uz keltirgan tergov ko'rsatmasida esa u shunday deydi:"),
    ("quote", "Anvar poshoni tanimaganim uchun hurmatini joyiga qo'ya olmaganman.",
     "Ibrohimbekning tergovdagi ko'rsatmasidan [20]"),
    ("p", "Amir Ibrohimbekka Anvarga bo'ysunishni buyurdi. 1922 yil aprelida Boysun yaqinidagi Kofirun "
          "qurultoyida Anvar bosh qo'mondon etib saylandi [13][21]. Ammo o'sha yozda Anvar Boysunni qamal "
          "qilayotganda Ibrohimbek 7 mingga yaqin yigiti bilan chekinib ketdi [13]. Pavel Gusterin sovet harbiy "
          "arxivlariga tayanib, 1922 yilda Ibrohimbek ko'proq Anvarga qarshi kurashgan, uni «da'vogar» deb "
          "hisoblagan, degan xulosaga keladi [11][21]. 1922 yil 4 avgustda Anvar posho Ko'lob yaqinida qizil "
          "qismlar bilan jangda halok bo'ldi [11][21]."),
    ("box", "Tarixchilar bahosi",
     "Anvar posho bilan ziddiyat Ibrohimbek faoliyatidagi eng ko'p bahs-munozaraga sabab bo'lgan masaladir. "
     "Sovet razvedkasi bu ziddiyatdan foydalanib, harakatni bo'lib tashlashga uringan; B. Irzayev Ibrohimbekka "
     "qarshi aytilgan ayblarning bir qismini sovet maxsus xizmatlari tomonidan tarqatilgan tuhmat, deb hisoblaydi "
     "[20]. Boshqa tadqiqotchilar esa bu ziddiyat harakatning ikki xil maqsadini — amirlikni tiklash va "
     "umumturkiy davlat qurish g'oyalarini aks ettirganini ta'kidlaydi [8][13]."),
    ("h2", "3.3. 1922–1925 yillar: Sharqiy Buxoro qo'rboshilarining rahbari"),
    ("p", "Anvar halok bo'lgach, 1922 yil dekabrida Hisorda chaqirilgan qo'rboshilar qurultoyi Ibrohimbekni amalda "
          "barcha guruhlarning muvofiqlashtiruvchisi sifatida tan oldi [11][21]. Q. Rajabovning yozishicha, 1923 "
          "yil bahorida Sharqiy Buxoroda unga bo'ysunuvchi 47 ta guruh harakat qilgan, faqat Hisorning o'zida "
          "20 mingga yaqin qurolli kishi bo'lgan [1][20]. U. Ritter esa 1923–1924 yillarda uning tayanchi "
          "bo'lgan aholini 43 ming kishi (shundan 25 400 nafari laqay), qo'l ostidagi kuchlarni esa 200 ga yaqin "
          "qo'rboshi va 5 ming jangchi deb baholaydi [9][21]. Bu raqamlar turli o'lchovlarga asoslanganini "
          "(tayanch aholi va qurolli jangchilar) hisobga olish lozim."),
    ("fig", [("basmachi_vest.jpg", 30)],
     "6-rasm. Qo'rboshi yigitining qo'lbola himoya kamzuli. O'rta Osiyo, 1918–1919 yillar. "
     "Rossiya zamonaviy tarixi davlat markaziy muzeyi, Moskva.",
     "Surat: Asħab, Wikimedia Commons, CC BY-SA 4.0."),
    ("p", "1924–1925 yillarda O'rta Osiyoda milliy-hududiy chegaralanish o'tkazildi: Buxoro Xalq Respublikasi "
          "tugatilib, uning hududi O'zbekiston SSR va Tojikiston ASSR o'rtasida bo'lindi. F. Boboyevning fikricha, "
          "bu siyosatning maqsadlaridan biri Ibrohimbek, Fuzayl Maxsum, Junaydxon kabi yirik qo'rboshilar "
          "tayanchini zaiflashtirish edi [18]. 1925 yil yanvarida Sherobod va Boysun atrofida janglar bo'ldi; "
          "shu yili sovet 13-o'qchi korpusi keng hujum boshladi [21]."),
    ("p", "Sovet hokimiyati harbiy kuch bilan bir qatorda amnistiya, soliq imtiyozlari va diniy murosa siyosatini "
          "ham qo'llab, aholining qo'rboshilarga yordamini kamaytirdi. N. Xatunog'li ma'lumotiga ko'ra, 1925 yil "
          "sentyabriga kelib Ibrohimbek ixtiyorida bor-yo'g'i 23 qo'rboshi va 412 jangchi qolgan edi [13][21]."),
    ("h2", "3.4. 1926 yil: Afg'onistonga chekinish"),
    ("p", "1926 yil iyunida og'ir janglardan so'ng Ibrohimbek Amudaryodan o'tib, Afg'onistonga chekindi. Bu sana "
          "Q. Rajabov va Vikipediya maqolasida 21 iyun, K. Abdullayevda esa 23 iyun — Qurbon hayitining birinchi "
          "kuni, Beshkappa kechuvi deb ko'rsatiladi [8][21]. Abdullayev Ibrohimbekning o'sha paytdagi holatini "
          "quyidagicha ifodalaydi:"),
    ("quote", "Yagona yo'l qolgan edi — Afg'onistonga o'tish.", "K. Abdullayev, «Laqaylik Napoleon» (rus tilidan tarjima) [8]"),
]

# ---------------------------------------------------------------- IV BOB
CH4 = [
    ("h2", "4.1. Kobul yaqinida: Qal'ai Fotu (1926–1929)"),
    ("p", "Afg'onistonga o'tgach, Ibrohimbek Kobul yaqinidagi Qal'ai Fotu qishlog'ida — sobiq amir Said Olimxon "
          "qarorgohida yashadi. Afg'on qiroli Omonullaxon unga shimoldagi tarafdorlari oldiga borishni man "
          "etgan edi [20][21]. F. Boboyev keltirgan ma'lumotga ko'ra, Afg'oniston hukumati unga oyiga 550 Kobul "
          "rupiyasi to'lagan [7][18]; K. Abdullayev esa amir Olimxon unga oyiga 1500, keyinroq yana 500 rupiya "
          "bergani, u bilan birga 13 kishi yashagani haqida yozadi [8]. Amir bilan shaxsiy tanishuv ham shu "
          "yillarga — 1926 yil yoz oxiriga to'g'ri keladi [8]."),
    ("p", "Bu davrda Ibrohimbek tarafdorlari va ularning oilalari Shimoliy Afg'onistonning Qatag'on viloyatida — "
          "Xonobod, Toluqon, Chordara, Oqtepa va ayniqsa Aliobodda joylashdilar. Ma'lumotlarga ko'ra, faqat "
          "Aliobodda 4 ming xonadon, 20 mingdan ortiq muhojir yashagan [21]. Bu qishloqlar keyinchalik uning "
          "asosiy tayanch bazasiga aylandi [19]."),
    ("h2", "4.2. Afg'onistondagi to'ntarishlar va 1929 yil"),
    ("p", "1929 yil yanvarida Omonullaxon hokimiyatdan ag'darildi va Kobulni tojik millatiga mansub Habibulla "
          "Kalakoniy (Bachai Saqo) egalladi. Ibrohimbek uni qo'llab-quvvatladi va 1929 yil bahorida 50 ga yaqin "
          "kishi bilan shimolga yo'l oldi [8][21]. 1929 yil 15 apreldan 31 maygacha Omonullaxonni qo'llash "
          "maqsadida sovet qo'shinlari (V. Primakov boshchiligida) Afg'oniston hududiga kirib, Mozori Sharif "
          "va Toshqo'rg'onni egalladi; Ibrohimbek 3 mingga yaqin otliq bilan bu qismga qarshi jang qildi [21][22]."),
    ("p", "1929 yil kuzida Kobulda hokimiyat Nodirshoh qo'liga o'tdi, 2 noyabrda Habibulla Kalakoniy qatl etildi [8]. "
          "Nodirshoh hukumati Ibrohimbekni jiddiy xavf deb bildi. Sovet razvedkasi ma'lumotlariga ko'ra, "
          "Ibrohimbek Shimoliy-Sharqiy Afg'onistonda sobiq Buxoro amiri boshchiligida mustaqil o'zbek-tojik "
          "davlati tuzishni rejalashtirgan [19][21]. K. Abdullayev esa bu talqinga shubha bilan qaraydi: uning "
          "fikricha, Ibrohimbek va uning odamlari ko'proq afg'on ichki kurashlari girdobiga tushib qolgan va "
          "avvalo o'z jamoalarining omon qolishi haqida qayg'urgan [8]."),
    ("h2", "4.3. 1930 yil: Melkumov reydi va «laqay urushi»"),
    ("p", "1930 yil 24–25 mayda o'tgan qo'rboshilar qurultoyi sovet hududiga yurish sanasini 3 iyul deb belgiladi "
          "[1][21]. B. Irzayevning yozishicha, Ibrohimbek bundan oldin Yusuf Muqumboyev orqali Millatlar Ligasiga "
          "yordam so'rab murojaat qilgan, ammo natija bo'lmagan [20]. Iyun boshida u Qatag'on va Badaxshonda "
          "qo'zg'olon ko'tarib, o'z ma'muriyatini o'rnatdi [21]."),
    ("p", "1930 yil iyun oxirida Afg'on hukumatining roziligi bilan kombrig Yakov Melkumov boshchiligidagi sovet "
          "otryadi Shimoliy Afg'onistonga reyd uyushtirdi. Aliobod, Oqtepa va Chordaradagi muhojir qishloqlari "
          "vayron qilindi; turli manbalarda 839 tadan 900 tagacha qo'rboshi yigiti halok bo'lgani aytiladi [21]. "
          "K. Abdullayev «mingga yaqin halok bo'lgan» degan raqamlarni bo'rttirilgan deb hisoblaydi [8]. Reydning "
          "asosiy maqsadi — Ibrohimbekni qo'lga olish — amalga oshmadi: u tog'larga chekindi [19][21]."),
    ("p", "1930 yil kuzida Nodirshoh harbiy vazir Shoh Mahmudxon boshchiligidagi muntazam qo'shinni Ibrohimbekka "
          "qarshi yubordi. Afg'on o'zbek va tojiklaridan 2500 kishilik 20 ga yaqin ko'ngilli guruh tuzilib, "
          "front Maymanadan Rustoqqacha cho'zildi [21]. Abdullayev bu to'qnashuvlarni xalq tilida «jangi laqay» "
          "(«laqay urushi») deb atalganini qayd etadi [8]. Shu paytda Nodirshoh Said Olimxon orqali Ibrohimbekka "
          "qurolni topshirib, Kobulga kelishni va shimoliy viloyatlardan birida hokim o'rinbosari lavozimini "
          "taklif qildi. Ibrohimbek qarindoshlari va turkman ittifoqchilari bilan maslahatlashib, bu taklifni "
          "tuzoq deb rad etdi [19][21]."),
    ("p", "1930 yil dekabrida Britaniya Kobul hukumatiga qurol va pul yordami berdi [19][21]. 1931 yil 6 martda "
          "Shoh Mahmudxon Toluqon yaqinida Ibrohimbekning eng katta guruhiga zarba berdi: 315 kishi halok bo'ldi, "
          "16 martda Xonobodda 35 asir omma oldida qatl etildi [19][21]. Turkman sardori Xalifa Qizil Oyoq afg'on "
          "hukumati bilan yashirin kelishib, yordam berishdan bosh tortdi; laqaylar va turkmanlar yo'llari "
          "ajraldi: Qizil Oyoq Eronga, Ibrohimbek esa sovet tomoniga yo'l olishni tanladi [8][19]."),
    ("h3", "Kaptarali kengashi"),
    ("p", "Kun.uz tergov ishiga (№123469, 36-varaq) tayanib yozishicha, mart o'rtalarida Kaptarali qishlog'ida "
          "o'tgan kengashda Ibrohimbek shunday qaror qabul qilgan:"),
    ("quote", "Sovet hududiga o'tamiz, u yoqda esa ko'ramiz, agar aholi yordam bersa, kurashni davom ettiramiz.",
     "Tergov ishidan, Kun.uz nashri bo'yicha [19]"),
    ("p", "Xuddi shu manbada uning «Meni afg'onlar emas, bolsheviklar o'ldira qolsin» degan so'zlari ham "
          "keltiriladi [19]. K. Abdullayev keltirgan boshqa bir ko'rsatmada esa u ona yurtida qurolni sovet "
          "hokimiyatiga topshirish niyatini ham bildirgan [8]. Bu ziddiyatli bayonotlar 1931 yil bahoridagi "
          "qarorning murakkab va ko'p sababli bo'lganini ko'rsatadi."),
]

# ---------------------------------------------------------------- V BOB
CH5 = [
    ("h2", "5.1. So'nggi yurish (1931 yil mart–iyun)"),
    ("p", "1931 yil 21–22 mart va 31 mart – 1 aprel kunlari Ibrohimbek guruhlari Amudaryo (Panj) orqali sovet "
          "hududiga o'tdi. P. Gusterin va Q. Rajabov ma'lumotlariga ko'ra, Ibrohimbekning o'zi 30 martda Chubek "
          "kechuvidan 400 ga yaqin yigit bilan o'tgan; jami o'tganlar soni turli manbalarda 600–800 dan 1500 "
          "gacha baholanadi [1][11][21]. U bilan birga Abduqayum parvonachi, Mulla Niyoz parvonachi, Alimardon "
          "dodxoh, Isoxon eshon, Ko'ganbek va Toshmat dodxoh kabi qo'rboshilar bor edi [21]. 1 mayga kelib "
          "uning kuchlari 2500 kishiga yetgan [21]."),
    ("p", "Sovet tomoni bu yurishga qarshi O'rta Osiyo harbiy okrugi qo'mondoni o'rinbosari I. K. Gryaznov "
          "boshchiligida maxsus Tojik qo'shinlar guruhini tuzdi; unga 3-Turkiston tog'-o'qchi diviziyasi, 9- va "
          "10-tog'-o'qchi diviziyalari kiritildi. 10 aprelda sovet qo'shinlari hujumga o'tdi [12][21]. OGPU "
          "hisobotlariga ko'ra, Ibrohimbek may oyida olti marta qurshovni yorib chiqqan [21]. May oxiriga kelib "
          "uning kuchlari 900 kishiga qisqardi; u Vaxshdan o'tib, Bobotog' tizmasiga chekindi [21]."),
    ("p", "Q. Rajabovning yozishicha, 1931 yil 12 iyunda Oqbosh tog'idagi so'nggi jangda Ibrohimbek yaralangan "
          "[1][21]. 19 iyunda sovet otliqlari tunash joyida qolgan guruhni to'satdan bosib, 11 qo'rboshini asirga "
          "oldi; Ibrohimbek bir necha soqchisi bilan qochib qutuldi [12][21]."),
    ("svg", "ogpu1931", "7-rasm. 1931 yilgi operatsiya yakunlari OGPU hisobotlari bo'yicha (qo'rboshilar va oddiy "
            "jangchilar birga, kishi). Manba: [21] (A. Kartashov va Q. Rajabov ma'lumotlari asosida)."),
    ("p", "Raqamlarga sovet maxsus xizmatlarining hisobotlari sifatida tanqidiy yondashish zarur. Shunga qaramay, "
          "ular harakatning yakuniy bosqichida «taslim bo'lganlar» soni halok bo'lganlar va asirlardan ancha ko'p "
          "bo'lganini ko'rsatadi. Bu sovet amnistiya siyosati va aholining urushdan charchaganini aks ettiradi. "
          "Ibrohimbek asirga olingach, OGPU yana 2249 nafar oqsoqol va nufuzli kishini uning «sheriklari» sifatida "
          "hibsga oldi [21]."),
    ("h2", "5.2. Asirga olinishi: 23 iyun 1931 yil"),
    ("p", "Barcha asosiy manbalar Ibrohimbek 1931 yil 23 iyunda asirga olinganini tasdiqlaydi, ammo voqea "
          "tafsilotlari turlicha beriladi. A. Kartashov va Rus Vikipediyasiga ko'ra, 21 iyunda OGPU vakili "
          "A. N. Valishev guruhi Kofarnihon daryosi kechuvlarini to'sish uchun Stalinoboddan chiqdi; 23 iyun kuni "
          "soat 13:30 atrofida Xo'ja Bulbuloq qishlog'i yaqinida daryodan sol bilan o'tgan Ibrohimbekni ko'ngilli "
          "otryad komandiri Muqum Sultonov va mahalliy kiyimdagi uch jangchi qo'lga oldi; uning joyini mahalliy "
          "aholi ko'rsatgan [12][21]. U bilan birga jiyani va kotibi Ahmadbek hamda qo'rboshi Sohib ham asirga "
          "olindi; Ibrohimbek yonidan taslim bo'lish haqida tayyorlangan xat topilgan [21]."),
    ("p", "Kun.uz maqolalarida u Kofarnihon daryosidan o'tayotganda Muqum Sultonov boshchiligidagi maxsus guruh "
          "pistirmasiga tushib, yaralangan holda asir olingani aytiladi; operatsiyada keyinchalik general bo'lgan "
          "Sobir Rahimov ham qatnashib, Qizil Yulduz ordeni bilan taqdirlangan [19][20]. F. Boboyev esa asirlik "
          "joyini Bobotog' deb ko'rsatadi [18]. Ibrohimbekning qaynotasi Abduqayum parvonachi bir kun oldin "
          "sovetlar bilan muzokaraga ketayotganda hibsga olingan edi [21]."),
    ("fig", [("ib_custody.jpg", 46), ("ib_sud.jpg", 42)],
     "8-rasm. Chapda: Ibrohimbek asirlikda, 1931 yil (Rus Vikipediyasidagi izoh: «asirga olingandan so'ng»). "
     "O'ngda: Ibrohimbek tergov/sud jarayonida, 1931–1932 yillar.",
     "Manba: Wikimedia Commons («Ибрагим-бек в заключении», «Ибрагим-бек на суде»); muallif noma'lum, "
     "PD-anon-70-EU. Kun.uz arxiv suratlari orasida uning Stalinobodda (Dushanbe) Toshkentga jo'natilish "
     "arafasidagi surati ham bor [19]."),
    ("h2", "5.3. Tergov, hukm va qatl"),
    ("p", "Asir avtomobil va samolyotda Stalinobodga, so'ngra Toshkentga keltirildi [21]. Tergov O'rta Osiyo "
          "harbiy okrugi OGPU maxsus bo'limida olib borildi. P. Gusterin so'roqlar 1931 yil 10–26 iyulda bo'lganini "
          "yozsa, Q. Rajabov tergov 1931 yil 25 iyundan 1932 yil 12 aprelgacha davom etganini ko'rsatadi [1][11]. "
          "Tergov ko'rsatmalarida Ibrohimbek o'z kurashining mazmunini shunday ifodalagan:"),
    ("quote", "Sovetlar zulmi ostiga tashlangan yurtimni ularning qo'lidan ozod qilish orzusida hayot-mamot jangiga kirganman.",
     "Ibrohimbekning tergovdagi ko'rsatmasidan [20]"),
    ("p", "Ibrohimbek va uning 15 nafar safdoshi sudsiz, OGPU organlarining qarori bilan otuvga hukm qilindi. "
          "A. Kartashov hukm sanasini 1932 yil 17 mart (OGPU uchligi), Q. Rajabov esa 1932 yil 13 aprel "
          "(OGPU kollegiyasi qarori) deb ko'rsatadi [1][12][21]. Safdoshlaridan 13 nafari 1932 yil 10 avgustda "
          "Toshkentda otib tashlandi; Mulla Niyoz parvonachi qamoqxona kasalxonasida vafot etdi [21]."),
    ("p", "Q. Rajabov keltirgan OGPU'ning 1932 yil 10 sentyabrdagi Moskvaga yuborgan telegrammasiga ko'ra, "
          "Ibrohimbek <b>1932 yil 31 avgustda</b> Toshkentda 43 yoshida otib o'ldirilgan [1][21]. Ayni paytda "
          "Kun.uz, Gusterin va bir qator ommabop manbalarda 1931 yil 31 avgust sanasi uchraydi [11][19][20]. "
          "Tergovning 1932 yil apreligacha davom etgani va hukm sanalari 1932 yilni ko'rsatishi hisobga olinsa, "
          "<b>1932 yil</b> sanasi hujjatlar bilan kuchliroq asoslangan ko'rinadi."),
    ("box", "Ibrohimbek bilan birga hukm qilinganlar (Q. Rajabov ro'yxati bo'yicha)",
     "Sulaymon Salohiddinov (Eshoni Sudur), Abduqayum parvonachi Ulayev, Eshon Isoxon Mansurxonov, Alimardon "
     "dodxoh Muhammedov, Ortiq dodxoh Ashirov, Ko'ganbek Kenjayev, Toshmat Xo'jaberdiyev, Mulla Niyoz parvonachi "
     "Hakimov, Olot polvon Elmirzayev, Shohasan Imonqulov, Ko'ganbek Sheraliyev, Mulla Ahmadbiy Saidov, "
     "Mirzaqayum Sherov, Azim Marqa Ostonaqulov, Eshon polvon Bahodirzoda [1][21]. Bu shaxslarning barchasi "
     "2021 yil 25 avgustda Ibrohimbek bilan birga oqlandi [19]."),
    ("p", "Ibrohimbek asirga olingach, 1931 yil iyun oxirida tuzilgan sovet-afg'on kelishuvi Shimoliy "
          "Afg'onistonda qo'rboshilarga qarshi birgalikdagi harakatlarga yo'l ochdi. Utanbek boshchiligidagi "
          "so'nggi guruhlar dekabrgacha qarshilik ko'rsatdi [21]. Ibrohimbekning Afg'onistonda qolgan oilasi "
          "ta'qibga uchradi, xotini Qal'ai Xumdon qamoqxonasida saqlandi [21]. Shu bilan Sharqiy Buxorodagi "
          "o'n yildan ortiq davom etgan qurolli qarshilik amalda yakunlandi."),
]

# ---------------------------------------------------------------- VI BOB
CH6 = [
    ("h2", "6.1. Sovet tarixshunosligi"),
    ("p", "Sovet davri adabiyotida Ibrohimbek faqat «bandit», «bosmachilar sardori», «xalq dushmani» sifatida "
          "tasvirlangan. Sovet badiiy filmlari va romanlarida u salbiy qahramon timsoli bo'lib xizmat qilgan; "
          "B. Irzayevning ta'kidlashicha, u haqidagi arxiv hujjatlarining bir qismi uzoq vaqt «maxfiy» muhri "
          "ostida saqlangan [20]. Shu bilan birga, sovet harbiy hujjatlarining o'zida ham uning nufuzi tan "
          "olingan: 1931 yilgi ma'lumotnomalardan birida ayrim milliy qismlar uni «o'q o'tmas» deb ishongani "
          "qayd etilgan, okrug qo'mondonligining 1931 yil iyuldagi xatida esa u «O'rta Osiyoning afsonaviy "
          "shaxsi» deb atalgan [14][21]."),
    ("h2", "6.2. Muhojir va xorijiy qarashlar"),
    ("p", "Turkiston muhojirlari orasida ham Ibrohimbekka munosabat bir xil bo'lmagan. Berlinda chiqqan «Yosh "
          "Turkiston» jurnali 1931 yilda u mustaqil Turkiston uchun emas, balki amir uchun kurashganini yozgan; "
          "Zaki Validiy To'g'on laqay boshliqlarini milliy harakatning raqiblari deb hisoblagan [13][21]. "
          "Amerikalik tarixchi Uilyam Ritter 1985 yilgi maqolasida Ibrohimbek faoliyatini Tojikistonda "
          "sovetlarga qarshi qarshilikning «so'nggi bosqichi» sifatida tahlil qiladi [9]. Turk tadqiqotchisi "
          "N. Xatunog'li 2022 yilgi maqolasini «Xoinlik va qahramonlik soyasida» deb nomlab, uning siymosi "
          "atrofidagi qarama-qarshi baholarni ko'rsatib bergan [13]."),
    ("h2", "6.3. Mustaqillik davri o'zbek tarixshunosligi"),
    ("p", "Mustaqillik yillarida Ibrohimbek siymosi milliy ozodlik kurashi kontekstida qayta baholandi. Professor "
          "Qahramon Rajabov uni va safdoshlarini mustaqillik uchun kurashchilar deb hisoblab, ularga «O'zbekiston "
          "Qahramoni» unvonini berishni taklif qilgan [4][21]. Uning «Ibrohimbek qo'rboshi» kitobi O'zbekiston "
          "Fanlar akademiyasi Tarix instituti tomonidan nashr etilgan [1]. N. Nazarovning «Muhammad Ibrohimbek "
          "Laqay» kitobi ham keng tarqalgan, biroq K. Abdullayev uni millatchilik ruhidagi asar deb baholaydi [5][8]."),
    ("p", "Xalq orasida Ibrohimbek «Laqaylik Robin Gud», «Sharq Napoleoni», «Laqaydan chiqqan Bonapart» kabi "
          "nomlar bilan tanilgan. B. Irzayevning ta'kidlashicha, bu laqablarni laqaylarning o'zlari emas, balki "
          "unga qarshi kurashganlar — uning harbiy mahoratini tan olgan raqiblari bergan [20]. Kun.uz maqolasi "
          "muallifi uni «ijtimoiy kurashchi» deb ataydi [19]."),
    ("quote", "Qizil askarlarga qarshi kurash hayotim mazmuni bo'ldi.", "Ibrohimbekning tergovdagi ko'rsatmasidan [20]"),
    ("h2", "6.4. Tanqidiy va muqobil qarashlar"),
    ("p", "Ilmiy xolislik nuqtai nazaridan tanqidiy fikrlarni ham qayd etish lozim. Toshkentdagi «Ma'no» tadqiqot "
          "markazi rahbari Baxtiyor Ergashev 2021 yilgi reabilitatsiyadan so'ng bosmachilik dasturini (amirlikni "
          "tiklash, yirik yer egaligi, shariat tartiblari) reaksion deb baholagan [21]. Ingliz tarixchisi "
          "Aleksandr Morrison Ibrohimbekda aniq siyosiy dastur bo'lganiga shubha bildirib, uning maqsadlari "
          "ko'proq mintaqaviy hokimiyat bilan bog'liq bo'lgan, degan fikrni ilgari suradi [21]. Ayrim tojik "
          "mualliflari esa harakat yetakchilarining o'zbek bo'lganiga urg'u beradi [13][21]."),
    ("p", "K. Abdullayevning fikricha, Ibrohimbek avvalo din va an'analarga sodiq urug' boshlig'i va harbiy "
          "yetakchi bo'lgan; uning qo'shini ko'p millatli — o'zbek, tojik va turkmanlardan iborat edi [8][21]. "
          "Abdullayev bosmachilik harakatining muhim tarixiy natijasi sifatida Qizil Armiyaning Xurosan, Janubiy "
          "Osiyo va G'arbiy Xitoy tomon rejalashtirilgan yurishlarini to'sib qo'yganini ko'rsatadi [8]."),
    ("h2", "6.5. 2021 yilgi reabilitatsiya"),
    ("p", "2020 yil 8 oktyabrda Prezident farmoyishi bilan qatag'on qurbonlarini reabilitatsiya qilish bo'yicha "
          "ishchi guruh tuzildi. 2021 yil 25 avgustda O'zbekiston Oliy sudi (sudya — Oliy sud raisi o'rinbosari "
          "Ikrom Muslimov) 115 kishiga oid olti jinoyat ishini ko'rib chiqdi [19][21]. Sud Ibrohimbek ishida "
          "sud majlisi bayonnomasi ham, hukm ham yo'qligini, faqat OGPU majlisi bayonnomasidan ko'chirma "
          "mavjudligini aniqladi va Jinoyat-protsessual kodeksining 83-moddasiga asosan Ibrohimbek hamda "
          "u bilan birga qatl etilgan 15 kishini oqladi [19]."),
    ("table", ["Yondashuv", "Asosiy baho", "Vakillari"], [
        ["Sovet davri", "«bandit», «bosmachilar sardori», «xalq dushmani»", "Sovet matbuoti, Ya. Nalskiy, harbiy memuarlar"],
        ["Muhojir matbuoti", "amir manfaati uchun kurashgan, milliy harakatdan chetda", "«Yosh Turkiston» (1931), Z. V. To'g'on"],
        ["G'arb va turk tadqiqotlari", "murakkab, ziddiyatli siymo; arxiv asosida tahlil", "W. Ritter, M. Olcott, N. Hatunoğlu, O. Yeşilot"],
        ["Mustaqillik davri", "milliy ozodlik kurashchisi, xalq qahramoni", "Q. Rajabov, N. Nazarov, B. Irzayev"],
        ["Tanqidiy qarash", "reaksion dastur, aniq siyosiy maqsad yo'q", "B. Ergashev, A. Morrison"],
        ["Tojik tarixshunosligi", "urug' boshlig'i, afg'on ichki kurashlari ishtirokchisi", "K. Abdullayev, S. Tavakkalxon"],
    ], "1-jadval. Ibrohimbek siymosiga oid asosiy baholar"),
]

# ---------------------------------------------------------------- VII BOB
CH7 = [
    ("h2", "7.1. Badiiy adabiyotda"),
    ("p", "Tojikistonlik yozuvchi Sayyid Tavakkalxonning «Muhammad Ibrohimbek» hujjatli qissasi (Dushanbe, 2009) "
          "Ibrohimbek haqidagi eng mufassal badiiy asarlardan biridir. F. Boboyevning yozishicha, muallif "
          "Ya. Nalskiyning uch jildlik asari, N. Nazarovning kitobi, Nabijon Boqiy to'plagan arxiv hujjatlari va "
          "o'ndan ortiq keksa guvohning — Elmurod bobo, Subhonqul botir bobo, Mullo Abdurahim bobo, O'roq bobo "
          "va boshqalarning og'zaki xotiralaridan foydalangan [17][18]. Qissada Ibrohimbek qiyofasi shunday "
          "tasvirlanadi: «Bek bobo uzun bo'yli, qotma, burunlari enib kelgan» [18]."),
    ("p", "Tog'ay Murodning «Otamdan qolgan dalalar» romanida (1994) qo'rboshilar davri xalq nigohi orqali "
          "aks etadi. Romandagi Aqrab qo'rboshining «Qizillar keldi, qizil rang bu — qon rangi, bu yaxshilik "
          "alomati emas» degan so'zlari o'sha davr kayfiyatini ifodalaydi [18][23]."),
    ("h2", "7.2. Musiqa va ommaviy madaniyatda"),
    ("p", "Ibrohimbek siymosi zamonaviy yoshlar madaniyatida ham o'z aksini topmoqda: o'zbek ijrochisi DOXXIM'ning "
          "«Sharq Napoleoni» qo'shig'i, YouTube'dagi ko'p qismli dramatik seriallar va qisqa ma'rifiy videolar "
          "shular jumlasidandir. Biroq bunday materiallar ilmiy manba emasligini, ularda badiiy to'qima va "
          "sun'iy intellekt yordamida yaratilgan tasvirlar uchrashini yodda tutish lozim."),
    ("h2", "7.3. YouTube'dagi videomanbalar"),
    ("p", "Quyida mavzuga oid eng mazmunli videolar keltirildi. Har bir videoni QR-kod orqali ochish mumkin. "
          "Videolarni tanlashda tarixchilar ishtirokidagi va hujjatli materiallarga ustunlik berildi."),
    ("videos", None),
    ("box", "Videomanbalardan qanday foydalanish kerak?",
     "1) Videoda tilga olingan fakt va sanalarni ushbu risoladagi ilmiy manbalar bilan solishtiring. "
     "2) Muallif kimligini aniqlang: tarixchi, jurnalist yoki havaskor bloger? "
     "3) Arxiv hujjati yoki fotosurat ko'rsatilsa, uning manbasi aytilganmi? "
     "4) Dramatik sahnalar, musiqa va sun'iy intellekt tasvirlari faktni emas, muallif talqinini ifodalaydi."),
]

CONCLUSION = [
    ("p", "Muhammad Ibrohimbek Chaqaboy o'g'li (1889–1932) XX asr boshidagi O'rta Osiyo tarixining eng ko'p "
          "munozaralarga sabab bo'lgan siymolaridan biridir. O'tkazilgan tahlil quyidagi xulosalarga olib keladi."),
    ("list", [
        "<b>Kelib chiqishi va mavqei.</b> Ibrohimbek laqaylarning eshonxo'ja urug'i boshlig'i, to'qsabo Chaqaboyning "
        "kenja o'g'li bo'lib, amirlik tizimida qorovulbegi unvoniga ega edi. Uning yetakchiligi urug' an'analari, "
        "shaxsiy jasorati va harbiy iste'dodiga tayangan.",
        "<b>Kurash maqsadi.</b> Manbalar uning asosiy maqsadi Qizil Armiyani sobiq amirlik hududidan haydab chiqarish "
        "va Said Olimxon hokimiyatini tiklash bo'lganini ko'rsatadi. Shu sababli u jadidlar va Anvar posho bilan "
        "ziddiyatga borgan; bu esa harakat birligiga putur yetkazgan.",
        "<b>Harbiy faoliyati.</b> 1921–1926 yillarda u Sharqiy Buxorodagi qo'rboshilarning amaldagi rahbari bo'ldi, "
        "1926–1931 yillarda Afg'onistonda muhojirlar jamoasining yetakchisi sifatida ham sovet, ham afg'on "
        "qo'shinlariga qarshi kurashdi.",
        "<b>Fojiali yakun.</b> 1931 yil 23 iyunda asirga olingan Ibrohimbek sudsiz, OGPU qarori bilan otib tashlandi. "
        "Hujjatlar asosida qatl sanasi 1932 yil 31 avgust deb hisoblanadi.",
        "<b>Tarixiy xotira.</b> 2021 yildagi reabilitatsiya sovet davri tamg'asini rasman bekor qildi. Ammo tarix fani "
        "uchun asosiy vazifa — uni na ilohiylashtirish, na qoralash, balki hujjatlar asosida o'z davri kontekstida "
        "o'rganishdir.",
    ]),
    ("p", "Kelgusi tadqiqotlar uchun O'zbekiston, Tojikiston, Rossiya va Afg'oniston arxivlaridagi hujjatlarni, "
          "ayniqsa tergov ishining to'liq matnini ilmiy muomalaga kiritish, laqaylarning og'zaki tarixini "
          "yozib olish va xorijiy tadqiqotlarni o'zbek tiliga tarjima qilish muhim ahamiyatga ega."),
]

# ---------------------------------------------------------------- ILOVALAR
CHRONO = [
    ("1889", "Hisor bekligining Ko'ktosh qishlog'ida tug'ildi (ayrim manbalarda 1888)."),
    ("1912", "Otasi Chaqaboy to'qsabo vafot etdi."),
    ("1919", "Hisor begi unga qorovulbegi unvonini berdi."),
    ("1920, 2 sentyabr", "Buxoro amirligi ag'darildi; amir Said Olimxon Sharqiy Buxoroga chekindi."),
    ("1921, bahor", "Amir Afg'onistonga o'tdi; laqaylar Abduqayum parvonachi boshchiligida qo'zg'olon ko'tardi."),
    ("1921, 17 sentyabr", "Qorasuv-quduq qurultoyi «Islom lashkarboshisi» unvonini berdi."),
    ("1921, 22 sentyabr", "Dushanbe qamali boshlandi (4 mingga yaqin kishi)."),
    ("1921, 30 noyabr", "Orol qishlog'ida Anvar posho soqchilari qurolsizlantirildi."),
    ("1922, aprel", "Kofirun qurultoyi Anvar poshoni bosh qo'mondon etib sayladi."),
    ("1922, 4 avgust", "Anvar posho qizil qismlar bilan jangda halok bo'ldi."),
    ("1922, dekabr", "Hisor qurultoyi Ibrohimbekni qo'rboshilarning yetakchisi deb tan oldi."),
    ("1923, bahor", "Unga 47 ta guruh bo'ysungan (Q. Rajabov)."),
    ("1924–1925", "Milliy-hududiy chegaralanish; sovet 13-o'qchi korpusining hujumi."),
    ("1926, 21/23 iyun", "Afg'onistonga chekindi; Kobul yaqinidagi Qal'ai Fotuda yashadi."),
    ("1929", "Habibulla Kalakoniyni qo'llab, shimolga ketdi; Mozori Sharif yaqinida sovet qismi bilan jang."),
    ("1930, 24–25 may", "Qurultoy sovet hududiga yurishni 3 iyulga belgiladi."),
    ("1930, iyun", "Y. Melkumov reydi: Aliobod, Oqtepa, Chordara vayron qilindi."),
    ("1930–1931", "Nodirshoh qo'shinlari bilan «laqay urushi»; Toluqon yaqinida mag'lubiyat (6.03.1931)."),
    ("1931, 30 mart", "Chubek kechuvidan sovet hududiga o'tdi."),
    ("1931, 12 iyun", "Oqbosh tog'idagi jangda yaralandi (Q. Rajabov)."),
    ("1931, 23 iyun", "Kofarnihon daryosi bo'yida asirga olindi."),
    ("1932, 17 mart / 13 aprel", "OGPU organlari otuvga hukm qildi (sanalar manbaga qarab farqlanadi)."),
    ("1932, 31 avgust", "Toshkentda otib o'ldirildi (ayrim manbalarda 1931 yil)."),
    ("2021, 25 avgust", "O'zbekiston Oliy sudi Ibrohimbek va 15 safdoshini oqladi."),
]

DISAGREE = [
    ("Tug'ilgan yili", "1889 (Rajabov, Nazarov, Vikipediya)", "1888 (Gusterin; Kartashov — muqobil sana)"),
    ("Hisorga kelish va 1919 yilgi unvon", "Hisor begi zakot yig'ishni topshirgan (Nazarov)", "amir qo'shiniga olingan (Irzayev)"),
    ("Anvar ozod qilingan sana", "1921 yil 31 dekabr", "1922 yil 15 yanvar (ikkalasi ham Xatunog'lida)"),
    ("Afg'onistonga o'tish (1926)", "21 iyun (Rajabov, Vikipediya)", "23 iyun, Beshkappa (Abdullayev)"),
    ("1931 yilda o'tganlar soni", "400 ga yaqin — o'zi bilan (Gusterin, Rajabov)", "600–800 dan 1500 gacha — jami"),
    ("1930 yilgi reyd qurbonlari", "839–900 kishi (sovet manbalari)", "«bo'rttirilgan» (Abdullayev)"),
    ("Asirlik joyi", "Kofarnihon, Xo'ja Bulbuloq (Kartashov)", "Bobotog' (Boboyev)"),
    ("Hukm sanasi", "1932 yil 17 mart (Kartashov)", "1932 yil 13 aprel (Rajabov)"),
    ("Qatl yili", "1932 yil 31 avgust (OGPU telegrammasi, Rajabov)", "1931 yil 31 avgust (Gusterin, Kun.uz)"),
    ("Xotinlari", "uch xotin: To'ymaxal, Bibixadicha, Meyhuvon (Xatunog'li)", "dastlabki ikkisi farzandsiz (Abdullayev)"),
]

PERSONS = [
    ("Said Olimxon (1880–1944)", "Buxoroning so'nggi amiri (1910–1920). 1921 yildan Kobulda muhojirlikda yashagan."),
    ("Abduqayum parvonachi", "Laqay oqsoqoli, Ibrohimbekning qaynotasi va eng yaqin maslahatchisi; 1932 yilda qatl etilgan."),
    ("Anvar posho (1881–1922)", "Usmonli imperiyasining sobiq harbiy vaziri; 1921–1922 yillarda Sharqiy Buxoroda qo'rboshilarga boshchilik qilgan."),
    ("Usmonxo'ja Po'latxo'jayev", "Buxoro Xalq Respublikasi rahbarlaridan, jadid; keyinchalik sovet hokimiyatiga qarshi chiqqan."),
    ("Davlatmandbiy", "Baljuvon hokimi, 1921 yildagi qo'zg'olon tashkilotchilaridan."),
    ("Eshon Sulton", "Amirning Sharqiy Buxorodagi vakili, Hisor laqaylarining diniy rahnamosi."),
    ("Fuzayl Maxsum", "Qorategin qo'rboshisi; 1929 yilda Garmga yurish qilgan."),
    ("Habibulla Kalakoniy", "1929 yilda Kobulni egallagan, «Bachai Saqo» laqabi bilan tanilgan hukmdor."),
    ("Nodirshoh (1883–1933)", "1929 yildan Afg'oniston qiroli; Ibrohimbekka qarshi qo'shin yuborgan."),
    ("Shoh Mahmudxon", "Afg'oniston harbiy vaziri; 1930–1931 yillarda Qatag'ondagi harbiy harakatlarga boshchilik qilgan."),
    ("Yakov Melkumov", "Sovet qo'mondoni; 1930 yilda Shimoliy Afg'onistonga reyd uyushtirgan."),
    ("I. K. Gryaznov", "O'rta Osiyo harbiy okrugi qo'mondoni o'rinbosari; 1931 yilgi operatsiya rahbari."),
    ("Muqum Sultonov", "Ko'ngilli otryad komandiri; 1931 yil 23 iyunda Ibrohimbekni asirga olgan."),
    ("Sobir Rahimov (1902–1945)", "Keyinchalik sovet generali; 1931 yilgi operatsiyada qatnashgan."),
]

GLOSSARY = [
    ("Bosmachilik harakati", "1916/1918–1930-yillarda Turkistonda sovet hokimiyatiga qarshi qurolli harakat (sovet atamasi)."),
    ("Qo'rboshi", "Qurolli guruh boshlig'i."),
    ("Qurultoy", "Qo'rboshilar, urug' boshliqlari yig'ini, kengashi."),
    ("Jadidlar", "XIX asr oxiri – XX asr boshidagi islohotchi ma'rifatparvarlar harakati vakillari."),
    ("Panturkizm", "Turkiy xalqlarni siyosiy birlashtirish g'oyasi."),
    ("OGPU", "Birlashgan davlat siyosiy boshqarmasi (1923–1934) — SSSR maxfiy politsiyasi."),
    ("Uchlik (troyka)", "Sudsiz hukm chiqaruvchi uch kishilik OGPU/NKVD organi."),
    ("Reabilitatsiya", "Asossiz ayblangan shaxsning yaxshi nomini huquqiy jihatdan tiklash."),
    ("Milliy-hududiy chegaralanish", "1924–1925 yillarda O'rta Osiyoda yangi milliy respublikalarning tuzilishi."),
    ("Muhojir", "O'z yurtini tark etib, boshqa mamlakatda yashovchi kishi."),
]

QUESTIONS = [
    "Nima uchun Ibrohimbekning tug'ilgan va vafot etgan yillari turli manbalarda turlicha beriladi? Qaysi sanani ishonchliroq deb hisoblaysiz va nega?",
    "Ibrohimbek nega jadidlarga va Anvar poshoga ishonmagan? Uning 1921 yil 20 dekabrdagi maktubini tahlil qiling.",
    "1924–1925 yillardagi milliy-hududiy chegaralanish qo'rboshilar harakatiga qanday ta'sir ko'rsatgan?",
    "Afg'onistondagi siyosiy o'zgarishlar (1929–1931) Ibrohimbek taqdirini qanday belgilab berdi?",
    "1931 yilgi OGPU statistikasida «taslim bo'lganlar» soni nima uchun ko'p? Bu raqamlarga qanday tanqidiy yondashish kerak?",
    "Sovet, muhojir va mustaqillik davri tarixshunosligidagi baholarni solishtiring. Har birining kuchli va zaif tomonlari nimada?",
    "«Laqaylik Robin Gud» va «Sharq Napoleoni» laqablari tarixiy haqiqatni qanchalik aks ettiradi?",
    "YouTube'dagi videolardan birini tanlab, undagi faktlarni ushbu risoladagi manbalar bilan solishtiring va xulosa yozing.",
    "2021 yilgi reabilitatsiya qarorining huquqiy asosi nima edi? Tarixiy va huquqiy baho o'rtasidagi farqni tushuntiring.",
    "Ibrohimbek haqida 300 so'zli ilmiy-ommabop maqola yozing: kamida uchta manbaga havola bering.",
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
    ("Muqova, 8-rasm", "Ибрагим-бек в заключении.jpg; Ибрагим-бек на суде.jpg", "Wikimedia Commons; muallif noma'lum", "PD-anon-70-EU / jamoat mulki"),
    ("4-rasm", "Ibragimbek.jpg", "Wikimedia Commons; manba: fergananews.com", "PD-anon-70-EU / jamoat mulki"),
    ("2-rasm", "Gorskii 04653u.jpg", "S. M. Prokudin-Gorskiy, AQSh Kongressi kutubxonasi", "Jamoat mulki"),
    ("3-rasm", "Negotiations with basmachs Fergana, 1921.jpg", "Wikimedia Commons", "AQShda jamoat mulki (PD-1923)"),
    ("5-rasm", "Enver Pasha 1911.jpg; Enver Pasha … New York Herald Tribune 2 Nov 1922 (cropped).jpg", "N. Perscheid; New York Herald Tribune", "Jamoat mulki"),
    ("6-rasm", "Защитный жилет басмача.jpg", "Asħab, Wikimedia Commons", "CC BY-SA 4.0"),
    ("1- va 7-rasmlar", "Sxematik xarita va diagramma", "Risola muallifi", "—"),
]

# ---- temporary shim (replaced by full structure) ----
PREFACE = INTRO[:2]
PARTS = [dict(num=1, title="Davr va makon", desc="Tavsif.", epigraph="Epigraf matni.", src="Manba", anchors=["c01"]),
         dict(num=2, title="Hayot yo'li", desc="Tavsif.", epigraph="Epigraf.", src="Manba", anchors=["c04", "c05", "c08", "c09"]),
         dict(num=3, title="Xotira", desc="Tavsif.", epigraph="Epigraf.", src="Manba", anchors=["c11", "c13"])]
APPX_TOC = [("i1", "1-ilova. Xronologiya"), ("adab", "Foydalanilgan adabiyotlar")]
PLACES = [("Ko'ktosh", "qishloq")]
DOCS = [("OGPU telegrammasi", "Matn", "Rajabov [1]")]
AUDIENCE = "talabalar"
IMPRINT = ["Toshkent, 2026."]
BLURB = ["Blurb."]
QUESTIONS = [("Umumiy savollar", QUESTIONS)]
