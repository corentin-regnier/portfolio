"""Build the static site from content/ and site.json into public/. Standard library only. Run: python3 tools/build.py"""
import json
import re
import unicodedata
from html import escape
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public"
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
NAME = "Corentin REGNIER"


ORIGIN = "https://corentinregnier.fr"  # link previews need absolute addresses


def nbsp(html):
    """French typography: no line break before double punctuation, percent signs or inside quotes."""
    return re.sub(r" ([:;?!%»])", "\u00a0\\1", html).replace("« ", "«\u00a0")


def load(path):
    head, body = path.read_text(encoding="utf-8").split("\n\n", 1)
    project = dict(line.split(": ", 1) for line in head.splitlines())
    return project | {"slug": path.stem.split("-", 1)[1], "body": body}


def slug(title):
    ascii_title = unicodedata.normalize("NFD", title.lower()).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", "-", ascii_title).strip("-")


def render(body):
    html, in_list = [], False
    for line in filter(None, body.splitlines()):
        item = line.startswith("- ")
        if item != in_list:
            html.append("<ul>" if item else "</ul>")
            in_list = item
        if item:
            html.append(f"<li>{escape(line[2:], False)}</li>")
        elif line.startswith("## "):
            html.append(f'<h2 id="{slug(line[3:])}">{escape(line[3:], False)}</h2>')
        else:
            html.append(f"<p>{escape(line, False)}</p>")
    return "\n".join(html + ["</ul>"] * in_list)


MARK = ('<svg class="mark" viewBox="0 0 64 64" width="40" height="40" aria-hidden="true"><rect width="64" height="64" rx="15"/>'
        '<path class="mark-echo" d="M29 17 44 32 38 38"/><path class="mark-prompt" d="M14 17 29 32 14 47"/>'
        '<path class="mark-cursor" d="M36 47H50"/></svg>')
SEARCH = "M10.500 17a6.500 6.500 0 1 0 0-13 6.500 6.500 0 0 0 0 13M15.500 15.500 20 20"
SUN = ("M12 16a4 4 0 1 0 0-8 4 4 0 0 0 0 8M12 2.500v2M12 19.500v2M2.500 12h2M19.500 12h2M5.300 5.300l1.400 1.400"
       "M17.300 17.300l1.400 1.400M5.300 18.700l1.400-1.400M17.300 6.700l1.400-1.400")
MOON = "M19.500 14.500A8 8 0 0 1 9.500 4.500a8 8 0 1 0 10 10"


# Brand mark from Simple Icons (CC0)
GITHUB = ("M12 .297c-6.63 0-12 5.373-12 12 0 5.303 3.438 9.8 8.205 11.385.6.113.82-.258.82-.577 0-.285-.01-1.04-.015-2.04"
          "-3.338.724-4.042-1.61-4.042-1.61C4.422 18.07 3.633 17.7 3.633 17.7c-1.087-.744.084-.729.084-.729 1.205.084 1.838 1.236"
          " 1.838 1.236 1.07 1.835 2.809 1.305 3.495.998.108-.776.417-1.305.76-1.605-2.665-.3-5.466-1.332-5.466-5.93 0-1.31.465"
          "-2.38 1.235-3.22-.135-.303-.54-1.523.105-3.176 0 0 1.005-.322 3.3 1.23.96-.267 1.98-.399 3-.405 1.02.006 2.04.138 3 "
          ".405 2.28-1.552 3.285-1.23 3.285-1.23.645 1.653.24 2.873.12 3.176.765.84 1.23 1.91 1.23 3.22 0 4.61-2.805 5.625-5.475 "
          "5.92.42.36.81 1.096.81 2.22 0 1.606-.015 2.896-.015 3.286 0 .315.21.69.825.57C20.565 22.092 24 17.592 24 12.297c0-6.627"
          "-5.373-12-12-12")


def icon(path, name=""):
    return f'<svg class="i {name}" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="{path}"/></svg>'


def address(path):
    return f'{ORIGIN}{SITE["path"]}{"" if path == "index.html" else path}'


