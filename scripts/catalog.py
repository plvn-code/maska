"""MasKa catalogue — curated by hand from Instagram @maskaua (posts July – December 2026).

Prices, materials, colours and sizes come from the captions; nothing is invented. Captions rarely name a model, so names
are plain descriptions. The brand states «Індивідуальний пошив XS–XXL» for its own pieces → those get XS–XXL plus the
made-to-measure option; the cashmere coats (fabric by an outside mill) get no size grid («підберемо в Direct»).
colors — (id, name, hex, [photo ids]);  fabric — key of FABRICS;  cat — CATS.  parts — pieces sold separately
(id, name, price, sizes); the PDP sums them into «Весь комплект».
"""

RATIO = 3 / 4

CATS = [
    ("coats", "Пальто і тренчі", "Кашемір, вовна, тренч-коттон", "DgXvJAfI9Tb_0"),
    ("jackets", "Куртки", "Шкіра, рептилія, пуховики", "DfmzCumo6Fd_0"),
    ("suits", "Костюми і жакети", "Жакети, сети, костюми з льону", "DfcJgjht9pT_0"),
    ("dresses", "Сукні", "Від міні до максі", "Dg2rkC3owCg_0"),
    ("bottoms", "Спідниці та брюки", "Максі, мереживо, екошкіра", "Dgnxu37Owon_0"),
    ("knit", "Трикотаж і сорочки", "Мохер, мереживо, льон", "DegblxVoe1p_0"),
]

FABRICS = {
    "cashmere": "Кашемір і вовна",
    "leather": "Шкіра та екошкіра",
    "suiting": "Костюмні тканини",
    "linen": "Льон",
    "denim": "Денім",
    "lace": "Мереживо і шовк",
    "knit": "Трикотаж",
    "cotton": "Бавовна",
}

FOCUS = {
    "DgfNn78OzIU_0": 0.6,
}
CROP = {
    "DgfMubcOL7i_0": (0.225, 0.195, 0.775, 0.82),
    "DgfNfLLuAer_0": (0, 0.2, 0.6, 0.8),
}

# colours
BLACK, MILK, CHOCO, BURGUNDY = "#141414", "#efe9df", "#4a2e25", "#4b1e2b"
RED, POWDER, PINK, GREY = "#b11a1f", "#c9a19c", "#e6b9b7", "#8e8e8b"
BEIGE, SAND, MOCHA, DENIM = "#d9c4a6", "#e3d6c0", "#7d6458", "#a9c3dd"
NAVY, ORANGE, WHITE, SKY = "#1d2433", "#e0662a", "#f7f5f0", "#9cbbe0"

XXL = ["XS", "S", "M", "L", "XL", "XXL"]
XL = ["XS", "S", "M", "L", "XL"]
TAILOR = "Індивідуальний пошив за вашими параметрами"
WORLD = "Доставка по Україні та по всьому світу"


def P(code, *ix):
    return [f"{code}_{i}" for i in ix]


def palette(s):
    return f"Кольори: {s}"


