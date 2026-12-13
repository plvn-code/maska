# MasKa — український бренд одягу (Instagram @maskaua)

- Client: MasKa, Ukrainian fashion brand since 2016, Dnipro / Kyiv (@ukrainianfashionshop), worldwide delivery, orders in
  Direct, no phone/address published. Own pieces XS–XXL + made-to-measure («пошив за вашими параметрами»).
  Order terms (highlight «Як замовити»): накладений платіж on Нова Пошта or 100% to card (shipped the same day),
  exchange/return within 14 days.
- Brief 2026-12-13: premium, expensive, **white**, examples **onebyone.ua + prykhodko.store**, **mobile first**.
- Ukrainian only, port **3104**, Chrome. Built by copying ~/Desktop/tilky (domino/onebyone shop) → **do not run `_ig/sync.sh`**.
- Style: MasKa layer at the end of `src/app/site.css` — pure white, Arimo text, IBM Plex Mono caps labels/prices
  (prykhodko), Bodoni Moda only for the «MasKa» wordmark (`--didone`), square corners, cards 3:4, full-bleed hero.
- Catalogue: `scripts/catalog.py` — 33 models / 6 cats (coats 5, jackets 6, suits 11, dresses 4, bottoms 4, knit 3) from
  posts July–Dec 2026; most captions have no price → «Ціну уточнюйте» (hidden on cards). Suits with per-piece prices
  use `parts`. Cashmere coats (Loro Piana / Max Mara cloth per captions) have no size grid. New = posted ≥ 2026-11-17.
- Home (`src/app/[lang]/page.tsx` + `HOME` in content.ts): hero (3 slides) → 2 big + 4 small category tiles → новинки
  → «Образи сезону» trio → reels «У русі» (public/video) → coats rail → made-to-measure split → Instagram row.
- Favicon/OG: `scripts/brand.py "MasKa" "Ukrainian fashion brand · since 2016" DgXvJAfI9Tb_0 DgItMD-oSBl_0 DfmzCumo6Fd_0`
  (Bodoni woff2 in research/fonts).
- Screenshots: `node ~/Desktop/_ig/cdpshot.mjs <url> <out.png> <width> [mobile=1]` (pass `0` for desktop).
- Live 2026-12-13: GitHub plvn-code/maska (public) + https://maskaua.vercel.app (Vlad's Vercel, project maskaua). Redeploy: `~/Desktop/_ig/ship.sh maska maska maskaua`.

# Client store built on the shared shop template

**Talk to the user in Russian.** The client section at the top of this file says who the client is, the languages and
the port. Read `docs/STATUS.md` first.

## How the site is put together
- Template source: `~/Desktop/_shoptpl` (white onebyone.ua style, from LAIMA/Brooklyn). Shared code is copied into a site
  with `~/Desktop/_ig/sync.sh <folder>` — it never touches the site's own files:
  `src/lib/site.ts` (facts, languages, currency, chat), `src/content.ts` (all brand copy), `scripts/catalog.py`,
  `src/data/`, `public/`, `src/app/site.css`, icons/OG image, `CLAUDE.md`, `docs/`. Fix shared bugs in the template, then sync.
- Languages: `site.langs` — first is the default (no URL prefix), the second (kz) lives under `/kz/…`.
  Texts are `{ ru, kz }`; `ru` is the **primary slot** (it holds Ukrainian on a Ukrainian site). Interface strings
  are Russian in code and go through `src/lib/ua.ts` on Ukrainian sites (`tr(lang, ru, kz, ua?)`).
- Orders: `/checkout` → `api/orders` → Telegram if `TELEGRAM_BOT_TOKEN`+`TELEGRAM_CHAT_ID`, otherwise the order text is
  sent to the brand's chat (`site.chat`: WhatsApp prefilled; Direct/Telegram/Viber — text copied, chat opened).
- Wordmark = text (`site.logoText`), or a traced PNG via `site.logo` (CSS mask).

## Commands
```bash
./scripts/restart.sh                          # build + restart preview on the port in .port
npm run lint && npx tsc --noEmit              # must stay clean
PY=~/Desktop/nudes/research/.venv/bin/python
$PY -I scripts/prep.py <name>                 # ~/Desktop/_ig/<name>.json → research/ (posts since 2026-09-01)
$PY -I scripts/fetch.py covers|<code>…        # photos → research/raw/<code>_<i>.jpg (CDN links expire in days → re-scrape)
$PY -I scripts/frames.py <code>…              # 10 frames per reel → research/raw/<code>_f0…f9.jpg
$PY -I scripts/covers.py <sheet> · rows.py <sheet> <code>…   # contact sheets → research/sheets
$PY -I scripts/build.py                       # catalog.py + raw → src/data/catalog.json + public/images/{p,ed}
$PY -I scripts/reels.py <code>[:start]…       # muted loops → public/video
$PY -I scripts/brand.py "WORD" "SUBLINE" ed1 ed2 ed3   # icon, apple-icon, OG image
```
`node_modules` → symlink to `~/Desktop/nudes/node_modules`. Raw frames are deleted after a build (low disk).

## Rules
- Only facts from the brand's Instagram (bio, captions, highlights). No invented prices, sizes, addresses, history.
- Cards are 2:3 (`RATIO` in catalog.py); avoid frames with two people or items on hangers when a worn shot exists.
- Never put state-driven classes on a `[data-reveal]` element. Check 390 px and 1440 px (and the second language).
