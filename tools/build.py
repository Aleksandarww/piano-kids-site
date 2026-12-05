#!/usr/bin/env python3
"""Pravi stranice sajta Piano Luna (FR /, EN /en/, SR /sr/) + sitemap.xml + robots.txt.

Pokretanje iz korena repoa:  python3 tools/build.py
Ulazi: tools/faq.json (izvoz iz aplikacije: src/help/faq.ts), privacy-policy.html i support.html
(zatečeni, Apple ih koristi — putanje i sadržaj ostaju; ovde im se samo menja izgled).
Konstante za izmenu na jednom mestu: BASE, APP_ID, EMAIL.
"""
import html, json, os, re

BASE = 'https://pianoluna.app'          # promeniti kad domen bude kupljen (canonical u v1 stranicama)
NOINDEX = True  # dok vlasnik ne kaže "objavi": nema Google-a
SITEMAP_BASE = 'https://aleksandarww.github.io/piano-kids-site'  # sitemap.xml i robots.txt: adresa koja STVARNO postoji; zameniti jednim redom kad domen proradi
APP_ID = '6817922269'                   # App Store ID (src/diploma/model.ts u aplikaciji)
APP_URL = f'https://apps.apple.com/app/id{APP_ID}'
EMAIL = 'contact@topartparis.com'       # kasnije contact@pianoluna.app
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

LANGS = ['fr', 'en', 'sr']
DIR = {'fr': '', 'en': 'en', 'sr': 'sr'}
HREFLANG = {'fr': 'fr', 'en': 'en', 'sr': 'sr-Latn'}
LOCALE = {'fr': 'fr_FR', 'en': 'en_GB', 'sr': 'sr_Latn_RS'}
LABEL = {'fr': 'FR', 'en': 'EN', 'sr': 'SR'}
LANGNAME = {'fr': 'Français', 'en': 'English', 'sr': 'Srpski'}
SLUGS = ['home', 'faq', 'support', 'privacy']
SUBDIR = {'home': '', 'faq': 'faq', 'support': 'support', 'privacy': 'privacy'}
# imena nota po dirkama (Fa Sol La Si Do Re Mi Fa Sol La Si, kao u aplikaciji)
NOTES = {
    'fr': ['Fa', 'Sol', 'La', 'Si', 'Do', 'Ré', 'Mi', 'Fa', 'Sol', 'La', 'Si'],
    'en': ['F', 'G', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'A', 'B'],
    'sr': ['Fa', 'Sol', 'La', 'Si', 'Do', 'Re', 'Mi', 'Fa', 'Sol', 'La', 'Si'],
}
KEYCOL = ['#4FB861', '#3D86F5', '#8B6BF0', '#E85FC0', '#FF5D73', '#FF9F45', '#F5C518']  # Fa..Mi

