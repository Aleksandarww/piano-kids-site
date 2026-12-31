#!/usr/bin/env python3
"""Pravi PREGLED sajta v2 u podfolderu v2/ (v2/, v2/en/, v2/sr/). Ne dira postojeće stranice ni sitemap.
Tekst, cene i pravni podaci dolaze iz tools/build.py (T). Pokretanje iz korena repoa: python3 tools/build_v2.py
"""
import html, json, math, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build as B
import v2_guides as G

# ====== JEDNA PROMENLJIVA ZA ADRESU SAJTA: zameniti ovde kad domen pianoluna.app bude kupljen ======
BASE_URL = 'https://pianoluna.app'
# v2 je pregled: dok vlasnik ne kaže "objavi", stranice imaju noindex. Pri objavi: NOINDEX = False i ponovo pokrenuti.
NOINDEX = True
DATE = '2026-12-05'

E = html.escape
T, APP_URL, EMAIL = B.T, B.APP_URL, B.EMAIL

# Google Play: ostaje None dok Android verzija nije JAVNA (plan 4.6). Kad bude, upisati adresu stranice
# i ponovo pokrenuti oba generatora; dugme se tada pojavi pored App Store dugmeta. Nema „uskoro“.
PLAY_URL = None
PLAY_BADGE = {'fr': ('Disponible sur', 'Google Play'), 'en': ('Get it on', 'Google Play'), 'sr': ('Preuzmi na', 'Google Play')}


def play_badge(lang):
    if not PLAY_URL:
        return ''
    a, b = PLAY_BADGE[lang]
    return (f'<a class="badge" href="{PLAY_URL}" aria-label="{a} {b}">'
            f'<span class="b1">{a}</span><span class="b2">{b}</span></a>')
KEY = B.KEYCOL  # Fa..Mi (7 boja)

# --- novi tekstovi (sve što se ne nalazi u build.py) ---
N = {
 'fr': dict(
  badge=('Télécharger dans', 'l’App Store'), badge_aria='Télécharger dans l’App Store',
  trust_h='Grandir en musique, en toute confiance.', trust_sub='Un environnement conçu pour apprendre sereinement.',
  trust=[('Sans publicité', 'Toute l’attention reste sur la musique.'), ('Un espace parents dédié', 'Gardez le contrôle des réglages.'), ('Sans compte', 'Pas de chat ni de messagerie.'), ('Même sans Internet', 'Apprenez où que vous soyez.')],
  how_h='De la première touche à la lecture des notes.', how_sub='Une méthode progressive, au rythme de votre enfant.',
  how=[('Observer', 'La touche à jouer s’allume.'), ('Jouer', 'Le doigt est indiqué. La note prend vie.'), ('Comprendre', 'L’aide disparaît progressivement, jusqu’à lire les notes.')],
  how_alt=['Le clavier : la touche Do est allumée', 'Le clavier : les doigts 5 et 3 sont indiqués, la note sonne', 'La portée en clé de sol : les notes à lire, sans leur nom'],
  sub_s='Pour iPhone et iPad. La touche à jouer s’allume : on appuie. Dès 4 ans avec un parent, et pour les adultes.',
  blocks=[('Apprendre', '20 leçons, la maison des notes et 24 niveaux de doigts : une touche à la fois.'), ('Jouer', '17 chansons à 5 niveaux, et 10 niveaux de constellations à allumer.'), ('À deux', 'Le duo en 10 niveaux : l’un joue, l’autre répète.'), ('Avec votre piano numérique', 'Reliez un piano compatible Bluetooth MIDI : vous jouez sur ses touches et l’application suit vos notes. Jusqu’à 5 profils.')],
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
  blocks=[('Learn', '20 lessons, the Note House and 24 finger levels: one key at a time.'), ('Play', '17 songs with 5 levels each, and 10 constellation levels to light up.'), ('Together', 'A 10-level duet: one plays, the other repeats.'), ('With your digital piano', 'Connect a Bluetooth MIDI piano: play its keys and the app follows your notes. Up to 5 profiles.')],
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
  blocks=[('Učenje', '20 lekcija, Kuća nota i 24 nivoa za prste: jedna po jedna dirka.'), ('Igra', '15 pesmica sa po 5 nivoa i 10 nivoa sazvežđa koja se pale.'), ('Udvoje', 'Duo sa 10 nivoa: jedan svira, drugi ponavlja.'), ('Uz vaš digitalni klavir', 'Povežite klavir koji podržava Bluetooth MIDI: svirate na njegovim dirkama, a aplikacija prati note. Do 5 profila.')],
  free_s='Besplatno zauvek: lekcije 1 do 9, 4 pesmice i prvi nivoi svake aktivnosti.', trial_s='7 dana probe na godišnjem paketu, automatsko obnavljanje, otkazivanje bilo kada.', cancel_l='Kako otkazati?', fine='Ovaj sajt ne koristi kolačiće ni analitiku. Piano Luna je zabavan uvod u sviranje; ne zamenjuje učitelja klavira.',
  free_k='Besplatno', plan_trial='7 dana besplatno na godišnjim paketima',
  device_alt='Piano Luna na iPhone-u',
  nav_aria='Meni'),
}

