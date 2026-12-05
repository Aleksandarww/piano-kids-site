# SEO plan: Piano Luna (sajt)

## Šta je urađeno (5.12.2026)
- `robots.txt` (root, živo): eksplicitno `Allow: /` za OAI-SearchBot, ChatGPT-User, GPTBot, ClaudeBot, Claude-SearchBot, PerplexityBot, Googlebot, Bingbot i `*`. Sitemap linija pokazuje na adresu koja stvarno postoji.
- `sitemap.xml` (root, živo): ranije je upućivao na pianoluna.app (domen nije kupljen); sada koristi `SITEMAP_BASE` iz `tools/build.py`. v1 stranice nisu menjane (njihov canonical i dalje pokazuje na pianoluna.app, vidi „Rizici“).
- v2 (pregled, `noindex`): canonical, hreflang (fr, en, sr-Latn, x-default=fr), meta description, Open Graph/Twitter, JSON-LD (MobileApplication sa ponudama 0 EUR + pretplate, Organization, FAQPage). Bez aggregateRating.
- Rečenica „Piano Luna est une application…“ (FR/EN/SR) kao kratak pasus ispod hero-a, u JSON-LD opisu, u vodičima i u `llms.txt`.
- FAQ blok (7 pitanja, `<details>`) na FR/EN/SR, uključujući „Piano Luna est-elle gratuite ?“; istaknut okvir „Gratuit pour commencer“ sa tačnom listom besplatnog.
- 7 tematskih FR stranica (noindex, nisu u glavnom meniju, vezane iz footera „Guides“ i iz FAQ-a): `piano-enfant`, `piano-enfant-4-ans`, `piano-debutant`, `piano-parent-enfant`, `apprendre-les-notes`, `application-piano-sans-publicite`, `application-piano-gratuite`. Sadržaj: `tools/v2_guides.py`.
- `v2/llms.txt` i `v2/sitemap.xml` (sa konačnim adresama; root `llms.txt` ne postoji još).
- Alt tekst na svim slikama.

## BASE_URL
Jedan red u `tools/build_v2.py`: `BASE_URL = 'https://aleksandarww.github.io/piano-kids-site'`. Za v1 sitemap/robots: `SITEMAP_BASE` u `tools/build.py`. Posle izmene: `python3 tools/build.py && python3 tools/build_v2.py`.
Kad domen bude kupljen: BASE_URL i SITEMAP_BASE = `https://pianoluna.app`; v1 `BASE` je već taj domen. Tada i `CNAME.sledeci` → `CNAME`.

## Koraci pri objavi (kad vlasnik kaže „objavi“)
1. U `tools/build_v2.py` postaviti `NOINDEX = False` (skida noindex sa v2 i vodiča).
2. Premestiti v2 u root (v2/index.html → /index.html, v2/en, v2/sr, vodiči u /<slug>/, v2/v2.css, v2/fonts, v2/img) i prilagoditi relativne putanje u generatoru; ili ostaviti v2 i dodati preusmeravanje sa v1. Canonical su već pisani za konačne adrese (bez /v2/).
3. Premestiti `v2/llms.txt` u root `llms.txt`; zameniti root `sitemap.xml` sadržajem `v2/sitemap.xml` (već ima vodiče).
4. Proveriti: robots.txt, sitemap.xml, canonical, `view-source`, JSON-LD (https://validator.schema.org i https://search.google.com/test/rich-results).
5. Vlasnik sam: prijava i potvrda vlasništva u Google Search Console (https://search.google.com/search-console) i Bing Webmaster Tools (https://www.bing.com/webmasters); poslati sitemap; zatražiti indeksiranje početne stranice. Za domen pianoluna.app potvrda ide preko DNS TXT zapisa kod registrara.
6. Link na sajt dodati u App Store Connect (Marketing URL / Support URL).

## Rizici i nepotvrđeno
- robots.txt u podfolderu GitHub Pages projekta (`/piano-kids-site/robots.txt`) botovi ne čitaju: važi samo `https://aleksandarww.github.io/robots.txt`. Pravi robots.txt počinje da važi tek sa sopstvenim domenom.
- v1 stranice imaju canonical i hreflang na pianoluna.app (ne postoji). Dok domen ne postoji, to je loš signal; popravlja se kupovinom domena ili, uz dozvolu, izmenom v1.
- JSON-LD: `billingDuration`/`unitCode` u ponudama i `installUrl` nisu proveravani validatorom (nema pristupa mreži za validaciju); JSON je sintaksno validan.
- hreflang za srpski je `sr-Latn` (kao u v1), ne `sr`.