T = {
 'fr': dict(
  home_title='Piano Luna : apprendre le piano, dès 4 ans avec un parent',
  home_desc='Application de piano pour débutants sur iPhone et iPad : la touche à jouer s’allume. Leçons, chansons, jeux, duo. Sans publicité, sans compte. Gratuit pour commencer.',
  h1='Apprendre le piano, une touche à la fois',
  sub='Pour iPhone et iPad. La touche à jouer s’allume : on appuie. Pour les enfants dès 4 ans avec un parent, et pour les adultes. L’aide diminue peu à peu, jusqu’à la lecture des notes.',
  dl='Télécharger sur l’App Store',
  priceline='Gratuit pour commencer. <span>Abonnement facultatif : 27,99 € ou 34,99 € par an, 7 jours d’essai gratuit.</span>',
  luna_alt='Luna, la lune du piano, fait un signe de la main',
  shots_h='Dans l’application',
  shots=[('01', 'L’écran d’accueil : le clavier, les activités, un cercle doré pour savoir où commencer.', 'L’écran d’accueil de Piano Luna : un clavier coloré sous un ciel étoilé et la rangée des activités'),
         ('03', 'Une leçon : la touche à jouer s’allume et le doigt à utiliser est indiqué.', 'Une leçon : la note Do est sur la portée, la touche Do est allumée et les numéros de doigts sont affichés'),
         ('05', 'Le duo : l’un joue une courte phrase, l’autre la répète, puis on change.', 'Le duo : le rôle Enfant joue une phrase avec les doigts 5 et 3, le rôle Adulte la répète')],
  feat_h='Ce qu’il y a dedans',
  feat=[('La maison des notes', 'Où se place chaque note sur la portée, la clé de sol, les durées. Une histoire, page après page.'),
        ('Les leçons', '20 leçons : une note à la fois, de petites suites, les premières chansons, puis la lecture sur la portée.'),
        ('17 chansons, 5 niveaux chacune', 'Des touches qui brillent jusqu’à la vraie partition. Écouter, « Attends-moi » ou « Joue avec moi ».'),
        ('Les constellations', 'Un jeu en 10 niveaux : allumer les étoiles en jouant les bonnes notes.'),
        ('Mes doigts', '24 niveaux : main droite, main gauche, deux mains, avec les numéros de doigts.'),
        ('Écho à deux', 'Un duo en 10 niveaux, à jouer à deux : l’un joue, l’autre répète.'),
        ('Ma mélodie', 'Inventez une mélodie ; elle devient une étoile dans le ciel.'),
        ('Espace parents', 'Protégé par un appui de 3 secondes : progrès, réglages, langue (français, anglais, serbe), voix du narrateur.')],
  price_h='Prix',
  plans=[('Gratuit', 'pour toujours', '', 'Leçons 1 à 9, 4 chansons, jeu niveaux 1 à 3, doigts main droite, duo 1 à 3, Ma mélodie niveau 1, maison des notes chapitres 1 et 2.'),
         ('L’essentiel', '', '27,99 € <small>par an</small><br><small>ou 2,99 € par mois</small>', 'Tout le parcours (20 leçons), les 17 chansons, le jeu et les doigts.'),
         ('Tout le piano', '', '34,99 € <small>par an</small><br><small>ou 4,99 € par mois</small>', 'Tout L’essentiel, plus le duo complet, Ma mélodie niveaux 2 et 3 et toute la maison des notes.')],
  price_note='<strong>7 jours d’essai gratuit</strong> sur les formules annuelles (un essai par compte Apple). Renouvellement automatique. Prix pour la France ; l’App Store affiche le prix dans votre devise. De nouvelles chansons et leçons sont ajoutées régulièrement.',
  cancel_b='Résilier en 30 secondes',
  cancel='Réglages de l’iPhone → votre nom (compte Apple) → Abonnements → Piano Luna → Annuler l’abonnement, au plus tard 24 h avant la fin de la période. Supprimer l’application n’annule pas l’abonnement.',
  respect_h='Sans publicité, sans compte, sans collecte',
  respect=['Aucune publicité, aucun compte. Aucune donnée collectée : la progression reste sur l’appareil. L’application se joue sans internet ; seul l’achat d’un abonnement demande une connexion.',
           'Ce site n’utilise ni cookies, ni outil de mesure d’audience, ni service tiers.',
           'Piano Luna est une initiation ludique ; elle ne remplace pas un professeur de piano.'],
  more_h='Une question ?',
  more_links=[('faq', 'Questions fréquentes'), ('support', 'Écrire à l’assistance'), ('privacy', 'Confidentialité et mentions légales')],
  nav=[('faq', 'FAQ'), ('support', 'Assistance'), ('privacy', 'Confidentialité')],
  foot_nav=[('faq', 'Questions fréquentes'), ('support', 'Assistance'), ('privacy', 'Confidentialité et mentions légales')],
  legal='TopArtParis – Micro-entreprise, SIRET 883 025 702 00027, Levallois-Perret, France. TVA non applicable, article 293 B du CGI.',
  host='Hébergeur : GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.',
  nocookie='Pas de cookies, pas de mesure d’audience.',
  faq_title='Piano Luna : questions fréquentes',
  faq_desc='Réponses aux questions sur Piano Luna : où commencer, espace parents, son, abonnement, résiliation, restauration des achats.',
  faq_h1='Questions fréquentes', faq_lead='Une question ou un problème ? Écrivez-nous : {email}',
  faq_contact='Écrire à l’assistance', faq_toc='Sur cette page',
  sup_title='Piano Luna : assistance',
  sup_desc='Contacter l’assistance de Piano Luna : adresse e-mail, informations utiles, résiliation et remboursement.',
  sup_h1='Assistance',
  sup_lead='Une question ou un problème ? Écrivez-nous.',
  sup_btn='Écrire à l’assistance',
  sup_addr='Adresse e-mail :',
  sup_tips_h='Pour nous aider à répondre',
  sup_tips='Indiquez si possible le modèle d’iPhone ou d’iPad, la version d’iOS et la version de l’application (visible en bas de l’Espace parents).',
  sup_sub_h='Abonnement',
  sup_sub=['Résilier : Réglages de l’iPhone → votre nom (compte Apple) → Abonnements → Piano Luna → Annuler l’abonnement, au plus tard 24 h avant la fin de la période. Supprimer l’application n’annule pas l’abonnement.',
           'Restaurer un achat : dans l’application, Espace parents → Abonnement → « Restaurer les achats », avec le même compte Apple.',
           'Remboursement : c’est Apple qui gère les paiements et les remboursements, sur reportaproblem.apple.com.'],
  sup_more='Plus de réponses : ', sup_more_a='questions fréquentes',
  priv_title='Piano Luna : confidentialité et mentions légales',
  priv_desc='Piano Luna ne collecte aucune donnée. Politique de confidentialité et mentions légales.',
  legal_h='Mentions légales',
  legal_p=['Éditeur : TopArtParis (Aleksandar Topalovic), micro-entreprise, SIRET 883 025 702 00027, 71 Rue Jules Guesde, 92300 Levallois-Perret, France. TVA non applicable, article 293 B du CGI. Contact : {email}',
           'Hébergeur du site : GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis.'],
  other_langs='Autres langues',
  skip='Aller au contenu',
 ),
 'en': dict(
  home_title='Piano Luna: learn piano, from age 4 with a parent',
  home_desc='A piano app for beginners on iPhone and iPad: the key to play lights up. Lessons, songs, games, duet. No ads, no account. Free to start.',
  h1='Learn piano, one key at a time',
  sub='For iPhone and iPad. The key to play lights up: you press it. For children from age 4 with a parent, and for adults. The help fades out step by step, until you read the notes.',
  dl='Download on the App Store',
  priceline='Free to start. <span>Optional subscription: €27.99 or €34.99 a year, 7 days free trial.</span>',
  luna_alt='Luna, the piano moon, waving',
  shots_h='Inside the app',
  shots=[('01', 'The home screen: the keyboard, the activities, a golden circle showing where to start.', 'The Piano Luna home screen: a colored keyboard under a starry sky and a row of activities'),
         ('03', 'A lesson: the key to play lights up and the finger to use is shown.', 'A lesson: the note C is on the staff, the C key is lit and finger numbers are shown'),
         ('05', 'The duet: one plays a short phrase, the other repeats it, then you swap.', 'The duet: the Child role plays a phrase with fingers 5 and 3, the Adult role repeats it')],
  feat_h='What is inside',
  feat=[('The Note House', 'Where each note sits on the staff, the treble clef, note lengths. A story, page after page.'),
        ('Lessons', '20 lessons: one note at a time, short sequences, the first songs, then reading on the staff.'),
        ('17 songs, 5 levels each', 'Glowing keys, all the way to the real sheet music. Listen, “Wait for me” or “Play with me”.'),
        ('The constellations', 'A game with 10 levels: light up the stars by playing the right notes.'),
        ('My fingers', '24 levels: right hand, left hand, both hands, with finger numbers.'),
        ('Echo for two', 'A duet with 10 levels, played by two: one plays, the other repeats.'),
        ('My melody', 'Make up a melody; it becomes a star in the sky.'),
        ('Parents area', 'Protected by a 3-second press: progress, settings, language (French, English, Serbian), narrator voice.')],
  price_h='Price',
  plans=[('Free', 'forever', '', 'Lessons 1 to 9, 4 songs, game levels 1 to 3, right-hand fingers, duet 1 to 3, My melody level 1, Note House chapters 1 and 2.'),
         ('L’essentiel', '', '€27.99 <small>a year</small><br><small>or €2.99 a month</small>', 'The whole path (20 lessons), all 17 songs, the game and the fingers.'),
         ('Tout le piano', '', '€34.99 <small>a year</small><br><small>or €4.99 a month</small>', 'Everything in L’essentiel, plus the full duet, My melody levels 2 and 3 and the whole Note House.')],
  price_note='<strong>7 days free trial</strong> on the annual plans (one trial per Apple account). Renews automatically. Prices for France; the App Store shows the price in your currency. New songs and lessons are added regularly.',
  cancel_b='Cancel in 30 seconds',
  cancel='iPhone Settings → your name (Apple Account) → Subscriptions → Piano Luna → Cancel Subscription, at least 24 hours before the end of the period. Deleting the app does not cancel the subscription.',
  respect_h='No ads, no account, no data collected',
  respect=['No ads, no account. No data collected: progress stays on the device. The app works without internet; only buying a subscription needs a connection.',
           'This website uses no cookies, no analytics and no third-party service.',
           'Piano Luna is a playful introduction; it does not replace a piano teacher.'],
  more_h='A question?',
  more_links=[('faq', 'Frequently asked questions'), ('support', 'Write to support'), ('privacy', 'Privacy and legal notice')],
  nav=[('faq', 'FAQ'), ('support', 'Support'), ('privacy', 'Privacy')],
  foot_nav=[('faq', 'FAQ'), ('support', 'Support'), ('privacy', 'Privacy and legal notice')],
  legal='TopArtParis – Micro-entreprise, SIRET 883 025 702 00027, Levallois-Perret, France. VAT not applicable, article 293 B of the French tax code (CGI).',
  host='Host: GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA.',
  nocookie='No cookies, no analytics.',
  faq_title='Piano Luna: frequently asked questions',
  faq_desc='Answers about Piano Luna: where to start, parents area, sound, subscription, cancelling, restoring purchases.',
  faq_h1='Frequently asked questions', faq_lead='A question or a problem? Write to us: {email}',
  faq_contact='Write to support', faq_toc='On this page',
  sup_title='Piano Luna: support',
  sup_desc='Contact Piano Luna support: email address, useful details, cancelling and refunds.',
  sup_h1='Support',
  sup_lead='A question or a problem? Write to us.',
  sup_btn='Write to support',
  sup_addr='Email address:',
  sup_tips_h='To help us answer',
  sup_tips='If you can, tell us the iPhone or iPad model, the iOS version and the app version (shown at the bottom of the Parents area).',
  sup_sub_h='Subscription',
  sup_sub=['Cancel: iPhone Settings → your name (Apple Account) → Subscriptions → Piano Luna → Cancel Subscription, at least 24 hours before the end of the period. Deleting the app does not cancel the subscription.',
           'Restore a purchase: in the app, Parents area → Subscription → “Restore purchases”, with the same Apple account.',
           'Refund: Apple handles payments and refunds, at reportaproblem.apple.com.'],
  sup_more='More answers: ', sup_more_a='frequently asked questions',
  priv_title='Piano Luna: privacy and legal notice',
  priv_desc='Piano Luna collects no data. Privacy policy and legal notice.',
  legal_h='Legal notice',
  legal_p=['Publisher: TopArtParis (Aleksandar Topalovic), micro-entreprise, SIRET 883 025 702 00027, 71 Rue Jules Guesde, 92300 Levallois-Perret, France. VAT not applicable, article 293 B of the French tax code (CGI). Contact: {email}',
           'Website host: GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, USA.'],
  other_langs='Other languages',
  skip='Skip to content',
 ),
 'sr': dict(
  home_title='Piano Luna: klavir za početnike, od 4 godine uz roditelja',
  home_desc='Aplikacija za učenje klavira na iPhone-u i iPad-u: dirka koju treba odsvirati zasvetli. Lekcije, pesmice, igre, duo. Bez reklama i naloga. Besplatno za početak.',
  h1='Uči klavir, jednu dirku po dirku',
  sub='Za iPhone i iPad. Dirka koju treba odsvirati zasvetli: pritisneš je. Za decu od 4 godine uz roditelja i za odrasle. Pomoć se postepeno smanjuje, sve do čitanja nota.',
  dl='Preuzmi na App Store-u',
  priceline='Besplatno za početak. <span>Neobavezna pretplata: 27,99 € ili 34,99 € godišnje, 7 dana besplatno.</span>',
  luna_alt='Luna, mesec sa klavira, maše rukom',
  shots_h='U aplikaciji',
  shots=[('01', 'Početni ekran: klavijatura, aktivnosti i zlatni krug koji pokazuje odakle da se krene.', 'Početni ekran Piano Lune: šarena klavijatura pod zvezdanim nebom i red aktivnosti'),
         ('03', 'Lekcija: dirka koju treba odsvirati zasvetli i pokazan je prst kojim se svira.', 'Lekcija: nota Do je na notnom sistemu, dirka Do svetli i prikazani su brojevi prstiju'),
         ('05', 'Duo: jedan svira kratku frazu, drugi je ponovi, pa zamene uloge.', 'Duo: uloga Dete svira frazu prstima 5 i 3, uloga Odrasli je ponavlja')],
  feat_h='Šta je unutra',
  feat=[('Kuća nota', 'Gde je koja nota na notnom sistemu, violinski ključ, trajanja nota. Priča, stranicu po stranicu.'),
        ('Lekcije', '20 lekcija: jedna po jedna nota, kratki nizovi, prve pesmice, pa čitanje sa notnog sistema.'),
        ('17 pesmica, 5 nivoa svaka', 'Dirke koje sijaju, sve do prave partiture. Slušaj, „Čekaj me“ ili „Sviraj sa mnom“.'),
        ('Sazvežđa', 'Igra sa 10 nivoa: pale se zvezde kad se odsviraju prave note.'),
        ('Moji prsti', '24 nivoa: desna ruka, leva ruka, obe ruke, sa brojevima prstiju.'),
        ('Eho za dvoje', 'Duo sa 10 nivoa, za dvoje: jedan svira, drugi ponavlja.'),
        ('Moja melodija', 'Smisli melodiju; ona postaje zvezda na nebu.'),
        ('Za roditelje', 'Zaštićeno pritiskom od 3 sekunde: napredak, podešavanja, jezik (francuski, engleski, srpski), glas naratora.')],
  price_h='Cena',
  plans=[('Besplatno', 'zauvek', '', 'Lekcije 1 do 9, 4 pesmice, igra nivoi 1 do 3, prsti desna ruka, duo 1 do 3, Moja melodija nivo 1, Kuća nota poglavlja 1 i 2.'),
         ('L’essentiel', '', '27,99 € <small>godišnje</small><br><small>ili 2,99 € mesečno</small>', 'Ceo put (20 lekcija), svih 17 pesmica, igra i prsti.'),
         ('Tout le piano', '', '34,99 € <small>godišnje</small><br><small>ili 4,99 € mesečno</small>', 'Sve iz paketa L’essentiel, plus ceo duo, Moja melodija nivoi 2 i 3 i cela Kuća nota.')],
  price_note='<strong>7 dana besplatno</strong> na godišnjim paketima (jedna proba po Apple nalogu). Obnavlja se automatski. Cene važe za Francusku; App Store prikazuje cenu u vašoj valuti. Nove pesmice i lekcije se dodaju redovno.',
  cancel_b='Otkazivanje za 30 sekundi',
  cancel='iPhone Podešavanja → vaše ime (Apple ID) → Pretplate → Piano Luna → Otkaži pretplatu, najkasnije 24 h pre kraja perioda. Brisanje aplikacije ne otkazuje pretplatu.',
  respect_h='Bez reklama, bez naloga, bez prikupljanja podataka',
  respect=['Nema reklama ni naloga. Podaci se ne prikupljaju: napredak ostaje na uređaju. Aplikacija radi bez interneta; samo kupovina pretplate traži vezu.',
           'Ovaj sajt ne koristi kolačiće, analitiku ni usluge trećih strana.',
           'Piano Luna je zabavan uvod u sviranje; ne zamenjuje učitelja klavira.'],
  more_h='Imate pitanje?',
  more_links=[('faq', 'Česta pitanja'), ('support', 'Pišite podršci'), ('privacy', 'Privatnost i pravne napomene')],
  nav=[('faq', 'Česta pitanja'), ('support', 'Podrška'), ('privacy', 'Privatnost')],
  foot_nav=[('faq', 'Česta pitanja'), ('support', 'Podrška'), ('privacy', 'Privatnost i pravne napomene')],
  legal='TopArtParis – Micro-entreprise, SIRET 883 025 702 00027, Levallois-Perret, Francuska. PDV se ne obračunava, član 293 B francuskog poreskog zakonika (CGI).',
  host='Hosting: GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, SAD.',
  nocookie='Bez kolačića, bez analitike.',
  faq_title='Piano Luna: česta pitanja',
  faq_desc='Odgovori o Piano Luni: odakle početi, deo za roditelje, zvuk, pretplata, otkazivanje, vraćanje kupovine.',
  faq_h1='Česta pitanja', faq_lead='Pitanje ili problem? Pišite nam: {email}',
  faq_contact='Pišite podršci', faq_toc='Na ovoj stranici',
  sup_title='Piano Luna: podrška',
  sup_desc='Kontakt podrške Piano Lune: mejl adresa, korisni podaci, otkazivanje i povraćaj novca.',
  sup_h1='Podrška',
  sup_lead='Pitanje ili problem? Pišite nam.',
  sup_btn='Pišite podršci',
  sup_addr='Mejl adresa:',
  sup_tips_h='Da bismo lakše odgovorili',
  sup_tips='Ako možete, navedite model iPhone-a ili iPad-a, verziju iOS-a i verziju aplikacije (na dnu dela Za roditelje).',
  sup_sub_h='Pretplata',
  sup_sub=['Otkazivanje: iPhone Podešavanja → vaše ime (Apple ID) → Pretplate → Piano Luna → Otkaži pretplatu, najkasnije 24 h pre kraja perioda. Brisanje aplikacije ne otkazuje pretplatu.',
           'Vraćanje kupovine: u aplikaciji, Za roditelje → Pretplata → „Vrati kupovine“, sa istim Apple nalogom.',
           'Povraćaj novca: plaćanja i povraćaje vodi Apple, na reportaproblem.apple.com.'],
  sup_more='Više odgovora: ', sup_more_a='česta pitanja',
  priv_title='Piano Luna: privatnost i pravne napomene',
  priv_desc='Piano Luna ne prikuplja nikakve podatke. Politika privatnosti i pravne napomene.',
  legal_h='Pravne napomene (mentions légales)',
  legal_p=['Izdavač: TopArtParis (Aleksandar Topalovic), micro-entreprise, SIRET 883 025 702 00027, 71 Rue Jules Guesde, 92300 Levallois-Perret, Francuska. PDV se ne obračunava, član 293 B francuskog poreskog zakonika (CGI). Kontakt: {email}',
           'Hosting sajta: GitHub Inc., 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, SAD.'],
  other_langs='Drugi jezici',
  skip='Idi na sadržaj',
 ),
}
# prevodi poruka u tekstu o plaćanju iz legacy tačke 'Vrati kupovine' proveravaju se u aplikaciji (i18n)

