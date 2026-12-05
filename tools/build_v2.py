#!/usr/bin/env python3
"""Pravi PREGLED sajta v2 u podfolderu v2/ (v2/, v2/en/, v2/sr/). Ne dira postojeće stranice ni sitemap.
Tekst, cene i pravni podaci dolaze iz tools/build.py (T). Pokretanje iz korena repoa: python3 tools/build_v2.py
"""
import html, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B

E = html.escape
T, APP_URL, EMAIL = B.T, B.APP_URL, B.EMAIL
KEY = B.KEYCOL  # Fa..Mi (7 boja)

# --- novi tekstovi (sve što se ne nalazi u build.py) ---
N = {
 'fr': dict(
  badge=('Télécharger dans', 'l’App Store'), badge_aria='Télécharger dans l’App Store',
  trust_h='Grandir en musique, en toute confiance.', trust_sub='Un environnement conçu pour apprendre sereinement.',
  trust=[('Sans publicité', 'Toute l’attention reste sur la musique.'), ('Un espace parents dédié', 'Gardez le contrôle des réglages.'), ('Sans compte', 'Pas de chat ni de messagerie.'), ('Même sans Internet', 'Apprenez où que vous soyez.')],
  how_h='De la première touche à la lecture des notes.', how_sub='Une méthode progressive, au rythme de votre enfant.',
  how=[('Observer', 'La touche à jouer s’allume.'), ('Jouer', 'Le doigt est indiqué. La note prend vie.'), ('Comprendre', 'L’aide disparaît progressivement, jusqu’à lire les notes.')],
  how_alt=['Le clavier : la touche Do est allumée', 'Le clavier : les doigts 5 et 3 sont indiqués, la note sonne', 'La portée en clé de sol, avec les notes à jouer'],
  sub_s='Pour iPhone et iPad. La touche à jouer s’allume : on appuie. Dès 4 ans avec un parent, et pour les adultes.',
  blocks=[('Apprendre', '20 leçons, la maison des notes et 24 niveaux de doigts : une touche à la fois.'), ('Jouer', '17 chansons à 5 niveaux, et 10 niveaux de constellations à allumer.'), ('À deux', 'Le duo en 10 niveaux : l’un joue, l’autre répète.')],
  free_s='Gratuit pour toujours : leçons 1 à 9, 4 chansons et les premiers niveaux de chaque activité.', trial_s='7 jours d’essai sur l’annuel, renouvellement automatique, résiliable à tout moment.', cancel_l='Comment résilier ?', fine='Ce site n’utilise ni cookies, ni outil de mesure d’audience. Piano Luna est une initiation ludique ; elle ne remplace pas un professeur de piano.',
  free_k='Gratuit', plan_trial='7 jours d’essai gratuit sur les formules annuelles',
  device_alt='Piano Luna sur un iPhone',
  nav_aria='Menu'),
 'en': dict(
  badge=('Download on the', 'App Store'), badge_aria='Download on the App Store',
  trust_h='Growing up with music, with peace of mind.', trust_sub='A space designed for calm learning.',
  trust=[('No ads', 'All the attention stays on the music.'), ('A dedicated parent area', 'Stay in control of the settings.'), ('No account', 'No chat, no messaging.'), ('Even offline', 'Learn wherever you are.')],
  how_h='From the first key to reading music.', how_sub='A step-by-step method, at your child’s pace.',
  how=[('Watch', 'The key to play lights up.'), ('Play', 'The finger is shown. The note comes alive.'), ('Understand', 'The help fades step by step, until your child reads the notes.')],
  how_alt=['The keyboard: the C key is lit', 'The keyboard: fingers 5 and 3 are shown, the note sounds', 'The treble clef staff with the notes to play'],
  sub_s='For iPhone and iPad. The key to play lights up: you press it. From age 4 with a parent, and for adults.',
  blocks=[('Learn', '20 lessons, the Note House and 24 finger levels: one key at a time.'), ('Play', '17 songs with 5 levels each, and 10 constellation levels to light up.'), ('Together', 'A 10-level duet: one plays, the other repeats.')],
  free_s='Free forever: lessons 1 to 9, 4 songs and the first levels of every activity.', trial_s='7-day trial on the annual plan, automatic renewal, cancel any time.', cancel_l='How to cancel?', fine='This website uses no cookies and no analytics. Piano Luna is a playful introduction; it does not replace a piano teacher.',
  free_k='Free', plan_trial='7 days free trial on the annual plans',
  device_alt='Piano Luna on an iPhone',
  nav_aria='Menu'),
 'sr': dict(
  badge=('Preuzmi u', 'App Store-u'), badge_aria='Preuzmi u App Store-u',
  trust_h='Rasti uz muziku, bez brige.', trust_sub='Okruženje napravljeno za mirno učenje.',
  trust=[('Bez reklama', 'Sva pažnja ostaje na muzici.'), ('Poseban roditeljski deo', 'Vi upravljate podešavanjima.'), ('Bez naloga', 'Bez četa i poruka.'), ('I bez interneta', 'Učite gde god da ste.')],
  how_h='Od prve dirke do čitanja nota.', how_sub='Postepena metoda, tempom vašeg deteta.',
  how=[('Posmatraj', 'Dirka koju treba svirati zasvetli.'), ('Sviraj', 'Prst je označen. Nota oživi.'), ('Razumi', 'Pomoć postepeno nestaje, dok dete ne počne da čita note.')],
  how_alt=['Klavijatura: dirka Do je upaljena', 'Klavijatura: prsti 5 i 3 su označeni, nota svira', 'Notni sistem sa ključem sol i notama za sviranje'],
  sub_s='Za iPhone i iPad. Dirka koju treba odsvirati zasvetli: pritisneš je. Od 4 godine uz roditelja i za odrasle.',
  blocks=[('Učenje', '20 lekcija, Kuća nota i 24 nivoa za prste: jedna po jedna dirka.'), ('Igra', '17 pesmica sa po 5 nivoa i 10 nivoa sazvežđa koja se pale.'), ('Udvoje', 'Duo sa 10 nivoa: jedan svira, drugi ponavlja.')],
  free_s='Besplatno zauvek: lekcije 1 do 9, 4 pesmice i prvi nivoi svake aktivnosti.', trial_s='7 dana probe na godišnjem paketu, automatsko obnavljanje, otkazivanje bilo kada.', cancel_l='Kako otkazati?', fine='Ovaj sajt ne koristi kolačiće ni analitiku. Piano Luna je zabavan uvod u sviranje; ne zamenjuje učitelja klavira.',
  free_k='Besplatno', plan_trial='7 dana besplatno na godišnjim paketima',
  device_alt='Piano Luna na iPhone-u',
  nav_aria='Meni'),
}
# kartice "Šta je unutra": indeksi u T[lang]['feat'] i snimak ekrana (None = bez slike)
# feat redosled: 0 Kuća nota, 1 Lekcije, 2 Pesme, 3 Sazvežđa, 4 Prsti, 5 Duo
_OLD = [(1, '03', 4), (2, None, 5), (0, None, 1), (4, None, 6), (3, None, 2), (5, '05', 0)]  # (feat idx, shot, boja)

