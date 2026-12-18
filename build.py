#!/usr/bin/env python3
"""Génère le site statique de La Caverne aux Merveilles dans ./site
Pour mettre à jour : modifier les données ci-dessous (INFO, THEMES, CREATEURS, ATELIERS, AGENDA) puis relancer :  python3 build.py
"""
import json, os, re, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(ROOT, 'site')
arts = json.load(open(os.path.join(ROOT, 'articles.json'), encoding='utf-8'))
imap = json.load(open(os.path.join(ROOT, 'image_map.json'), encoding='utf-8'))
covers = json.load(open(os.path.join(ROOT, 'covers.json'), encoding='utf-8'))

def esc(s): return html.escape(s, quote=True)

# =====================================================================
# 1. INFOS PRATIQUES
# =====================================================================
NOEL = True   # bandeau et décor du mois (changent tout seuls selon la date)
INFO = {
    'adresse1': '73, rue de la Liberté', 'adresse2': '05200 Embrun',
    'tel': '06 08 03 95 85', 'tel_lien': '+33608039585',
    'email': 'an.nat.lav@gmail.com',
    'horaires': ['Fêtes de fin d’année : ouvert tous les jours', 'du 19 au 23 décembre : 10h – 12h30 et 14h – 19h', 'à partir du 24 décembre : 10h – 12h30 et 14h30 – 19h'],
    # horaires habituels : ['Du mardi au samedi', '10h – 12h30 et 14h30 – 19h', 'Dimanche et lundi : fermé'],
    'facebook': 'https://facebook.com/profile.php?id=100090816190372',
    'instagram': 'https://instagram.com/caverne_aux_merveilles_embrun/',
}

# =====================================================================
# 2. UNIVERS (thèmes de la galerie)
# =====================================================================
THEMES = [
    ('terre-bois',  'Terre, bois & sculpture', 'Céramique, poterie, ébénisterie et jouets façonnés à la main.'),
    ('peinture',    'Peinture, photo & illustration', 'Aquarelles, encres, toiles, photos et cartes à offrir.'),
    ('textiles',    'Textiles & laine',        'Laine feutrée, tissus et pièces cousues main.'),
    ('metal-verre', 'Métal & verre',           'Couteaux forgés à la main et vitraux qui jouent avec la lumière.'),
    ('bijoux',      'Bijoux & accessoires',    'Bijoux, cyanotypes et petits accessoires uniques.'),
    ('bien-etre',   'Bien-être & plantes',     'Savons, cosmétiques et préparations aux plantes de nos montagnes.'),
    ('gourmandises','Gourmandises',            'Miels, biscuits et douceurs de nos fermes et ateliers.'),
]

# =====================================================================
# 3. CRÉATEURS : nom affiché, métier, univers, lieu (slug = adresse de la fiche)
# =====================================================================
CREATEURS = {
    'anne-vandenhove-sculptrice-ceramiste':  ('Anne Vandenhove', 'Sculptrice & céramiste', 'terre-bois', 'Paris & Embrun'),
    'tarrataterre-virginie-loyer':           ('Tarrataterre', 'Virginie Loyer, potière', 'terre-bois', 'Savines-le-Lac'),
    'en-vie-de-bois-diane-magallon-menuisiere-ebeniste': ('En Vie de Bois', 'Diane Magallon, menuisière-ébéniste', 'terre-bois', 'Serre-Ponçon'),
    'atelier-ellipse-christele-bergeret':    ('Atelier Ellipse', 'Christèle Bergeret, tourneuse sur bois', 'terre-bois', 'Alpes-de-Haute-Provence'),
    'bart-musschoot-sculptures-lampes-bois':  ('Bart Musschoot', 'Sculptures & lampes en bois', 'terre-bois', ''),
    'les-jouets-du-queyras':                 ('Les jouets du Queyras', 'Jeux et animaux en bois', 'terre-bois', 'Queyras'),
    'estelle-grisot-artiste-peintre-enseignante': ('Estelle Grisot', 'Aquarelle & encre', 'peinture', 'Briançon'),
    'elise-baron-artiste-peintre-et-illustratrice': ('Élise Baron', 'Peintre & illustratrice', 'peinture', 'Hautes-Alpes'),
    'veronique-barbero':                     ('Véronique Barbero', 'Cartes photo & poésie', 'peinture', ''),
    'haifa-bonnevie-aquarelles-botaniques': ('Haïfa Bonnevie', 'Aquarelles botaniques · Atelier Modestine', 'peinture', 'Embrun'),
    'mabelura-couture-angelique':            ('Mabelura Couture', 'Angélique, couturière', 'textiles', 'Tallard'),
    'anne-la-vie-en-couleurs-laine-feutree': ('La vie en couleurs', 'Anne Lavelle, laine feutrée', 'textiles', ''),
    'le-verre-autrement-sylvie-peyra':       ('Le Verre Autrement', 'Sylvie Peyra, vitrail', 'metal-verre', 'Neffes'),
    'le-jardin-de-mylla':                    ('Le Jardin de Mylla', 'Mylla, fleurs figées & bijoux botaniques', 'bijoux', 'Briançon'),
    'pompons-et-bobinette-bp-creation':      ('Pompons & Bobinette', 'Muriel Gassin, bijoux & accessoires', 'bijoux', 'Hautes-Alpes'),
    'in-lapis-veritas-alain-besson':         ('In Lapis Veritas', 'Alain Besson, lapidaire bijoutier', 'bijoux', 'Salérans'),
    'jh-coutellerie-julien-hamard':          ('JH Coutellerie', 'Julien Hamard, coutelier d’art', 'metal-verre', 'Freissinières'),
    'l-atelier-de-sandra':                   ("L'atelier de Sandra", 'Bijoux & accessoires', 'bijoux', ''),
    'cyantasia':                             ('Cyantasia', 'Claire, cyanotypes', 'bijoux', ''),
    'saponine-et-sacados':                   ('Saponine & Sacàdos', 'Sabine, savons à froid', 'bien-etre', 'Sigoyer'),
    'myriam-yaffee-oleaflor':                ('Oleaflor', 'Myriam Yaffee, paysanne-herboriste', 'bien-etre', 'Hautes-Alpes'),
    'ceibo-artisane-cueilleuse':             ('Ceibo', 'Artisane cueilleuse', 'bien-etre', ''),
    'arteralya-ferme-florale':               ('Arteralya', 'Microferme florale, douceurs bio', 'gourmandises', 'Savines-le-Lac'),
    'l-anthecime-magali':                    ('L’Anthécime', 'Magali, biscuiterie sucrée & salée', 'gourmandises', 'Vinon-sur-Verdon'),
    'les-abeilles-de-lucie':                 ('Les abeilles de Lucie', 'Lucie Gantes, apicultrice', 'gourmandises', 'L’Épine'),
    'kreativ-macrame-kristina-lillethun': ('Kreativ Macramé', 'Kristina Lillethun, macramé', 'textiles', ''),
    'une-coccinelle-sur-un-fil-sandra-moreno-mayor': ('Une Coccinelle sur un Fil', 'Sandra Moreno Mayor, couture', 'textiles', ''),
    'crycina-christine-zoonekyndt': ('Crycina', 'Christine Zoonekyndt, sacs & porte-monnaie en liège', 'textiles', ''),
    'damelo-elodie-villain': ('Damelo', 'Élodie Villain, créations en bois', 'terre-bois', ''),
    'le-rabot-des-bois-tom-minaudo': ('Le Rabot des Bois', 'Tom Minaudo, menuisier créateur', 'terre-bois', ''),
    'didier-mesange-peintre': ('Didier Mésange', 'Peintre', 'peinture', ''),
    'mathis-neuhauser-photographe-animalier': ('Mathis Neuhauser', 'Photographe animalier', 'peinture', ''),
    'marie-christine-jacot-peintre': ('Marie-Christine Jacot', 'Peintre', 'peinture', ''),
    'la-fee-des-delices-jihanne': ('La Fée des Délices', 'Jihanne, tisanes & cosmétiques', 'bien-etre', ''),
    'les-sens-de-violette-violette-lyons': ('Les Sens de Violette', 'Violette Lyons, huiles & cosmétiques', 'bien-etre', ''),
}

# =====================================================================
# 4. ATELIERS PROPOSÉS (par créateur) — « None » = à compléter
#    Chaque champ à None s'affiche « à préciser » sur le site.
# =====================================================================
ATELIERS = [
    dict(id='aquarelle', titre='Aquarelle créative', createur='Haïfa Bonnevie', tel='06 68 98 34 54', fiche='haifa-bonnevie-aquarelles-botaniques',
         photo='aquarelle-atelier-rue.jpg',
         texte="Un tableau au format A5 sur le thème de votre choix, guidé pas à pas : techniques, essais d'aplats et de dégradés, croquis puis mise en couleur. Été comme hiver, un vrai moment de déconnexion.",
         duree='2 h', public='Ados et adultes', tarif='15 € / personne', materiel='Matériel fourni',
         article='aquarelle-libre-creative-avec-haifa-bonnevie'),
    dict(id='laine', titre='Laine feutrée', createur='Anne Lavelle', tel='06 08 03 95 85', fiche='anne-la-vie-en-couleurs-laine-feutree',
         photo='laine-ete-03.jpg',
         texte="Plonger les mains dans la laine colorée et apprendre les gestes du feutrage : boules de Noël, cadeaux originaux, petites pièces ou mobiles multicolores.",
         duree='2 h', public='Petits et grands', tarif='30 € adulte · 15 € enfant', materiel='Matériel fourni',
         article='atelier-enchanteur-de-laine-feutree-d-anne-un-moment-creatif-pour-petits-et-grands'),
    dict(id='poterie', titre='Poterie', createur='Virginie Loyer – Tarrataterre', tel='06 02 21 65 18', fiche='tarrataterre-virginie-loyer',
         photo='atelier-tarataterre-toi-modeleur-de-citrouilles-en-argile-01.jpg',
         texte="Donner forme à l'argile avec les conseils d'une tourneuse passionnée. Séances enfants et adultes ; chaque création est cuite puis récupérée.",
         duree='1 h enfants · 2 h adultes', public='Enfants et adultes', tarif='30 € adulte · 15 € enfant', materiel='Terre fournie',
         article='atelier-tarataterre-toi-modeleur-de-citrouilles-en-argile'),
    dict(id='sumie', titre='Peinture japonaise (Sumi-e)', createur='Estelle Grisot', tel='06 86 03 95 85', fiche='estelle-grisot-artiste-peintre-enseignante',
         photo='estelle-grisot-artiste-peintre-enseignante-02.jpg',
         texte="L'art de l'encre japonaise : le geste, la spontanéité et la transparence, pour créer ses propres cartes de vœux.",
         duree='2 h 30', public='Adultes', tarif='30 € / adulte', materiel=None, article=None),
    dict(id='cyanotype', titre='Cyanotype', createur='Claire – Cyantasia', tel=None, fiche='cyantasia',
         photo='cyanotype-atelier.jpg',
         texte="Découvrir le cyanotype, ce tirage photographique du XIXe siècle qui révèle au soleil des empreintes blanches sur fond bleu : herbes, fleurs, fougères et dentelles composent cartes, marque-pages et petits tableaux à rapporter chez soi.",
         duree=None, public=None, tarif=None, materiel='Matériel fourni', article=None),
    dict(id='vegetal', titre='Créations végétales', createur='Anahi Berger – Ceibo', tel='07 66 11 07 76', fiche='ceibo-artisane-cueilleuse',
         photo='vegetal.jpg',
         texte="Glands, mousses, écorces et feuilles séchées deviennent de petits personnages et décorations de saison.",
         duree='1 h 30', public='Enfants dès 6 ans', tarif='15 €', materiel=None, article=None),
    dict(id='plantes', titre='Balade plantes sauvages', createur='Ceibo, artisane cueilleuse', tel=None, fiche='ceibo-artisane-cueilleuse',
         photo='ceibo-artisane-cueilleuse-02.jpg',
         texte="Partir à la rencontre des plantes comestibles et médicinales : les reconnaître, les identifier et comprendre leurs usages.",
         duree=None, public=None, tarif=None, materiel=None, article=None),
    dict(id='bois', titre='Atelier bois', createur='Tom – Le Rabot des Bois', tel=None, fiche='le-rabot-des-bois-tom-minaudo',
         photo='la-fabrication-de-balais-de-sorciere-tom-le-menuisier-01.jpg',
         texte="Bois naturel, brindilles, ficelles et cordes : fabriquer un objet en bois de ses mains, comme les célèbres balais de sorcière d'Halloween.",
         duree=None, public='Enfants et adultes', tarif=None, materiel='Matériel fourni',
         article='la-fabrication-de-balais-de-sorciere-tom-le-menuisier'),
]

# =====================================================================
# 5. AGENDA DU MOIS — une ligne par séance (date au format AAAA-MM-JJ).
#    Les séances passées disparaissent toutes seules du site.
# =====================================================================
AFFICHE = 'affiche-2026-12.jpg'
AGENDA_MOIS = 'Décembre 2026'
AGENDA_EXEMPLE = False
AGENDA = [
    dict(d='2026-12-06', atelier='laine',     heure='10h – 12h',     prix='30 € · enfant 15 €', note='Boules de Noël et cadeaux originaux'),
    dict(d='2026-12-06', atelier='aquarelle', heure='14h – 16h',     prix='15 €', note='Ados et adultes'),
    dict(d='2026-12-09', atelier='vegetal',   heure='13h – 14h30',   prix='15 €', note='Enfants dès 6 ans'),
    dict(d='2026-12-09', atelier='aquarelle', heure='14h – 16h',     prix='15 €', note='Ados et adultes'),
    dict(d='2026-12-13', atelier='laine',     heure='10h – 12h',     prix='30 € · enfant 15 €', note='Boules de Noël et cadeaux originaux'),
    dict(d='2026-12-13', atelier='aquarelle', heure='14h – 16h',     prix='15 €', note='Ados et adultes'),
    dict(d='2026-12-14', atelier='sumie',     heure='10h – 12h30',   prix='30 €', note='Création de cartes de vœux'),
    dict(d='2026-12-14', atelier='poterie',   heure='13h30 – 15h30', prix='30 €', note='Séance adultes'),
    dict(d='2026-12-16', atelier='vegetal',   heure='13h – 14h30',   prix='15 €', note='Enfants dès 6 ans'),
    dict(d='2026-12-23', atelier='aquarelle', heure='14h – 16h',     prix='15 €', note='Thème Noël'),
    dict(d='2026-12-27', atelier='poterie',   heure='13h30 – 14h30', prix='15 €', note='Séance enfants'),
    dict(d='2026-12-30', atelier='aquarelle', heure='14h – 16h',     prix='15 €', note='Thème Noël'),
]