E = html.escape


def page_dir(lang, slug):
    d = DIR[lang]
    s = SUBDIR[slug]
    return '/'.join(x for x in (d, s) if x)


def rel(frm, to):
    """relativni link do direktorijuma `to` iz direktorijuma `frm` ('' = koren)."""
    r = os.path.relpath(to or '.', frm or '.')
    return './' if r == '.' else r + '/'


def assets(frm):
    r = os.path.relpath('assets', frm or '.')
    return r + '/'


def canon(lang, slug):
    d = page_dir(lang, slug)
    return BASE + '/' + (d + '/' if d else '')


def keyboard(lang):
    n = NOTES[lang]
    kw = 100
    W = kw * 11
    out = [f'<svg class="kb" viewBox="0 0 {W} 190" aria-hidden="true" focusable="false">']
    for i in range(11):
        x = i * kw + 4
        out.append(f'<rect x="{x}" y="0" width="{kw - 8}" height="190" rx="12" fill="#fff"/>')
        out.append(f'<rect x="{x + 10}" y="162" width="{kw - 28}" height="10" rx="5" fill="{KEYCOL[i % 7]}"/>')
        out.append(f'<text x="{x + (kw - 8) / 2}" y="146" text-anchor="middle" font-size="34" font-weight="800" fill="#23203A" font-family="ui-rounded,-apple-system,system-ui,sans-serif">{n[i]}</text>')
    for i in (0, 1, 2, 4, 5, 7, 8, 9):
        x = (i + 1) * kw - kw * 0.29
        out.append(f'<rect x="{x:.1f}" y="-6" width="{kw * 0.58:.1f}" height="104" rx="8" fill="#23203A"/>')
    out.append('</svg>')
    return ''.join(out)