# ---- v2.4: SEO tekstovi (about rečenica, meta, FAQ, besplatno)
ABOUT = {
 'fr': 'Piano Luna est une application pour apprendre le piano sur iPhone et iPad, dès 4 ans avec un parent, et pour les adultes débutants. Leçons progressives, chansons et jeux musicaux ; sans publicité, sans compte, même sans Internet.',
 'en': 'Piano Luna is an app for learning piano on iPhone and iPad, from age 4 with a parent, and for adult beginners. Progressive lessons, songs and music games; no ads, no account, even without internet.',
 'sr': 'Piano Luna je aplikacija za učenje klavira na iPhone-u i iPad-u, od 4 godine uz roditelja, i za odrasle početnike. Postepene lekcije, pesmice i muzičke igre; bez reklama, bez naloga, čak i bez interneta.',
}
SEO = {
 'fr': dict(title='Piano Luna : apprendre le piano sur iPhone et iPad',
            desc='Piano Luna : apprendre le piano sur iPhone et iPad, dès 4 ans avec un parent et pour les adultes débutants. Gratuit pour commencer, sans publicité, sans compte.',
            free_h='Gratuit pour commencer', free_p='Sans payer, pour toujours :', faq_h='Questions fréquentes', faq_all='Toutes les questions', guides='Guides'),
 'en': dict(title='Piano Luna: learn piano on iPhone and iPad',
            desc='Piano Luna: learn piano on iPhone and iPad, from age 4 with a parent and for adult beginners. Free to start, no ads, no account, works offline.',
            free_h='Free to start', free_p='Without paying, forever:', faq_h='Frequently asked questions', faq_all='All questions', guides='Guides (in French)'),
 'sr': dict(title='Piano Luna: uči klavir na iPhone-u i iPad-u',
            desc='Piano Luna: uči klavir na iPhone-u i iPad-u, od 4 godine uz roditelja i za odrasle početnike. Besplatno za početak, bez reklama i naloga, radi bez interneta.',
            free_h='Besplatno za početak', free_p='Bez plaćanja, zauvek:', faq_h='Česta pitanja', faq_all='Sva pitanja', guides='Vodiči (na francuskom)'),
}
# FAQ: (pitanje, odgovor, slug vodiča za link — samo FR, oznaka linka)
FAQ = {
 'fr': [
  ('À partir de quel âge peut-on utiliser Piano Luna ?', 'Dès 4 ans, avec un parent. Piano Luna s’adresse aussi aux adultes débutants : la progression est la même, de la touche qui s’allume jusqu’à la lecture des notes.', 'piano-enfant-4-ans', 'Commencer à 4 ans'),
  ('Piano Luna est-elle gratuite ?', 'On peut commencer gratuitement : leçons 1 à 9, 4 chansons, jeu niveaux 1 à 3, doigts de la main droite, duo niveaux 1 à 3, Ma mélodie niveau 1 et maison des notes chapitres 1 et 2. Cette partie reste gratuite. Un abonnement facultatif ouvre le reste.', 'application-piano-gratuite', 'Ce qui est gratuit'),
  ('L’application contient-elle de la publicité ?', 'Non. Piano Luna ne contient aucune publicité ni outil de suivi.', 'application-piano-sans-publicite', 'Sans publicité, sans compte'),
  ('Faut-il créer un compte ?', 'Non. Il n’y a ni inscription ni connexion. Seul l’achat d’un abonnement passe par l’App Store d’Apple.', None, None),
  ('Fonctionne-t-elle sans Internet ?', 'Oui. Tout le contenu est inclus dans l’application, qui fonctionne en mode avion. Seul l’achat ou la restauration d’un abonnement demande une connexion.', None, None),
  ('Peut-on jouer à deux, parent et enfant ?', 'Oui. Le duo « Écho à deux » compte 10 niveaux : l’un joue une courte phrase, l’autre la répète, puis on change les rôles. Les niveaux 1 à 3 sont gratuits.', 'piano-parent-enfant', 'Jouer à deux'),
  ('Combien coûte l’abonnement ?', '« L’essentiel » : 27,90 € par an ou 4,99 € par mois. « Tout le piano » : 34,90 € par an ou 5,99 € par mois. 7 jours d’essai gratuit sur les formules annuelles, renouvellement automatique, résiliable à tout moment. Prix pour la France ; l’App Store affiche le prix dans votre devise.', None, None),
 ],
 'en': [
  ('How old do you have to be to use Piano Luna?', 'From age 4, with a parent. Piano Luna is also for adult beginners: the path is the same, from the key that lights up to reading the notes.', None, None),
  ('Is Piano Luna free?', 'You can start for free: lessons 1 to 9, 4 songs, game levels 1 to 3, right-hand fingers, duet levels 1 to 3, My melody level 1 and Note House chapters 1 and 2. This part stays free. An optional subscription opens the rest.', None, None),
  ('Does the app contain ads?', 'No. Piano Luna has no ads and no tracking tools.', None, None),
  ('Do I need to create an account?', 'No. There is no sign-up and no login. Only buying a subscription goes through Apple’s App Store.', None, None),
  ('Does it work without internet?', 'Yes. All the content is inside the app, which works in airplane mode. Only buying or restoring a subscription needs a connection.', None, None),
  ('Can a parent and a child play together?', 'Yes. The “Echo for two” duet has 10 levels: one plays a short phrase, the other repeats it, then you swap roles. Levels 1 to 3 are free.', None, None),
  ('How much does the subscription cost?', '“The essentials”: €27.90 a year or €4.99 a month. “The whole piano”: €34.90 a year or €5.99 a month. 7 days free trial on the annual plans, automatic renewal, cancel at any time. Prices for France; the App Store shows the price in your currency.', None, None),
 ],
 'sr': [
  ('Od koliko godina se može koristiti Piano Luna?', 'Od 4 godine, uz roditelja. Piano Luna je i za odrasle početnike: put je isti, od dirke koja zasvetli do čitanja nota.', None, None),
  ('Da li je Piano Luna besplatna?', 'Može se početi besplatno: lekcije 1 do 9, 4 pesmice, igra nivoi 1 do 3, prsti desne ruke, duo nivoi 1 do 3, Moja melodija nivo 1 i Kuća nota poglavlja 1 i 2. Taj deo ostaje besplatan. Neobavezna pretplata otvara ostatak.', None, None),
  ('Da li aplikacija ima reklame?', 'Ne. Piano Luna nema reklame ni alate za praćenje.', None, None),
  ('Da li treba napraviti nalog?', 'Ne. Nema registracije ni prijave. Samo kupovina pretplate ide preko Apple App Store-a.', None, None),
  ('Radi li bez interneta?', 'Da. Sav sadržaj je u aplikaciji, koja radi i u režimu rada u avionu. Samo kupovina ili vraćanje pretplate traži vezu.', None, None),
  ('Može li se svirati udvoje, roditelj i dete?', 'Da. Duo „Eho za dvoje“ ima 10 nivoa: jedan svira kratku frazu, drugi je ponovi, pa zamene uloge. Nivoi 1 do 3 su besplatni.', None, None),
  ('Koliko košta pretplata?', '„Osnovno“: 27,90 € godišnje ili 4,99 € mesečno. „Ceo klavir“: 34,90 € godišnje ili 5,99 € mesečno. 7 dana besplatne probe na godišnjim paketima, automatsko obnavljanje, otkazivanje bilo kada. Cene važe za Francusku; App Store prikazuje cenu u vašoj valuti.', None, None),
 ],
}