def structured(data):
    """Data for search engines. Not executed, so the security policy lets it through."""
    return ('<script type="application/ld+json">'
            + json.dumps({"@context": "https://schema.org"} | data, ensure_ascii=False).replace("<", "\\u003c") + "</script>")


def page(path, title, description, main, current="", image="partage", data=None):
    up = SITE["path"] if path == "404.html" else "../" * path.count("/")
    # The error page must not be listed by search engines.
    seo = ('<meta name="robots" content="noindex">' if path == "404.html"
           else f'<link rel="canonical" href="{address(path)}">') + ("\n" + structured(data) if data else "")
    links = [("index.html#projets", "Projets", "projets"), ("index.html#services", "Services", "services"),
             ("contact.html", "Contact", "contact")]
    nav = "".join(f'<li><a href="{up}{href}"{" aria-current=page" if key == current else ""}>{label}</a></li>'
                  for href, label, key in links)
    github = (f'<a href="{escape(SITE["github"])}" rel="me" aria-label="Mon profil GitHub" title="GitHub">'
              f'<svg class="gh" viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="{GITHUB}"/></svg></a>\n'
              if SITE["github"] else "")
    html = f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; img-src 'self'; style-src 'self'; script-src 'self'; connect-src 'self'; base-uri 'none'; form-action 'none'">
<title>{escape(title)}</title>
<meta name="description" content="{escape(description)}">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(description)}">
<meta property="og:type" content="website">
<meta property="og:locale" content="fr_FR">
<meta property="og:site_name" content="{NAME}">
{seo}
<meta property="og:url" content="{address(path)}">
<meta property="og:image" content="{ORIGIN}{SITE["path"]}assets/{image}.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="{630 if image == "partage" else 800}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#1b2329">
<link rel="icon" href="{up}assets/icon-180.png" type="image/png" sizes="180x180">
<link rel="icon" href="{up}assets/icon.svg" type="image/svg+xml" sizes="any">
<link rel="apple-touch-icon" href="{up}assets/icon-180.png">
<script src="{up}assets/theme.js"></script>
<link rel="stylesheet" href="{up}assets/style.css">
<link rel="stylesheet" href="{up}assets/motion.css">
<script type="module" src="{up}assets/app.js"></script>
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<header class="top"><div class="wrap">
<a class="brand" href="{up}index.html">{MARK} {NAME}</a>
<nav aria-label="Navigation principale"><ul>{nav}</ul></nav>
<div class="tools-bar">{github}<button type="button" id="search" aria-label="Rechercher (Ctrl+K)" title="Rechercher (Ctrl+K)">{icon(SEARCH)}<kbd>Ctrl K</kbd></button>
<button type="button" id="theme" aria-label="Changer entre thème clair et sombre" title="Thème clair ou sombre">{icon(SUN, "sun")}{icon(MOON, "moon")}</button></div>
</div></header>
<main id="contenu" class="wrap">
{main}
</main>
<footer><div class="wrap">
<p>{NAME}, architecte cloud et DevOps freelance</p>
<ul><li><a href="{up}contact.html">Contact</a></li><li><a href="{up}mentions-legales.html">Mentions légales</a></li></ul>
</div></footer>
</body>
</html>
"""
    target = OUT / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(nbsp(html), encoding="utf-8")


# The first card plays its thumbnail: four pieces fall and fill one machine.
TETRIS = ('<svg class="shot tetris" viewBox="0 0 1200 800" aria-hidden="true"><rect width="1200" height="800" fill="#10161a"/>'
          '<rect x="410" y="140" width="380" height="380" rx="24" fill="#1a2228" stroke="#53626c" stroke-width="14"/>'
          + "".join(f'<path class="piece" fill="{color}" d="{d}"/>' for color, d in (
              ("#f0a55a", "M430 334H514V420H684V500H430Z"), ("#edf2f0", "M690 160H770V500H690Z"),
              ("#81909a", "M520 250H684V414H520Z"), ("#5fdb6a", "M430 160H684V244H514V328H430Z")))
          + '<text x="600" y="650">Clusters resserrés</text><text class="key" x="600" y="735">Stockage inutile supprimé</text></svg>')


def card(p):
    picture = TETRIS if p["image"] == "1-couts" else (
        f"""<img class="shot" src="assets/miniatures/{p['image']}.png" alt="" width="1200" height="800" loading="lazy">""")
    return f"""<li class="card" data-theme="{escape(p['theme'])}">{picture}