def head(lang, slug, title, desc, extra=''):
    d = page_dir(lang, slug)
    a = assets(d)
    alts = ''.join(
        f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{canon(l, slug)}">\n' for l in LANGS)
    alts += f'<link rel="alternate" hreflang="x-default" href="{canon("fr", slug)}">\n'
    return f'''<!doctype html>
<html lang="{HREFLANG[lang]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
{'<meta name="robots" content="noindex, nofollow">' if NOINDEX else ''}
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<link rel="canonical" href="{canon(lang, slug)}">
{alts}<meta name="theme-color" content="#1B1035">
<meta name="apple-itunes-app" content="app-id={APP_ID}">
<link rel="icon" href="{a}favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="32x32" href="{a}favicon-32.png">
<link rel="apple-touch-icon" href="{a}apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Piano Luna">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{canon(lang, slug)}">
<meta property="og:locale" content="{LOCALE[lang]}">
<meta property="og:image" content="{BASE}/assets/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Luna, la lune du piano, au-dessus d’un clavier / Luna above a piano keyboard">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{a}site.css">
{extra}</head>
'''


def header(lang, slug, cur=None):
    d = page_dir(lang, slug)
    t = T[lang]
    a = assets(d)
    home = rel(d, DIR[lang])
    nav = ''.join(
        f'<a href="{rel(d, page_dir(lang, s))}"{" aria-current=\"page\"" if s == slug else ""}>{E(n)}</a>'
        for s, n in t['nav'])
    langs = ''.join(
        f'<a href="{rel(d, page_dir(l, slug))}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}" title="{LANGNAME[l]}"'
        f'{" aria-current=\"true\"" if l == lang else ""}>{LABEL[l]}</a>' for l in LANGS)
    return f'''<body>
<a class="skip" href="#main">{E(t['skip'])}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{home}"><img src="{a}icon-192.png" width="36" height="36" alt="">Piano Luna</a>
<nav aria-label="Menu">{nav}</nav>
<div class="langs" role="group" aria-label="{E(t['other_langs'])}">{langs}</div>
</div></header>
'''


def footer(lang, slug):
    d = page_dir(lang, slug)
    t = T[lang]
    nav = ''.join(f'<a href="{rel(d, page_dir(lang, s))}">{E(n)}</a>' for s, n in t['foot_nav'])
    return f'''<footer class="site"><div class="wrap">
<nav aria-label="Piano Luna">{nav}</nav>
<p>{E(t['legal'])}</p>
<p>{E(t['host'])} {E(t['nocookie'])}</p>
<p>© 2026 TopArtParis · <a href="mailto:{EMAIL}">{EMAIL}</a></p>
</div></footer>
</body>
</html>
'''


def write(path, s):
    p = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(p) or ROOT, exist_ok=True)
    open(p, 'w', encoding='utf-8').write(s)


