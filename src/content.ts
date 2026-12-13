import type { Content } from "@/lib/content-types";

/**
 * MasKa — copy (Ukrainian only; texts sit in the primary `ru` slot).
 * Facts only from Instagram @maskaua — bio: «MasKa | Ukrainian fashion brand · Dnipro / Kyiv @ukrainianfashionshop ·
 * Worldwide delivery»; captions: «MasKa 2016», «WEAR YOUR UNIQUENESS», «Made in Ukraine», «Індивідуальний пошив XS–XXL»,
 * «пошив за вашими параметрами», «Worldwide shipping», «Замовлення — у Direct»; highlight «Як замовити»: накладений
 * платіж на Новій Пошті або 100% оплата на карту (відправлення в день оплати), обмін і повернення 14 днів.
 * Highlights also: NEW, COSTUMES, DENIM, FOR HIM (men's denim — not in the catalogue yet).
 */
const U = (ru: string) => ({ ru });

export const C: Content = {
  meta: {
    title: U("MasKa — український бренд одягу: пальто, костюми, сукні, шкіра"),
    description: U(
      "MasKa — український бренд одягу з 2016 року. Кашемірові пальто, тренчі, костюми, шкіра, сукні та трикотаж. Індивідуальний пошив XS–XXL, доставка по Україні та по всьому світу.",
    ),
    og: U("MasKa 2016 — Wear your uniqueness"),
  },
  h1: U("MasKa — український бренд одягу"),
  notes: [U("Worldwide delivery — доставка по всьому світу"), U("Індивідуальний пошив XS–XXL"), U("Обмін і повернення — 14 днів")],
  nav: [
    { href: "/catalog?c=new", label: U("Новинки") },
    { href: "/catalog?c=coats", label: U("Пальто і тренчі") },
    { href: "/catalog?c=jackets", label: U("Куртки") },
    { href: "/catalog?c=suits", label: U("Костюми") },
    { href: "/catalog?c=dresses", label: U("Сукні") },
    { href: "/catalog?c=bottoms", label: U("Спідниці та брюки") },
    { href: "/catalog?c=knit", label: U("Трикотаж") },
    { href: "/about", label: U("Про бренд") },
  ],
  searchHint: U("Пальто, тренч, костюм, сукня…"),
  hero: [
    {
      frames: ["DgXvJAfI9Tb_0", "Ddt1mniCCAJ_2", "DfUGI9go0Vu_0"],
      kicker: U("Wear your uniqueness"),
      title: U("Пальто і тренчі"),
      href: "/catalog?c=coats",
      cta: U("Дивитися колекцію"),
    },
    {
      frames: ["DgItMD-oSBl_0", "Df61VQTIN8k_0", "DfcJgjht9pT_0"],
      kicker: U("Red, redefined"),
      title: U("Костюми і жакети"),
      href: "/catalog?c=suits",
      cta: U("Дивитися колекцію"),
    },
    {
      frames: ["DfmzCumo6Fd_0", "DdpJzqfo5X3_0", "Dgnxu37Owon_0"],
      kicker: U("The art of silhouette"),
      title: U("Шкіра і текстура"),
      href: "/catalog?c=jackets",
      cta: U("Дивитися колекцію"),
    },
  ],
  home: {
    fresh: { eyebrow: U("New in"), title: U("Новинки"), link: U("Усі новинки") },
    cats: { eyebrow: U("Каталог"), title: U("Категорії") },
    rail2: { cat: "coats", label: U("Пальто і тренчі") },
    shop: {
      img: "Df2hYlKoj4q_0",
      alt: U("MasKa 2016"),
      eyebrow: U("Замовлення"),
      title: U("Як ми працюємо"),
      facts: [
        { dt: U("Пошив"), dd: U("За вашими параметрами, XS–XXL") },
        { dt: U("Оплата"), dd: U("Накладений платіж або на карту") },
        { dt: U("Доставка"), dd: U("По Україні та по всьому світу") },
      ],
      link: { href: "/info/how-to-order", label: U("Як замовити") },
    },
  },
  footer: {
    ctaEyebrow: U("Особиста консультація"),
    ctaTitle: U("Підберемо розмір або відшиємо за вашими мірками"),
    ctaText: U("Напишіть нам у Direct модель, свій звичний розмір або параметри — підкажемо посадку, покажемо більше фото й тканини та розповімо про наявність."),
    tag: U("Wear your uniqueness."),
    sign: "MasKa",
    copy: "MasKa · Ukrainian fashion brand · since 2016",
  },
  catalogEyebrow: "MasKa 2016",
  pdp: {
    perks: [U("Індивідуальний пошив за вашими параметрами"), U("Накладений платіж або 100% на карту"), U("Обмін і повернення — 14 днів")],
    delivery: U(
      "Відправляємо Новою Поштою по всій Україні та доставляємо по всьому світу. Оплата — накладеним платежем при отриманні або 100% на карту: тоді відправляємо в день оплати. Обмін і повернення — протягом 14 днів після отримання.",
    ),
    fitTitle: U("Розмір і пошив"),
    fit: U(
      "Розміри XS–XXL. Більшість моделей можемо відшити за вашим зростом і параметрами — оберіть «За моїми мірками», і ми уточнимо заміри в Direct.",
    ),
    video: U("Дивитися в Instagram"),
    noSizes: U("Розмір і наявність підтвердимо в Direct."),
    measure: U("Після замовлення попросимо в Direct ваш зріст, обхват грудей, талії та стегон — відшиємо модель саме на вас."),
  },
  bag: {
    emptyText: U("Почніть з новинок або колекції пальто."),
    emptyLinks: [
      { href: "/catalog?c=new", label: U("Новинки") },
      { href: "/catalog?c=coats", label: U("Пальто і тренчі") },
    ],
    note: U("Перед відправкою підтвердимо розмір і наявність у Direct. Оплата — накладений платіж або 100% на карту."),
  },
  checkout: {
    namePh: U("Олена"),
    cityPh: U("Дніпро"),
    phonePrefix: "+380 ",
    shipNote: U("Доставка Новою Поштою по Україні — за тарифами перевізника. За кордон — узгодимо в Direct."),
    pickupNote: U(""),
    commentHint: U("Розмір, зріст, параметри для пошиву — необов’язково"),
    commentPh: U("Зріст 170, зазвичай ношу S…"),
    payNote: U("Оплата — накладеним платежем на Новій Пошті при отриманні або 100% на карту (тоді відправимо в день оплати)."),
    direct: U("Надішліть замовлення нам у Direct — текст уже скопійовано, просто вставте його в чат. Ми підтвердимо розмір і наявність."),
    steps: [U("Підтвердимо розмір і наявність"), U("Узгодимо оплату"), U("Відправимо замовлення")],
  },
  delivery: [
    { id: "np", label: U("Нова Пошта"), hint: U("Місто та відділення або поштомат"), place: U("Дніпро, відділення № 1") },
    { id: "world", label: U("Доставка за кордон"), hint: U("Країна, місто, адреса"), place: U("Warszawa, ul. …") },
  ],
  contacts: [
    { id: "instagram", label: U("Instagram") },
    { id: "telegram", label: U("Telegram") },
    { id: "viber", label: U("Viber") },
    { id: "phone", label: U("Дзвінок") },
  ],
  empty: U("Спробуйте інший запит або скиньте фільтри. Шукаєте конкретну модель — надішліть скрін у Direct, підкажемо наявність."),
  about: {
    hero: "Ddt1mniCCAJ_1",
    sub: U("Ukrainian fashion brand · since 2016"),
    eyebrow: "MasKa 2016",
    title: U("Мистецтво створювати особливе починається з деталей"),
    text: U(
      "MasKa — український бренд одягу, що з 2016 року створює речі, які говорять силуетом. Власна естетика, бездоганна увага до кожного елемента та любов до своєї справи: архітектурні жакети, кашемірові пальто, шкіра, мереживо й денім. Більшість моделей ми відшиваємо за вашими параметрами — від XS до XXL, а доставляємо по Україні та по всьому світу. Дніпро / Київ. Made in Ukraine.",
    ),
    facts: [
      { h: U("Since 2016"), p: U("Власна естетика і крій, що залишаються поза часом.") },
      { h: U("Пошив за параметрами"), p: U("Розміри XS–XXL або індивідуально — за вашим зростом і замірами.") },
      { h: U("Made in Ukraine"), p: U("Дніпро / Київ — і доставка по всьому світу.") },
      { h: U("Обмін і повернення"), p: U("Протягом 14 днів після отримання.") },
    ],
    mosaic: ["DgvIGCZo_Vl_0", "Df61Y5UIvj__0", "DegblxVoe1p_0", "DgPi9ZBou6X_0", "DeyuEimoZv4_0", "DgnxnVPO82o_0"],
    description: U("MasKa — український бренд одягу з 2016 року: пальто, костюми, шкіра, сукні. Індивідуальний пошив XS–XXL, доставка по всьому світу."),
  },
  info: {
    "how-to-order": {
      title: U("Як замовити"),
      lead: U("Оберіть модель на сайті — розмір, наявність і деталі підтвердимо в Direct."),
      blocks: [
        {
          h: U("Оберіть модель і розмір"),
          p: [
            U("Оберіть колір і розмір від XS до XXL та додайте модель у кошик. Хочете пошиття за своїми параметрами — оберіть «За моїми мірками». Не впевнені з розміром — «Підберіть мені», і ми підкажемо."),
          ],
        },
        {
          h: U("Надішліть замовлення"),
          p: [U("Оформіть кошик — ми сформуємо текст замовлення, і ви надішлете його нам у Direct. Можна й одразу написати в Direct @maskaua зі скріном моделі.")],
        },
        {
          h: U("Оплатіть і отримайте"),
          p: [U("Накладений платіж — сплачуєте на Новій Пошті після отримання. Або 100% оплата на карту — тоді відправляємо в день оплати.")],
        },
      ],
    },
    delivery: {
      title: U("Доставка і оплата"),
      lead: U("По Україні та по всьому світу."),
      blocks: [
        { h: U("По Україні"), p: [U("Новою Поштою у відділення або поштомат. Вартість — за тарифами перевізника.")] },
        { h: U("Worldwide"), p: [U("Доставляємо по всьому світу — країну, спосіб і вартість доставки узгодимо в Direct.")] },
        {
          h: U("Оплата"),
          p: [U("1. Накладений платіж — сплачуєте на Новій Пошті після отримання."), U("2. 100% оплата на карту — відправлення в день оплати.")],
        },
      ],
    },
    returns: {
      title: U("Обмін і повернення"),
      lead: U("Є обмін і повернення протягом 14 днів після отримання."),
      blocks: [
        { h: U("14 днів"), p: [U("Якщо річ не підійшла, напишіть нам у Direct протягом 14 днів після отримання — підкажемо, як оформити обмін або повернення.")] },
        { h: U("Пошив за мірками"), p: [U("Умови для моделей, відшитих за вашими індивідуальними параметрами, уточнюйте в Direct до замовлення.")] },
      ],
    },
    sizes: {
      title: U("Розміри та пошив"),
      lead: U("Розміри XS–XXL — або індивідуальний пошив за вашими параметрами."),
      blocks: [
        {
          h: U("Розміри"),
          p: [
            U("Більшість моделей MasKa — від XS до XXL; колекція з екошкіри «Рептилія» — XS–XL. Розмір і посадку конкретної моделі підкажемо в Direct."),
          ],
        },
        {
          h: U("Пошив за вашими параметрами"),
          p: [
            U("Можемо відшити модель за вашим зростом і замірами. Напишіть у Direct зріст, обхват грудей, талії та стегон — уточнимо деталі та терміни."),
          ],
        },
      ],
    },
    contacts: {
      title: U("Контакти"),
      lead: U("MasKa — український бренд одягу. Дніпро / Київ."),
      blocks: [
        { h: U("Instagram"), p: [U("@maskaua — замовлення, підбір розміру та питання в Direct.")] },
        { h: U("Місто"), p: [U("Дніпро / Київ · @ukrainianfashionshop")] },
        { h: U("Доставка"), p: [U("По Україні та по всьому світу.")] },
      ],
    },
  },
};