ORG = {'@type': 'Organization', '@id': BASE_URL + '/#organization', 'name': 'Piano Luna',
       'email': B.EMAIL, 'address': {'@type': 'PostalAddress', 'addressCountry': 'FR'}}


def canon(lang):
    d = B.DIR[lang]
    return BASE_URL + '/' + (d + '/' if d else '')


def ld(obj):
    s = json.dumps(obj, ensure_ascii=False)
    json.loads(s)  # provera
    return '<script type="application/ld+json">' + s.replace('</', '<\\/') + '</script>\n'


TRIAL = {'fr': ('7 jours gratuits', 'avec l’abonnement annuel, résiliable à tout moment'),
         'en': ('7 days free', 'with the yearly plan, cancel anytime'),
         'sr': ('7 dana besplatno', 'uz godišnju pretplatu, otkaži kad hoćeš')}


def trial_line(lang, cls=''):
    b, s = TRIAL[lang]
    return f'<p class="trial{cls}"><strong>{E(b)}</strong> <span>{E(s)}</span></p>'


def robots():
    return '<meta name="robots" content="noindex, nofollow">\n' if NOINDEX else '<meta name="robots" content="index, follow, max-image-preview:large">\n'


def og_block(title, desc, url, locale, alt, typ='website'):
    return (f'<meta property="og:type" content="{typ}">\n<meta property="og:site_name" content="Piano Luna">\n'
            f'<meta property="og:title" content="{E(title)}">\n<meta property="og:description" content="{E(desc)}">\n'
            f'<meta property="og:url" content="{url}">\n<meta property="og:locale" content="{locale}">\n'
            f'<meta property="og:image" content="{BASE_URL}/assets/og.jpg">\n<meta property="og:image:width" content="1200">\n<meta property="og:image:height" content="630">\n'
            f'<meta property="og:image:alt" content="{E(alt)}">\n<meta name="twitter:card" content="summary_large_image">\n'
            f'<meta name="twitter:title" content="{E(title)}">\n<meta name="twitter:description" content="{E(desc)}">\n<meta name="twitter:image" content="{BASE_URL}/assets/og.jpg">\n')