def jsonld(lang):
    t = T[lang]
    data = {
        '@context': 'https://schema.org',
        '@type': 'MobileApplication',
        'name': 'Piano Luna',
        'operatingSystem': 'iOS',
        'applicationCategory': 'EducationalApplication',
        'description': t['home_desc'],
        'url': canon(lang, 'home'),
        'downloadUrl': APP_URL,
        'image': BASE + '/assets/og.jpg',
        'inLanguage': ['fr', 'en', 'sr-Latn'],
        'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'EUR',
                   'description': {'fr': 'Gratuit ; abonnements intégrés : 27,99 € ou 34,99 € par an.',
                                   'en': 'Free; in-app subscriptions: €27.99 or €34.99 a year.',
                                   'sr': 'Besplatno; pretplate u aplikaciji: 27,99 € ili 34,99 € godišnje.'}[lang]},
        'publisher': {'@type': 'Organization', 'name': 'TopArtParis'},
    }
    return '<script type="application/ld+json">' + json.dumps(data, ensure_ascii=False) + '</script>\n'


def home(lang):
    t = T[lang]
    d = page_dir(lang, 'home')
    a = assets(d)
    sfx = 'en' if lang == 'en' else 'fr'  # snimci ekrana postoje na fr i en (sr koristi en)
    sfx = 'fr' if lang == 'fr' else 'en'
    shots = ''.join(
        f'<li><figure><picture><source srcset="{a}shot-{sfx}-{n}.webp" type="image/webp">'
        f'<img src="{a}shot-{sfx}-{n}.jpg" width="1100" height="506" loading="lazy" alt="{E(alt)}"></picture>'
        f'<figcaption>{E(cap)}</figcaption></figure></li>' for n, cap, alt in t['shots'])
    feat = ''.join(f'<li><strong>{E(h)}</strong><span>{E(p)}</span></li>' for h, p in t['feat'])
    plans = ''
    for name, sub, price, desc in t['plans']:
        p = f'<div class="p">{price}</div>' if price else f'<div class="p">0 € <small>{E(sub)}</small></div>'
        plans += f'<div class="plan"><h3>{E(name)}</h3><span class="bar"></span>{p}<p>{E(desc)}</p></div>'
    respect = ''.join(f'<p>{E(x)}</p>' for x in t['respect'])
    links = ''.join(f'<a href="{rel(d, page_dir(lang, s))}">{E(n)}</a>' for s, n in t['more_links'])
    pic = lambda n, w, h, alt, cls='', lazy=True: (
        f'<picture><source srcset="{a}{n}.webp" type="image/webp"><img{cls} src="{a}{n}.png" width="{w}" height="{h}" alt="{E(alt)}"{" loading=\"lazy\"" if lazy else ""}></picture>')
    luna = (f'<picture><source srcset="{a}luna-hello.webp" type="image/webp">'
            f'<img class="luna" src="{a}luna-hello.png" width="431" height="480" alt="{E(t["luna_alt"])}"></picture>')
    body = f'''<main id="main">
<section class="hero"><div class="wrap">
{luna}
<div class="txt">
<h1>{E(t['h1'])}</h1>
<p>{E(t['sub'])}</p>
<a class="btn" href="{APP_URL}">{E(t['dl'])}</a>
<p class="price-line">{t['priceline']}</p>
</div>
</div>
<div class="wrap kb-wrap">{keyboard(lang)}</div>
</section>
<div class="wrap">
<section class="block"><h2>{E(t['shots_h'])}</h2><ul class="shots">{shots}</ul></section>
<section class="block"><h2>{E(t['feat_h'])}</h2><ul class="feat">{feat}</ul></section>
<section class="block" id="prix"><div class="paper">
<h2>{E(t['price_h'])}</h2>
<div class="plans">{plans}</div>
<p class="note">{t['price_note']}</p>
<div class="cancel"><b>{E(t['cancel_b'])}</b>{E(t['cancel'])}</div>
</div></section>
<section class="block plain"><h2>{E(t['respect_h'])}</h2>{respect}</section>
<section class="block plain"><div class="luna-side">{pic('luna-ok', 84, 94, '', '', True)}<div><h2>{E(t['more_h'])}</h2><div class="links">{links}</div></div></div></section>
</div>
</main>
'''
    return (head(lang, 'home', t['home_title'], t['home_desc'], jsonld(lang)) + header(lang, 'home')
            + body + footer(lang, 'home'))