# =====================================================================
# Corrections de contenu des fiches
# =====================================================================
TITLE_FIX = {
    'estelle-grisot-artiste-peintre-enseignante': 'Estelle Grisot – Artiste peintre & enseignante',
    'la-fabrication-de-balais-de-sorciere-tom-le-menuisier': 'La fabrication de balais de sorcière, Tom le menuisier',
}
LINK_FIX = {'https://www.atelier-bonnevie.fr/atelier-modestine': 'https://www.haifabonnevie.com',
            'www.atelier-bonnevie.fr/atelier-modestine': 'haifabonnevie.com'}

def short_date(d): return d.split(' à ')[0] if d else ''

for a in arts:
    a['title'] = TITLE_FIX.get(a['slug'], a['title'])
    body = []
    for b in a['body']:
        for o, n in LINK_FIX.items(): b = b.replace(o, n)
        b = b.replace('<a href=', '<a target="_blank" rel="noopener" href=')
        body.append(b)
    a['body'] = body
    a['images'] = imap.get(f"{a['section']}__{a.get('id','')}", a['images'])
# Photos remplacées ou ajoutées
ART_IMG = {
    'ceibo-artisane-cueilleuse': ['ceibo-artisane-cueilleuse-01.jpg', 'ceibo-artisane-cueilleuse-04.jpg'],
    'cyantasia': ['cyantasia-stand-%02d.jpg' % i for i in range(1, 5)] + ['cyantasia-%02d.jpg' % i for i in range(1, 5)],
    'tarrataterre-virginie-loyer': ['tarrataterre-stand-01.jpg', 'tarrataterre-stand-02.jpg'] + ['tarrataterre-virginie-loyer-%02d.jpg' % i for i in range(1, 5)],
    'saponine-et-sacados': ['saponine-stand-%02d.jpg' % i for i in range(1, 6)] + ['saponine-et-sacados-%02d.jpg' % i for i in range(1, 7)],
    'les-abeilles-de-lucie': ['abeilles-lucie-%02d.jpg' % i for i in range(1, 4)] + ['les-abeilles-de-lucie-%02d.jpg' % i for i in range(1, 4)],
    'myriam-yaffee-oleaflor': ['oleaflor-stand-01.jpg', 'oleaflor-stand-02.jpg', 'oleaflor-stand-03.jpg'] + ['myriam-yaffee-oleaflor-%02d.jpg' % i for i in range(1, 5)],
    'anne-la-vie-en-couleurs-laine-feutree': ['anne-laine-%02d.jpg' % i for i in range(1, 11)],
    'atelier-enchanteur-de-laine-feutree-d-anne-un-moment-creatif-pour-petits-et-grands': ['laine-ete-03.jpg', 'laine-ete-01.jpg', 'laine-ete-02.jpg', 'anne-portrait.jpg'],
    'aquarelle-libre-creative-avec-haifa-bonnevie': ['aquarelle-atelier-rue.jpg', 'facade-ete.jpg', 'aquarelle-atelier-sourires.jpg', 'aquarelle-table.jpg', 'aquarelle-libre-creative-avec-haifa-bonnevie-01.jpg', 'aquarelle-libre-creative-avec-haifa-bonnevie-02.jpg'],
    'la-fabrication-de-balais-de-sorciere-tom-le-menuisier': ['balais-facade.jpg', 'la-fabrication-de-balais-de-sorciere-tom-le-menuisier-01.jpg', 'la-fabrication-de-balais-de-sorciere-tom-le-menuisier-02.jpg'],
}
arts.append(dict(section='ateliers', slug='fleurs-en-crepon-avec-haifa-bonnevie', title='Fleurs en papier crépon avec Haïfa Bonnevie', date='',
    body=['<p>Le temps d’un atelier en terrasse, devant la boutique, les participants ont façonné leurs propres <strong>fleurs en papier crépon</strong> : pétales découpés, étirés et modelés un à un, puis assemblés en bouquets aux couleurs de l’été.</p>',
          '<p>Un moment <strong>simple et joyeux</strong>, accessible à tous, où chacun est reparti avec une fleur qui ne fanera jamais.</p>'],
    images=['crepon-03.jpg', 'crepon-01.jpg', 'crepon-02.jpg']))

# Mots essentiels mis en gras (première occurrence dans chaque fiche)
GRAS = {
    'en-vie-de-bois-diane-magallon-menuisiere-ebeniste': ['savoir-faire artisanal', 'Hautes-Alpes', 'lac de Serre-Ponçon', 'Diane Magallon', 'En Vie de Bois', 'bois massif', 'Menuisière-ébéniste', 'pièces uniques', 'authenticité, esthétique et fonctionnalité', 'Mobilier', 'aménagements sur mesure', 'jeux en bois', 'objets décoratifs personnalisables', 'reconversion professionnelle', 'menuiserie traditionnelle', 'belles essences de bois', 'Pin sylvestre, frêne, merisier', 'créations durables', 'en scierie', 'artisanat authentique', 'approche plus durable'],
    'anne-vandenhove-sculptrice-ceramiste': ['Les Puissantes', 'corps féminin', 'singularité, sa force et sa résilience', 'femmes fortes', 'thérapie', 'l’humain et la nature', 'émaux brillants', 'jus d’oxydes', 'cuisson Raku', 'imprévu et de hasard', 'reflets de la Durance', 'puissance et délicatesse', 'Paris et Embrun', 'sculpture et de la céramique', 'modelage', 'Fol Été de la Céramique 2026'],
    'ceibo-artisane-cueilleuse': ['plantes sauvages', 'nature', 'partage ses connaissances', 'Cosmétiques naturels', 'préparations végétales', 'boissons fermentées', 'savoir-faire artisanal', 'ingrédients naturels', 'faire soi-même', 'gestes simples et naturels', 'comestibles et médicinales', 'propriétés et leurs usages'],
    'elise-baron-artiste-peintre-et-illustratrice': ['beauté du monde', 'école Pivaut d’Arts Appliqués', 'voyages à travers le monde', 'portraitiste', 'concept artist', 'illustration indépendante', 'Hautes-Alpes', 'montagnes majestueuses', 'lac de Serre-Ponçon', 'peintures et illustrations', 'regard sensible et singulier', 'poésie et d’évasion'],
    'estelle-grisot-artiste-peintre-enseignante': ['transparence, poésie et nature', 'Briançon', 'artiste peintre', 'enseignante en arts visuels', 'vingt ans', 'aquarelle', 'peinture de paysage', 'Sumi-e', 'peinture traditionnelle japonaise à l’encre', 'le geste, la spontanéité et la transparence', 'encre de Chine', 'délicatesse et de sensibilité'],
    'les-jouets-du-queyras': ['créations en bois', 'esprit de la montagne', 'plaisir de jouer', 'jeux pour enfants', 'animaux en bois', 'souvenirs de montagne', 'supports pour médailles de ski ESF', 'plaisir, authenticité et esprit montagnard', 'idées originales à offrir'],
    'veronique-barbero': ['La beauté est là', 'nature', 'forme, une texture', 'collecte', 'Je récolte sans rien prendre', 'écrits', 'cartes', 'photo et poésie'],
}
def mettre_gras(body, mots):
    out = list(body)
    for m in mots:
        for i, para in enumerate(out):
            j = para.find(m)
            if j >= 0 and para.rfind('<strong>', 0, j) <= para.rfind('</strong>', 0, j):
                out[i] = para[:j] + '<strong>' + m + '</strong>' + para[j + len(m):]
                break
    return out
for a in arts:
    if a['slug'] in ART_IMG: a['images'] = ART_IMG[a['slug']]
    if a['slug'] in GRAS: a['body'] = mettre_gras(a['body'], GRAS[a['slug']])
    if a['slug'] == 'cyantasia':
        a['body'] = a['body'] + ['<h2>À la boutique</h2><p>Le coin bleu de la caverne, près de la vitrine : des <strong>abat-jours et lampes</strong> où le cyanotype se marie à des tissus vintage aux motifs orange et fleuris, des <strong>tableaux sur tambour à broder</strong> (dentelle, hirondelle, nuages, feuillages…), des pochettes, et toute une ligne de <strong>bijoux</strong> : boucles d’oreilles, bracelets en cuir ou en liège et cabochons en cyanotype.</p>', '<p>Claire anime aussi des <strong>ateliers de cyanotype</strong> : composer avec des herbes, des fleurs et des dentelles, puis laisser le soleil révéler le bleu, pour repartir avec ses propres cartes et marque-pages. Dates et réservation sur la <a href="../../ateliers/">page des ateliers</a>.</p>']
    if a['slug'] == 'tarrataterre-virginie-loyer':
        a['body'] = a['body'] + ['<h2>À la boutique</h2><p>Sur son stand, ses pièces en grès aux éclaboussures turquoise et brunes : <strong>bols, mugs, gobelets, vases, pichets, assiettes</strong>, coupelles en forme de feuille, porte-savons, théières et petites maisons lanternes. Et pour offrir une expérience, Virginie propose aussi des <strong>bons cadeaux pour un atelier de poterie</strong> (adulte, duo ou parent-enfant).</p>',
                                 '<p>À côté de la poterie, vous trouverez les douceurs de la microferme florale <a href="../arteralya-ferme-florale/"><strong>Arteralya</strong></a>, à Savines-le-Lac.</p>']
    if a['slug'] == 'saponine-et-sacados':
        a['body'] = a['body'] + ['<h2>À la boutique</h2><p>Installée à <strong>Sigoyer, au pied de la Céüze</strong>, Sabine présente toute sa gamme de savons de toilette et shampoings : <strong>Fol’avoine</strong> à l’huile d’amande douce et à l’avoine des Hautes-Alpes, <strong>Lauréat</strong> aux baies de laurier, <strong>Nomade</strong> au charbon végétal (savon, shampoing et dentifrice à la fois), <strong>GR20</strong>, <strong>Estive</strong>, <strong>Céüzette au miel</strong> ou <strong>Lait lavande de Céüze</strong>, aussi en format rond « petit voyageur » à suspendre.</p>',
                                 '<p>On y trouve aussi ses <strong>lotions après-shampoing</strong> à l’hydrolat et au vinaigre (camomille romaine, romarin, ortie…), ses éponges et <strong>sauve-savon en loofah</strong>, le pochon de voyage, et de jolis <strong>coffrets cadeaux</strong> : un savon en spirale et son porte-savon en loofah, glissés dans une boîte en papier origami.</p>',
                                 '<p>Plus d’infos sur <a href="https://www.saponineetsacados.com">saponineetsacados.com</a></p>']
    if a['slug'] == 'les-abeilles-de-lucie':
        a['body'] = a['body'] + ['<p><strong>Lucie Gantes</strong> est <strong>apicultrice transhumante</strong>, installée à L’Épine dans les Hautes-Alpes. Par respect pour ses abeilles, elle les emmène passer l’hiver au bord de la Méditerranée, puis les installe au printemps au plus près des floraisons, en les déplaçant de nuit.</p>',
                                 '<h2>À la boutique</h2><p>Ses miels (lavande, lavande vraie, toutes fleurs, montagne, châtaignier…) mais aussi des gourmandises à base de miel : <strong>nougat</strong>, <strong>moutarde au miel et au vinaigre de miel</strong>, <strong>vinaigre au miel</strong>, <strong>hydromel moelleux</strong> et petites douceurs. De belles idées pour garnir une boîte de Noël !</p>']
    if a['slug'] == 'myriam-yaffee-oleaflor':
        a['body'] = a['body'] + ['<p>Les plantes sont <strong>cueillies ou cultivées à Rabou</strong>, dans les Hautes-Alpes, et la gamme porte la mention <strong>Nature &amp; Progrès</strong>. À la boutique, on retrouve ses incontournables : le <strong>baume des miracles</strong>, le <strong>baume des bobos</strong> (achillée, lavande, millepertuis), le <strong>baume chauffant</strong> des sportifs, l’<strong>huile de fleurs d’arnica</strong>, l’huile de massage <em>Souplesse</em>, les soins du visage comme le sérum sublimant, ou encore le baume à lèvres à la propolis.</p>',
                                 '<p>Pour offrir, Myriam compose de jolis <strong>coffrets</strong> : <em>Découverte</em>, <em>Sportif</em>, <em>Belle mine</em> ou <em>Essentiel visage &amp; corps</em>, tous 100 % fabriqués dans les Hautes-Alpes. Des testeurs sont à votre disposition sur le stand.</p>']
    if a['slug'] == 'anne-la-vie-en-couleurs-laine-feutree' and len(a['body']) < 3:
        a['body'] += ['<p>Dans son univers, tout est <strong>doux, coloré et fait main</strong> : fleurs de laine qui grimpent le long des treillages, boules de Noël à pois et à étoiles, couronnes et petits sapins, suspensions de pastilles multicolores, colliers et boucles d’oreilles en laine feutrée, pochettes, porte-clés en spirale, vide-poches et abat-jour fleuris.</p>',
                      '<p>Anne partage aussi son savoir-faire lors d’<strong>ateliers de laine feutrée</strong> à la boutique, pour petits et grands.</p>']
