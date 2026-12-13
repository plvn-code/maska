/**
 * Brand facts — from Instagram @maskaua («MasKa Бренд одягу»). Bio: «MasKa | Ukrainian fashion brand · Dnipro / Kyiv
 * @ukrainianfashionshop · Worldwide delivery». Captions: «MasKa 2016», «Made in Ukraine», «Індивідуальний пошив XS–XXL»,
 * «Замовлення — у Direct». Highlight «Як замовити»: накладений платіж (Нова Пошта) або 100% на карту — відправка в день
 * оплати; обмін і повернення протягом 14 днів. No phone or street address published → everything goes to Direct.
 */
export type Chat = "whatsapp" | "telegram" | "direct" | "viber";

export const site = {
  name: "MasKa",
  full: "MasKa — український бренд одягу, Дніпро / Київ",
  logoText: "MasKa",
  logo: "" as string,
  langs: ["ua"] as const,
  country: "UA" as "KZ" | "UA",
  currency: "₴",
  phone: "" as string,
  phoneHref: "" as string,
  phone2: "" as string,
  chat: "direct" as Chat,
  whatsapp: "" as string,
  telegram: "" as string,
  instagram: "maskaua",
  city: { ru: "Дніпро / Київ" },
  address: { ru: "Дніпро / Київ" } as { ru: string; kz?: string },
  hours: { ru: "" } as { ru: string; kz?: string },
  mapUrl: "" as string,
  measure: true,
  sizeHelp: true,
  sizeWord: { ru: "Розмір" } as { ru: string; kz?: string },
  facetWord: { ru: "Матеріал" } as { ru: string; kz?: string },
  unit: "thing" as "thing" | "item",
  showSizeGuide: true,
  url: process.env.NEXT_PUBLIC_SITE_URL || "http://localhost:3104",
};

export const instagramUrl = `https://www.instagram.com/${site.instagram}/`;
export const directUrl = `https://ig.me/m/${site.instagram}`;
export const whatsappUrl = site.whatsapp ? `https://wa.me/${site.whatsapp}` : "";
export const telegramUrl = site.telegram ? `https://t.me/${site.telegram}` : "";
export const viberUrl = site.phoneHref ? `viber://chat?number=${encodeURIComponent(site.phoneHref.replace("tel:", ""))}` : "";

/** the main chat link; WhatsApp can carry a prefilled text, the others open the chat (the text is copied first) */
export const chatUrl = site.chat === "whatsapp" ? whatsappUrl : site.chat === "telegram" ? telegramUrl : site.chat === "viber" ? viberUrl : directUrl;
export const chatName = site.chat === "whatsapp" ? "WhatsApp" : site.chat === "telegram" ? "Telegram" : site.chat === "viber" ? "Viber" : "Direct";
export const chatPrefill = site.chat === "whatsapp";
export const chatLink = (text: string) => (chatPrefill ? `${whatsappUrl}?text=${encodeURIComponent(text)}` : chatUrl);