<div><p class="tags"><span>{escape(p['theme'])}</span> <span class="status">{escape(p['status'], False)}</span></p>
<h3><a href="projets/{p['slug']}.html">{escape(p['title'], False)}</a></h3>
<p>{escape(p['summary'], False)}</p></div></li>"""


def field(value, label):
    return escape(value) if value else f'<span class="todo">[à compléter : {label}]</span>'


projects = [load(f) for f in sorted((ROOT / "content").glob("*.md"))]
ECHO = ('<svg class="hero-echo" viewBox="0 0 900 400" preserveAspectRatio="xMaxYMid slice" aria-hidden="true">'
        + "".join(f'<path d="M{x} 60 {x + 140} 200 {x} 340"/>' for x in (240, 380, 520, 660)) + "</svg>")
PHOTO = f'<img class="photo" src="assets/photo.jpg" alt="Portrait de {NAME}" width="480" height="480">'
SALARIED = "Projet réalisé en tant que salarié, pas une mission freelance."


def neighbour(p, label):
    return f"""<a href="{p['slug']}.html"><img class="shot" src="../assets/miniatures/{p['image']}.png" alt="" width="1200" height="800" loading="lazy">
<span><small>{label}</small> {escape(p['title'], False)}</span></a>"""


for i, p in enumerate(projects):
    titles = re.findall(r"^## (.+)$", p["body"], re.M) + ["Outils"]
    assert len({slug(t) for t in titles}) == len(titles), f"{p['slug']}: two headings with the same anchor"
    toc = "".join(f'<li><a href="#{slug(t)}">{escape(t, False)}</a></li>' for t in titles)
    following = projects[(i + 1) % len(projects)]
    width, height = (int.from_bytes((OUT / f"assets/schemas/{p['image']}.png").read_bytes()[a:a + 4]) for a in (16, 20))
    page(f"projets/{p['slug']}.html", f"{p['search']} | {NAME}", p["summary"], f"""<div class="progress" aria-hidden="true"></div>