covers['fleurs-en-crepon-avec-haifa-bonnevie'] = 'crepon-03.jpg'
arts.append(dict(section='galerie', slug='le-verre-autrement-sylvie-peyra', title='Le Verre Autrement – Sylvie Peyra', date='',
    body=['<p><em>Des morceaux de verre de toutes les couleurs peuvent donner des objets de décoration uniques.</em></p>',
          '<p>Installée à <strong>Neffes</strong>, dans les Hautes-Alpes, <strong>Sylvie Peyra</strong> crée ses pièces en <strong>vitrail</strong> selon la <strong>méthode Tiffany</strong>, une technique née au XIXe siècle : chaque morceau de verre est découpé, bordé puis soudé à la main pour former un objet unique.</p>',
          '<p>Oiseaux à piquer dans les pots, chats, chouettes, anges, étoiles, visages stylisés posés sur leur socle de bois et décorations de Noël : ses créations <strong>jouent avec la lumière</strong> et colorent les fenêtres comme les intérieurs.</p>',
          '<p>À découvrir à la Caverne aux Merveilles.</p>',
          '<p><strong>Le Verre Autrement (LVA)</strong> · Sylvie Peyra · 06 98 58 79 86</p>'],
    images=['le-verre-autrement-0%d.jpg' % i for i in range(1, 7)]))
covers['le-verre-autrement-sylvie-peyra'] = 'le-verre-autrement-01.jpg'
arts.append(dict(section='galerie', slug='in-lapis-veritas-alain-besson', title='In Lapis Veritas – Alain Besson', date='',
    body=['<p><em>De la matière brute au bijou unique, un art ancestral de sublimer la nature.</em></p>',
          '<p>Passionné depuis longtemps par les <strong>minéraux</strong>, trésors de la nature et témoins de l’histoire de la Terre, <strong>Alain Besson</strong> s’est formé en autodidacte à la <strong>taille des pierres</strong>, puis à la <strong>bijouterie</strong>.</p>',
          '<p>Depuis la nuit des temps, le bijou tient un rôle symbolique fort, bien au-delà de l’esthétique, et les minéraux y occupent une place centrale. C’est dans cet esprit qu’il propose une collection inspirée de <strong>cultures et d’époques diverses</strong> : bagues en argent serties d’agate, de labradorite, de larimar ou de maw sit sit, pendentifs en jaspe, turquoise ou opale…</p>',
          '<p><strong>Offrez un bon cadeau !</strong> Taille, couleur, forme de pierre : difficile de choisir une bague à offrir ? Le bon cadeau permet à la personne de se faire faire une <strong>bague sur mesure</strong>, avec le choix entre trois types de montage et une vingtaine de pierres différentes. À demander en caisse.</p>',
          '<p><strong>In Lapis Veritas</strong> · Alain Besson · 06 30 85 41 78 · <a href="https://inlapisveritas.fr">inlapisveritas.fr</a></p>'],
    images=['in-lapis-veritas-0%d.jpg' % i for i in range(1, 5)]))
covers['in-lapis-veritas-alain-besson'] = 'in-lapis-veritas-01.jpg'
arts.append(dict(section='galerie', slug='jh-coutellerie-julien-hamard', title='JH Coutellerie – Julien Hamard', date='',
    body=['<p><em>Coutelier d’art : couteaux de poche, couteaux de cuisine, chasse et outdoor.</em></p>',
          '<p>Installé à <strong>Freissinières</strong>, <strong>Julien Hamard</strong> façonne à la main des couteaux uniques, reconnaissables à leur poinçon « JH » : <strong>couteaux de cuisine</strong>, <strong>couteaux de poche</strong> avec leur étui en cuir cousu, lames en acier ou en damas, et coffrets de couteaux de table.</p>',
          '<p>Pour les manches, il travaille un large choix de <strong>bois naturels et de bois stabilisés</strong> : loupes, ébène, bouleau madré, bois teintés aux reflets bleus ou verts… chaque pièce est unique.</p>',
          '<p><strong>Sur mesure :</strong> prenez contact avec lui pour créer ensemble le couteau de vos rêves, en choisissant la forme, le métal de la lame et le matériau du manche.</p>',
          '<p><strong>Entretien :</strong> lavez votre couteau à la main directement après chaque utilisation (pas de lave-vaisselle), essuyez lame et manche avec un chiffon doux, et nourrissez le manche régulièrement (cire ou huile de lin).</p>',
          '<p><strong>JH Coutellerie</strong> · Julien Hamard · 06 29 57 48 32 · Instagram <a href="https://instagram.com/jhcoutellerie">@jhcoutellerie</a></p>'],
    images=['jh-coutellerie-0%d.jpg' % i for i in range(1, 5)]))
covers['jh-coutellerie-julien-hamard'] = 'jh-coutellerie-01.jpg'
arts.append(dict(section='galerie', slug='atelier-ellipse-christele-bergeret', title='Atelier Ellipse – Christèle Bergeret, tourneuse sur bois', date='',
    body=['<p><em>S’inspirer et résonner dans la nature. Toucher le bois, éprouver la matière…</em></p>',
          '<p><strong>Christèle Bergeret</strong> est <strong>tourneuse sur bois</strong>. Dans son <strong>Atelier Ellipse</strong>, elle part d’essences <strong>locales</strong>, qu’elle collecte, manipule et éprouve avant de les mettre sur le tour, pour révéler le caractère singulier de chaque bois et faire dialoguer les textures.</p>',
          '<p>À la gouge, le bois brut devient des <strong>formes douces et harmonieuses</strong> : bols et coupelles, boîtes à couvercle, vases et soliflores, coupes associées au verre, mais aussi des <strong>bijoux</strong> (bracelets, boucles d’oreilles, pendentifs) où le bois rencontre le métal argenté.</p>',
          '<p>Chêne, noyer, olivier, frêne, if, érable… chaque pièce est unique, et l’étiquette indique les essences qui la composent. Des objets à la fois <strong>décoratifs et utiles</strong>, à découvrir sur son étagère lumineuse au fond de la boutique.</p>',
          '<p><strong>Atelier Ellipse</strong> · Christèle Bergeret · Alpes-de-Haute-Provence · <a href="https://atelier-ellipse.fr">atelier-ellipse.fr</a></p>'],
    images=['atelier-ellipse-%02d.jpg' % i for i in (2, 1, 3, 4)]))
covers['atelier-ellipse-christele-bergeret'] = 'atelier-ellipse-02.jpg'
arts.append(dict(section='galerie', slug='bart-musschoot-sculptures-lampes-bois', title='Bart Musschoot – Sculptures et lampes en bois', date='',
    body=['<p><strong>Bart Musschoot</strong> sculpte le <strong>bois local</strong> et le transforme en objets qui éclairent la maison : <strong>lampes champignons</strong>, <strong>lampadaires</strong> taillés dans des branches et du bois flotté posés sur une dalle de pierre, <strong>lampes « grimpeur »</strong> où un petit alpiniste s’attaque à un bloc de roche, mais aussi coupes sculptées, spatules et petites pièces décoratives.</p>',
          '<p>Chaque lampe est <strong>unique</strong> : les nœuds, les fentes et les veines du bois restent visibles et donnent son caractère à chaque champignon.</p>',
          '<p>Toutes ses créations sont à découvrir dans le coin bois de la boutique, près de la vitrine.</p>'],
    images=['bart-musschoot-%02d.jpg' % i for i in (2, 1, 3, 4)]))
covers['bart-musschoot-sculptures-lampes-bois'] = 'bart-musschoot-03.jpg'
arts.append(dict(section='galerie', slug='mabelura-couture-angelique', title='Mabelura Couture – Angélique, couturière', date='',
    body=['<p><em>Créatrice locale, couturière et amoureuse des étoffes.</em></p>',
          '<p><strong>Angélique</strong> est couturière et créatrice de <strong>sacs et d’accessoires en tissu</strong>. Dans son atelier de <strong>Tallard</strong>, elle confectionne des <strong>pièces uniques</strong>, pour les femmes comme pour les p’tits bouts d’chou.</p>',
          '<p>À la boutique, vous trouverez ses <strong>sacs banane</strong> en bouclette, velours côtelé ou tissus imprimés, des <strong>portefeuilles</strong> à rabat fleuri et fermoir doré, des <strong>porte-monnaie</strong> moelleux dans toutes les couleurs, des trousses, des <strong>lingettes lavables</strong> et bien d’autres petites créations, toutes cousues main et reconnaissables à leur petit drapeau bleu-blanc-rouge.</p>',
          '<p><strong>Mabelura Couture</strong> · Angélique · Tallard · <a href="https://mabeluracouture.fr">mabeluracouture.fr</a> · Instagram <a href="https://www.instagram.com/mabeluracouture/">@mabeluracouture</a></p>'],
    images=['mabelura-%02d.jpg' % i for i in range(1, 6)]))
covers['mabelura-couture-angelique'] = 'mabelura-01.jpg'
arts.append(dict(section='galerie', slug='le-jardin-de-mylla', title='Le Jardin de Mylla – fleurs figées et cueillette botanique', date='',
    body=['<p><strong>Mylla</strong> est créatrice florale et artisane, installée à <strong>Briançon</strong>, au cœur des Hautes-Alpes. À travers <strong>Le Jardin de Mylla</strong>, elle crée des <strong>bijoux et des décorations botaniques</strong> à partir de <strong>vraies fleurs</strong>, fraîchement cueillies, surtout dans les Hautes-Alpes et au fil de ses voyages, dans le respect du vivant et au rythme des floraisons.</p>',
          '<p>Les fleurs sont utilisées sans traitement préalable, puis <strong>figées</strong> selon un procédé artisanal qui préserve leur relief et leur poésie. Les collections changent avec les saisons : chaque pièce est <strong>unique</strong> et signée à la main, au dos d’un pétale ou du support. Une démarche à la croisée de l’art, de l’artisanat et du vivant, pour faire connaître et aimer la flore alpine.</p>',
          '<p>Mylla cueille aussi elle-même des <strong>feuilles et des baies sauvages</strong> en montagne, séchées puis proposées pour les infusions, ainsi que des graines de fleurs à semer.</p>',
          '<p><strong>Le Jardin de Mylla</strong> · Briançon · Instagram <a href="https://www.instagram.com/le_jardin_de_mylla/">@le_jardin_de_mylla</a> · commandes et envois partout en France</p>'],
    images=['jardin-mylla-%02d.jpg' % i for i in range(1, 8)]))
covers['le-jardin-de-mylla'] = 'jardin-mylla-01.jpg'
arts.append(dict(section='galerie', slug='arteralya-ferme-florale', title='Arteralya – microferme florale à Savines-le-Lac', date='',
    body=['<p><strong>Arteralya</strong> est une <strong>micro-ferme florale</strong> installée à <strong>Savines-le-Lac</strong>, au bord du lac de Serre-Ponçon, cultivée en <strong>agriculture biologique</strong>. On y fait pousser des <strong>fleurs comestibles et médicinales</strong>, des plantes aromatiques et des petits fruits, et l’on y ramasse les fleurs sauvages de montagne.</p>',
          '<p>Une fois séchées, les fleurs sont transformées sur place en <strong>douceurs artisanales</strong> : <strong>tisanes florales</strong>, <strong>guimauves</strong> (à la menthe douce…), <strong>biscuits sucrés et salés</strong>, <strong>sirops</strong> comme le sirop de menthe, et la <strong>frenette</strong>.</p>',
          '<h2>La frenette, la boisson qui pétille naturellement</h2><p>Une boisson <strong>fermentée naturellement et sans alcool</strong>, à base d’infusion de feuilles de frêne, à servir bien fraîche. Plusieurs recettes : <em>Nature</em>, la plus simple, avec une pointe de citron ; <em>La Reinette</em>, qui marie le frêne à la reine-des-prés ; et <em>L’Hibernale</em>, entre frêne et pomme, pour les soirées au coin du poêle.</p>',
          '<p>À la boutique, les sachets se glissent dans de petits coffrets <em>Plaisir d’offrir</em>, parfaits pour une boîte de Noël. Arteralya est aussi la ferme de <a href="../tarrataterre-virginie-loyer/">Virginie Loyer, la potière de Tarrataterre</a>. L’été, la ferme accueille parfois les visiteurs pour un goûter préparé avec ses produits (sur inscription).</p>',
          '<p><strong>Arteralya</strong> · ferme florale · Savines-le-Lac · <a href="https://www.arteralya.fr">arteralya.fr</a></p>'],
    images=['arteralya-%02d.jpg' % i for i in range(1, 5)]))
covers['arteralya-ferme-florale'] = 'arteralya-01.jpg'
arts.append(dict(section='galerie', slug='pompons-et-bobinette-bp-creation', title='Pompons & Bobinette – BP Création, bijoux et accessoires', date='',
    body=['<p><strong>Muriel Gassin</strong> crée sous la marque <strong>BP Création</strong> (Pompons &amp; Bobinette) des <strong>bijoux fantaisie</strong> et des <strong>accessoires de mode</strong>, entièrement faits main dans les Hautes-Alpes. Des modèles uniques, et sur mesure à la demande.</p>',
          '<p>Côté bijoux : <strong>boucles d’oreilles en perles tissées</strong> aux franges colorées, <strong>sautoirs</strong> à plume émaillée, colliers de pierres et de perles, bracelets fins. Côté accessoires : <strong>sacs banane</strong>, cabas, <strong>trousses</strong> et pochettes en bouclette moelleuse, et de jolies pièces en <strong>papier kraft lavable</strong>, une matière légère et résistante qui ressemble au cuir, comme ses pochettes de téléphone à fermoir.</p>',
          '<p><strong>Pompons &amp; Bobinette</strong> · BP Création · Muriel Gassin · <a href="https://www.pomponbobinette.fr">pomponbobinette.fr</a></p>'],
    images=['pompons-bobinette-%02d.jpg' % i for i in range(1, 6)]))
