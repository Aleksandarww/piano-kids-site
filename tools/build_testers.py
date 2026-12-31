#!/usr/bin/env python3
"""Stranica za zahtev „godinu dana pristupa“ (plan 4.5): /testers/, /en/testers/, /sr/testers/.

Pokretanje POSLE build.py i build_v2.py:  python3 tools/build_testers.py
Uvek noindex, nije u sitemap-u ni u meniju: link se šalje ručno. NE objavljivati pre nego što
u App Store Connect-u postoji ponuda (offer code: 1 godina besplatno, BEZ automatskog produženja).
Ne obećava pristup, ne traži ocenu ni recenziju zauzvrat (Apple 3.1.1 / 5.6).
"""
import build as B

SLUG = 'testers'
B.SUBDIR[SLUG] = SLUG
E = B.E

T = {
 'fr': dict(
  title='Piano Luna : demander un accès d’un an', desc='Demander un accès d’un an à Piano Luna.',
  h1='Demander un accès d’un an',
  lead='Nous cherchons quelques personnes qui veulent apprendre le piano avec Piano Luna : parents d’un débutant, adultes débutants, professeurs.',
  what_h='Ce que c’est',
  what=['Si nous répondons oui, vous recevez par e-mail un code Apple à usage unique : la formule « Tout le piano » gratuite pendant un an.',
        'Aucun renouvellement automatique : rien n’est facturé à la fin de l’année. Vos progrès restent sur l’appareil.',
        'Aucune contrepartie : ni avis, ni note sur l’App Store. Si quelque chose vous gêne, vous pouvez nous l’écrire, c’est facultatif.',
        'Le nombre de codes est limité. La demande ne garantit pas l’accès.'],
  ask_h='À écrire dans votre message',
  ask=['Qui êtes-vous (parent, adulte débutant, professeur) ?', 'Pour qui : vous-même ou un enfant (seulement sa tranche d’âge) ?', 'Pourquoi voulez-vous l’essayer ?', 'Dans quel pays êtes-vous ?', 'iPhone ou iPad ?'],
  adult='La demande doit être envoyée par une personne de 18 ans ou plus. N’écrivez ni le nom ni l’âge exact d’un enfant.',
  btn='Écrire la demande', subject='Acc%C3%A8s%20d%E2%80%99un%20an',
  data_h='Vos données',
  data='Nous utilisons votre message uniquement pour répondre à votre demande et gérer le code (base : votre demande). Demande refusée : suppression après 30 jours. Demande acceptée : suppression au plus tard un mois après la fin de l’accès. Vous pouvez demander l’accès, la rectification ou l’effacement à tout moment, et saisir la CNIL (cnil.fr).'),
 'en': dict(
  title='Piano Luna: request one year of access', desc='Request one year of access to Piano Luna.',
  h1='Request one year of access',
  lead='We are looking for a few people who want to learn piano with Piano Luna: parents of a beginner, adult beginners, teachers.',
  what_h='What it is',
  what=['If we say yes, you receive a one-time Apple code by email: the “Tout le piano” plan free for one year.',
        'No automatic renewal: nothing is charged when the year ends. Your progress stays on your device.',
        'Nothing is asked in return: no review, no App Store rating. If something bothers you, you may tell us, but you do not have to.',
        'The number of codes is limited. A request does not guarantee access.'],
  ask_h='What to write in your message',
  ask=['Who are you (parent, adult beginner, teacher)?', 'Who is it for: yourself or a child (age group only)?', 'Why do you want to try it?', 'Which country are you in?', 'iPhone or iPad?'],
  adult='The request must come from a person aged 18 or over. Do not write a child’s name or exact age.',
  btn='Write your request', subject='One%20year%20of%20access',
  data_h='Your data',
  data='We use your message only to answer your request and manage the code (basis: your request). Declined: deleted after 30 days. Accepted: deleted no later than one month after the access ends. You can ask for access, correction or erasure at any time, and complain to the CNIL (cnil.fr).'),
 'sr': dict(
  title='Piano Luna: zahtev za godinu dana pristupa', desc='Zahtev za godinu dana pristupa Piano Luni.',
  h1='Zatražite godinu dana pristupa',
  lead='Tražimo nekoliko ljudi koji žele da uče klavir uz Piano Lunu: roditelje početnika, odrasle početnike, nastavnike.',
  what_h='Šta je to',
  what=['Ako odgovorimo potvrdno, mejlom dobijate jednokratni Apple kod: paket „Tout le piano“ besplatno godinu dana.',
        'Bez automatskog produženja: na kraju godine se ništa ne naplaćuje. Napredak ostaje na vašem uređaju.',
        'Ništa se ne traži zauzvrat: ni recenzija ni ocena u App Store-u. Ako vam nešto smeta, možete nam pisati, ali ne morate.',
        'Broj kodova je ograničen. Zahtev ne garantuje pristup.'],
  ask_h='Šta napisati u poruci',
  ask=['Ko ste (roditelj, odrasli početnik, nastavnik)?', 'Za koga: za vas ili za dete (samo uzrasna grupa)?', 'Zašto želite da probate?', 'U kojoj ste zemlji?', 'iPhone ili iPad?'],
  adult='Zahtev šalje osoba sa 18 ili više godina. Ne pišite ime ni tačan uzrast deteta.',
  btn='Napišite zahtev', subject='Godinu%20dana%20pristupa',
  data_h='Vaši podaci',
  data='Poruku koristimo samo da odgovorimo na zahtev i vodimo kod (osnov: vaš zahtev). Odbijen zahtev: briše se posle 30 dana. Odobren: najkasnije mesec dana po isteku pristupa. U svakom trenutku možete tražiti uvid, ispravku ili brisanje, i obratiti se organu CNIL (cnil.fr).'),
}


def page(lang):
    t = T[lang]
    ul = lambda xs: '<ul>' + ''.join(f'<li>{E(x)}</li>' for x in xs) + '</ul>'
    body = f'''<main id="main" class="paper doc">
<h1>{E(t['h1'])}</h1>
<p class="lead">{E(t['lead'])}</p>
<h2>{E(t['what_h'])}</h2>
{ul(t['what'])}
<h2>{E(t['ask_h'])}</h2>
{ul(t['ask'])}
<p>{E(t['adult'])}</p>
<p class="contact"><a class="btn" href="mailto:{B.EMAIL}?subject={t['subject']}">{E(t['btn'])}</a> <span class="mail">{B.EMAIL}</span></p>
<h2>{E(t['data_h'])}</h2>
<p>{E(t['data'])}</p>
</main>
'''
    B.NOINDEX = True
    return B.head(lang, SLUG, t['title'], t['desc']) + B.header(lang, SLUG) + '<div class="wrap">' + body + '</div>' + B.footer(lang, SLUG)


def main():
    for lang in B.LANGS:
        B.write(B.page_dir(lang, SLUG) + '/index.html', page(lang))
    print('ok testers')


if __name__ == '__main__':
    main()
