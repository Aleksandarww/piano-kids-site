#!/usr/bin/env python3
"""Pravi PREGLED sajta v2 u podfolderu v2/ (v2/, v2/en/, v2/sr/). Ne dira postojeće stranice ni sitemap.
Tekst, cene i pravni podaci dolaze iz tools/build.py (T). Pokretanje iz korena repoa: python3 tools/build_v2.py
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

E = html.escape
T, APP_URL, EMAIL = B.T, B.APP_URL, B.EMAIL
KEY = B.KEYCOL  # Fa..Mi (7 boja)

# --- novi tekstovi (sve što se ne nalazi u build.py) ---
N = {
 'fr': dict(
  badge=('Télécharger dans', 'l’App Store'), badge_aria='Télécharger dans l’App Store',
  trust_h='Pensé pour les enfants',
  trust=[('Sans publicité', 'Aucune publicité, nulle part dans l’application.'),
         ('Pas de discussion avec des inconnus', 'Aucun compte, aucun contact avec d’autres utilisateurs.'),
         ('Espace parents verrouillé', 'Réglages et abonnement derrière un appui de 3 secondes.'),
         ('Données chez personne', 'Aucune donnée collectée : la progression reste sur l’appareil.')],
  how_h='Comment ça marche',
  how=[('La touche s’allume', 'Sur le clavier, la touche à jouer brille.'),
       ('L’enfant appuie', 'Un appui, et la note sonne. Le doigt à utiliser est indiqué.'),
       ('L’aide diminue', 'Peu à peu, les touches s’éteignent, jusqu’à la lecture des notes.')],
  free_k='Gratuit', plan_trial='7 jours d’essai gratuit sur les formules annuelles',
  device_alt='Piano Luna sur un iPhone',
  nav_aria='Menu'),
 'en': dict(
  badge=('Download on the', 'App Store'), badge_aria='Download on the App Store',
  trust_h='Made for children',
  trust=[('No ads', 'No advertising, anywhere in the app.'),
         ('No talking to strangers', 'No account, no contact with other users.'),
         ('Parents area locked', 'Settings and subscription sit behind a 3-second press.'),
         ('Data goes nowhere', 'No data collected: progress stays on the device.')],
  how_h='How it works',
  how=[('The key lights up', 'On the keyboard, the key to play glows.'),
       ('The child presses it', 'One press and the note sounds. The finger to use is shown.'),
       ('The help fades', 'Little by little the keys go dark, until you read the notes.')],
  free_k='Free', plan_trial='7 days free trial on the annual plans',
  device_alt='Piano Luna on an iPhone',
  nav_aria='Menu'),
 'sr': dict(
  badge=('Preuzmi u', 'App Store-u'), badge_aria='Preuzmi u App Store-u',
  trust_h='Pravljeno za decu',
  trust=[('Bez reklama', 'Nema reklama nigde u aplikaciji.'),
         ('Bez razgovora sa nepoznatima', 'Nema naloga ni kontakta sa drugim korisnicima.'),
         ('Deo za roditelje je zaključan', 'Podešavanja i pretplata iza pritiska od 3 sekunde.'),
         ('Podaci ne idu nikome', 'Podaci se ne prikupljaju: napredak ostaje na uređaju.')],
  how_h='Kako radi',
  how=[('Dirka zasvetli', 'Na klavijaturi svetli dirka koju treba odsvirati.'),
       ('Dete pritisne', 'Jedan pritisak i nota zazvuči. Pokazan je prst kojim se svira.'),
       ('Pomoć se smanjuje', 'Polako se dirke gase, sve do čitanja nota.')],
  free_k='Besplatno', plan_trial='7 dana besplatno na godišnjim paketima',
  device_alt='Piano Luna na iPhone-u',
  nav_aria='Meni'),
}
# kartice "Šta je unutra": indeksi u T[lang]['feat'] i snimak ekrana (None = bez slike)
# feat redosled: 0 Kuća nota, 1 Lekcije, 2 Pesme, 3 Sazvežđa, 4 Prsti, 5 Duo
CARDS = [(1, '03', 4), (2, None, 5), (0, None, 1), (4, None, 6), (3, None, 2), (5, '05', 0)]  # (feat idx, shot, boja)

ICONS = {
 'ads': '<circle cx="16" cy="16" r="11"/><path d="M8.5 23.5l15-15"/>',
 'strangers': '<circle cx="16" cy="12" r="4.5"/><path d="M7 26c1-5 4.6-7.5 9-7.5s8 2.5 9 7.5"/><path d="M5 5l22 22"/>',
 'lock': '<rect x="7" y="14" width="18" height="12" rx="2.5"/><path d="M11 14v-3.5a5 5 0 0 1 10 0V14"/><circle cx="16" cy="20" r="1.2"/>',
 'data': '<path d="M16 4l10 4v7c0 6-4.2 10.5-10 13-5.8-2.5-10-7-10-13V8z"/><path d="M11.5 16l3.2 3.2 5.8-6"/>',
}

STEP_SVG = [
 # 1: touche allumée
 '<svg viewBox="0 0 150 64" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.5">'
 '<rect x="2" y="2" width="28" height="60" rx="5"/><rect x="32" y="2" width="28" height="60" rx="5" fill="{c}" fill-opacity=".28" stroke="{c}"/>'
 '<rect x="62" y="2" width="28" height="60" rx="5"/><rect x="92" y="2" width="28" height="60" rx="5"/><rect x="122" y="2" width="26" height="60" rx="5"/></g></svg>',
 # 2: appui
 '<svg viewBox="0 0 150 64" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.5">'
 '<rect x="2" y="2" width="28" height="60" rx="5"/><rect x="32" y="2" width="28" height="60" rx="5" fill="{c}" fill-opacity=".6" stroke="{c}"/>'
 '<rect x="62" y="2" width="28" height="60" rx="5"/><rect x="92" y="2" width="28" height="60" rx="5"/><rect x="122" y="2" width="26" height="60" rx="5"/>'
 '<circle cx="46" cy="40" r="9" stroke="{c}"/><circle cx="46" cy="40" r="3.5" fill="{c}" stroke="none"/></g></svg>',
 # 3: portée
 '<svg viewBox="0 0 150 64" aria-hidden="true"><g fill="none" stroke="currentColor" stroke-width="1.5">'
 '<path d="M4 14h142M4 24h142M4 34h142M4 44h142M4 54h142" stroke-opacity=".55"/>'
 '<ellipse cx="40" cy="39" rx="7" ry="5" transform="rotate(-20 40 39)" fill="{c}" stroke="{c}"/><path d="M46 37V12" stroke="{c}"/>'
 '<ellipse cx="82" cy="29" rx="7" ry="5" transform="rotate(-20 82 29)"/><path d="M88 27V4"/>'
 '<ellipse cx="124" cy="24" rx="7" ry="5" transform="rotate(-20 124 24)"/><path d="M130 22V1"/></g></svg>',
]


def pth(lang, sub):
    """relativna putanja iz v2/<lang>/ do stranice podstranice u v1 (faq, support, privacy)."""
    up = '../' if lang == 'fr' else '../../'
    return up + (B.DIR[lang] + '/' if B.DIR[lang] else '') + sub + '/'


def v2rel(frm, to):
    """link između v2 početnih stranica (frm/to su 'fr','en','sr')."""
    if frm == to: return './'
    if frm == 'fr': return B.DIR[to] + '/'
    return '../' + (B.DIR[to] + '/' if to != 'fr' else '')


def page(lang):
    t, n = T[lang], N[lang]
    up = '../' if lang == 'fr' else '../../'      # do korena repoa
    css = 'v2.css' if lang == 'fr' else '../v2.css'
    a = up + 'assets/'
    sfx = 'fr' if lang in ('fr', 'sr') else 'en'   # sr koristi fr snimke (imena nota Do Re Mi)
    shot = lambda k, cls='': (f'<picture><source srcset="{a}shot-{sfx}-{k}.webp" type="image/webp">'
                              f'<img{cls} src="{a}shot-{sfx}-{k}.jpg" width="1100" height="506" alt="{E(t["shots"][{"01":0,"03":1,"05":2}[k]][2])}"')
    langs = ''.join(
        f'<a href="{v2rel(lang, l)}" hreflang="{B.HREFLANG[l]}" lang="{B.HREFLANG[l]}" title="{B.LANGNAME[l]}"'
        f'{" aria-current=\"true\"" if l == lang else ""}>{B.LABEL[l]}</a>' for l in B.LANGS)
    nav = ''.join(f'<a href="{pth(lang, s)}">{E(x)}</a>' for s, x in t['nav'])
    badge = (f'<a class="badge" href="{APP_URL}" aria-label="{E(n["badge_aria"])}">'
             f'<span class="b1">{E(n["badge"][0])}</span><span class="b2">{E(n["badge"][1])}</span></a>')
    trust = ''
    for i, ((h, p), ic) in enumerate(zip(n['trust'], ('ads', 'strangers', 'lock', 'data'))):
        trust += (f'<li style="--c:{KEY[[0, 4, 5, 3][i]]}"><svg viewBox="0 0 32 32" width="32" height="32" fill="none" stroke="currentColor" '
                  f'stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONS[ic]}</svg>'
                  f'<h3>{E(h)}</h3><p>{E(p)}</p></li>')
    how = ''.join(f'<li style="--c:{KEY[[0, 5, 4][i]]}"><div class="vis">{STEP_SVG[i].replace("{c}", KEY[[0, 5, 4][i]])}</div>'
                  f'<span class="num">{i + 1}</span><h3>{E(h)}</h3><p>{E(p)}</p></li>' for i, (h, p) in enumerate(n['how']))
    cards = ''
    for fi, sh, ci in CARDS:
        h, p = t['feat'][fi]
        img = (shot(sh) + ' loading="lazy"></picture>') if sh else ''
        cls = ' class="has-img"' if sh else ''
        cards += f'<li{cls} style="--c:{KEY[ci]}">{img}<div class="in"><h3>{E(h)}</h3><p>{E(p)}</p></div></li>'
    PER = {'fr': ('Par an', 'Par mois', 'par an', 'par mois', '7 jours d’essai gratuit', 'Sans engagement, résiliable chaque mois'),
           'en': ('Yearly', 'Monthly', 'per year', 'per month', '7 days free trial', 'No commitment, cancel any month'),
           'sr': ('Godišnje', 'Mesečno', 'godišnje', 'mesečno', '7 dana besplatno', 'Bez obaveze, otkazuje se svakog meseca')}[lang]
    AMT = (('27,99 €', '2,99 €'), ('34,99 €', '4,99 €'))
    plans = ''
    for (name, _, price, desc), ci, (yr, mo) in zip(t['plans'][1:], (2, 0), AMT):
        plans += (f'<div class="plan" style="--c:{KEY[ci]}"><h3>{E(name)}</h3>'
                  f'<div class="p yr">{yr} <small>{E(PER[2])}</small><span class="tag">{E(PER[4])}</span></div>'
                  f'<div class="p mo">{mo} <small>{E(PER[3])}</small><span class="tag">{E(PER[5])}</span></div>'
                  f'<p>{E(desc)}</p></div>')
    plans = (f'<input type="radio" name="per" id="per-y" class="per-in" checked>'
             f'<input type="radio" name="per" id="per-m" class="per-in">'
             f'<div class="per" role="group"><label for="per-y">{E(PER[0])}</label><label for="per-m">{E(PER[1])}</label></div>'
             f'<div class="plans">{plans}</div>')
    free = t['plans'][0]
    plan_free = f'<p class="free"><strong>{E(free[0])}, {E(free[1])}.</strong> {E(free[3])}</p>'
    respect = ''.join(f'<p>{E(x)}</p>' for x in t['respect'][1:])
    links = ''.join(f'<a href="{pth(lang, s)}">{E(x)}</a>' for s, x in t['more_links'])
    fnav = ''.join(f'<a href="{pth(lang, s)}">{E(x)}</a>' for s, x in t['foot_nav'])
    luna = (f'<picture><source srcset="{a}luna-hello.webp" type="image/webp"><img class="luna" src="{a}luna-hello.png" '
            f'width="431" height="480" alt="{E(t["luna_alt"])}"></picture>')
    device = ('<div class="device"><div class="frame">' + shot('01') + ' fetchpriority="high"></picture></div></div>')
    return f'''<!doctype html>
<html lang="{B.HREFLANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>{E(t['home_title'])}</title>
<meta name="description" content="{E(t['home_desc'])}">
<meta name="theme-color" content="#1d1240">
<link rel="icon" href="{a}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{a}favicon-32.png">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<link rel="preload" href="{up}v2/fonts/nunito-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{css}">
</head>
<body>
<a class="skip" href="#main">{E(t['skip'])}</a>
<div class="hero">
<header class="top wrap">
<a class="brand" href="./"><img src="{a}icon-192.png" width="32" height="32" alt="">Piano Luna</a>
<nav aria-label="{E(n['nav_aria'])}">{nav}</nav>
<div class="langs" role="group" aria-label="{E(t['other_langs'])}">{langs}</div>
</header>
<div class="wrap hero-in">
<div class="txt">
<div class="titlerow">{luna}<h1>{E(t['h1'])}</h1></div>
<p class="sub">{E(t['sub'])}</p>
<div class="cta">{badge}</div>
<p class="priceline">{t['priceline']}</p>
</div>
{device}
</div>
</div>
<main id="main">
<section class="sec trust"><div class="wrap"><h2>{E(n['trust_h'])}</h2><ul class="cols4">{trust}</ul></div></section>
<section class="sec how"><div class="wrap"><h2>{E(n['how_h'])}</h2><ol class="cols3">{how}</ol></div></section>
<section class="sec inside"><div class="wrap"><h2>{E(t['feat_h'])}</h2><ul class="cards">{cards}</ul></div></section>
<section class="sec price" id="prix"><div class="wrap"><h2>{E(t['price_h'])}</h2>
{plans}
{plan_free}
<p class="note">{t['price_note']}</p>
<p class="cancel"><strong>{E(t['cancel_b'])}.</strong> {E(t['cancel'])}</p>
<div class="cta cta-b">{badge}</div>
</div></section>
<section class="sec small"><div class="wrap">{respect}</div></section>
</main>
<footer class="site"><div class="wrap">
<nav aria-label="Piano Luna">{fnav}</nav>
<p>{E(t['legal'])}</p>
<p>{E(t['host'])} {E(t['nocookie'])}</p>
<p>© 2026 TopArtParis · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></footer>
</body>
</html>
'''


def main():
    for lang in B.LANGS:
        d = os.path.join(B.ROOT, 'v2', B.DIR[lang])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(lang))
    print('ok v2')


if __name__ == '__main__':
    main()