/** Home blocks (src/app/[lang]/page.tsx). Photos: ed = editorial, p = product. */
export const HOME = {
  bigTiles: [
    { cat: "coats", img: "Ddt1mniCCAJ_1", pos: "50% 30%" },
    { cat: "jackets", img: "DfmzCumo6Fd_0", pos: "50% 25%" },
  ],
  smallTiles: ["suits", "dresses", "bottoms", "knit"],
  /** new-in products to push to the end of the home rail */
  freshLast: [] as string[],
  trio: [
    { slug: "zhaket-maxi-makrame", img: "DgvHvPFo62b_0", title: U("Макраме"), sub: U("Жакет і спідниця максі з витонченою фактурою") },
    { slug: "suknia-uteplena", img: "Dg2rkC3owCg_0", title: U("Зимова сукня"), sub: U("Архітектурний силует з утеплювачем") },
    { slug: "kurtka-reptyliia", img: "DeyuEimoZv4_0", title: U("Рептилія"), sub: U("Фактурна екошкіра — чорний, молочний, шоколад") },
  ],
  reels: {
    title: U("У русі"),
    items: [
      { code: "Dg2rkC3owCg", slug: "suknia-uteplena" },
      { code: "DfmzNRkoiPS", slug: "kostium-burgundy-shkira" },
      { code: "DfKLYF5ICGC", slug: "trench-pudra" },
      { code: "Deml3qNIHjj", slug: "kurtka-hliantseva" },
    ],
  },
  tailor: {
    img: "Df2hYlKoj4q_0",
    eyebrow: U("Made to measure"),
    h: U("Відшиємо за вашими параметрами"),
    p: U("Розміри XS–XXL — або індивідуальний пошив за вашим зростом і замірами. Оберіть модель, а деталі узгодимо в Direct."),
    cta: U("Розміри та пошив"),
    href: "/info/sizes",
  },
  insta: ["DgItPRQoPl0_0", "DfUGBUKoGNS_0", "DeyuL1AIQse_0", "DdpKgynIf9p_0", "Dgnxr_NOXtl_0", "DfcJm7vNiqm_0"],
};