covers['pompons-et-bobinette-bp-creation'] = 'pompons-bobinette-01.jpg'
arts.append(dict(section='galerie', slug='l-anthecime-magali', title='L’Anthécime – biscuiterie sucrée et salée par Magali', date='',
    body=['<p>Née d’une passion pour la pâtisserie, <strong>L’Anthécime</strong> est la jeune biscuiterie de <strong>Magali</strong>, à Vinon-sur-Verdon. Elle y prépare des <strong>biscuits</strong>, des <strong>pralinés</strong>, de la pâte à tartiner et des <strong>amandes salées</strong>, avec des matières premières rigoureusement sélectionnées, <strong>sans conservateurs ni arômes artificiels</strong>. De nouvelles recettes arrivent tout au long de l’année.</p>',
          '<p>À la boutique : des <strong>biscuits à la farine de sarrasin</strong> (chocolat, citron-pavot…), des <strong>sablés</strong> au cacao, à la vanille ou à la cannelle, des <strong>amandes salées</strong> aux épices (curry, paprika…) et, pour les fêtes, ses <strong>biscuits de Noël</strong> à l’orange confite et aux épices, ainsi qu’un <strong>coffret de Noël</strong> réunissant un sablé cannelle, des biscuits de Noël et un sarrasin chocolat.</p>',
          '<p><em>À conserver à l’abri de l’humidité et de la lumière ; les pralinés ne se mettent pas au réfrigérateur.</em></p>',
          '<p><strong>Les gourmandises de L’Anthécime</strong> · Magali · <a href="https://anthecime.fr">anthecime.fr</a> · Instagram <a href="https://www.instagram.com/anthecime/">@anthecime</a></p>'],
    images=['anthecime-%02d.jpg' % i for i in range(1, 5)]))