def faq(lang, FAQ):
    t = T[lang]
    d = page_dir(lang, 'faq')
    f = FAQ[lang]
    items = f['items']
    toc = ''.join(f'<li><a href="#{it["id"]}">{E(it["q"])}</a></li>' for it in items)
    sec = ''
    for it in items:
        sec += f'<h2 id="{it["id"]}">{E(it["q"])}</h2>\n'
        for b in it['blocks']:
            if 'p' in b:
                sec += f'<p>{E(b["p"])}</p>\n'
            else:
                sec += '<ul>' + ''.join(
                    f'<li>{"<strong>" + E(x["b"]) + "</strong>" if x.get("b") else ""}{E(x["t"])}</li>' for x in b['ul']) + '</ul>\n'
    lead = E(f['intro'][0]).replace('{email}', f'<span class="mail">{EMAIL}</span>')
    rest = ''.join(f'<p>{E(x)}</p>' for x in f['intro'][1:])
    body = f'''<main id="main" class="paper doc">
<h1>{E(t['faq_h1'])}</h1>
<p class="lead">{lead}</p>
{rest}
<p class="contact"><a class="btn" href="mailto:{EMAIL}?subject=Piano%20Luna">{E(t['faq_contact'])}</a></p>
<h2>{E(t['faq_toc'])}</h2>
<ul class="toc">{toc}</ul>
{sec}
</main>
'''
    return head(lang, 'faq', t['faq_title'], t['faq_desc']) + header(lang, 'faq') + '<div class="wrap">' + body + '</div>' + footer(lang, 'faq')


