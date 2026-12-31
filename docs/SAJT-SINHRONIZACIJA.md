# Sajt i aplikacija: šta uraditi pri svakoj verziji

`main` je ŽIV (pianoluna.app). Priprema ide na granu `claude/sajt-<verzija>`; spaja se tek kad je verzija javna u App Store-u i vlasnik to kaže.

## Spisak
- [ ] Verzija je stvarno javna u App Store-u (proveriti stranicu aplikacije).
- [ ] Politika: `store/privacy-policy.html` iz aplikacije -> `tools/privacy-source.html`.
- [ ] Podrška: `store/support.html` -> `tools/support-source.html`.
- [ ] FAQ: izvoz `FAQ` iz `src/help/faq.ts` -> `tools/faq.json`.
- [ ] Cene, broj pesama po jeziku (FR/EN 17, SR 15), lekcija i nivoa, nazivi paketa: `tools/build.py`, `tools/build_v2.py`, `tools/v2_guides.py`.
- [ ] Nove funkcije: blokovi na početnoj i `llms.txt`.
- [ ] Pregledati ručno: tvrdnje o podacima (`aucune donnée`, `no data`, `ne prikuplja`), `description`/`og:` tagovi.
- [ ] `python3 tools/build.py && python3 tools/build_v2.py` (uvek oba, tim redom). Stranice se ne menjaju ručno.
- [ ] Pregled na 390 i 1100 px, linkovi (paziti na `<base href="/v2/...">`).
- [ ] Posle spajanja: `gh run list`, pa proveriti živi sajt (FR/EN/SR, privatnost, podrška).

## Pravila
Nikad ne pisati da klavir nije potreban. Bez lažnih snimaka i recenzija. Slike pravog klavira samo prave, i tek kad je verzija javna. Bez ličnih podataka vlasnika i drugih njegovih firmi.

## Pre objave 1.4.1 (otvoreno)
- [ ] Politika na grani je kopija od 27.12.2026; uporediti ponovo sa konačnom.
- [ ] TelemetryDeck: DPA, rok čuvanja, da li beleži zemlju (vidi `docs/APPLE-1.4.1.md` u repou aplikacije).
- [ ] Lektura novih rečenica (klavir i profili na početnoj, vodič „sans publicité“).
- [ ] Prvi commit grane (usklađeni generatori, ispravke cena u `llms.txt`) važi i pre 1.4.1.
- [ ] Grana `claude/privatnost-140` je zastarela: ne spajati.

## 2027: pripremljeno na grani `claude/sajt-2027` (od `claude/sajt-141`, ne spajati pre izlaska 1.4.1)
- [ ] `python3 tools/build_testers.py` posle oba generatora. Stranice `/testers/`, `/en/testers/`, `/sr/testers/` (noindex, van menija).
- [ ] Pre objave stranice: offer code (1 godina, bez produženja) postoji i probano je jedno aktiviranje; lektura FR/EN/SR; politika dopunjena odeljkom o zahtevima (aplikacioni repo, `docs/2027/PRAVNO.md`).
- [ ] Android: tek kad je Google Play stranica javna, upisati `PLAY_URL` u `tools/build_v2.py`; tada uskladiti i tekstove „iPhone i iPad“, `llms.txt`, JSON-LD i politiku.

## Hitno, nezavisno od 1.4.1
Grana `claude/sajt-cene` (od `main`): stare cene u `llms.txt` i „17 pesmica“ na srpskoj početnoj (tačno je 15). Može na `main` kad vlasnik kaže.