# Ikonice: 48x48, stroke 1.75, zaobljeni potezi. Telo u boji ink (currentColor), jedan tanak akcenat u boji dirke ({a}).
ICONS = [
 # bez reklama: baner sa precrtanom linijom
 ('<rect x="6" y="12" width="36" height="24" rx="5"/><path d="M13 21h10M13 27h16"/><path d="M10 40L38 8" stroke="#fff" stroke-width="5"/><path d="M10 40L38 8" stroke="{a}"/>', KEY[4]),
 # roditeljski deo: tri klizača
 ('<path d="M8 14h32M8 24h32M8 34h32"/><circle cx="17" cy="14" r="3.5" fill="#fffdf8"/><circle cx="31" cy="24" r="3.5" fill="#fffdf8" stroke="{a}"/><circle cx="21" cy="34" r="3.5" fill="#fffdf8"/>', KEY[1]),
 # bez naloga: čovečuljak u krugu, precrtan sa procepom (iOS stil)
 ('<circle cx="24" cy="24" r="17"/><circle cx="24" cy="20" r="5.2"/><path d="M14.5 35.5c1.8-4.6 5.2-6.8 9.5-6.8s7.7 2.2 9.5 6.8"/><path d="M12.5 35.5L35.5 12.5" stroke="#fff" stroke-width="5"/><path d="M12.5 35.5L35.5 12.5" stroke="{a}"/>', KEY[2]),
 # bez interneta: lukovi mreže sa tačkom i precrtanom linijom
 ('<path d="M7 20c9.5-8.5 24.5-8.5 34 0M13 27c6-5.2 16-5.2 22 0M19 34c3-2.4 7-2.4 10 0"/><circle cx="24" cy="40" r="1.6" fill="currentColor"/><path d="M9 41L39 7" stroke="#fff" stroke-width="5"/><path d="M9 41L39 7" stroke="{a}"/>', KEY[0]),
]