PRODUCTS = [
    # ════════════════════════════ ПАЛЬТО І ТРЕНЧІ ════════════════════════════
    dict(slug="palto-kashemir-membrana", cat="coats", fabric="cashmere", name="Довге пальто з кашеміру на мембрані", price=None, sizes=[],
         colors=[("black", "Чорний", BLACK, P("DgXvJAfI9Tb", 0) + P("DgXvrMkouLo", 0))],
         lead="Розкіш, що відчувається в деталях: м’який кашемір, вишуканий силует і мембрана, що дає додатковий захист від вітру та вологи. Пальто поза часом — luxury, made to last.",
         details=["Кашемір Loro Piana", "Мембранна основа", "Довжина максі", "Деталі та замовлення — у Direct"],
         source="DgXvJAfI9Tb", date="2026-11-30"),
    dict(slug="palto-kashemir-sire", cat="coats", fabric="cashmere", name="Пальто з натурального кашеміру", price=None, sizes=[],
         colors=[("grey", "Графіт", GREY, P("De-PUmJIIux", 0) + P("De-Q0x3oxXJ", 0))],
         lead="Колекція пальто з натурального кашеміру: вільний силует, пояс і лаконічний комір. Є в наявності — або відшиємо за вашими замірами.",
         details=["Натуральний кашемір", "Пояс у комплекті", "В наявності", "Можемо відшити за вашими замірами"],
         source="De-QsBaIe3t", date="2026-10-26"),
    dict(slug="palto-kashemir-maxi", cat="coats", fabric="cashmere", name="Кашемірове пальто максі", price=None, sizes=[],
         colors=[("black", "Темно-синій", NAVY, P("Ddt1mniCCAJ", 2, 1, 3, 0) + P("Ddt2IVoCNms", 0))],
         lead="Пальто максі зі 100% кашеміру — об’ємні лацкани, хлястики на рукавах і вільний силует, що рухається разом з вами.",
         details=["100% кашемір", "Довжина maxi", "Хлястики з пряжками на рукавах"],
         source="Ddt1mniCCAJ", date="2026-09-25"),
    dict(slug="trench-pudra", cat="coats", fabric="cotton", name="Тренч MasKa кольору пудри", price=None, sizes=XXL,
         colors=[("pink", "Пудра", PINK, P("DfUGI9go0Vu", 0) + P("DfKLYF5ICGC", "f6", "f3") + P("DfUGBUKoGNS", 0) + P("DfKLYF5ICGC", "f9"))],
         lead="MasKa Trench — позачасова елегантність, визначена деталями: об’ємні рукави, кокетка, погони та пояс, що формує силует.",
         details=["Oversize-силует", "Пояс і хлястики на манжетах", TAILOR],
         source="DfUGI9go0Vu", date="2026-11-04"),
    dict(slug="trench-bezh", cat="coats", fabric="cotton", name="Тренч MasKa", price=11500, sizes=XXL,
         colors=[("beige", "Бежевий", BEIGE, P("Dcs9CBbiMQr", 0) + P("DcvDkHqIu_J", 0))],
         lead="Тренч про чисті лінії, правильний силует і effortless elegance. Доступний у декількох відтінках.",
         details=["Довжина міді", "Пояс у комплекті", "Інші відтінки — уточнюйте в Direct", TAILOR],
         source="Dcs9CBbiMQr", date="2026-08-31"),

    # ════════════════════════════ КУРТКИ ════════════════════════════
    dict(slug="kurtka-shkira-shorty", cat="jackets", fabric="leather", name="Коротка шкіряна куртка з шортами", price=None, sizes=XXL,
         colors=[("black", "Чорний", BLACK, P("DgfMubcOL7i", 0) + P("DgfNfLLuAer", 0) + P("DgfNn78OzIU", 0))],
         lead="Естетика шкіри, бездоганний крій і акцент на деталях. Коротка шкіряна куртка в поєднанні з шортами — сучасна жіночність, впевненість і effortless luxury.",
         details=["Куртка + шорти", "Деталі та замовлення — у Direct"],
         source="DgfNn78OzIU", date="2026-12-03"),
    dict(slug="puhovyk-chervonyi", cat="jackets", fabric="cotton", name="Пуховик з поясом", price=None, sizes=XXL,
         colors=[("red", "Червоний", RED, P("Df9lK8boz6z", 0) + P("Df9lVidoSQy", 0))],
         lead="Winter hits different. Об’ємний пуховик з високим коміром, капюшоном і поясом — теплий, яскравий і з чітким силуетом.",
         details=["Капюшон і високий комір", "Пояс на талії"],
         source="Df9lK8boz6z", date="2026-11-20"),
    dict(slug="kostium-burgundy-shkira", cat="jackets", fabric="leather", name="Шкіряний сет кольору бургунді", price=None, sizes=XXL,
         colors=[("burgundy", "Бургунді", BURGUNDY, P("DfmzCumo6Fd", 0) + P("DfmzNRkoiPS", "f4", "f7", 0, "f2"))],
         lead="The art of sophistication: об’ємна куртка-бомбер, топ-бра та спідниця максі з розрізом — образ, у якому шкіра звучить м’яко і глибоко.",
         details=["Куртка, топ і спідниця максі", "Речі можна замовити окремо — напишіть у Direct"],
         source="DfmzNRkoiPS", date="2026-11-11"),
    dict(slug="kurtka-reptyliia", cat="jackets", fabric="leather", name="Куртка з екошкіри «Рептилія»", price=None, sizes=XL,
         colors=[("black", "Чорний", BLACK, P("DdpJzqfo5X3", 0) + P("DdpKgynIf9p", 0) + P("DdpKDpVotIL", 0)),
                 ("choco", "Шоколадний", CHOCO, P("DeyuEimoZv4", 0) + P("DeyuL1AIQse", 0) + P("DeyuIisII93", 0))],
         lead="Quiet confidence, rendered in texture. Куртка з фактурної екошкіри «Рептилія» з поясом — силует, що залишається поза часом. Пасує і до спідниці з тієї ж колекції, і до дениму.",
         details=["Фактурна екошкіра «Рептилія»", "Пояс у комплекті", palette("чорний · молочний · шоколадний"), "Розміри XS–XL"],
         source="DdpJzqfo5X3", date="2026-10-22"),
    dict(slug="kurtka-hliantseva", cat="jackets", fabric="leather", name="Глянцева куртка oversize", price=None, sizes=XXL,
         colors=[("black", "Чорний", BLACK, P("DemmM5VIgVH", 0) + P("Deml3qNIHjj", 0) + P("DemmG2ho2Gh", 0))],
         lead="New collection by MasKa: глянцева куртка з об’ємними рукавами та високим коміром. З топом і спідницею максі — вечірній образ, з денимом — щоденний.",
         details=["Глянцева екошкіра", "Об’ємні рукави, високий комір", "Деталі — у Direct"],
         source="DemmM5VIgVH", date="2026-10-17"),
    dict(slug="parka-kashemir", cat="jackets", fabric="cashmere", name="Кашемірова парка", price=None, sizes=XXL,
         colors=[("milk", "Молочний", MILK, P("DdRhEKvoNzE", 0) + P("DdLX4azIh48", 0))],
         lead="Кашемірова парка з поясом на талії — образ разом із кашеміровою спідницею та светром. Тепло, м’яко і дуже елегантно.",
         details=["Кашемір", "Пояс на талії", "В образі: кашемірова спідниця і светр"],
         source="DdRhEKvoNzE", date="2026-09-14"),

    # ════════════════════════════ КОСТЮМИ І ЖАКЕТИ ════════════════════════════
    dict(slug="zhaket-maxi-makrame", cat="suits", fabric="suiting", name="Жакет і спідниця максі макраме", price=None, sizes=XXL,
         colors=[("black", "Чорний", BLACK, P("DgvHvPFo62b", 0) + P("DgvIKuoIYiD", 0))],
         lead="Жакет — елегантність у кожній деталі: вишуканий силует і бездоганна посадка. Спідниця максі макраме — витончена фактура і жіночність у кожному русі.",
         details=["Жакет з поясом", "Спідниця максі з макраме", "Замовлення — у Direct", "Made in Ukraine"],
         source="DgvIKuoIYiD", date="2026-12-09"),
    dict(slug="kostium-red", cat="suits", fabric="suiting", name="Жакет і спідниця з розрізом", price=None, sizes=XXL,
         colors=[("red", "Червоний", RED, P("DgItMD-oSBl", 0) + P("DgItPRQoPl0", 0))],
         lead="Red, redefined. Червоний поза правилами: архітектурний жакет на блискавці з баскою, спідниця з високим розрізом — силует, що говорить раніше за вас.",
         details=["Жакет на блискавці з баскою", "Спідниця максі з розрізом", TAILOR],
         source="DgItJnToRY4", date="2026-11-24"),
    dict(slug="blazer-kashemir-burgundy", cat="suits", fabric="cashmere", name="Двобортний блейзер oversize", price=None, sizes=XXL,
         colors=[("burgundy", "Бургунді", BURGUNDY, P("Df61VQTIN8k", 0) + P("Df61Y5UIvj_", 0) + P("Df6zfzSoxn0", 0))],
         lead="The art of sophistication: бездоганний oversize у поєднанні кашеміру та вовни. Вишукана фактура, вільний силует і позачасова елегантність — блейзер, що формує настрій образу.",
         details=["Кашемір і вовна", "Двобортна застібка", "Носити як жакет або міні-сукню", TAILOR],
         source="Df61Y5UIvj_", date="2026-11-19"),
    dict(slug="kostium-pudra", cat="suits", fabric="suiting", name="Костюм з баскою", price=None, sizes=XXL,
         colors=[("powder", "Пудра", POWDER, P("DfcJgjht9pT", 0) + P("DfcJokGN1IR", 0) + P("DfcJm7vNiqm", 0))],
         lead="Силует, що говорить сам за себе: жакет на блискавці з баскою і брюки кльош. Жіночність у кожній лінії, бездоганний крій і витончений відтінок пудри.",
         details=["Жакет з баскою + брюки кльош", "Доступний у різних кольорах", "Для замовлення — у Direct"],
         source="DfcJokGN1IR", date="2026-11-07"),
    dict(slug="zhaket-spidnytsia-chocolate", cat="suits", fabric="suiting", name="Жакет і міні-спідниця", price=None, sizes=XXL,
         colors=[("choco", "Шоколад", CHOCO, P("DeJ-qm1M5Yt", 0) + P("DeJ-n4PMXQE", 0))],
         lead="Quiet power. Tailored in chocolate. Подовжений жакет з поясом і міні-спідниця в глибокому шоколадному відтінку.",
         details=["Жакет з поясом", "Міні-спідниця", TAILOR],
         source="DeJ-qm1M5Yt", date="2026-10-06"),
    dict(slug="zhaket-oversize-palazzo", cat="suits", fabric="suiting", name="Жакет oversize і палаццо", price=None, sizes=XXL,
         parts=[("jacket", "Жакет oversize", 9990, XXL), ("palazzo", "Брюки палаццо", 4500, XXL)],
         colors=[("choco", "Шоколад", CHOCO, P("Ddgiei5ouxe", 0, "f1", "f9"))],
         lead="Бездоганний крій, преміальна посадка і той самий образ, який працює завжди: жакет oversize і широкі палаццо.",
         details=["XS–XXL", "Пошив за вашими параметрами", "Worldwide shipping"],
         source="DdbGKDqotYm", date="2026-09-20"),
    dict(slug="zhaket-sorochka-briuky", cat="suits", fabric="suiting", name="Жакет, мереживна сорочка і брюки", price=None, sizes=XXL,
         parts=[("jacket", "Жакет", 9990, XXL), ("shirt", "Сорочка", 5990, XXL), ("trousers", "Брюки", 4500, XXL)],
         colors=[("mocha", "Мокко", MOCHA, P("DdTxDOioJSv", 0) + P("DdTa2Zhoz_6", "f4", "f0", "f7"))],
         lead="Quiet luxury, який не потребує зайвих слів: жакет вільного крою, мереживна сорочка з високим коміром і прямі брюки.",
         details=["Можна замовити весь образ або окремі речі", "Worldwide shopping"],
         source="DdTxDOioJSv", date="2026-09-15"),
    dict(slug="bazovyi-set", cat="suits", fabric="cotton", name="Базовий сет: куртка, топ і брюки-банани", price=None, sizes=XXL,
         colors=[("milk", "Молочний", MILK, P("DdXGn1qo_nH", 0) + P("DdWLehaIDFH", "f2") + P("DdXGZ92IhF5", 0) + P("DdWLehaIDFH", "f6"))],
         lead="Мастхев сезону: легка та затишна куртка, лаконічний топ і стильні брюки-банани з високою посадкою.",
         details=["Куртка + топ + брюки", "Брюки-банани з високою посадкою"],
         source="DdXGn1qo_nH", date="2026-09-16"),
    dict(slug="kostium-lion-chornyi", cat="suits", fabric="linen", name="Лляний костюм з жакетом oversize", price=None, sizes=XXL,
         parts=[("jacket", "Жакет oversize", 9990, XXL), ("trousers", "Брюки", 4990, XXL)],
         colors=[("black", "Чорний", BLACK, P("DaYraLUosRT", 0) + P("DaQSg8lq9NR", 0))],
         lead="Літній лляний костюм: вільний крій, oversize жакет і штани на високій посадці.",
         details=["100% льон", "Можливе пошиття за вашим зростом і параметрами"],
         source="DaYraLUosRT", date="2026-07-04"),
    dict(slug="kostium-lion-zhylet", cat="suits", fabric="linen", name="Лляний костюм з жилетом", price=None, sizes=XXL,
         parts=[("vest", "Жилет", 4990, XXL), ("trousers", "Брюки", 4500, XXL)],
         colors=[("pink", "Рожевий", PINK, P("DbP1zkYI0v9", 0) + P("DbDTXnZI13F", "f3", "f2", "f9"))],
         lead="Льняний костюм by MasKa: жилет на ґудзиках і широкі брюки зі стрілками. Доступний у різних кольорах.",
         details=["Льон", "Доступний у різних кольорах", TAILOR],
         source="DbP1zkYI0v9", date="2026-07-26"),
    dict(slug="zhylet-shorty-lion", cat="suits", fabric="linen", name="Лляний жилет і шорти", price=None, sizes=XXL,
         colors=[("sand", "Пісочний", SAND, P("DbSnLrxIjls", 0, "f0", "f8", "f3"))],
         lead="Поєднання комфорту, жіночності та бездоганного крою: жилет на ґудзиках і шорти з високою посадкою. Великий вибір кольорів.",
         details=["Розміри XS–XXL", "Великий вибір кольорів", "Індивідуальний відшив за вашим запитом"],
         source="DbSnLrxIjls", date="2026-07-27"),

    # ════════════════════════════ СУКНІ ════════════════════════════
    dict(slug="suknia-uteplena", cat="dresses", fabric="suiting", name="Сукня з утеплювачем", price=None, sizes=XXL,
         colors=[("choco", "Шоколад", CHOCO, P("Dg2rkC3owCg", 0, "f7", "f9")),
                 ("milk", "Молочний", MILK, P("Dg2rkC3owCg", "f4", "f3", "f2"))],
         lead="Силует, у якому поєднуються архітектурність ліній і бездоганний комфорт. Сукня з утеплювачем — вишукана інтерпретація зимової елегантності.",
         details=["Утеплювач", "Об’ємні рукави, рельєфні шви"],
         source="Dg2rkC3owCg", date="2026-12-12"),
    dict(slug="dzhynsova-minisuknia", cat="dresses", fabric="denim", name="Джинсова мінісукня", price=5500, sizes=XXL,
         colors=[("beige", "Беж", BEIGE, P("Df2hH31In5V", 0) + P("DfxLuqPoAlD", 0) + P("Dc_M4UFNP1R", "f3", "f0") + P("Dc0a9v3oFP1", 0))],
         lead="Джинсова сукня MasKa з чіткою талією та об’ємними рукавами. Всі розміри в наявності.",
         details=["100% бавовна", palette("чорний · молоко · беж · червоний · блакитний · рожевий"), "Всі розміри в наявності"],
         source="Df2hH31In5V", date="2026-11-17"),
    dict(slug="suknia-horoshok", cat="dresses", fabric="cotton", name="Сукня в міні горошок", price=None, sizes=XXL,
         colors=[("white", "Білий", WHITE, P("DbqbnLdI8CJ", 0) + P("DbiYweMoHon", "f3", "f5") + P("Db3RGkzoAd5", 0))],
         lead="Сукні в міні горошок by MasKa — з рукавами-крильцями, поясом і воланом. У довжині максі та міні.",
         details=["Довжина максі або міні", "Пояс у комплекті"],
         source="DbqbnLdI8CJ", date="2026-08-10"),
    dict(slug="suknia-print", cat="dresses", fabric="cotton", name="Сукня максі з принтом", price=None, sizes=XXL,
         colors=[("sky", "Блакитний", SKY, P("Daxi822IONQ", 0) + P("Da-zUGMIGsL", 0) + P("Dak8fiPKeTq", "f1")),
                 ("navy", "Синій", NAVY, P("Dak8fiPKeTq", "f9", "f3")),
                 ("orange", "Помаранчевий", ORANGE, P("Dak8fiPKeTq", "f7", "f6"))],
         lead="Сукні by MasKa на запах: V-виріз, рукави-ліхтарики, пояс і розріз. Доступні в різних кольорах і розмірах.",
         details=["Довжина максі", "Пояс на запах", "Інші кольори — уточнюйте в Direct"],
         source="Daxi822IONQ", date="2026-07-19"),

    # ════════════════════════════ СПІДНИЦІ ТА БРЮКИ ════════════════════════════
    dict(slug="briuky-ekoshkira-rozrizy", cat="bottoms", fabric="leather", name="Брюки з екошкіри з розрізами", price=None, sizes=XXL,
         colors=[("black", "Чорний", BLACK, P("Dgnxu37Owon", 0) + P("Dgnxr_NOXtl", 0))],
         lead="The art of silhouette: чорні брюки з екошкіри з розрізами — акцент, що робить образ сміливим і витонченим одночасно.",
         details=["Екошкіра", "Розрізи спереду", "Колір: чорний"],
         source="Dgnxu37Owon", date="2026-12-06"),
    dict(slug="spidnytsia-merezhyvo-shovk", cat="bottoms", fabric="lace", name="Спідниця максі з мережива", price=None, sizes=XXL,
         colors=[("black", "Чорний", BLACK, P("DgPi9ZBou6X", 0) + P("DgPjXVjI8ct", 0))],
         lead="Шовк, делікатне мереживо і жіночність у кожному русі. Прозора спідниця максі — з грубими черевиками або на підборах.",
         details=["Шовк і мереживо", "Довжина максі"],
         source="DgPjXVjI8ct", date="2026-11-27"),
    dict(slug="spidnytsia-reptyliia", cat="bottoms", fabric="leather", name="Спідниця з екошкіри «Рептилія»", price=None, sizes=XL,
         colors=[("black", "Чорний", BLACK, P("DdpKDpVotIL", 0) + P("DdpKgynIf9p", 0))],
         lead="Спідниця міді з фактурної екошкіри «Рептилія» з розрізом — у парі з курткою з тієї ж колекції.",
         details=["Фактурна екошкіра «Рептилія»", palette("чорний · молочний · шоколадний"), "Розміри XS–XL"],
         source="DdpKDpVotIL", date="2026-09-23"),
    dict(slug="dzhynsy-shyroki", cat="bottoms", fabric="denim", name="Широкі джинси", price=None, sizes=XXL,
         colors=[("denim", "Блакитний", DENIM, P("DcBYEQ6IfYM", "f3", "f8") + P("DcL3r_uoFtq", 0))],
         lead="Широкі джинси з високою посадкою — база літнього образу з сорочкою з льону-вуалі та топом.",
         details=["Висока посадка", "Широкий крій"],
         source="DcX-C09oh8w", date="2026-08-23"),

    # ════════════════════════════ ТРИКОТАЖ І СОРОЧКИ ════════════════════════════
    dict(slug="dzhemper-moher", cat="knit", fabric="knit", name="Джемпер із мохеру", price=None, sizes=XXL,
         colors=[("milk", "Молочний", MILK, P("DegblxVoe1p", 0) + P("DegZHMroygD", 0) + P("DeR5CiuII2R", 0))],
         lead="Mohair knitwear: витончена база поза часом. Невагома текстура, м’який силует і бездоганна естетика.",
         details=["Мохер", palette("молочний · чорний"), "Деталі та замовлення — у Direct"],
         source="DegblxVoe1p", date="2026-10-15"),
    dict(slug="bluza-black-lace", cat="knit", fabric="lace", name="Мереживна блуза", price=None, sizes=XXL,
         colors=[("black", "Чорний", BLACK, P("Dd6kpSXowIL", 0) + P("Dd6ksdLoCFV", 0) + P("Dd6kmJqoTUW", 0))],
         lead="Black lace: мереживо, яке говорить саме за себе. Витончена прозорість, чіткий силует і бездоганний total black.",
         details=["Мереживо", "Колір: чорний", "Індивідуальне пошиття", "Worldwide shopping"],
         source="Dd6ksdLoCFV", date="2026-09-30"),
    dict(slug="sorochka-lion-vual", cat="knit", fabric="linen", name="Сорочка з льону-вуалі", price=None, sizes=XXL,
         colors=[("white", "Білий", WHITE, P("DcX-C09oh8w", 0) + P("DcBYEQ6IfYM", "f0"))],
         lead="Подовжена сорочка з льону-вуалі — легка, напівпрозора і дуже літня. В образі з топом і широкими джинсами.",
         details=["Льон-вуаль", "Подовжений крій"],
         source="DcX-C09oh8w", date="2026-08-23"),
]

for _p in PRODUCTS:
    _p.setdefault("new", _p["date"] >= "2026-11-17")

# editorial photos (native ratio) → public/images/ed: hero, banners, lookbook, about mosaic
ED = [
    # hero
    "DgXvJAfI9Tb_0", "DgItMD-oSBl_0", "Df61VQTIN8k_0",
    "DgvHvPFo62b_0", "DfcJgjht9pT_0", "DfUGI9go0Vu_0",
    # banners / lookbook
    "Ddt1mniCCAJ_1", "Ddt1mniCCAJ_2", "DfmzCumo6Fd_0", "Dgnxu37Owon_0", "DegblxVoe1p_0", "DeyuEimoZv4_0",
    "DdpJzqfo5X3_0", "Df9lK8boz6z_0", "Dg2rkC3owCg_0", "DgPi9ZBou6X_0", "DgvIGCZo_Vl_0", "DgnxnVPO82o_0", "Df61Y5UIvj__0",
    "Df2hYlKoj4q_0", "DdTx6i2IKBi_0", "DgfMubcOL7i_0", "DemmM5VIgVH_0", "DeJ-qm1M5Yt_0", "DcvDTdXon5I_0",
]