<article>
<p><a class="back" href="../index.html#projets">← Tous les projets</a></p>
<p class="tags"><span>{escape(p['theme'])}</span> <span class="status">{escape(p['status'], False)}</span></p>
<h1>{escape(p['title'], False)}</h1>
<p class="lead">{escape(p['summary'], False)}</p>
<div class="benefit"><h2>Ce que ça change pour vous</h2><p>{escape(p['benefit'], False)}</p></div>
<p class="notice">{SALARIED} {escape(p.get('note', ''), False)}</p>
<figure><a class="stage" href="../assets/schemas/{p['image']}.png"><img src="../assets/schemas/{p['image']}.png" alt="{escape(p['alt'])}" width="{width}" height="{height}"><img class="flow" src="../assets/schemas/{p['image']}-flux.svg" alt="" width="{width}" height="{height}"></a>
<figcaption>Schéma simplifié. Touchez ou cliquez pour l'agrandir. <button type="button" id="still">Arrêter l'animation</button></figcaption></figure>
<div class="reading">
<nav class="toc" aria-label="Sur cette page"><p>Sur cette page</p><ul>{toc}</ul></nav>
<div class="prose">
{render(p['body'])}
<h2 id="outils">Outils</h2>
<ul class="tools">{''.join(f'<li>{escape(t)}</li>' for t in p['tools'].split(', '))}</ul>
<blockquote><p>{escape(p['quote'], False)}</p></blockquote>
</div>
</div>
<nav class="neighbours" aria-label="Autres projets">{neighbour(projects[i - 1], "Projet précédent")}{neighbour(following, "Projet suivant")}</nav>
</article>""", "projets", f"miniatures/{p['image']}")

# Same figures and same context as in the project pages.
figures = "\n".join(f'<li class="figure"><a href="projets/{link}.html"><strong>{value}</strong> <b>{benefit}</b> <span>{proof}</span></a></li>'
                    for value, benefit, proof, link in (
    ('&lt; <span data-count="15">15</span> min', "Pour lancer une version en recette",
     "Depuis le GitOps, sur les premières versions de deux produits Retail : de la fusion du code au lancement du déploiement.", "gitops-signe"),
    ('<span data-count="77">77</span> / 77', "Mises en production sans retour arrière en 2026",
     "En équipe, contre 69 sur 73 en 2025.", "gitops-signe"),
    ('-<span data-count="10">10</span> %', "Sur la facture mensuelle",
     "En équipe : près de 10 % de moins pour une activité Retail, après suppression du stockage inutile.", "couts-kubernetes")))
themes = list(dict.fromkeys(p["theme"] for p in projects))
# With JavaScript the list opens on the first projects (cost, AI, security); without it, all are shown.
FEATURED = 3
filters = ('<button type="button" aria-pressed="true" data-theme="top">À la une</button>'
           f'<button type="button" aria-pressed="false" data-theme="">Tous <small>{len(projects)}</small></button>') + "".join(
    f'<button type="button" aria-pressed="false" data-theme="{escape(t)}">{escape(t)} <small>{sum(p["theme"] == t for p in projects)}</small></button>'
    for t in themes)

PERSON = {"@type": "Person", "name": NAME, "jobTitle": "Architecte cloud et DevOps freelance", "url": address("index.html"),
          "image": address("assets/photo.jpg"), "email": f"mailto:{SITE['email']}",
          "knowsAbout": ["Azure", "Scaleway", "Kubernetes", "Terraform", "DevOps", "GitOps", "Sécurité cloud", "Agents IA"],
          "sameAs": [SITE[k] for k in ("github", "linkedin", "malt") if SITE[k]]}
page("index.html", f"{NAME} | Architecte cloud et DevOps freelance",
     "Architecte cloud et DevOps freelance : facture cloud, sécurité, Kubernetes et agents IA. À distance et autour de Perpignan.",
     f"""<section class="hero">
{ECHO}
<div>
<p class="prompt" aria-hidden="true">$ <span class="typed">cloud --moins-cher --plus-sûr</span><i class="caret"></i></p>
<h1>Un cloud moins cher, plus sûr, et que vos équipes comprennent</h1>
<p class="lead">Je suis {NAME}, architecte cloud et DevOps freelance. J'ai environ 10 ans d'expérience, d'abord comme développeur, puis comme responsable DevOps et architecte. Mes outils : Azure, Scaleway, Kubernetes, Terraform et des agents IA.</p>
<p class="actions"><a class="button" href="#projets">Voir les projets</a> <a class="button ghost" href="contact.html">Me contacter</a></p>
</div>
{PHOTO}
</section>
<ul class="figures" aria-label="Quelques résultats">
{figures}
</ul>
<section aria-labelledby="apports">
<h2 id="apports">Ce que j'apporte</h2>
<ul class="grid">
<li class="panel"><h3>Des économies</h3><p>Je cherche ce qui pèse dans la facture : machines à moitié vides, stockage oublié, tailles mal choisies. Puis je classe les actions par gain, effort et risque.</p></li>
<li class="panel"><h3>De la sécurité</h3><p>Privé par défaut, droits limités, secrets protégés, images figées par empreinte. Les règles sont écrites dans le code.</p></li>
<li class="panel"><h3>Une IA cadrée</h3><p>J'utilise des agents IA pour automatiser des tâches techniques, avec des règles et des accès limités. Aujourd'hui, l'agent propose et une personne décide.</p></li>
</ul>
</section>
<section aria-labelledby="projets">
<h2 id="projets">Projets</h2>
<p>J'ai réalisé ces projets en tant que salarié, souvent en équipe. Ce ne sont pas des missions freelance. Chaque page dit ce qui est en service, en prototype ou encore une cible.</p>
<div class="filters" role="group" aria-label="Filtrer les projets par thème">{filters}</div>
<ul class="grid" id="liste" data-top="{FEATURED}">{''.join(map(card, projects))}</ul>
<p class="more"><button type="button" class="button" id="more">Voir les {len(projects) - FEATURED} autres projets</button></p>
</section>
<section aria-labelledby="services">
<h2 id="services">Services</h2>
<ul class="grid">
<li class="panel"><h3>Diagnostic de facture cloud</h3><p>Ce qui pèse dans votre facture, quoi corriger et dans quel ordre, avec l'économie estimée quand elle est chiffrable.</p></li>
<li class="panel"><h3>Revue Terraform, Kubernetes ou sécurité cloud</h3><p>Un seul sujet, les points à corriger en premier, chacun avec sa preuve et sa conséquence concrète.</p></li>
<li class="panel"><h3>Avis écrit sur une question précise</h3><p>Une recommandation courte et argumentée, avec les risques et les autres options.</p></li>
</ul>
<h3>Comment ça se passe</h3>
<ol class="steps">
<li>Un appel gratuit de 20 minutes, puis un devis à prix fixe.</li>
<li>Un accès en lecture seule ou des exports. Je ne modifie rien chez vous.</li>
<li>Un rapport court, classé par priorité, que vos équipes peuvent appliquer.</li>
</ol>
<h3>Bon à savoir</h3>
<ul>
<li>J'exerce en parallèle d'un emploi salarié : une mission à la fois, à des dates fixées dans le devis.</li>
<li>Je ne prends ni urgence, ni astreinte, ni mission à temps plein.</li>
<li>La mise en œuvre des corrections n'est pas incluse, et les économies sont des estimations, pas une garantie.</li>
<li>Je travaille à distance partout en France, et sur site autour de Perpignan.</li>
</ul>
<p><a class="button" href="contact.html">Me contacter</a></p>
</section>""", data=PERSON)

email = escape(SITE["email"])
# One ready-made message per need: the visitor only fills in the blanks, in their own mail application.
NEEDS = [("Réduire ma facture cloud", "Diagnostic de facture cloud : ce qui pèse, quoi corriger, dans quel ordre.",
          ["Hébergeur (Azure, Scaleway, autre)", "Facture mensuelle, environ", "Ce qui m'inquiète"]),
         ("Faire relire mon infrastructure", "Revue Terraform, Kubernetes ou sécurité cloud : les points à corriger en premier.",
          ["Sujet à relire", "Taille (dépôts, clusters)", "Ce qui m'inquiète"]),
         ("Poser une question précise", "Avis écrit et argumenté, avec les risques et les autres options.",
          ["Ma question", "Contexte en deux lignes", "Date souhaitée"])]


def mailto(subject, blanks):
    body = "Bonjour Corentin,\r\n\r\n" + "".join(f"{b} : \r\n" for b in blanks) + "\r\nMerci,\r\n"
    return f"mailto:{email}?subject={quote(subject)}&amp;body={quote(body)}"


needs = "".join(f"""<li class="card need"><div><h3><a href="{mailto(title, blanks)}">{title}</a></h3>
<p>{text}</p><p class="go" aria-hidden="true">Écrire →</p></div></li>""" for title, text, blanks in NEEDS)
# Brand marks from Simple Icons (CC0)
LOGOS = {"github": f"""<svg class="logo" viewBox="0 0 24 24" width="44" height="44" aria-hidden="true"><path fill="currentColor" d="{GITHUB}"/></svg>""",
         "linkedin": """<svg class="logo" viewBox="0 0 24 24" width="44" height="44" aria-hidden="true"><rect x="1" y="1" width="22" height="22" fill="#fff"/><path fill="#0a66c2" d="M20.447 20.452h-3.554v-5.569c0-1.328-.027-3.037-1.852-3.037-1.853 0-2.136 1.445-2.136 2.939v5.667H9.351V9h3.414v1.561h.046c.477-.9 1.637-1.85 3.37-1.85 3.601 0 4.267 2.37 4.267 5.455v6.286zM5.337 7.433c-1.144 0-2.063-.926-2.063-2.065 0-1.138.92-2.063 2.063-2.063 1.14 0 2.064.925 2.064 2.063 0 1.139-.925 2.065-2.064 2.065zm1.782 13.019H3.555V9h3.564v11.452zM22.225 0H1.771C.792 0 0 .774 0 1.729v20.542C0 23.227.792 24 1.771 24h20.451C23.2 24 24 23.227 24 22.271V1.729C24 .774 23.2 0 22.222 0h.003z"/></svg>""",
         "malt": """<svg class="logo" viewBox="-1.2 8.2 8.42 8.42" width="44" height="44" aria-hidden="true"><rect x="-1.2" y="8.2" width="8.42" height="8.42" rx=".85" fill="#fc5757"/><path fill="#fff" d="M20.195 8.581c-.069 0-.285.026-.484.113-.432.181-.597.311-.597.58v5.023c0 .277.26.355.735.355.467 0 .649-.087.649-.355V8.858c0-.173-.113-.277-.303-.277zm3.502 4.903c-.345.087-.45.113-.57.113-.147 0-.2-.044-.2-.2v-2.161h.788c.207 0 .285-.078.285-.285 0-.173-.078-.26-.285-.26h-.787v-.839c0-.259-.087-.363-.268-.363-.173 0-.415.156-.934.597-.528.45-.83.744-.83.951 0 .121.086.199.224.199h.424v2.335c0 .683.337 1.08.925 1.08.39 0 .675-.146 1.012-.406.311-.242.51-.432.51-.596 0-.139-.103-.217-.294-.165zm-15.21-3.078c-.13 0-.285.026-.484.112-.433.19-.597.312-.597.58v3.2c0 .276.26.354.735.354.467 0 .649-.087.649-.355v-3.614c0-.173-.113-.277-.303-.277Zm1.816 0c-.355 0-.675.121-.986.363-.173.138-.32.294-.32.424 0 .112.078.173.19.173.19 0 .251-.078.416-.078.164 0 .25.173.25.476v2.533c0 .277.26.355.735.355.467 0 .649-.087.649-.355v-2.776c0-.657-.39-1.115-.934-1.115zm2.43 0c-.337 0-.692.121-1.003.363-.173.138-.32.294-.32.424 0 .112.078.173.19.173.19 0 .25-.078.432-.078s.268.173.268.476v2.533c0 .277.26.355.735.355.467 0 .649-.087.649-.355v-2.776c0-.657-.39-1.115-.951-1.115zm5.335 0a1.29 1.29 0 0 0-.484.112c-.26.113-.398.2-.467.312-.26-.303-.597-.398-.977-.398-1.116 0-1.911.942-1.911 2.283 0 1.124.605 1.954 1.461 1.954.26 0 .493-.104.77-.363.216-.2.32-.329.32-.45a.14.14 0 0 0-.147-.147c-.121 0-.251.104-.416.104-.354 0-.596-.545-.596-1.35 0-.803.32-1.348.804-1.348.32 0 .562.242.562.657v2.525c0 .277.26.355.735.355.467 0 .649-.087.649-.355v-3.614c0-.173-.113-.277-.303-.277ZM3.499 13.563l-.21.21.619.618c.304.304.79.598 1.244.144.339-.34.26-.695.073-.98-.06.004-1.726.008-1.726.008zm-.963-2.325.21-.21-.608-.607c-.304-.303-.765-.621-1.243-.143-.351.35-.273.692-.087.97Zm2.86.416c-.037.043-1.511 1.524-1.511 1.524h1.154c.43 0 .981-.101.981-.777 0-.496-.296-.683-.624-.747zm-3.244-.031H.981c-.43 0-.981.135-.981.778 0 .479.307.676.641.745.04-.046 1.511-1.523 1.511-1.523zm1.484 3.04-.618-.618-.608.607a2.613 2.613 0 0 1-.137.128c.07.333.266.639.745.639s.676-.307.745-.641c-.043-.037-.085-.073-.127-.115zM2.41 10.15l.608.607.618-.618a2.25 2.25 0 0 1 .128-.118c-.065-.327-.251-.623-.747-.623s-.682.297-.746.625c.046.04.092.08.14.127zm2.742.117c-.455-.454-.94-.16-1.244.144l-2.87 2.87c-.303.303-.621.765-.143 1.243.478.478.94.16 1.243-.143l2.87-2.87c.304-.304.598-.79.144-1.244Z"/></svg>"""}
profiles = "".join(f"""<li class="card need profile">{LOGOS[key]}<div><h3><a href="{escape(SITE[key])}" rel="me">{label}</a></h3>
<p>{text}</p><p class="go" aria-hidden="true">Voir le profil →</p></div></li>""" for key, label, text in (
    ("github", "GitHub", "Mes dépôts publics."),
    ("linkedin", "LinkedIn", "Mon parcours, et la messagerie si vous préférez."),
    ("malt", "Malt", "Pour passer par la plateforme de freelances.")) if SITE[key])
page("contact.html", f"Contact | {NAME}", f"Contacter {NAME}, architecte cloud et DevOps freelance.", f"""<section class="hero">
{ECHO}
<div>
<p class="prompt" aria-hidden="true">$ <span class="typed">contact --premier-appel gratuit</span><i class="caret"></i></p>
<h1>Parlons de votre cloud</h1>
<p class="lead">Quelques lignes suffisent. Le premier appel dure 20 minutes, il est gratuit et ne vous engage à rien.</p>
<p class="actions"><a class="button" href="mailto:{email}">M'écrire</a> <button type="button" class="button ghost copy" data-copy="{email}">Copier l'adresse</button></p>
<p class="address">{email}</p>
</div>
{PHOTO}
</section>
<section aria-labelledby="besoin">
<h2 id="besoin">De quoi avez-vous besoin ?</h2>
<p>Choisissez : votre messagerie s'ouvre avec un message déjà préparé, à compléter.</p>
<ul class="grid">{needs}</ul>
<p class="notice">N'envoyez jamais de mot de passe, de clé ou de donnée confidentielle dans un premier message.</p>
</section>
<section aria-labelledby="suite">
<h2 id="suite">Et ensuite ?</h2>
<ol class="steps">
<li><b>Un appel gratuit de 20 minutes</b><br>Vous m'expliquez la situation, je vous dis si je peux aider.</li>
<li><b>Un devis à prix fixe</b><br>Avec le contenu, les dates et le résultat attendu.</li>
<li><b>Un rapport court et clair</b><br>Classé par priorité, à partir d'un accès en lecture seule ou d'exports.</li>
</ol>
</section>
<section aria-labelledby="ailleurs">
<h2 id="ailleurs">Me retrouver ailleurs</h2>
<ul class="grid">{profiles}</ul>
</section>""", "contact")

legal = SITE["legal"]
# null in site.json: no VAT number, no line
vat = "" if legal["vat"] is None else f'<div><dt>TVA</dt><dd>{field(legal["vat"], "numéro de TVA, ou aucun")}</dd></div>\n'
LEGAL = [("Éditeur du site", f"""<dl class="identity">
<div><dt>Nom</dt><dd>{NAME}, entrepreneur individuel (EI)</dd></div>
<div><dt>Adresse</dt><dd>{field(legal['address'], "adresse professionnelle")}</dd></div>
<div><dt>Téléphone</dt><dd>{field(legal['phone'], "numéro professionnel")}</dd></div>
<div><dt>E-mail</dt><dd><a href="mailto:{email}">{email}</a></dd></div>
<div><dt>Immatriculation</dt><dd>{field(legal['siren'], "numéro SIREN et registre")}</dd></div>
{vat}<div><dt>Directeur de la publication</dt><dd>{NAME}</dd></div>
</dl>"""),
         ("Hébergeur", """<p>GitHub, Inc. (service GitHub Pages), 88 Colin P. Kelly Jr. Street, San Francisco, CA 94107, États-Unis. Téléphone : +1 415 735 4488. Contact : <a href="https://support.github.com/">support.github.com</a>.</p>"""),
         ("Données personnelles", f"""<p>Le thème choisi (clair ou sombre) est gardé seulement dans votre navigateur. Ce site n'utilise ni cookie, ni outil de mesure d'audience, ni formulaire, ni ressource externe. L'hébergeur peut enregistrer des données techniques, comme l'adresse IP des visiteurs, pour la sécurité de son service : voir sa <a href="https://docs.github.com/site-policy/privacy-policies/github-privacy-statement">déclaration de confidentialité</a> (en anglais).</p>