OG_ALT = 'Luna, la lune du piano, au-dessus d’un clavier / Luna above a piano keyboard'


def home_jsonld(lang):
    names = {'fr': ('Gratuit', 'L’essentiel (annuel)', 'L’essentiel (mensuel)', 'Tout le piano (annuel)', 'Tout le piano (mensuel)'),
             'en': ('Free', 'The essentials (yearly)', 'The essentials (monthly)', 'The whole piano (yearly)', 'The whole piano (monthly)'),
             'sr': ('Besplatno', 'Osnovno (godišnje)', 'Osnovno (mesečno)', 'Ceo klavir (godišnje)', 'Ceo klavir (mesečno)')}[lang]
    offers = [{'@type': 'Offer', 'name': names[0], 'price': '0', 'priceCurrency': 'EUR', 'url': APP_URL}]
    for nm, pr in zip(names[1:], [('27.90', 'P1Y', 'ANN'), ('4.99', 'P1M', 'MON'), ('34.90', 'P1Y', 'ANN'), ('5.99', 'P1M', 'MON')]):
        offers.append({'@type': 'Offer', 'name': nm, 'price': pr[0], 'priceCurrency': 'EUR', 'url': APP_URL,
                       'priceSpecification': {'@type': 'UnitPriceSpecification', 'price': pr[0], 'priceCurrency': 'EUR', 'billingDuration': pr[1], 'unitCode': pr[2]}})
    app = {'@context': 'https://schema.org', '@type': 'MobileApplication', 'name': 'Piano Luna',
           'description': ABOUT[lang], 'url': canon(lang), 'installUrl': APP_URL, 'downloadUrl': APP_URL, 'sameAs': [APP_URL],
           'operatingSystem': 'iOS', 'applicationCategory': 'EducationalApplication',
           'inLanguage': ['fr', 'en', 'sr-Latn'], 'image': BASE_URL + '/assets/og.jpg',
           'audience': [{'@type': 'PeopleAudience', 'suggestedMinAge': 4, 'audienceType': {'fr': 'Enfants dès 4 ans avec un parent', 'en': 'Children from age 4 with a parent', 'sr': 'Deca od 4 godine uz roditelja'}[lang]},
                        {'@type': 'Audience', 'audienceType': {'fr': 'Adultes débutants', 'en': 'Adult beginners', 'sr': 'Odrasli početnici'}[lang]}],
           'offers': offers, 'publisher': ORG}
    org = dict(ORG, **{'@context': 'https://schema.org'})
    faq = {'@context': 'https://schema.org', '@type': 'FAQPage', 'inLanguage': B.HREFLANG[lang],
           'mainEntity': [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a, _, _ in FAQ[lang]]}
    return ld(app) + ld(org) + ld(faq)