STEP_IMG = ['step-1', 'step-2', 'step-3']  # v2/img/<ime>-<fr|en>.webp/.jpg (isečci pravih snimaka)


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
    trust = ''.join(
        f'<li><svg viewBox="0 0 48 48" width="44" height="44" fill="none" stroke="currentColor" '
        f'stroke-width="1.75" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body.replace("{a}", col)}</svg>'
        f'<h3>{E(h)}</h3><p>{E(d)}</p></li>' for (h, d), (body, col) in zip(n['trust'], ICONS))
    sl = 'en' if lang == 'en' else 'fr'   # sr koristi fr snimke (Do Re Mi)
    how = ''.join(
        f'<li><span class="num" aria-hidden="true">0{i + 1}</span>'
        f'<picture><source srcset="{up}v2/img/{STEP_IMG[i]}-{sl}.webp" type="image/webp">'
        f'<img src="{up}v2/img/{STEP_IMG[i]}-{sl}.jpg" width="880" height="660" loading="lazy" alt="{E(n["how_alt"][i])}"></picture>'
        f'<h3>{E(h)}</h3><p>{E(p)}</p></li>' for i, (h, p) in enumerate(n['how']))
    # tri bloka: (snimak ili None, indeks alt teksta u t['shots'])
    cards = ''
    for (h, p), (sh, ai) in zip(n['blocks'], (('03', 1), (None, 0), ('05', 2))):
        img = (shot(sh) + ' loading="lazy"></picture>') if sh else ''
        cards += (f'<li class="{"has-img" if sh else "no-img"}">{img}<div class="in"><h3>{E(h)}</h3><p>{E(p)}</p></div></li>')
    # cene: sve se računa u kodu (godišnje/12 na 2 decimale; ušteda zaokružena NADOLE na ceo procenat)
    PLAN_EUR = ((27.99, 2.99), (34.99, 4.99))
    def eur(x):
        v = f'{x:.2f}'
        return f'€{v}' if lang == 'en' else v.replace('.', ',') + ' €'
    PER = {'fr': dict(y='Par an', m='Par mois', mo='/ mois', billed='{p} facturés une fois par an', save='−{s} % par rapport au mensuel',
                      trial='7 jours d’essai gratuit', nocommit='Sans engagement', best='Le plus complet'),
           'en': dict(y='Yearly', m='Monthly', mo='/ mo', billed='{p} billed once a year', save='−{s} % compared with monthly',
                      trial='7 days free trial', nocommit='No commitment', best='Most complete'),
           'sr': dict(y='Godišnje', m='Mesečno', mo='/ mes.', billed='{p} naplaćuje se jednom godišnje', save='−{s} % u odnosu na mesečno',
                      trial='7 dana besplatno', nocommit='Bez obaveze', best='Najpotpuniji')}[lang]
    plans = ''
    saves = []
    for i, ((name, _, price, desc), (yr, mo)) in enumerate(zip(t['plans'][1:], PLAN_EUR)):
        sv = math.floor((1 - yr / (mo * 12)) * 100)
        saves.append(sv)
        best = i == 1
        plans += (f'<div class="plan{" best" if best else ""}">' + (f'<span class="ribbon">{E(PER["best"])}</span>' if best else '') +
                  f'<h3>{E(name)}</h3>'
                  f'<div class="yr"><div class="p">{eur(round(yr / 12, 2))} <small>{E(PER["mo"])}</small>'
                  f'<span class="save">{E(PER["save"].format(s=sv))}</span></div>'
                  f'<span class="tag">{E(PER["billed"].format(p=eur(yr)))} · {E(PER["trial"])}</span></div>'
                  f'<div class="mo"><div class="p">{eur(mo)} <small>{E(PER["mo"])}</small></div>'
                  f'<span class="tag">{E(PER["nocommit"])}</span></div>'
                  f'<p>{E(desc)}</p></div>')
    plans = (f'<input type="radio" name="per" id="per-y" class="per-in" checked>'
             f'<input type="radio" name="per" id="per-m" class="per-in">'
             f'<div class="per" role="group"><label for="per-y">{E(PER["y"])} <em>−{max(saves)} %</em></label><label for="per-m">{E(PER["m"])}</label></div>'
             f'<div class="plans">{plans}</div>')
    print(lang, 'ušteda', saves, [round(y / 12, 2) for y, _ in PLAN_EUR])
    plan_free = f'<p class="free">{E(n["free_s"])}</p>'
    trial = f'<p class="note">{E(n["trial_s"])} <a href="{pth(lang, "faq")}#subscription">{E(n["cancel_l"])}</a></p>'
    fine = f'<p>{E(n["fine"])}</p>'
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
<p class="sub">{E(n['sub_s'])}</p>
<div class="cta">{badge}</div>
<p class="priceline">{t['priceline']}</p>
</div>
{device}
</div>
</div>
<main id="main">
<section class="sec trust"><div class="wrap"><h2>{E(n['trust_h'])}</h2><p class="lead">{E(n['trust_sub'])}</p><ul class="cols4">{trust}</ul></div></section>
<section class="sec how"><div class="wrap"><h2>{E(n['how_h'])}</h2><p class="lead">{E(n['how_sub'])}</p><ol class="cols3">{how}</ol></div></section>
<section class="sec inside"><div class="wrap"><h2>{E(t['feat_h'])}</h2><ul class="cards">{cards}</ul></div></section>
<section class="sec price" id="prix"><div class="wrap"><h2>{E(t['price_h'])}</h2>
{plans}
{plan_free}
{trial}
<div class="cta cta-b">{badge}</div>
</div></section>
<section class="sec small"><div class="wrap">{fine}</div></section>
</main>
<footer class="site"><div class="wrap">
<nav aria-label="Piano Luna">{fnav}</nav>
<p>{E(t['legal'])}</p>
<p>{E(t['host'])}</p>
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