<p>Si vous m'écrivez, j'utilise votre adresse et votre message seulement pour vous répondre et suivre votre demande. Durée de conservation : {field(legal['retention'], "durée choisie")}. Vous pouvez demander l'accès à ces données, leur correction ou leur suppression par e-mail, et adresser une réclamation à la CNIL.</p>"""),
         ("Contenus", f"""<p>Les textes et les schémas sont de {NAME}. Les noms de produits cités appartiennent à leurs propriétaires et ne signifient pas un partenariat.</p>""")]
page("mentions-legales.html", f"Mentions légales | {NAME}", "Mentions légales et données personnelles.", f"""<p><a class="back" href="index.html">← Accueil</a></p>
<h1>Mentions légales</h1>
<p class="lead">Qui publie ce site, qui l'héberge, et ce que deviennent vos données : ni cookie, ni suivi.</p>
<div class="reading">
<nav class="toc" aria-label="Sur cette page"><p>Sur cette page</p><ul>{"".join(f'<li><a href="#{slug(h)}">{h}</a></li>' for h, _ in LEGAL)}</ul></nav>
<div class="prose">
{"".join(f'<h2 id="{slug(h)}">{h}</h2>{chr(10)}{body}{chr(10)}' for h, body in LEGAL)}</div>
</div>""")