def support(lang):
    t = T[lang]
    d = page_dir(lang, 'support')
    a = assets(d)
    subs = ''.join(f'<li>{E(x)}</li>' for x in t['sup_sub'])
    body = f'''<main id="main" class="paper doc">
<picture><source srcset="{a}luna-happy.webp" type="image/webp"><img class="luna-top" src="{a}luna-happy.png" width="416" height="480" alt=""></picture>
<h1>{E(t['sup_h1'])}</h1>
<p class="lead">{E(t['sup_lead'])}</p>
<p class="contact"><a class="btn" href="mailto:{EMAIL}?subject=Piano%20Luna">{E(t['sup_btn'])}</a>
<span class="mail">{E(t['sup_addr'])} {EMAIL}</span></p>
<h2>{E(t['sup_tips_h'])}</h2>
<p>{E(t['sup_tips'])}</p>
<h2>{E(t['sup_sub_h'])}</h2>
<ul>{subs}</ul>
<p>{E(t['sup_more'])}<a href="{rel(d, page_dir(lang, 'faq'))}">{E(t['sup_more_a'])}</a>.</p>
</main>
'''
    return head(lang, 'support', t['sup_title'], t['sup_desc']) + header(lang, 'support') + '<div class="wrap">' + body + '</div>' + footer(lang, 'support')


def privacy(lang, legacy_sections):
    t = T[lang]
    sec = legacy_sections[lang]
    legal = f'<h2>{E(t["legal_h"])}</h2>\n' + ''.join(
        f'<p>{E(x).replace("{email}", "<span class=\"mail\">" + EMAIL + "</span>")}</p>\n' for x in t['legal_p'])
    body = f'<main id="main" class="paper doc">\n{sec}\n{legal}</main>\n'
    return head(lang, 'privacy', t['priv_title'], t['priv_desc']) + header(lang, 'privacy') + '<div class="wrap">' + body + '</div>' + footer(lang, 'privacy')