def guides_nav(prefix, lang='fr'):
    sc = SEO[lang]
    links = ''.join(f'<a href="{prefix}{g["slug"]}/" hreflang="fr" lang="fr">{E(g["short"])}</a>' for g in G.GUIDES)
    return f'<nav class="guides" aria-label="{E(sc["guides"])}"><b>{E(sc["guides"])}</b>{links}</nav>'


def guide_page(g):
    fr = N['fr']
    a = '../../assets/'
    url = f'{BASE_URL}/{g["slug"]}/'
    free_html = f'Gratuit pour commencer : {E(G.FREE)}.'

    def render(items):
        out = ''
        for x in items:
            if x == 'FREE':
                out += free_html
            elif x.startswith('LINK:'):
                sl = x[5:]
                tgt = next(h for h in G.GUIDES if h['slug'] == sl)
                out += f'<a href="../{sl}/">{E(tgt["short"])}</a>'
            elif x.startswith('LINKV1:'):
                path, label = x[7:].split('|')
                out += f'<a href="../../{path}">{E(label)}</a>'
            else:
                out += E(x)
        return out
    secs = ''.join(f'<section><h2>{E(h)}</h2><p>{render(ps)}</p></section>' for h, ps in g['secs'])
    w, h = g['size']
    bn = '../../' + g['img']
    fig = (f'<figure><picture><source srcset="{bn}.webp" type="image/webp"><img src="{bn}.jpg" width="{w}" height="{h}" alt="{E(g["alt"])}" loading="lazy"></picture>'
           f'<figcaption>{E(g["cap"])}</figcaption></figure>')
    rel = ''.join(f'<li><a href="../{x["slug"]}/">{E(x["short"])}</a></li>' for x in G.GUIDES if x['slug'] != g['slug'])
    badge = (f'<a class="badge" href="{APP_URL}" aria-label="{E(fr["badge_aria"])}"><span class="b1">{E(fr["badge"][0])}</span><span class="b2">{E(fr["badge"][1])}</span></a>')
    t = T['fr']
    fnav = ''.join(f'<a href="../../{s}/">{E(x)}</a>' for s, x in t['foot_nav'])
    nav = ''.join(f'<a href="../../{s}/">{E(x)}</a>' for s, x in t['nav'])
    art = {'@context': 'https://schema.org', '@type': 'Article', 'headline': g['h1'], 'description': g['desc'], 'inLanguage': 'fr',
           'datePublished': DATE, 'dateModified': DATE, 'mainEntityOfPage': url, 'image': BASE_URL + '/assets/og.jpg',
           'author': ORG, 'publisher': ORG}
    crumbs = {'@context': 'https://schema.org', '@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': 1, 'name': 'Piano Luna', 'item': canon('fr')},
        {'@type': 'ListItem', 'position': 2, 'name': g['short'], 'item': url}]}
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots()}<title>{E(g['title'])}</title>
<meta name="description" content="{E(g['desc'])}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1d1240">
{og_block(g['title'], g['desc'], url, 'fr_FR', OG_ALT, 'article')}<link rel="icon" href="{a}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{a}favicon-32.png">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<link rel="preload" href="../fonts/nunito-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="../v2.css">
{ld(art)}{ld(crumbs)}</head>
<body>
<a class="skip" href="#main">{E(t['skip'])}</a>
<div class="hero mini">
<header class="top wrap">
<a class="brand" href="../"><img src="{a}icon-192.png" width="32" height="32" alt="">Piano Luna</a>
<nav aria-label="Menu">{nav}</nav>
</header>
<div class="wrap"><p class="crumb"><a href="../">Piano Luna</a> &rsaquo; Guides</p><h1>{E(g['h1'])}</h1><p class="sub">{E(g['lead'])}</p></div>
</div>
<main id="main" class="wrap article">
{fig}
{secs}
<aside class="about-box"><p>{E(ABOUT['fr'])}</p><div class="cta">{badge}{play_badge('fr')}</div>
<p class="priceline2"><strong>Gratuit pour commencer</strong> : {E(G.FREE)}. Abonnement facultatif.</p></aside>
<section class="related"><h2>À lire aussi</h2><ul>{rel}</ul><p><a href="../">Piano Luna : présentation</a> · <a href="../../faq/">Questions fréquentes</a></p></section>
</main>
<footer class="site"><div class="wrap">
{guides_nav('../')}
<nav aria-label="Piano Luna">{fnav}</nav>
<p>{E(t['legal'])}</p>
<p>{E(t['host'])}</p>
<p>© 2026 Piano Luna · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></footer>
</body>
</html>
'''


def llms():
    pl = lambda s: f'{BASE_URL}/{s}/'
    L = ['# Piano Luna', '', '> ' + ABOUT['fr'], '', '## En bref', '',
         '- Plateforme : iPhone et iPad (iOS). App Store : ' + APP_URL,
         '- Public : enfants dès 4 ans avec un parent ; adultes débutants.',
         '- Langues de l’application : français, anglais, serbe.',
         '- Contenu : 20 leçons ; 17 chansons à 5 niveaux ; jeu de constellations en 10 niveaux ; 24 niveaux de doigts ; duo « Écho à deux » en 10 niveaux ; la maison des notes ; Ma mélodie.',
         '- Sans publicité, sans compte, jusqu’à 5 profils ; se connecte à un piano numérique Bluetooth MIDI ; statistiques d’utilisation seulement avec votre accord ; fonctionne sans Internet (seul l’achat d’un abonnement demande une connexion).', '',
         '## Prix', '', '- Gratuit pour commencer : ' + G.FREE + '.',
         '- L’essentiel : 27,90 € par an ou 4,99 € par mois.',
         '- Tout le piano : 34,90 € par an ou 5,99 € par mois.',
         '- 7 jours d’essai gratuit sur les formules annuelles ; renouvellement automatique ; résiliable à tout moment (prix pour la France).', '',
         '## Pages', '',
         f'- [Accueil (français)]({BASE_URL}/) · [English]({BASE_URL}/en/) · [Srpski]({BASE_URL}/sr/)',
         f'- [Questions fréquentes]({BASE_URL}/faq/)', f'- [Confidentialité et mentions légales]({BASE_URL}/privacy/)', f'- [Assistance]({BASE_URL}/support/)', '',
         '## Guides', '']
    L += [f'- [{x["short"]}]({pl(x["slug"])}) : {x["desc"]}' for x in G.GUIDES]
    L += ['', '## Contact', '', f'- Assistance : {B.EMAIL} ({BASE_URL}/support/)',
          '- Éditeur : Piano Luna, France.', '',
          'Piano Luna est une initiation ludique ; elle ne remplace pas un professeur de piano.', '']
    return '\n'.join(L)


def sitemap():
    urls = []
    u = lambda l, slug: BASE_URL + B.canon(l, slug)[len(B.BASE):]
    for slug in B.SLUGS:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{B.HREFLANG[l]}" href="{u(l, slug)}"/>' for l in B.LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{u("fr", slug)}"/>'
        for l in B.LANGS:
            urls.append(f'<url><loc>{u(l, slug)}</loc>{alts}</url>')
    urls += [f'<url><loc>{BASE_URL}/{x["slug"]}/</loc></url>' for x in G.GUIDES]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + '\n'.join(urls) + '\n</urlset>\n')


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
    for (h, p), (sh, ai) in zip(n['blocks'], (('03', 1), (None, 0), ('05', 2), (None, 0))):
        img = (shot(sh) + ' loading="lazy"></picture>') if sh else ''
        cards += (f'<li class="{"has-img" if sh else "no-img"}">{img}<div class="in"><h3>{E(h)}</h3><p>{E(p)}</p></div></li>')
    # cene: sve se računa u kodu (godišnje/12 na 2 decimale; ušteda zaokružena NADOLE na ceo procenat)
    PLAN_EUR = ((27.90, 4.99), (34.90, 5.99))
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
                  f'<div class="yr"><div class="p">{eur(int(yr * 100 / 12 + 0.5) / 100)} <small>{E(PER["mo"])}</small>'
                  f'<span class="save">{E(PER["save"].format(s=sv))}</span></div>'
                  f'<span class="tag">{E(PER["billed"].format(p=eur(yr)))} · {E(PER["trial"])}</span></div>'
                  f'<div class="mo"><div class="p">{eur(mo)} <small>{E(PER["mo"])}</small></div>'
                  f'<span class="tag">{E(PER["nocommit"])}</span></div>'
                  f'<p>{E(desc)}</p></div>')
    plans = (f'<input type="radio" name="per" id="per-y" class="per-in" checked>'
             f'<input type="radio" name="per" id="per-m" class="per-in">'
             f'<div class="per" role="group"><label for="per-y">{E(PER["y"])} <em>−{min(saves)} %</em></label><label for="per-m">{E(PER["m"])}</label></div>'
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
    hreflangs = ''.join(f'<link rel="alternate" hreflang="{B.HREFLANG[l]}" href="{canon(l)}">\n' for l in B.LANGS) + f'<link rel="alternate" hreflang="x-default" href="{canon("fr")}">\n'
    sc = SEO[lang]
    gp = '' if lang == 'fr' else '../'
    def faq_item(q, a, sl, lab):
        link = f' <a href="{gp}{sl}/">{E(lab)}</a>' if (sl and lang == 'fr') else ''
        return f'<details><summary>{E(q)}</summary><p>{E(a)}{link}</p></details>'
    faq_html = (f'<section class="sec faq" id="faq"><div class="wrap"><h2>{E(sc["faq_h"])}</h2>'
                + ''.join(faq_item(*x) for x in FAQ[lang]) + f'<p class="all"><a href="{pth(lang, "faq")}">{E(sc["faq_all"])}</a></p></div></section>')
    about_html = f'<section class="sec about"><div class="wrap"><p>{E(ABOUT[lang])}</p></div></section>'
    free_box = f'<div class="freebox"><h3>{E(sc["free_h"])}</h3><p>{E(sc["free_p"])} {E(T[lang]["plans"][0][3])}</p></div>'
    guides_html = guides_nav(gp, lang)
    return f'''<!doctype html>