covers['l-anthecime-magali'] = 'anthecime-01.jpg'
# --- Créateurs dont les photos arrivent bientôt ---
arts.append(dict(section='galerie', slug='kreativ-macrame-kristina-lillethun', title='Kreativ Macramé', date='', body=['<p><strong>Kristina Lillethun</strong> noue la corde de coton pour créer des pièces en <strong>macramé</strong> : suspensions, décorations murales et petits objets pour la maison, faits main avec patience, nœud après nœud.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['kreativ-macrame-kristina-lillethun'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='une-coccinelle-sur-un-fil-sandra-moreno-mayor', title='Une Coccinelle sur un Fil', date='', body=['<p><strong>Sandra Moreno Mayor</strong> imagine et coud à la main des <strong>créations textiles</strong> colorées sous le nom d’<strong>Une Coccinelle sur un Fil</strong>.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['une-coccinelle-sur-un-fil-sandra-moreno-mayor'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='crycina-christine-zoonekyndt', title='Crycina', date='', body=['<p><strong>Christine Zoonekyndt</strong> crée des <strong>sacs et porte-monnaie en liège</strong>, une matière naturelle, légère et résistante, qu’elle travaille à la main sous le nom de <strong>Crycina</strong>.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['crycina-christine-zoonekyndt'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='damelo-elodie-villain', title='Damelo', date='', body=['<p><strong>Élodie Villain</strong> façonne de jolies <strong>créations en bois</strong> sous le nom de <strong>Damelo</strong>, entre objets du quotidien et petites pièces décoratives.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['damelo-elodie-villain'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='le-rabot-des-bois-tom-minaudo', title='Le Rabot des Bois', date='', images=['tom-portrait.jpg', 'balais-facade.jpg', 'la-fabrication-de-balais-de-sorciere-tom-le-menuisier-01.jpg', 'la-fabrication-de-balais-de-sorciere-tom-le-menuisier-02.jpg'], body=['<p><strong>Tom</strong>, l’un des quatre fondateurs de la boutique, est <strong>menuisier créateur</strong>. Sous le nom du <strong>Rabot des Bois</strong>, il conçoit du <strong>mobilier</strong> et des <strong>structures en bois</strong>, d’intérieur comme d’extérieur, avec passion et dans le respect du bois et de la nature. Ses créations sont <strong>sur mesure</strong> et disponibles sur commande.</p><p>Il anime aussi des <strong>ateliers bois</strong> à la boutique, comme la fabrication des célèbres balais de sorcière : <a href="../../ateliers/la-fabrication-de-balais-de-sorciere-tom-le-menuisier/">retour en images</a>. Tom travaille aux côtés de Virginie, potière de <a href="../tarrataterre-virginie-loyer/">Tarrataterre</a>, et de leur microferme florale <a href="../arteralya-ferme-florale/">Arteralya</a>, à Savines-le-Lac.</p>']))
covers['le-rabot-des-bois-tom-minaudo'] = 'tom-portrait.jpg'
arts.append(dict(section='galerie', slug='didier-mesange-peintre', title='Didier Mésange', date='', body=['<p><strong>Didier Mésange</strong> est <strong>peintre</strong>. Ses <strong>toiles</strong> sont exposées à la boutique.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['didier-mesange-peintre'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='mathis-neuhauser-photographe-animalier', title='Mathis Neuhauser', date='', body=['<p><strong>Mathis Neuhauser</strong> est <strong>photographe animalier</strong>. Patience et affût lui permettent de saisir la <strong>faune sauvage des Hautes-Alpes</strong> dans des tirages à découvrir à la boutique.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['mathis-neuhauser-photographe-animalier'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='marie-christine-jacot-peintre', title='Marie-Christine Jacot', date='', body=['<p><strong>Marie-Christine Jacot</strong> est <strong>peintre</strong>. Ses <strong>œuvres</strong> sont à découvrir à la boutique.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['marie-christine-jacot-peintre'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='la-fee-des-delices-jihanne', title='La Fée des Délices', date='', body=['<p><strong>Jihanne</strong> prépare sous le nom de <strong>La Fée des Délices</strong> des <strong>tisanes</strong> et des <strong>cosmétiques</strong> aux plantes, avec soin et gourmandise.</p>', '<p class="bientot"><em>Photos et présentation détaillée à venir : en attendant, venez découvrir ses créations à la boutique.</em></p>'], images=[]))
covers['la-fee-des-delices-jihanne'] = 'a-venir.jpg'
arts.append(dict(section='galerie', slug='les-sens-de-violette-violette-lyons', title='Les Sens de Violette', date='', body=['<p><strong>Violette Lyons</strong> élabore sous le nom des <strong>Sens de Violette</strong> des <strong>huiles d’olive</strong> et des <strong>cosmétiques naturels à base de lait</strong> : crèmes, laits pour le corps, savons et soins doux pour la peau, à découvrir sur son étagère de la boutique.</p>'], images=['sens-violette-01.jpg', 'sens-violette-02.jpg']))
covers['les-sens-de-violette-violette-lyons'] = 'sens-violette-01.jpg'

arts.append(dict(section='galerie', slug='haifa-bonnevie-aquarelles-botaniques', title='Haïfa Bonnevie – Aquarelles botaniques', date='',
    body=['<p><em>Entre délicatesse botanique et poésie du vivant.</em></p>',
          '<p>Architecte d’intérieur et aquarelliste installée dans les montagnes des Hautes-Alpes, <strong>Haïfa Bonnevie</strong> a retrouvé le plaisir de l’aquarelle en observant la nature qui l’entoure. Les <strong>fleurs</strong> sont devenues son sujet de prédilection, aux côtés des <strong>oiseaux</strong> de nos montagnes : iris, magnolias, œillets, lys, ancolies, mésanges, grives…</p>',
          '<p>Ses aquarelles sont proposées en <strong>reproductions sur papier Rusticus 350 g</strong>, du marque-page au format A3, avec ou sans cadre, ainsi qu’en <strong>cartes</strong>. Les <strong>tableaux originaux</strong> sont également exposés à la boutique.</p>',
          '<h2>Le calendrier haut-alpin 2027</h2><p>Treize illustrations botaniques à l’aquarelle, <strong>fleurs et oiseaux des Hautes-Alpes</strong>, une pour chaque mois. En fin d’année, les illustrations se découpent pour devenir de petits tableaux à encadrer. Un marque-page est offert. Disponible à la boutique ou sur <a href="https://www.etsy.com/listing/4629663406">Etsy</a>.</p>',
          '<h2>Apprendre l’aquarelle</h2><p>Haïfa anime des <strong>ateliers d’aquarelle créative</strong> à la boutique, et des <strong>cours réguliers</strong> d’aquarelle botanique, croquis et perspective de janvier à juin, pour débutants comme confirmés. Plus d’infos sur <a href="https://www.haifabonnevie.com/atelier/cours">haifabonnevie.com</a>.</p>',
          '<p><strong>Atelier Modestine</strong> · Haïfa Bonnevie · <a href="https://www.haifabonnevie.com">haifabonnevie.com</a> · Boutique en ligne : <a href="https://ateliermodestine.etsy.com">Etsy</a></p>'],
    images=['haifa-aquarelle-%02d.jpg' % i for i in range(1, 9)]))
covers['haifa-bonnevie-aquarelles-botaniques'] = 'haifa-aquarelle-01.jpg'
for k, v in ART_IMG.items(): covers[k] = v[0]
ART = {a['slug']: a for a in arts}
ATL = {x['id']: x for x in ATELIERS}

# =====================================================================
# Gabarit commun
# =====================================================================
NAV = [('Accueil', ''), ('Nos créateurs', 'galerie/'), ('Ateliers', 'ateliers/'), ('Contact', 'contact/')]
ICON_FB = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.3 2 10.5 3.6 10.5 6v2H8v3h2.5v11H14V11h2.7l.3-3z"/></svg>'
ICON_IG = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><path fill="currentColor" d="M12 7.3A4.7 4.7 0 1 0 12 16.7 4.7 4.7 0 0 0 12 7.3zm0 7.7a3 3 0 1 1 0-6 3 3 0 0 1 0 6zm6-7.9a1.1 1.1 0 1 1-2.2 0 1.1 1.1 0 0 1 2.2 0zM21.9 8c-.1-1.6-.4-3-1.6-4.2S17.6 2.2 16 2.1C14.4 2 9.6 2 8 2.1 6.4 2.2 5 2.6 3.8 3.8S2.2 6.4 2.1 8C2 9.6 2 14.4 2.1 16c.1 1.6.4 3 1.6 4.2s2.6 1.5 4.2 1.6c1.6.1 6.4.1 8 0 1.6-.1 3-.4 4.2-1.6s1.5-2.6 1.6-4.2c.1-1.6.1-6.4 0-8zM19.8 18a3.3 3.3 0 0 1-1.8 1.8c-1.3.5-4.3.4-6 .4s-4.7.1-6-.4A3.3 3.3 0 0 1 4.2 18c-.5-1.3-.4-4.3-.4-6s-.1-4.7.4-6A3.3 3.3 0 0 1 6 4.2c1.3-.5 4.3-.4 6-.4s4.7-.1 6 .4A3.3 3.3 0 0 1 19.8 6c.5 1.3.4 4.3.4 6s.1 4.7-.4 6z"/></svg>'
ICON_TEL = '<svg viewBox="0 0 24 24" width="17" height="17" aria-hidden="true"><path fill="currentColor" d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2c.3-.3.7-.4 1-.2 1.1.4 2.3.6 3.6.6.6 0 1 .4 1 1V20c0 .6-.4 1-1 1A17 17 0 0 1 3 4c0-.6.4-1 1-1h3.5c.6 0 1 .4 1 1 0 1.3.2 2.5.6 3.6.1.3 0 .7-.2 1z"/></svg>'
# silhouette de roche pour les transitions de section (clin d'œil à la caverne)
def LIANE(pre, v='vert'): return f'<img class="liane" src="{pre}images/liane-{v}.png" alt="" aria-hidden="true">'

NOEL_HTML = '''<div class="saison-band" id="saison-band"><span class="nb-star">✦</span><p id="saison-txt"></p><span class="nb-star">✦</span></div>
<div class="noel-sky" aria-hidden="true"></div>
<script>{
// Décor du mois : choisi automatiquement selon la date du jour
const C={red:'#a3262a',vert:'#4a5a3c',ocre:'#b98f3e',mousse:'#7d8f55',eau:'#5d8a80',marron:'#6e4f36',rouille:'#9a5a2e',lav:'#7b6aa0',ciel:'#4f7894'};
const svg=(b,v='0 0 24 24')=>`<svg viewBox="${v}" width="100%" height="100%">${b}</svg>`;
const S={
 star:()=>'✦',
 flake:()=>svg('<g stroke="#fff" stroke-width="1.6" stroke-linecap="round"><path d="M12 2v20M3.3 7l17.4 10M3.3 17L20.7 7"/><path d="M12 5l-2-2M12 5l2-2M12 19l-2 2M12 19l2 2"/></g>'),
 gift:c=>svg(`<rect x="3" y="9" width="18" height="12" rx="1.5" fill="${c}"/><rect x="2" y="6" width="20" height="4.5" rx="1" fill="${c}"/><rect x="10.6" y="6" width="2.8" height="15" fill="#e2c983"/><path d="M12 6c-1.8-3.4-5.6-3.2-4.7-.6.5 1.2 2.8.8 4.7.6zm0 0c1.8-3.4 5.6-3.2 4.7-.6-.5 1.2-2.8.8-4.7.6z" fill="#e2c983"/>`),
 ski:c=>svg(`<path d="M3 20L20 3" stroke="${c}" stroke-width="2.4" stroke-linecap="round"/><path d="M7 21L21 7" stroke="${c}" stroke-width="2.4" stroke-linecap="round"/><path d="M18.5 2.5l2 2M20.5 6.5l1.5 1.5" stroke="#fff" stroke-width="1.6"/>`),
 luge:c=>svg(`<path d="M3 15h16c2 0 3-1.5 2.5-3" stroke="${c}" stroke-width="2" fill="none" stroke-linecap="round"/><rect x="5" y="10" width="13" height="3" rx="1" fill="${c}"/><path d="M7 13v2M16 13v2" stroke="${c}" stroke-width="1.6"/>`),
 egg:c=>svg(`<ellipse cx="12" cy="13" rx="7" ry="9" fill="${c}"/><path d="M5.5 12c2-2 4 2 6.5 0s4.5-2 6.5 0" stroke="#fff" stroke-width="1.4" fill="none"/><circle cx="9" cy="17" r="1" fill="#fff"/><circle cx="15" cy="17" r="1" fill="#fff"/>`),
 fleur:c=>svg(`<g fill="${c}"><circle cx="12" cy="6" r="4"/><circle cx="18" cy="11" r="4"/><circle cx="15.5" cy="18" r="4"/><circle cx="8.5" cy="18" r="4"/><circle cx="6" cy="11" r="4"/></g><circle cx="12" cy="13" r="3" fill="#f3d27a"/>`),
 petale:c=>svg(`<path d="M12 3c5 4 5 12 0 18C7 15 7 7 12 3z" fill="${c}" opacity=".85"/>`),
 soleil:()=>svg('<circle cx="12" cy="12" r="5" fill="#f3c64a"/><g stroke="#f3c64a" stroke-width="2" stroke-linecap="round"><path d="M12 1.5v3M12 19.5v3M1.5 12h3M19.5 12h3M4.6 4.6l2.1 2.1M17.3 17.3l2.1 2.1M4.6 19.4l2.1-2.1M17.3 6.7l2.1-2.1"/></g>'),
 lavande:()=>svg('<path d="M12 23V8" stroke="#6f8a4c" stroke-width="1.5"/><g fill="#8c78b8"><ellipse cx="12" cy="3" rx="1.6" ry="2.2"/><ellipse cx="10.6" cy="6" rx="1.6" ry="2.2"/><ellipse cx="13.4" cy="6" rx="1.6" ry="2.2"/><ellipse cx="10.6" cy="9.4" rx="1.6" ry="2.2"/><ellipse cx="13.4" cy="9.4" rx="1.6" ry="2.2"/></g>'),
 champi:c=>svg(`<path d="M3 12c0-5 4-8 9-8s9 3 9 8z" fill="${c}"/><circle cx="8" cy="8.5" r="1.3" fill="#f8f1e0"/><circle cx="14" cy="7" r="1.1" fill="#f8f1e0"/><circle cx="17" cy="10" r="1" fill="#f8f1e0"/><path d="M9.5 12h5l.8 8.5c0 1-1.4 1.5-3.3 1.5s-3.3-.5-3.3-1.5z" fill="#efe4cc"/>`),
 feuille:c=>svg(`<path d="M12 2c6 4 8 10 3 17-1 1.5-5 1.5-6 0C4 12 6 6 12 2z" fill="${c}"/><path d="M12 4v18" stroke="#5a3a1e" stroke-width="1" opacity=".6"/>`),
};
const T={
 1:{bg:C.vert,txt:'<b>Bonne année 2027 !</b> Que cette nouvelle année soit belle, douce… et faite main.',items:[['flake',null,4],['star',null,1]]},
 2:{bg:C.ciel,txt:'<b>Vive la glisse !</b> Entre deux descentes, venez vous réchauffer au fond de la caverne.',items:[['flake',null,3],['ski',C.rouille,1],['luge',C.red,1]]},
 4:{bg:C.ocre,txt:'<b>Joyeuses Pâques !</b> Partez à la chasse aux trésors faits main à la boutique.',items:[['egg',C.red,1],['egg',C.eau,1],['egg',C.mousse,1],['fleur','#f2a7b5',1]]},
 5:{bg:C.mousse,txt:'<b>Le printemps fleurit à la caverne !</b> Couleurs, fleurs et nouvelles créations vous attendent.',items:[['fleur','#f2a7b5',1],['fleur','#f3d27a',1],['petale','#e98aa0',2],['petale','#b9c58f',1]]},
 7:{bg:C.eau,txt:'<b>Bel été à Embrun !</b> Lac, trail, Embrunman, marchés et lavande… faites une pause artisanale à la boutique.',items:[['soleil',null,1],['lavande',null,2],['petale','#8c78b8',1]]},
 9:{bg:C.marron,txt:'<b>C’est la rentrée… et la saison des champignons !</b> Venez cueillir de belles idées à la caverne.',items:[['champi',C.red,1],['champi','#a0703c',1],['feuille','#c58b2e',1]]},
 10:{bg:C.rouille,txt:'<b>L’automne s’installe dans la caverne.</b> Feuilles dorées et créations chaleureuses pour les jours plus frais.',items:[['feuille','#c58b2e',1],['feuille','#a3452a',1],['feuille','#d6a84a',1],['champi','#a0703c',.4]]},
 12:{bg:C.red,txt:'<b>Joyeuses fêtes de fin d’année !</b> À la boutique, des cadeaux qui font deux heureux : vous, et celui qui les a créés.',items:[['star',null,2],['gift',C.red,1],['gift',C.vert,1],['gift',C.ocre,1]]},
};
const MAP={1:1,2:2,3:2,4:4,5:5,6:5,7:7,8:7,9:9,10:10,11:10,12:12};
window.saison=m=>{
 const t=T[MAP[m]],band=document.getElementById('saison-band'),sky=document.querySelector('.noel-sky');
 band.style.setProperty('--band',t.bg);document.getElementById('saison-txt').innerHTML=t.txt;sky.innerHTML='';
 if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 const pool=[];t.items.forEach(([k,c,w])=>{for(let i=0;i<w*4;i++)pool.push([k,c])});
 for(let i=0;i<24;i++){const [k,c]=pool[Math.floor(Math.random()*pool.length)];const e=document.createElement('span');
  e.className='fall '+(k==='star'?'star':'obj')+(k==='flake'?' flake':'');e.style.left=Math.random()*100+'%';
  e.style.animationDuration=(9+Math.random()*9)+'s';e.style.animationDelay=(-Math.random()*16)+'s';
  const sz=k==='star'?6+Math.random()*9:k==='flake'?8+Math.random()*10:13+Math.random()*10;e.style.width=e.style.height=sz+'px';
  if(k==='star'){e.textContent='✦';e.style.fontSize=sz+'px'}else e.innerHTML=S[k](c);sky.appendChild(e)}
};
saison(new Date().getMonth()+1);
}</script>'''

SITE_URL = 'https://la-caverne-aux-merveilles-embrun.fr'
PAGES = []
JSONLD = '''<script type="application/ld+json">{"@context":"https://schema.org","@type":"Store","name":"La Caverne aux Merveilles","description":"Boutique associative de créateurs et d’artisanat d’art à Embrun (Hautes-Alpes) : céramique, poterie, bois, bijoux, aquarelles, savons, cosmétiques naturels, miel et gourmandises locales, ateliers créatifs.","url":"https://la-caverne-aux-merveilles-embrun.fr/","image":"https://la-caverne-aux-merveilles-embrun.fr/images/facade-ete.jpg","logo":"https://la-caverne-aux-merveilles-embrun.fr/images/logo.png","telephone":"+33608039585","email":"an.nat.lav@gmail.com","address":{"@type":"PostalAddress","streetAddress":"73 rue de la Liberté","postalCode":"05200","addressLocality":"Embrun","addressRegion":"Hautes-Alpes","addressCountry":"FR"},"geo":{"@type":"GeoCoordinates","latitude":44.5646,"longitude":6.4955},"openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"10:00","closes":"12:30"},{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"],"opens":"14:30","closes":"19:00"}],"sameAs":["https://facebook.com/profile.php?id=100090816190372","https://instagram.com/caverne_aux_merveilles_embrun/"]}</script>'''
def page(title, body, depth, current, description='', path=None, image=None):
    pre = '../' * depth
    nav = ''.join(f'<li><a href="{pre}{h}"{" aria-current=page" if l == current else ""}>{l}</a></li>' for l, h in NAV)
    full = f'{title} | La Caverne aux Merveilles, Embrun' if title else 'La Caverne aux Merveilles — Boutique de créateurs et artisanat local à Embrun, Hautes-Alpes'
    desc = description or "Boutique de créateurs à Embrun (Hautes-Alpes) : céramique, bois, bijoux, aquarelles, savons, cosmétiques naturels, miel et idées cadeaux faites main par 35 artisans locaux. Ateliers créatifs toute l'année."
    url = SITE_URL + '/' + (path or '')
    if path is not None: PAGES.append(path)
    og = SITE_URL + '/images/' + (image or 'facade-ete.jpg')
    return f'''<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(full)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(full)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="La Caverne aux Merveilles">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{url}">
<meta name="google-site-verification" content="C3AYc_wt8DwH2omgoZappHQ730GMk8W9QW31QodiSpU">
<link rel="icon" href="{pre}images/favicon.png">
<link rel="preload" href="{pre}fonts/alice-latin-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}fonts/amatic-sc-latin-700-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{pre}fonts/josefin-slab-latin-600-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}style.css">
{JSONLD if current == 'Accueil' and depth == 0 and not title else ''}
</head>
<body class="{"home" if current == "Accueil" else ""}">
<a class="skip" href="#contenu">Passer au contenu principal</a>
{NOEL_HTML if NOEL else ''}
<header class="site-header">
  <a class="logo" href="{pre}"><img src="{pre}images/logo.png" alt="La Caverne aux Merveilles" width="505" height="150"></a>
  <button class="burger" aria-label="Ouvrir le menu" aria-expanded="false"><span></span><span></span><span></span></button>
  <nav><ul>{nav}</ul></nav>
</header>
<main id="contenu">
{body}
</main>
<footer class="site-footer">
  {LIANE(pre,'fonce')}
  <div class="footer-in">
    <div class="footer-cols">
      <div><h3>La Caverne aux Merveilles</h3><p>Boutique associative de créateurs des Hautes-Alpes</p><p>{INFO['adresse1']}<br>{INFO['adresse2']}</p></div>
      <div><h3>Horaires</h3><p>{'<br>'.join(INFO['horaires'])}</p></div>
      <div><h3>Contact</h3><p><a href="tel:{INFO['tel_lien']}">{INFO['tel']}</a><br><a href="mailto:{INFO['email']}">{INFO['email']}</a></p>
        <p class="socials"><a href="{INFO['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ICON_FB}</a><a href="{INFO['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a></p></div>
    </div>
    <p class="copy">© 2024 – 2026 La Caverne aux Merveilles · Embrun</p>
  </div>
</footer>
<script>{{const b=document.querySelector('.burger');b.addEventListener('click',()=>b.setAttribute('aria-expanded',b.getAttribute('aria-expanded')!=='true'))}}</script>
<script>{{(function(){{const ph=document.querySelector('.photos');if(!ph)return;
const hero=document.querySelector('.arch.tall img, .lead img');const links=[...ph.querySelectorAll('a[href]')];
const srcs=(hero?[hero.getAttribute('src')]:[]).concat(links.map(a=>a.getAttribute('href')));if(!srcs.length)return;
const t=document.querySelector('h1')?document.querySelector('h1').textContent:'';
const lb=document.createElement('div');lb.className='lb';lb.setAttribute('role','dialog');lb.setAttribute('aria-modal','true');lb.setAttribute('aria-label','Album photos '+t);
lb.innerHTML='<button class="lb-x" aria-label="Fermer">×</button><button class="lb-p" aria-label="Photo précédente">‹</button><div class="lb-stage"><img alt=""></div><button class="lb-n" aria-label="Photo suivante">›</button><p class="lb-c"></p>';
document.body.appendChild(lb);const im=lb.querySelector('img'),c=lb.querySelector('.lb-c');let i=0,x0=null,dx=0;
function show(k){{i=(k+srcs.length)%srcs.length;im.style.transform='';im.src=srcs[i];im.alt=t+' – photo '+(i+1);c.textContent=(i+1)+' / '+srcs.length;
const pre=new Image();pre.src=srcs[(i+1)%srcs.length];}}
function open(k){{show(k);lb.classList.add('on');document.documentElement.style.overflow='hidden';lb.querySelector('.lb-x').focus();}}
function close(){{lb.classList.remove('on');document.documentElement.style.overflow='';}}
links.forEach((a,k)=>a.addEventListener('click',e=>{{e.preventDefault();open(k+(hero?1:0));}}));
if(hero){{hero.style.cursor='zoom-in';hero.addEventListener('click',()=>open(0));}}
lb.querySelector('.lb-x').onclick=close;lb.querySelector('.lb-p').onclick=()=>show(i-1);lb.querySelector('.lb-n').onclick=()=>show(i+1);
lb.addEventListener('click',e=>{{if(e.target===lb||e.target.classList.contains('lb-stage'))close();}});
addEventListener('keydown',e=>{{if(!lb.classList.contains('on'))return;if(e.key==='Escape')close();if(e.key==='ArrowLeft')show(i-1);if(e.key==='ArrowRight')show(i+1);}});
const st=lb.querySelector('.lb-stage');
st.addEventListener('touchstart',e=>{{x0=e.touches[0].clientX;dx=0;}},{{passive:true}});
st.addEventListener('touchmove',e=>{{if(x0===null)return;dx=e.touches[0].clientX-x0;im.style.transform='translateX('+dx+'px)';}},{{passive:true}});
st.addEventListener('touchend',()=>{{if(Math.abs(dx)>50)show(i+(dx<0?1:-1));else im.style.transform='';x0=null;dx=0;}});
}})()}}</script>
</body>
</html>
'''

def contact_box(compact=False):
    return f'''<div class="contact-box">
  <p class="kicker">Une question ? Contactez Anne Lavelle</p>
  <div class="cb-who">
    <div><h3>Vous êtes un particulier</h3><p>Pour un renseignement sur la boutique, les créations, les horaires ou les ateliers.</p></div>
    <div><h3>Vous êtes artisan ou artiste</h3><p>Vous aimeriez exposer vos créations et rejoindre la boutique ? Parlons-en !</p></div>
  </div>
  <p class="cb-links"><a href="tel:{INFO['tel_lien']}">{ICON_TEL} {INFO['tel']}</a><a href="mailto:{INFO['email']}">✉ {INFO['email']}</a></p>
</div>'''

def write(path, content):
    full = os.path.join(SITE, path); os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(content)

def val(v): return esc(v) if v else '<span class="tbd">à préciser</span>'
def tel_lien(t): return '+33' + t.replace(' ', '')[1:]
def reserver(tel=None, label='Réserver'):
    tel = tel or INFO['tel']
    return f'<a class="btn btn-tel" href="tel:{tel_lien(tel)}">{ICON_TEL}<span>{label}</span><small>{tel}</small></a>'

JOURS = ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim']
MOIS = ['janv.', 'févr.', 'mars', 'avr.', 'mai', 'juin', 'juil.', 'août', 'sept.', 'oct.', 'nov.', 'déc.']
import datetime
def agenda_html(pre, limit=None):
    rows = []
    for e in sorted(AGENDA, key=lambda e: e['d']):
        at = ATL[e['atelier']]; dt = datetime.date.fromisoformat(e['d'])
        tel = at.get('tel') or INFO['tel']
        rows.append(f'''<li class="ag" data-d="{e['d']}">
  <div class="ag-date"><span>{JOURS[dt.weekday()]}</span><b>{dt.day}</b><span>{MOIS[dt.month-1]}</span></div>
  <div class="ag-txt"><h3>{esc(at['titre'])}</h3><p class="who">avec {esc(at['createur'])}</p>
    <p class="meta">{esc(e['heure'])} · {esc(e['prix'])}{' · ' + esc(e['note']) if e.get('note') else ''}</p></div>
  <a class="ag-book" href="tel:{tel_lien(tel)}" aria-label="Réserver {esc(at['titre'])} au {tel}">{ICON_TEL}<span>Réserver<small>{tel}</small></span></a>
</li>''')
    note = '<p class="sample">Exemple de programme : dates, horaires et tarifs à remplacer.</p>' if AGENDA_EXEMPLE else ''
    empty = f'<div class="ag-empty" hidden><p><b>Les ateliers de ce mois sont terminés.</b> Le prochain programme arrive très bientôt : suivez-nous sur <a href="{INFO['instagram']}" target="_blank" rel="noopener">Instagram</a> ou appelez la boutique au {INFO['tel']}.</p></div>'
    script = '''<script>{const t=new Date();const today=t.getFullYear()+'-'+String(t.getMonth()+1).padStart(2,'0')+'-'+String(t.getDate()).padStart(2,'0');document.querySelectorAll('.agenda').forEach(l=>{let n=0;const lim=+l.dataset.limit||99;l.querySelectorAll('.ag').forEach(r=>{if(r.dataset.d<today||n>=lim)r.remove();else n++});if(!n)l.nextElementSibling.hidden=false})}</script>'''
    return f'<div class="agenda-wrap"><ul class="agenda" data-limit="{limit or ''}">{"".join(rows)}</ul>{empty}{note}</div>{script}'

# =====================================================================
# ACCUEIL
# =====================================================================
# --- Bande « Nouveautés » : ajouter des photos ici (fichier, légende) ---
NOUVEAUTES = [
    ('boite-noel-01.jpg', 'La vitrine : « Composez votre boîte avec des créations locales »'),
    ('boite-noel-02.jpg', 'Une boîte composée : huile d’olive, miel des Abeilles de Lucie, gourmandises, cyanotype…'),
    ('boite-noel-03.jpg', 'La vitrine de Noël : « Ici, chaque cadeau fait deux heureux »'),
]

# --- Bande « La vitrine » : quelques créations qui défilent (photo, fiche, légende) ---
VITRINE = [('haifa-aquarelle-01.jpg', 'haifa-bonnevie-aquarelles-botaniques', 'Aquarelles botaniques'), ('atelier-ellipse-02.jpg', 'atelier-ellipse-christele-bergeret', 'Bois tourné'), ('jardin-mylla-03.jpg', 'le-jardin-de-mylla', 'Fleurs figées'), ('cyantasia-stand-03.jpg', 'cyantasia', 'Cyanotypes'), ('anthecime-02.jpg', 'l-anthecime-magali', 'Amandes salées'), ('mabelura-03.jpg', 'mabelura-couture-angelique', 'Sacs banane'), ('bart-musschoot-02.jpg', 'bart-musschoot-sculptures-lampes-bois', 'Lampes champignons'), ('saponine-stand-01.jpg', 'saponine-et-sacados', 'Savons à froid'), ('pompons-bobinette-02.jpg', 'pompons-et-bobinette-bp-creation', 'Perles tissées'), ('tarrataterre-stand-02.jpg', 'tarrataterre-virginie-loyer', 'Poterie'), ('le-verre-autrement-01.jpg', 'le-verre-autrement-sylvie-peyra', 'Vitrail'), ('arteralya-01.jpg', 'arteralya-ferme-florale', 'Frenette'), ('anne-laine-01.jpg', 'anne-la-vie-en-couleurs-laine-feutree', 'Laine feutrée'), ('oleaflor-stand-02.jpg', 'myriam-yaffee-oleaflor', 'Cosmétiques naturels'), ('jh-coutellerie-01.jpg', 'jh-coutellerie-julien-hamard', 'Couteaux forgés'), ('abeilles-lucie-02.jpg', 'les-abeilles-de-lucie', 'Hydromel & miel'), ('in-lapis-veritas-01.jpg', 'in-lapis-veritas-alain-besson', 'Bijoux en pierres'), ('cyantasia-stand-04.jpg', 'cyantasia', 'Bracelets cyanotype')]
def vitrine_html():
    def card(f, slug, leg):
        nom = CREATEURS.get(slug, (slug,))[0]
        return (f'<a class="vt-card" href="galerie/{slug}/"><span class="vt-img"><img src="images/vitrine/{f}" alt="{esc(leg)} – {esc(nom)}" loading="lazy" width="240" height="240"></span>'
                f'<span class="vt-cap"><b>{esc(leg)}</b><small>{esc(nom)}</small></span></a>')
    cards = ''.join(card(*it) for it in VITRINE)
    return f'''<section class="vitrine" aria-label="La vitrine des créateurs">
  <div class="wrap vt-head">
    <div><p class="kicker">Un tour dans les rayons</p><h2 class="h1">La vitrine</h2></div>
    <p>Quelques trouvailles de nos créateurs, à découvrir en vrai à la boutique. Cliquez sur une pièce pour rencontrer celle ou celui qui l’a faite.</p>
  </div>
  <div class="vt-track-wrap"><div class="vt-track" id="vt-track">{cards}{cards.replace('<a class="vt-card"', '<a aria-hidden="true" tabindex="-1" class="vt-card"')}</div></div>
  <div class="wrap vt-foot"><a class="link" href="galerie/">Voir tous les créateurs →</a></div>
</section>
<script>(function(){{const t=document.getElementById('vt-track');if(!t)return;const c=[...t.children],n=c.length/2,o=[...Array(n).keys()].sort(()=>Math.random()-.5);t.innerHTML='';[0,1].forEach(k=>o.forEach(i=>t.appendChild(c[i+k*n])));}})()</script>'''

HOUX_SVG = '<svg class="nv-deco nv-houx-g" viewBox="0 0 260 200" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M10 190C60 150 110 120 190 95"/><path d="M60 150c-6-22 2-40 22-52 2 8 9 10 14 9-3 7 1 13 7 15-8 7-7 14-1 20-13 1-27 6-42 8z"/><path d="M110 120c4-24 20-36 44-38-2 8 3 14 8 16-6 4-6 11-2 16-9 3-10 10-7 17-15-6-28-9-43-11z"/><path d="M150 103c18-15 38-17 58-8-6 5-6 12-2 17-7 1-11 6-10 13-9-3-15 1-18 8-8-12-17-21-28-30z"/><path d="M85 140c-14 14-34 20-56 16 5-6 4-13-1-18 7-2 9-9 7-15 9 2 15-3 17-10 8 11 19 19 33 27z"/></g><g fill="#c0392b"><circle cx="128" cy="118" r="7"/><circle cx="141" cy="111" r="6"/><circle cx="133" cy="104" r="5.5"/><circle cx="72" cy="150" r="6"/><circle cx="82" cy="143" r="5"/></g><g fill="#fff" opacity=".9"><circle cx="128" cy="118" r="1.6"/><circle cx="141" cy="111" r="1.4"/><circle cx="72" cy="150" r="1.4"/></g></svg>'
CADEAUX_SVG = '<svg class="nv-deco nv-cadeaux" viewBox="0 0 300 170" aria-hidden="true"><g fill="none" stroke="#fff" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="14" y="70" width="92" height="88" rx="3"/><path d="M8 70h104M60 70v88"/><path d="M60 70c-22-26-46-22-40-6 4 9 26 8 40 6zM60 70c20-28 46-24 40-8-3 9-26 10-40 8z"/><rect x="124" y="36" width="78" height="122" rx="3"/><path d="M118 36h90M163 36v122M124 92h78"/><path d="M163 36c-16-22-38-18-33-5 4 8 21 7 33 5zM163 36c15-23 37-20 33-7-3 8-21 9-33 7z"/><rect x="220" y="98" width="68" height="60" rx="3"/><path d="M215 98h78M254 98v60"/><path d="M254 98c-14-16-30-13-26-3 3 6 16 5 26 3zM254 98c12-17 29-15 26-5-2 6-15 7-26 5z"/></g><g fill="#fff"><circle cx="30" cy="112" r="2"/><circle cx="88" cy="132" r="2"/><circle cx="40" cy="146" r="2"/><circle cx="140" cy="60" r="2"/><circle cx="186" cy="124" r="2"/><circle cx="142" cy="140" r="2"/><circle cx="236" cy="120" r="2"/><circle cx="274" cy="140" r="2"/></g></svg>'
def nouveautes_html():
    big = NOUVEAUTES[0]
    thumbs = ''.join(f'<button type="button" class="{"on" if i == 0 else ""}" data-src="images/{f}" data-cap="{c}" aria-label="Photo {i+1}"><img src="images/{f}" alt="" loading="lazy"></button>' for i, (f, c) in enumerate(NOUVEAUTES))
    return f'''<section class="nouv noel">
  {HOUX_SVG}{HOUX_SVG.replace('nv-houx-g', 'nv-houx-d')}{CADEAUX_SVG}
  <div class="nv-neige" aria-hidden="true"></div>
  <div class="wrap nouv-in">
    <div class="album">
      <figure><img id="album-big" src="images/{big[0]}" alt="{big[1]}" loading="lazy"><figcaption id="album-cap">{big[1]}</figcaption></figure>
      <div class="album-thumbs">{thumbs}</div>
    </div>
    <div class="nouv-txt">
      <p class="kicker">Nouveauté · pour les fêtes</p>
      <h2 class="h1">Composez votre boîte de Noël</h2>
      <p>Pour soutenir <strong>tous les artisans et créateurs de la boutique</strong>, nous avons lancé un petit concept à l’occasion des fêtes : <strong>composez vous-même votre boîte de Noël</strong> en choisissant parmi les créations de la caverne.</p>
      <p>Un pot de miel, une huile, des gourmandises, une carte, un bijou, un petit objet en bois ou en laine… vous mélangez les univers selon vos envies et la personne à qui vous l’offrez.</p>
      <p class="nouv-gift"><strong>La boîte est offerte par la boutique.</strong></p>
      <p>Un cadeau local, fait main, qui fait deux heureux : celui qui le reçoit, et celui qui l’a créé.</p>
    </div>
  </div>
</section>
<script>document.querySelectorAll('.album-thumbs button').forEach(b=>b.onclick=()=>{{document.querySelectorAll('.album-thumbs button').forEach(x=>x.classList.remove('on'));b.classList.add('on');const g=document.getElementById('album-big');g.src=b.dataset.src;g.alt=b.dataset.cap;document.getElementById('album-cap').textContent=b.dataset.cap}})</script>'''

slides = '<img src="images/slider-01.jpg" alt="La boutique La Caverne aux Merveilles" class="on">'
# Réserve de photos : une ou plusieurs par créateur ; le site en tire 5 de 5 créateurs différents à chaque visite
POOL = {}
for slug_, (nom_, metier_, th_, lieu_) in CREATEURS.items():
    a_ = ART.get(slug_)
    imgs_ = (a_['images'] if a_ else [])[:3] or ([covers[slug_]] if slug_ in covers else [])
    imgs_ = [x for x in imgs_ if x != 'a-venir.jpg']
    if imgs_: POOL[slug_] = {'n': nom_, 'i': imgs_}
POOL_JSON = html.escape(json.dumps(POOL, ensure_ascii=False), quote=True)
theme_counts = {k: sum(1 for c in CREATEURS.values() if c[2] == k) for k, _, _ in THEMES}
theme_cover = {}
for slug, c in CREATEURS.items():
    theme_cover.setdefault(c[2], covers[slug])
theme_cover['textiles'] = covers['anne-la-vie-en-couleurs-laine-feutree']
univers = ''.join(f'''<a class="univers" href="galerie/#{k}">
  <span class="arch"><img src="images/th/{theme_cover[k]}" alt="" loading="lazy" decoding="async"></span>
  <span class="u-name"><img class="ico" src="images/icones/{k}.svg" alt="" width="30" height="30">{esc(n)}</span><span class="u-count">{theme_counts[k]} créateur{"s" if theme_counts[k] > 1 else ""}</span></a>''' for k, n, _ in THEMES)

FONDATEURS = [
    ('Anne', 'Laine feutrée', "Experte en laine feutrée, elle crée des pièces délicates et colorées, inspirées par la nature et les textures.", 'galerie/anne-la-vie-en-couleurs-laine-feutree/', 'anne-portrait.jpg'),
    ('Virginie', 'Poterie', "Elle excelle dans l’art de la poterie, transformant la terre en œuvres sculpturales et utilitaires d’une grande finesse.", 'galerie/tarrataterre-virginie-loyer/', 'tarrataterre-virginie-loyer-02.jpg'),
    ('Tom', 'Menuiserie', "Menuisier, il donne vie au bois et joue sur les textures, les formes et les couleurs pour des créations uniques.", 'galerie/le-rabot-des-bois-tom-minaudo/', 'tom-portrait.jpg'),
    ('Haïfa', 'Aquarelle botanique', "Architecte d’intérieur et aquarelliste, elle peint les fleurs et les oiseaux des Hautes-Alpes, entre délicatesse botanique et poésie du vivant.", 'galerie/haifa-bonnevie-aquarelles-botaniques/', 'haifa-portrait.jpg'),
]
fondateurs = ''.join(f'''<a class="founder" href="{h}"><span class="framed r34 small"><span class="arch"><img src="images/{im}" alt="" loading="lazy"></span></span>
  <span class="f-name">{n}</span><span class="f-role">{r}</span><span class="f-txt">{t}</span><span class="link">Voir sa fiche →</span></a>''' for n, r, t, h, im in FONDATEURS)

home = f'''
<section class="hero">
  <div class="hero-in wrap">
    <div class="hero-txt">
      <p class="kicker">Boutique de créateurs · Embrun</p>
      <h1>Entrez dans la caverne, les merveilles sont faites main</h1>
      <p><strong>Boutique de créateurs et d’artisanat d’art au cœur d’Embrun</strong> : céramique et poterie, bois tourné, bijoux, aquarelles, cyanotypes, couture et laine feutrée, savons artisanaux, cosmétiques naturels, miel et gourmandises locales. Plus de trente artisans des Hautes-Alpes et des alentours, des <strong>idées cadeaux uniques faites main en France</strong>, et des <strong>ateliers créatifs</strong> pour petits et grands.</p>
      <div class="hero-btns"><a class="btn" href="galerie/">Découvrir les créateurs</a><a class="btn btn-ghost" href="ateliers/">Les ateliers du mois</a></div>
    </div>
    <div class="hero-arch">
      <div class="framed r45 big"><div class="arch" id="slider" data-pool="{POOL_JSON}">{slides}</div></div>
      <div class="dots" id="dots"></div>
      <a class="slider-cap" id="slider-cap" href="galerie/">La boutique</a>
    </div>
  </div>
</section>

<section class="pictos wrap">
  <div><img src="images/accueil-01.png" alt="" width="54" height="54"><h2>Fabriqué en France</h2></div>
  <div><img src="images/accueil-02.png" alt="" width="54" height="54"><h2>Créations faites main</h2></div>
  <div><img src="images/accueil-03.png" alt="" width="54" height="54"><h2>Faire plaisir à toute la famille</h2></div>
</section>

<section class="panorama" id="panorama"><img src="images/facade-ete.jpg" alt="La façade de la boutique rue de la Liberté, avec un atelier installé devant en été" loading="lazy"></section>
<script>(function(){{const s=document.getElementById('panorama');if(!s||matchMedia('(prefers-reduced-motion:reduce)').matches)return;const im=s.querySelector('img');let t=0;
function f(){{t=0;const r=s.getBoundingClientRect(),vh=innerHeight;if(r.bottom<0||r.top>vh)return;const p=(r.top+r.height/2-vh/2)/(vh/2+r.height/2);im.style.transform='translate3d(0,'+(p*-18).toFixed(2)+'%,0)';}}
addEventListener('scroll',()=>{{if(!t)t=requestAnimationFrame(f)}},{{passive:true}});addEventListener('resize',f);f();}})()</script>

{nouveautes_html()}

{vitrine_html()}

<section class="wrap block">
  <div class="block-head"><h2 class="h1">Nos univers</h2><a class="link" href="galerie/">Voir tous les créateurs →</a></div>
  <div class="univers-grid">{univers}</div>
</section>

<section class="banner-createurs"><img src="images/banniere-createurs.jpg" alt="Boutique de créateurs" loading="lazy"></section>

<section class="wrap block story">
  <div class="story-txt">
    <h2 class="h1">Pour la petite histoire</h2>
    <p>La Caverne aux Merveilles est née de l’union créative de quatre artisans passionnés : <strong>Anne</strong>, <strong>Virginie</strong>, <strong>Tom</strong> et <strong>Haïfa</strong>. Chacun a apporté son savoir-faire unique et son univers, donnant naissance à <strong>un espace de création et de partage</strong>.</p>
    <p>Leurs parcours, bien que distincts, <strong>ont convergé vers une même passion pour l’artisanat</strong> et la volonté de sublimer le quotidien : <strong>une boutique où chaque objet raconte une histoire</strong>, témoignant d’un savoir-faire patient et d’une recherche constante d’authenticité, pour le plaisir des yeux et du cœur.</p>
  </div>
  <div class="founders">{fondateurs}</div>
</section>

<section class="cave">
  {LIANE("")}
  <div class="wrap cave-in">
    <div class="cave-head">
      <p class="kicker">Au fond de la caverne</p>
      <h2 class="h1">Les prochains ateliers</h2>
      <p>Chaque mois, nos créateurs partagent leurs gestes et leurs secrets. <b>Petits groupes</b>, <b>matériel fourni</b>, réservation directement auprès de l’artisan.</p>
      <a class="btn btn-light" href="ateliers/">Tout le programme</a>
    </div>
    {agenda_html('', 4)}
  </div>
</section>

<section class="split wrap block reverse">
  <div class="split-text">
    <h2 class="h1">Qui sommes-nous ?</h2>
    <p>La Caverne aux Merveilles est <strong>bien plus qu'une simple boutique</strong>. Située <strong>au cœur d'Embrun</strong>, notre <strong>association</strong> s'engage à <strong>promouvoir le savoir-faire local</strong> en offrant une plateforme aux <strong>artisans talentueux de la région</strong>. Chaque article raconte une histoire : celle de son créateur, de son <strong>inspiration</strong> et de sa <strong>passion</strong>.</p>
    <p>Nous organisons régulièrement des <strong>ateliers</strong> où vous pouvez <strong>apprendre directement des artisans</strong> : une occasion unique d'acquérir de nouvelles compétences, de <strong>rencontrer les créateurs</strong> et de comprendre le processus artistique derrière chaque œuvre.</p>
    <p>Que vous cherchiez <strong>un cadeau spécial</strong> ou <strong>une nouvelle activité</strong>, La Caverne aux Merveilles est l'endroit idéal pour trouver votre bonheur.</p>
  </div>
  <div class="split-img"><img src="images/accueil-08.jpg" alt="Vitrine de la boutique, rue de la Liberté à Embrun" loading="lazy"></div>
</section>

<section class="suivre">
  <div class="wrap suivre-in">
    <a class="ig-feed" href="{INFO['instagram']}" target="_blank" rel="noopener" aria-label="Voir notre Instagram">
      <span class="ig-head"><img class="ig-avatar" src="images/logo.png" alt=""><span><b>caverne_aux_merveilles_embrun</b><small>Embrun · Hautes-Alpes</small></span><span class="ig-btn">Suivre</span></span>
      <span class="ig-grid"><img src="images/th/boite-noel-01.jpg" alt="" loading="lazy"><img src="images/th/atelier-ellipse-02.jpg" alt="" loading="lazy"><img src="images/th/cyantasia-stand-03.jpg" alt="" loading="lazy"><img src="images/th/jardin-mylla-03.jpg" alt="" loading="lazy"><img src="images/th/aquarelle-atelier-sourires.jpg" alt="" loading="lazy"><img src="images/th/le-verre-autrement-01.jpg" alt="" loading="lazy"><img src="images/th/anne-laine-01.jpg" alt="" loading="lazy"><img src="images/th/mabelura-03.jpg" alt="" loading="lazy"><img src="images/th/abeilles-lucie-02.jpg" alt="" loading="lazy"></span>
      <span class="ig-foot">{ICON_IG} Voir plus sur Instagram</span>
    </a>
    <div class="suivre-txt">
      <h2 class="h1 suivre-title"><img class="suivre-ico" src="images/icones/suivre.svg" alt="" width="64" height="64">Suivez-nous</h2>
      <p>Nouveaux créateurs, <strong>nouvelles pièces sur les étagères</strong>, ateliers du mois, petits moments de la boutique… On partage la vie de la caverne sur <strong>Instagram</strong> et <strong>Facebook</strong>. Venez y faire un tour, et n’hésitez pas à nous écrire un mot.</p>
      <p class="suivre-btns"><a class="btn" href="{INFO['instagram']}" target="_blank" rel="noopener">{ICON_IG} @caverne_aux_merveilles_embrun</a><a class="btn btn-light" href="{INFO['facebook']}" target="_blank" rel="noopener">{ICON_FB} La Caverne aux Merveilles</a></p>
    </div>
  </div>
</section>

<section class="visit">
  <div class="wrap visit-in">
    <div class="framed r45 mid"><div class="arch"><img src="images/accueil-05.jpg" alt="Les créatrices dans la boutique" loading="lazy"></div></div>
    <div><blockquote class="quote">« Venez pousser la porte de notre caverne, rien que pour le plaisir des yeux. »</blockquote>
      <h2 class="h1">73, rue de la Liberté</h2>
      <p>{INFO['adresse2']}, dans la vieille ville · <b>{INFO['horaires'][0]}</b>, {INFO['horaires'][1]} · {INFO['horaires'][2]}</p>
      {contact_box()}
      <a class="btn" href="contact/">Plan d'accès</a>
    </div>
  </div>
</section>
<script>{{
const sl=document.getElementById('slider'),cap=document.getElementById('slider-cap');let pick=[];
try{{const P=JSON.parse(sl.dataset.pool),k=Object.keys(P).sort(()=>Math.random()-.5).slice(0,5);
pick=k.map(x=>({{slug:x,n:P[x].n,src:P[x].i[Math.floor(Math.random()*P[x].i.length)]}}));
sl.innerHTML=pick.map((p,i)=>'<img src="images/'+p.src+'" alt="Création de '+p.n.replace(/"/g,'')+'"'+(i?' loading="lazy"':'')+'>').join('');}}catch(e){{}}
const im=[...document.querySelectorAll('#slider img')],dots=document.getElementById('dots');let s=0;
im.forEach((_,i)=>{{const b=document.createElement('button');b.setAttribute('aria-label','Photo '+(i+1));b.onclick=()=>go(i);dots.appendChild(b)}});
function go(i){{im[s].classList.remove('on');dots.children[s].classList.remove('on');s=(i+im.length)%im.length;im[s].classList.add('on');dots.children[s].classList.add('on');if(pick[s]){{cap.textContent=pick[s].n+' →';cap.href='galerie/'+pick[s].slug+'/';}}}}
go(0);if(!matchMedia('(prefers-reduced-motion:reduce)').matches)setInterval(()=>go(s+1),5000);
}}</script>
'''
write('index.html', page('', home, 0, 'Accueil', path=''))

# =====================================================================
# GALERIE / CRÉATEURS
# =====================================================================
chips = '<button class="chip on" data-f="tous"><img class="ico" src="../images/icones/tous.svg" alt="" width="22" height="22">Tous</button>' + ''.join(f'<button class="chip" data-f="{k}"><img class="ico" src="../images/icones/{k}.svg" alt="" width="22" height="22">{esc(n)}</button>' for k, n, _ in THEMES)
sections = ''
for k, n, d in THEMES:
    cards = ''
    for slug, (nom, metier, th, lieu) in CREATEURS.items():
        if th != k: continue
        cards += f'''<a class="maker" href="{slug}/">
  <span class="arch"><img src="../images/th/{covers[slug]}" alt="{esc(nom)}" loading="lazy" decoding="async"></span>
  <span class="m-name">{esc(nom)}</span><span class="m-job">{esc(metier)}</span>{f'<span class="m-place">{esc(lieu)}</span>' if lieu else ''}
</a>'''
    sections += f'<section class="theme" id="{k}" data-t="{k}"><div class="theme-head"><h2><img class="ico" src="../images/icones/{k}.svg" alt="" width="44" height="44">{esc(n)}</h2><p>{esc(d)}</p></div><div class="makers">{cards}</div></section>'

gal = f'''<section class="page-hero">
  <div class="wrap"><p class="kicker">{len(CREATEURS)} créateurs des Hautes-Alpes et des alentours</p><h1>Nos créateurs</h1>
  <p>Chaque pièce de la boutique a un visage. Choisissez un univers, puis entrez dans l'atelier de chacun.</p></div>
</section>
<nav class="chips wrap" aria-label="Filtrer par univers">{chips}</nav>
<div class="wrap themes">{sections}</div>
<script>{{
const ch=[...document.querySelectorAll('.chip')],th=[...document.querySelectorAll('.theme')];
function f(k){{ch.forEach(c=>c.classList.toggle('on',c.dataset.f===k));th.forEach(t=>t.hidden=k!=='tous'&&t.dataset.t!==k)}}
ch.forEach(c=>c.onclick=()=>{{f(c.dataset.f);history.replaceState(null,'',c.dataset.f==='tous'?location.pathname:'#'+c.dataset.f)}});
const h=location.hash.slice(1);if(th.some(t=>t.dataset.t===h))f(h);
const K='gal-pos';
document.querySelectorAll('.maker').forEach(a=>a.addEventListener('click',()=>{{try{{sessionStorage.setItem(K,JSON.stringify({{h:location.hash,s:a.getAttribute('href'),y:scrollY}}))}}catch(e){{}}}}));
try{{const r=document.referrer,p=JSON.parse(sessionStorage.getItem(K)||'null');
 if(p&&r&&r.indexOf('/galerie/')>-1&&!/\/galerie\/(#.*)?$/.test(r)){{
  if(p.h&&!h){{const k=p.h.slice(1);if(th.some(t=>t.dataset.t===k)){{f(k);history.replaceState(null,'',p.h)}}}}
  const c=document.querySelector('.maker[href="'+p.s+'"]');
  if(c)requestAnimationFrame(()=>{{c.scrollIntoView({{block:'center'}});c.classList.add('vu')}});
 }}}}catch(e){{}}
}}</script>'''
write('galerie/index.html', page('Nos créateurs et artisans', gal, 1, 'Nos créateurs', f"{len(CREATEURS)} créateurs et artisans d'art des Hautes-Alpes et des alentours : céramistes, potiers, tourneurs sur bois, bijoutiers, couturières, peintres, savonnières, apicultrice… à découvrir à La Caverne aux Merveilles, Embrun.", path='galerie/'))

# Fiches créateurs
gslugs = list(CREATEURS.keys())
for i, slug in enumerate(gslugs):
    a = ART[slug]; nom, metier, th, lieu = CREATEURS[slug]
    tname = dict((k, n) for k, n, _ in THEMES)[th]
    imgs = a['images']
    rest = ''.join(f'<a href="../../images/{im}"><img src="../../images/th/{im}" alt="{esc(nom)} – photo {n + 2}" loading="lazy" decoding="async"></a>' for n, im in enumerate(imgs[1:]))
    linked = [x for x in ATELIERS if x['fiche'] == slug]
    atl_box = ''.join(f'<div class="callout"><p class="kicker">Atelier</p><h3>{esc(x["titre"])}</h3><p>{esc(x["texte"])}</p><a class="link" href="../../ateliers/#{x["id"]}">Dates et réservation →</a></div>' for x in linked)
    prev_s, next_s = gslugs[i - 1], gslugs[(i + 1) % len(gslugs)]
    body = f'''<article class="wrap article">
  <p class="crumbs"><a href="../../">Accueil</a> › <a href="../" onclick="if(document.referrer.indexOf('/galerie/')>-1&&history.length>1){{history.back();return false}}">Nos créateurs</a> › <a href="../#{th}">{esc(tname)}</a></p>
  <div class="article-grid">
    <div class="arch tall"><img src="../../images/{covers[slug]}" alt="{esc(nom)}"></div>
    <div class="text">
      <p class="kicker">{esc(tname)}{' · ' + esc(lieu) if lieu else ''}</p>
      <h1>{esc(nom)}</h1><p class="job">{esc(metier)}</p>
      {''.join(a['body']) or '<p>Bijoux et accessoires faits main, à découvrir en images ci-dessous et en boutique.</p>'}
      {atl_box}
    </div>
  </div>
  {f'<h2 class="photos-title">En images</h2><div class="photos">{rest}</div>' if rest else ''}
  <nav class="prevnext"><a href="../{prev_s}/">‹ {esc(CREATEURS[prev_s][0])}</a><a href="../{next_s}/">{esc(CREATEURS[next_s][0])} ›</a></nav>
</article>'''
    plain = ' '.join(re.sub('<[^>]+>', ' ', ' '.join(a['body'])).split())[:155]
    seo_desc = f"{nom} – {metier}. " + (plain or '')
    seo_desc = (seo_desc[:150].rsplit(' ', 1)[0] + '…') if len(seo_desc) > 155 else seo_desc
    write(f'galerie/{slug}/index.html', page(f'{nom} – {metier}', body, 2, 'Nos créateurs', seo_desc + ' Créations faites main à Embrun.', path=f'galerie/{slug}/', image=covers[slug]))

# =====================================================================
# ATELIERS
# =====================================================================
offers = ''
for x in ATELIERS:
    fiche = f'<a class="link" href="../galerie/{x["fiche"]}/">Découvrir son univers →</a>' if x['fiche'] else ''
    if x['fiche'] and x['fiche'] in ('tarrataterre-virginie-loyer',): fiche = f'<a class="link" href="../galerie/{x["fiche"]}/">Découvrir son univers →</a>'
    art = f'<a class="link" href="{x["article"]}/">Retour en images →</a>' if x['article'] and x['article'] != 'aquarelle-libre-creative-avec-haifa-bonnevie' else (f'<a class="link" href="{x["article"]}/">Le programme détaillé →</a>' if x['article'] else '')
    offers += f'''<article class="offer" id="{x['id']}">
  <div class="offer-img"><img src="../images/{x['photo']}" alt="" loading="lazy"></div>
  <div class="offer-body">
    <p class="kicker">avec {esc(x['createur'])}</p>
    <h3>{esc(x['titre'])}</h3>
    <p>{esc(x['texte'])}</p>
    <dl class="facts"><div><dt>Durée</dt><dd>{val(x['duree'])}</dd></div><div><dt>Public</dt><dd>{val(x['public'])}</dd></div><div><dt>Tarif</dt><dd>{val(x['tarif'])}</dd></div><div><dt>Matériel</dt><dd>{val(x['materiel'])}</dd></div></dl>
    <div class="offer-actions">{reserver(x.get("tel"))}{art}{fiche}</div>
  </div>
</article>'''

past = [ART[s] for s in ['fleurs-en-crepon-avec-haifa-bonnevie', 'atelier-enchanteur-de-laine-feutree-d-anne-un-moment-creatif-pour-petits-et-grands',
                         'la-fabrication-de-balais-de-sorciere-tom-le-menuisier',
                         'atelier-tarataterre-toi-modeleur-de-citrouilles-en-argile']]
journal = ''.join(f'''<a class="post" href="{a['slug']}/">
  <img src="../images/{covers[a['slug']]}" alt="" loading="lazy">
  <span class="date">{short_date(a['date'])}</span><span class="p-title">{esc(a['title'])}</span></a>''' for a in past)

atl = f'''<section class="page-hero">
  <div class="wrap"><p class="kicker">Apprendre avec les créateurs</p><h1>Les ateliers</h1>
  <p>En petit groupe, à la boutique, pour petits et grands. Pour réserver, un simple appel à l’artisan suffit.</p></div>
</section>

<section class="wrap month">
  <figure class="poster"><a href="../images/{AFFICHE}" target="_blank"><img src="../images/{AFFICHE}" alt="Affiche des ateliers de {AGENDA_MOIS}"></a><figcaption>L'affiche du mois · cliquez pour l'agrandir</figcaption></figure>
  <div class="month-list">
    <p class="kicker">Ce mois-ci à la boutique</p>
    <h2 class="h1">{AGENDA_MOIS}</h2>
    {agenda_html('../')}
    <div class="howto"><h3>Comment réserver ?</h3><p>Chaque atelier se réserve directement auprès de l’artisan, au numéro indiqué sur le bouton « Réserver ». Vous pouvez aussi appeler la boutique au <a href="tel:{INFO['tel_lien']}">{INFO['tel']}</a> ou passer nous voir aux heures d’ouverture. Les places sont limitées pour garder des groupes à taille humaine.</p></div>
  </div>
</section>

<section class="offers-band">
  {LIANE("../","beige")}
  <div class="wrap">
    <div class="block-head"><h2 class="h1">Les ateliers par créateur</h2><p>Ce que chacun propose tout au long de l'année.</p></div>
    <div class="offers">{offers}</div>
  </div>
</section>

<section class="wrap block">
  <div class="block-head"><h2 class="h1">Retour sur nos ateliers</h2><p>Quelques souvenirs des ateliers passés, pour vous donner une idée de ce qui vous attend.</p></div>
  <div class="journal">{journal}</div>
</section>'''
write('ateliers/index.html', page('Ateliers créatifs à Embrun', atl, 1, 'Ateliers', "Ateliers créatifs à Embrun pour enfants et adultes avec les artisans de La Caverne aux Merveilles : aquarelle, poterie, laine feutrée, peinture japonaise, cyanotype, créations végétales. Réservation par téléphone.", path='ateliers/'))

aslugs = [a['slug'] for a in arts if a['section'] == 'ateliers']
for i, slug in enumerate(aslugs):
    a = ART[slug]; imgs = a['images']
    rest = ''.join(f'<a href="../../images/{im}"><img src="../../images/th/{im}" alt="{esc(nom)} – photo {n + 2}" loading="lazy" decoding="async"></a>' for n, im in enumerate(imgs[1:]))
    off = next((x for x in ATELIERS if x['article'] == slug), None)
    cta = f'<div class="callout"><p class="kicker">Envie de participer ?</p><h3>{esc(off["titre"])}</h3><p>Prochaines dates et tarifs sur la page des ateliers.</p><div class="offer-actions">{reserver(off.get("tel"))}<a class="link" href="../#{off["id"]}">Voir les infos →</a></div></div>' if off else ''
    d = short_date(a['date'])
    body = f'''<article class="wrap article">
  <p class="crumbs"><a href="../../">Accueil</a> › <a href="../">Ateliers</a></p>
  <div class="article-grid">
    <figure class="lead"><img src="../../images/{covers[slug]}" alt=""></figure>
    <div class="text"><p class="kicker">{'Atelier' if slug.startswith('aquarelle') else 'Retour sur'}{' · ' + d if d and not slug.startswith('aquarelle') else ''}</p><h1>{esc(a['title'])}</h1>{''.join(a['body'])}{cta}</div>
  </div>
  {f'<div class="photos">{rest}</div>' if rest else ''}
  <nav class="prevnext"><a href="../">‹ Tous les ateliers</a><a href="../../contact/">Nous contacter ›</a></nav>
</article>'''
    write(f'ateliers/{slug}/index.html', page(a['title'], body, 2, 'Ateliers', path=f'ateliers/{slug}/', description= ' '.join(re.sub('<[^>]+>', ' ', ' '.join(a['body'])).split())[:155]))

# =====================================================================
# CONTACT
# =====================================================================
q = 'La+Caverne+aux+Merveilles,+73+rue+de+la+Libert%C3%A9,+05200+Embrun'
contact = f'''<section class="page-hero"><div class="wrap"><p class="kicker">Embrun · vieille ville</p><h1>Nous trouver</h1>
<p>Venez pousser la porte de notre caverne, rien que pour le plaisir des yeux.</p></div></section>
<section class="wrap contact">
  <div class="contact-card">
    <h2>La Caverne aux Merveilles</h2>
    <p>{INFO['adresse1']}<br>{INFO['adresse2']}</p>
    <h3>Horaires d'ouverture</h3><p>{'<br>'.join(INFO['horaires'])}</p>
    {contact_box()}
    <p class="socials dark"><a href="{INFO['facebook']}" target="_blank" rel="noopener" aria-label="Facebook">{ICON_FB}</a><a href="{INFO['instagram']}" target="_blank" rel="noopener" aria-label="Instagram">{ICON_IG}</a></p>
  </div>
  <iframe class="map" title="Plan d'accès à la boutique" loading="lazy" src="https://maps.google.com/maps?q={q}&z=16&output=embed"></iframe>
</section>'''
write('contact/index.html', page('Contact, adresse et horaires', contact, 1, 'Contact', "La Caverne aux Merveilles, 73 rue de la Liberté, 05200 Embrun : boutique de créateurs ouverte tous les jours pendant les fêtes, 10h–12h30 et 14h30–19h. Téléphone 06 08 03 95 85.", path='contact/'))

# Redirections des anciennes adresses Webador + 404
lines = []
for f in sorted(os.listdir(os.path.join(ROOT, 'html'))):
    if '__' in f:
        sec, rest = f[:-5].split('__'); slug = rest.split('_', 1)[1]
        lines.append(f'/{sec}/{rest}  /{sec}/{slug}/  301')
lines = [l.replace('/galerie/haifa-bonnevie-atelier-modestine-linge-de-maison/', '/galerie/haifa-bonnevie-aquarelles-botaniques/') for l in lines] + ['/galerie/haifa-bonnevie-atelier-modestine-linge-de-maison/*  /galerie/haifa-bonnevie-aquarelles-botaniques/  301']
write('_redirects', '\n'.join(lines) + '\n')
import datetime as _dt
_today = _dt.date.today().isoformat()
write('sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{SITE_URL}/{p}</loc><lastmod>{_today}</lastmod><priority>{"1.0" if p == "" else "0.8" if p.count("/") == 1 else "0.6"}</priority></url>\n' for p in PAGES) + '</urlset>\n')
write('robots.txt', f'User-agent: *\nAllow: /\nSitemap: {SITE_URL}/sitemap.xml\n')
write('_headers', '''/images/*
  Cache-Control: public, max-age=2592000
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/style.css
  Cache-Control: public, max-age=3600, stale-while-revalidate=86400
''')
write('404.html', page('Page introuvable', '<section class="page-hero"><div class="wrap"><h1>Cette galerie de la caverne est vide…</h1><p>La page que vous cherchez n’existe plus.</p><a class="btn" href="/">Retour à l’accueil</a></div></section>', 0, ''))
_p404 = os.path.join(SITE, '404.html'); _t = open(_p404, encoding='utf-8').read().replace('<head>', '<head><base href="/">', 1); open(_p404, 'w', encoding='utf-8').write(_t)
print('Site généré :', SITE)

# --- Vignettes légères (600 px) pour les listes et galeries ---
from PIL import Image as _Im
_src = os.path.join(SITE, 'images'); _th = os.path.join(_src, 'th'); os.makedirs(_th, exist_ok=True)
for _f in os.listdir(_src):
    if not _f.lower().endswith('.jpg'): continue
    _o = os.path.join(_th, _f)
    if os.path.exists(_o) and os.path.getmtime(_o) >= os.path.getmtime(os.path.join(_src, _f)): continue
    _i = _Im.open(os.path.join(_src, _f)).convert('RGB'); _i.thumbnail((600, 600)); _i.save(_o, quality=78, progressive=True, optimize=True)