# GitHub Pages serves this page at any unknown address, hence links from the root of the site.
page("404.html", f"Page introuvable | {NAME}", "Cette page n'existe pas.", f"""<section class="hero">
{ECHO}
<div>
<p class="prompt" aria-hidden="true">$ <span class="typed">cd page-demandee : introuvable</span><i class="caret"></i></p>
<h1>Cette page n'existe pas</h1>
<p class="lead">Le lien est peut-être ancien, ou l'adresse contient une faute.</p>
<p class="actions"><a class="button" href="{SITE['path']}index.html">Retour à l'accueil</a> <a class="button ghost" href="{SITE['path']}index.html#projets">Voir les projets</a></p>
</div>
</section>""")

items = [{"label": p["title"], "hint": p["theme"], "text": f"{p['summary']} {p['tools']} {p['body']}",
          "url": f"projets/{p['slug']}.html"} for p in projects]
items += [{"label": label, "hint": "Page", "url": url} for label, url in (
    ("Accueil", "index.html"), ("Services", "index.html#services"), ("Contact", "contact.html"),
    ("Mentions légales", "mentions-legales.html"))]
(OUT / "assets/recherche.json").write_text(json.dumps({"email": SITE["email"], "items": items}, ensure_ascii=False),
                                          encoding="utf-8")

listed = ["index.html", "contact.html", "mentions-legales.html"] + [f"projets/{p['slug']}.html" for p in projects]
(OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
                                + "".join(f"<url><loc>{address(p)}</loc></url>\n" for p in listed) + "</urlset>\n", encoding="utf-8")
(OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {address('sitemap.xml')}\n", encoding="utf-8")

todo = sum(f.read_text(encoding="utf-8").count("[à compléter") for f in OUT.rglob("*.html"))
print(f"{len(projects)} projects, {todo} field(s) left to fill before publishing")