<html lang="{B.HREFLANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{robots()}<title>{E(SEO[lang]['title'])}</title>
<meta name="description" content="{E(SEO[lang]['desc'])}">
<link rel="canonical" href="{canon(lang)}">
{hreflangs}<meta name="theme-color" content="#1d1240">
<meta name="apple-itunes-app" content="app-id={B.APP_ID}">
{og_block(SEO[lang]['title'], SEO[lang]['desc'], canon(lang), B.LOCALE[lang], OG_ALT)}<link rel="icon" href="{a}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{a}favicon-32.png">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<link rel="preload" href="{up}v2/fonts/nunito-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{css}">
{home_jsonld(lang)}</head>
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
<div class="cta">{badge}{play_badge(lang)}</div>
{trial_line(lang)}
<p class="priceline">{t['priceline']}</p>
</div>
{device}
</div>
</div>
<main id="main">
{about_html}
<section class="sec trust"><div class="wrap"><h2>{E(n['trust_h'])}</h2><p class="lead">{E(n['trust_sub'])}</p><ul class="cols4">{trust}</ul></div></section>
<section class="sec how"><div class="wrap"><h2>{E(n['how_h'])}</h2><p class="lead">{E(n['how_sub'])}</p><ol class="cols3">{how}</ol></div></section>
<section class="sec inside"><div class="wrap"><h2>{E(t['feat_h'])}</h2><ul class="cards">{cards}</ul></div></section>
<section class="sec price" id="prix"><div class="wrap"><h2>{E(t['price_h'])}</h2>
{trial_line(lang, ' big')}
{free_box}
{plans}
{trial}
<div class="cta cta-b">{badge}{play_badge(lang)}</div>
</div></section>
{faq_html}
<section class="sec small"><div class="wrap">{fine}</div></section>
</main>
<footer class="site"><div class="wrap">
{guides_html}
<nav aria-label="Piano Luna">{fnav}</nav>
<p>{E(t['legal'])}</p>
<p>{E(t['host'])}</p>
<p>© 2026 Piano Luna · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></footer>
</body>
</html>
'''


def main():
    for lang in B.LANGS:
        d = os.path.join(B.ROOT, 'v2', B.DIR[lang])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(page(lang))
    for g in G.GUIDES:
        d = os.path.join(B.ROOT, 'v2', g['slug'])
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(guide_page(g))
    # v2 je GLAVNI sajt: iste stranice i na korenu (/, /en/, /sr/, /<vodič>/).
    # <base href> = folder u v2/, pa sve relativne putanje (css, slike, faq, privacy) rade isto.
    # build.py (v1) pravi stare početne stranice; build_v2.py se pokreće POSLE njega i prepisuje ih.
    def root_copy(rel_dir, html):
        base = '/v2/' + (rel_dir + '/' if rel_dir else '')
        d = os.path.join(B.ROOT, rel_dir) if rel_dir else B.ROOT
        os.makedirs(d, exist_ok=True)
        open(os.path.join(d, 'index.html'), 'w', encoding='utf-8').write(html.replace('<head>', f'<head>\n<base href="{base}">', 1)
              .replace('content="noindex, nofollow"', 'content="index, follow, max-image-preview:large"', 1)
              .replace('href="#main"', f'href="/{rel_dir + "/" if rel_dir else ""}#main"'))
    for lang in B.LANGS:
        root_copy(B.DIR[lang], page(lang))
    for g in G.GUIDES:
        root_copy(g['slug'], guide_page(g))
    open(os.path.join(B.ROOT, 'v2', 'llms.txt'), 'w', encoding='utf-8').write(llms())
    open(os.path.join(B.ROOT, 'v2', 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
    open(os.path.join(B.ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap())
    print('ok v2')


if __name__ == '__main__':
    main()