def legacy_sections():
    s = open(os.path.join(ROOT, 'tools', 'privacy-source.html'), encoding='utf-8').read()
    out = {}
    for l in LANGS:
        m = re.search(rf'<section id="{l}"[^>]*>(.*?)</section>', s, re.S)
        out[l] = m.group(1).strip()
    return out


def patch_legacy(fname, tools_name):
    """Zatečene stranice (Apple ih koristi): ostaju na istim putanjama i sa istim tekstom; menja se samo izgled."""
    src = open(os.path.join(ROOT, 'tools', tools_name), encoding='utf-8').read()
    t = T['fr']
    # glava: zameni <style> novim CSS-om
    src = re.sub(r'<style>.*?</style>', f'<link rel="icon" href="assets/favicon.ico" sizes="any">\n<link rel="icon" type="image/png" sizes="32x32" href="assets/favicon-32.png">\n<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">\n<meta name="theme-color" content="#1B1035">\n<meta name="apple-itunes-app" content="app-id={APP_ID}">\n<link rel="stylesheet" href="assets/site.css">', src, flags=re.S)
    other = 'support.html' if fname == 'privacy-policy.html' else 'privacy-policy.html'
    langs = ''.join(f'<a href="{rel("", DIR[l])}" hreflang="{HREFLANG[l]}" lang="{HREFLANG[l]}" title="{LANGNAME[l]}">{LABEL[l]}</a>' for l in LANGS)
    hdr = f'''<body>
<header class="top"><div class="wrap">
<a class="brand" href="./"><img src="assets/icon-192.png" width="36" height="36" alt="">Piano Luna</a>
<nav aria-label="Menu"><a href="faq/">FAQ</a><a href="support.html"{' aria-current="page"' if fname == 'support.html' else ''}>Assistance / Support</a><a href="privacy-policy.html"{' aria-current="page"' if fname == 'privacy-policy.html' else ''}>Confidentialité / Privacy</a></nav>
<div class="langs" role="group" aria-label="Langues / Languages">{langs}</div>
</div></header>
<div class="wrap">
<main id="main" class="paper doc">'''
    src = re.sub(r'<body>\s*<main>', hdr, src, count=1)
    src = src.replace('<nav><a href="#fr">', '<p class="langnav"><a href="#fr">', 1)
    src = re.sub(r'(<p class="langnav">.*?)</nav>', r'\1</p>', src, count=1, flags=re.S)
    # kraj: </main></body> -> </main></div> + podnožje sajta
    src = src.replace('</main>\n</body>', '</main>\n</div>\n' + footer('fr', 'home').replace('<footer class="site">', '<footer class="site">', 1).replace('href="./"', 'href="./"'), 1)
    # podnožje je napravljeno za dubinu 0 (koren), isto kao ove stranice
    return src


def main():
    FAQ = json.load(open(os.path.join(ROOT, 'tools', 'faq.json'), encoding='utf-8'))
    # izvorni (zatečeni) fajlovi se čuvaju u tools/ da se izgled može ponovo napraviti
    for f, n in (('privacy-policy.html', 'privacy-source.html'), ('support.html', 'support-source.html')):
        if not os.path.exists(os.path.join(ROOT, 'tools', n)):
            os.replace(os.path.join(ROOT, f), os.path.join(ROOT, 'tools', n))
    secs = legacy_sections()
    urls = []
    for lang in LANGS:
        write(page_dir(lang, 'home') + ('/' if page_dir(lang, 'home') else '') + 'index.html', home(lang))
        write(page_dir(lang, 'faq') + '/index.html', faq(lang, FAQ))
        write(page_dir(lang, 'support') + '/index.html', support(lang))
        write(page_dir(lang, 'privacy') + '/index.html', privacy(lang, secs))
    write('privacy-policy.html', patch_legacy('privacy-policy.html', 'privacy-source.html'))
    write('support.html', patch_legacy('support.html', 'support-source.html'))
    # sitemap sa hreflang (adrese koje stvarno postoje: SITEMAP_BASE)
    sm = lambda l, slug: SITEMAP_BASE + canon(l, slug)[len(BASE):]
    for slug in SLUGS:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{sm(l, slug)}"/>' for l in LANGS)
        alts += f'<xhtml:link rel="alternate" hreflang="x-default" href="{sm("fr", slug)}"/>'
        for l in LANGS:
            urls.append(f'<url><loc>{sm(l, slug)}</loc>{alts}</url>')
    write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + '\n'.join(urls) + '\n</urlset>\n')
    bots = ['OAI-SearchBot', 'ChatGPT-User', 'GPTBot', 'ClaudeBot', 'Claude-SearchBot', 'PerplexityBot', 'Googlebot', 'Bingbot']
    write('robots.txt', ''.join(f'User-agent: {b}\nAllow: /\n\n' for b in bots) + f'User-agent: *\nAllow: /\n\nSitemap: {SITEMAP_BASE}/sitemap.xml\n')
    write('CNAME.sledeci', 'pianoluna.app\n')
    print('ok')


if __name__ == '__main__':
    main()
