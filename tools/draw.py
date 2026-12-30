"""Portfolio diagrams, generic on purpose. Run: uv run --with resvg-py python tools/draw.py"""

from html import escape
from pathlib import Path

import resvg_py

W, H = 1600, 1080
OUT = Path(__file__).parent.parent / "public/assets/schemas"
FONTS = Path("/mnt/c/Windows/Fonts")
# Same theme as public/assets/style.css: slate, white, one green. Orange marks a check, red a refusal.
BG, CARD, INK, MUTED, LINE = "#10161a", "#1a2228", "#edf2f0", "#a0aeb4", "#53626c"
GREEN, AMBER, RED = "#5fdb6a", "#ecb44e", "#ff8f80"
BLUE = VIOLET = LINE
TINT = {LINE: CARD, MUTED: CARD, GREEN: "#17291f", AMBER: "#2b2519", RED: "#2e1f20"}
MARK = """<g transform="translate(60 38) scale(1.75)"><rect width="64" height="64" rx="15" fill="#1b2329"
 stroke="#2d3941"/><g fill="none" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
<path d="M29 17 44 32 38 38" stroke="#767b7f"/><path d="M14 17 29 32 14 47" stroke="#fff"/>
<path d="M36 47H50" stroke="#4fd15a"/></g></g>"""
# name: command, closing line
VOICE = {
    "1-couts": ("clusters --mode tetris", "Un cluster à moitié vide, c'est un loyer pour des pièces où personne ne va."),
    "2-ia": ("agent --propose --sans-secrets", "Si je le fais deux fois, je l'automatise. Mais c'est moi qui relis."),
    "3-scaleway": ("cloud --choix client", "Le bon cloud, c'est celui qui répond au besoin du client."),
    "10-livraison": ("equipe deploie --avec-filet", "Mon travail est réussi quand l'équipe n'a plus besoin de moi."),
    "4-gitops": ("cosign verify || exit 1", "Mon objectif : pas de signature, pas de déploiement."),
    "5-cve": ("cve --critique --auto-merge", "Une CVE critique n'attend pas la prochaine réunion."),
    "6-azure": ("azure --prive-par-defaut", "Un accès public, ça se décide. Ça ne s'oublie pas."),
    "7-airgap": ("airgap build client.yaml", "Pas d'Internet ? Pas d'excuse."),
    "8-agent-sre": ("incident --diagnose", "À 3 h du matin, je préfère lire « résolu » que fouiller des journaux."),
    "9-hermes": ("hermes --equipe devops", "Un agent, ça se cadre comme un nouveau collègue : des règles et des accès limités."),
}

# name: three key points (value, label), rounded on purpose
KPIS = {
    "1-couts": [("Près de -10 %", "sur la facture, via le stockage"), ("Moins de machines", "pour les mêmes charges"),
                ("Moins de stockage", "partages inutiles supprimés")],
    "2-ia": [("Plus de 150 cas", "de test sur le garde-fou"), ("Plus de 15", "procédures partagées entre équipes"),
             ("2 assistants", "une seule source")],
    "3-scaleway": [("Modèle réutilisé", "pour le second environnement"), ("2 clouds au choix", "Scaleway ou Azure"),
                   ("Hébergé en Europe", "par un fournisseur français")],
    "10-livraison": [("Des modèles prêts", "conçus et validés en amont"), ("Une dizaine", "de contrôles de sécurité et conformité"),
                     ("Une vingtaine", "de dépôts sur le même pipeline")],
    "4-gitops": [("1 seul dépôt", "pour piloter plusieurs clusters"), ("Plus de 50 images", "figées par empreinte"),
                 ("5 versions en 1 jour", "rattrapées sur tous les clusters")],
    "5-cve": [("4 CVE critiques", "Apache, nginx, PHP : en 1 mois"), ("Dès le lendemain", "PHP2Shell : 1ers correctifs en prod"),
              ("2 analyses / jour", "du lundi au vendredi")],
    "6-azure": [("Plus de 10", "abonnements gérés dans le code"), ("Plus de 10 règles", "écrites sur mesure, en équipe"),
                ("Privé par défaut", "un accès public se justifie")],
    "7-airgap": [("1 fichier, 10 choix", "pour décrire chaque client"), ("6 scénarios", "sur 3 distributions Linux"),
                 ("5 à 15 min", "par scénario complet en test")],
}


class Diagram:
    def __init__(self, name, title, subtitle):
        self.name = name
        self.kpis = KPIS.get(name, [])
        self.flow = []
        self.h = H + (180 if self.kpis else 0)
        self.svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{self.h}">',
                    f'<rect width="{W}" height="{self.h}" fill="{BG}"/>', MARK]
        self.text(200, 62, "$ " + VOICE[name][0], 23, GREEN, False, "start", "Consolas")
        self.text(200, 112, title, 46, INK, True, "start")
        self.text(200, 152, subtitle, 25, MUTED, False, "start")
        self.svg.append('<g transform="translate(0 30)">')

    def text(self, x, y, value, size=22, color=INK, bold=False, anchor="middle", font="Segoe UI"):
        color = INK if color == LINE else color
        self.svg.append(
            f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" fill="{color}" '
            f'font-weight="{"bold" if bold else "normal"}" text-anchor="{anchor}">{escape(value)}</text>')

    def rect(self, x, y, w, h, fill, stroke="none", radius=14, dash=False, width=3):
        extra = ' stroke-dasharray="12 9"' if dash else ""
        self.svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" fill="{fill}" '
                        f'stroke="{stroke}" stroke-width="{width}"{extra}/>')

    def zone(self, x, y, w, h, label, color=MUTED):
        self.rect(x, y, w, h, "#141b20", color, 22, True, 2)
        self.text(x + 24, y + 38, label, 23, color, True, "start")

    def box(self, x, y, w, h, title, lines=(), color=MUTED):
        for value, size, factor in [(title, 24, .70), *[(line, 20, .61) for line in lines]]:
            if len(value) * size * factor > w:
                print(f"{self.name}: may overflow: {value}")
        color = LINE if color == MUTED else color
        self.rect(x, y, w, h, TINT[color], color)
        top = y + h / 2 - (len(lines) * 29) / 2 + 9
        self.text(x + w / 2, top, title, 24, color, True)
        for i, line in enumerate(lines):
            self.text(x + w / 2, top + 32 + i * 28, line, 20)

    def arrow(self, *points, color=INK, dash=False, label=None, at=None, anchor="middle"):
        (x0, y0), (x1, y1) = points[-2:]
        dx, dy = (x1 > x0) - (x1 < x0), (y1 > y0) - (y1 < y0)
        path = "M" + "L".join(f"{x} {y}" for x, y in (*points[:-1], (x1 - dx * 12, y1 - dy * 12)))
        length = sum(abs(b[0] - a[0]) + abs(b[1] - a[1]) for a, b in zip(points, points[1:]))
        self.flow.append((path, "#edf2f0" if color in (INK, MUTED) else color, max(length, 620)))
        extra = ' stroke-dasharray="10 8"' if dash else ""
        self.svg.append(f'<path d="{path}" fill="none" stroke="{color}" stroke-width="4"{extra}/>')
        bx, by = x1 - dx * 18, y1 - dy * 18
        self.svg.append(f'<path d="M{x1} {y1}L{bx - dy * 10} {by - dx * 10}L{bx + dy * 10} {by + dx * 10}Z" '
                        f'fill="{color}"/>')
        if label:
            self.text(*at, label, 19, color, True, anchor)

    def save(self):
        self.svg.append("</g>")
        for i, (value, label) in enumerate(self.kpis):
            x = 60 + i * 500
            self.rect(x, 985, 480, 140, TINT[GREEN], GREEN)
            self.text(x + 240, 1050, value, 44, GREEN, True)
            self.text(x + 240, 1094, label, 23)
        self.svg.append(f'<path d="M60 {self.h - 90}H{W - 60}" stroke="#2d3941" stroke-width="2"/>')
        self.text(60, self.h - 40, VOICE[self.name][1], 29, INK, True, "start")
        self.text(W - 60, self.h - 40, "Corentin REGNIER  ·  schéma simplifié", 20, MUTED, False, "end")
        png = resvg_py.svg_to_bytes(
            svg_string="".join(self.svg) + "</svg>", skip_system_fonts=True,
            font_files=[str(FONTS / f) for f in ("segoeui.ttf", "segoeuib.ttf", "consola.ttf")])
        (OUT / f"{self.name}.png").write_bytes(bytes(png))
        # Layer laid over the PNG by the site: a light runs along each arrow, in the order they were drawn.
        lights = "".join(
            f'<path d="{path}" stroke="{color}" stroke-dasharray="24 {run + 24}" '
            f'style="--run:-{run}px;animation-duration:{run / 210:.1f}s;animation-delay:{i * .35:.2f}s"/>'
            for i, (path, color, run) in enumerate(self.flow))
        (OUT / f"{self.name}-flux.svg").write_text(
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {self.h}"><style>path{{fill:none;stroke-width:10;'
            'stroke-linecap:round;stroke-dashoffset:26px;animation:run linear infinite;filter:drop-shadow(0 0 7px #5fdb6a)}'
            '@keyframes run{to{stroke-dashoffset:var(--run)}}@media (prefers-reduced-motion:reduce){path{display:none}}'
            f'</style><g transform="translate(0 30)">{lights}</g></svg>\n', encoding="utf-8")


# Three full 4x4 machines, each made of four tetrominoes.
TILINGS = [["AAAB", "ACCB", "DCCB", "DDDB"], ["AAAB", "CABB", "CCDB", "CDDD"], ["AABB", "AABB", "CCCC", "DDDD"]]
PIECES = dict(zip("ABCD", [GREEN, "#edf2f0", "#81909a", "#f0a55a"]))


def costs():
    d = Diagram("1-couts", "Jouer à Tetris avec des clusters Kubernetes",
                "Secteur Retail : les mêmes charges, mieux rangées, sur moins de machines")

    def node(x, y, tiling, keep):
        d.rect(x, y, 200, 200, CARD, LINE, 12)
        rows = [[c if c in keep else " " for c in row] for row in tiling]
        while not any(c != " " for c in rows[-1]):
            rows = [rows[-1], *rows[:-1]]
        for r, row in enumerate(rows):
            for c, piece in enumerate(row):
                cx, cy = x + 12 + c * 44, y + 12 + r * 44
                if piece == " ":
                    d.rect(cx + 2, cy + 2, 40, 40, "none", "#2d3941", 5, width=1)
                    continue
                d.rect(cx + 2, cy + 2, 40, 40, PIECES[piece], radius=5)
                if c < 3 and row[c + 1] == piece:
                    d.rect(cx + 34, cy + 2, 20, 40, PIECES[piece], radius=0)
                if r < 3 and rows[r + 1][c] == piece:
                    d.rect(cx + 2, cy + 34, 40, 20, PIECES[piece], radius=0)
                if r < 3 and c < 3 and {row[c + 1], rows[r + 1][c], rows[r + 1][c + 1]} == {piece}:
                    d.rect(cx + 34, cy + 34, 20, 20, PIECES[piece], radius=0)

    d.zone(60, 180, 680, 510, "AVANT : 6 machines à moitié vides", RED)
    for i in range(6):
        node(80 + (i % 3) * 220, 240 + (i // 3) * 220, TILINGS[i // 2], "CD" if i % 2 else "AB")
    d.zone(860, 180, 680, 510, "APRÈS : 3 machines bien remplies", GREEN)
    for i in range(3):
        node(880 + i * 220, 240, TILINGS[i], "ABCD")
    d.text(1200, 540, "12 pièces avant, 12 pièces après", 28, GREEN, True)
    d.text(1200, 585, "Nombre de machines illustratif", 21, MUTED)
    d.arrow((755, 435), (845, 435), color=GREEN)
    for i, (title, lines) in enumerate([
            ("1. Mesurer", ["Ce que chaque charge", "utilise vraiment"]),
            ("2. Regrouper", ["Réservations ajustées,", "charges rassemblées"]),
            ("3. Adapter", ["Type de machine choisi", "selon la charge"]),
            ("4. Supprimer", ["Stockage partagé", "devenu inutile"])]):
        d.box(60 + i * 380, 740, 340, 150, title, lines)
        if i:
            d.arrow((22 + i * 380, 815), (58 + i * 380, 815))
    d.save()


def ai():
    d = Diagram("2-ia", "Des agents IA pour les équipes techniques",
                "L'agent travaille dans un cadre, une personne décide")
    d.box(60, 400, 240, 150, "Ingénieur", ["Décrit la tâche"], VIOLET)
    d.zone(400, 190, 480, 640, "CADRE COMMUN", BLUE)
    d.box(440, 250, 400, 130, "Procédures partagées", ["Livraison, revue, sécurité,", "coûts, performance"])
    d.box(440, 415, 400, 120, "Agent IA", ["Lit, propose, corrige"], VIOLET)
    d.box(440, 570, 400, 210, "Garde-fou", ["Contrôle chaque action", "avant son exécution", "Testé automatiquement"], AMBER)
    d.arrow((300, 475), (440, 475))
    d.arrow((640, 380), (640, 415))
    d.arrow((640, 535), (640, 570))
    d.box(1000, 250, 250, 130, "Règles", ["Standards", "et décisions"])
    d.arrow((1000, 315), (840, 315))
    d.box(1000, 570, 250, 110, "Code", ["Branche dédiée"], GREEN)
    d.arrow((840, 625), (1000, 625), color=GREEN, label="autorisé", at=(937, 608))
    d.box(1000, 740, 250, 110, "Secrets", ["Lecture refusée"], RED)
    d.arrow((840, 750), (940, 750), (940, 795), (1000, 795), color=RED, dash=True, label="bloqué", at=(930, 822))
    d.box(1330, 550, 220, 150, "Relecture", ["Tests automatiques", "puis une personne"], AMBER)
    d.arrow((1250, 625), (1330, 625))
    d.box(1330, 330, 220, 110, "Livraison", ["Après accord"], GREEN)
    d.arrow((1440, 550), (1440, 440), color=GREEN, label="oui", at=(1455, 503), anchor="start")
    d.arrow((1440, 700), (1440, 910), (180, 910), (180, 550), color=RED, dash=True,
            label="à revoir", at=(800, 895))
    d.save()


def autonomy():
    d = Diagram("3-scaleway", "Un cloud français en plus d'Azure",
                "Le client choisit : souverain chez Scaleway, ou hyperscaler chez Azure")
    d.box(60, 400, 230, 150, "Choix du client", ["Souverain ou", "hyperscaler"], VIOLET)
    d.box(370, 835, 1180, 90, "Azure", ["Toujours proposé aux clients qui veulent un hyperscaler"], BLUE)
    d.arrow((175, 550), (175, 880), (370, 880), color=BLUE)
    d.zone(370, 180, 520, 620, "MODÈLE COMMUN")
    for i, (title, line) in enumerate([("OpenTofu et Terragrunt", "Réseau, cluster, accès, stockage"),
                                       ("Ansible", "Machines et outils de déploiement"),
                                       ("GitLab CI/CD", "Contrôles, puis plan à relire"),
                                       ("FluxCD", "Services installés depuis Git")]):
        d.box(410, 245 + i * 137, 440, 110, title, [line])
    d.arrow((290, 475), (370, 475))
    d.box(960, 400, 200, 150, "Validation", ["Une personne", "lit et lance"], AMBER)
    d.arrow((890, 475), (960, 475))
    d.zone(1230, 180, 320, 620, "SCALEWAY", GREEN)
    for i, (title, line) in enumerate([("Réseau privé", "Relié à l'existant"), ("Kubernetes", "2 clusters"),
                                       ("Stockage objet", "Privé, environ 1 To"), ("Machine virtuelle", "Hors Kubernetes")]):
        d.box(1255, 245 + i * 137, 270, 110, title, [line], GREEN)
    d.arrow((1160, 475), (1230, 475), color=GREEN)
    d.save()


def livraison():
    d = Diagram("10-livraison", "Un socle commun pour déployer en sécurité",
                "Des modèles validés, des contrôles communs, et des équipes qui déploient elles-mêmes")
    d.box(50, 400, 190, 150, "Équipe", ["Décrit son besoin", "dans le code"], VIOLET)
    zones = [(290, "MODÈLES", INK, [("DAT", "Architecture validée"), ("Stacks", "Ensembles prêts à poser"),
                                    ("Units", "Briques normalisées")]),
             (640, "CONTRÔLES", INK, [("Sécurité", "Accès publics, secrets"), ("Coûts", "Propriétaire déclaré"),
                                      ("Plan", "Ce qui va changer")]),
             (1250, "INFRA SÉCURISÉE", GREEN, [("Réseau privé", "Nœuds sans IP publique"),
                                               ("Accès", "Droits limités au projet"), ("Secrets", "Chiffrés dans Git")])]
    for x, label, color, items in zones:
        d.zone(x, 180, 300, 520, label, *([GREEN] if color == GREEN else []))
        for i, (title, line) in enumerate(items):
            d.box(x + 15, 245 + i * 145, 270, 120, title, [line], *([GREEN] if color == GREEN else []))
    d.arrow((240, 475), (290, 475))
    d.arrow((590, 475), (640, 475))
    d.arrow((940, 475), (990, 475))
    d.box(990, 400, 210, 150, "Validation", ["Une personne lit", "le plan et lance"], AMBER)
    d.arrow((1200, 475), (1250, 475), color=GREEN)
    d.box(290, 750, 650, 110, "Règle de responsabilité", ["Qui déploie entretient et corrige"], AMBER)
    d.arrow((290, 805), (145, 805), (145, 550), color=AMBER, dash=True)
    d.save()


def gitops():
    d = Diagram("4-gitops", "Gitless GitOps",
                "Architecture cible : FluxCD ne lit plus Git, il lit des artefacts OCI signés")
    d.zone(60, 190, 340, 660, "DÉPÔT GIT", MUTED)
    d.box(90, 255, 280, 130, "Changement", ["Demande de fusion"])
    d.box(90, 445, 280, 150, "Contrôles", ["Configuration", "construite et testée"], AMBER)
    d.box(90, 655, 280, 150, "Relecture", ["Une personne valide"], AMBER)
    d.arrow((230, 385), (230, 445))
    d.arrow((230, 595), (230, 655))
    d.zone(480, 190, 400, 440, "PIPELINE ET REGISTRE", GREEN)
    d.box(510, 255, 340, 140, "Construire et signer", ["Un artefact immuable,", "signé avec Cosign"], GREEN)
    d.box(510, 455, 340, 140, "Registre OCI", ["Artefact et signature", "rangés ensemble"], GREEN)
    d.arrow((400, 730), (440, 730), (440, 325), (510, 325), color=GREEN)
    d.arrow((680, 395), (680, 455), color=GREEN)
    d.box(510, 700, 340, 130, "Artefact inconnu", ["Non signé, ou signé", "par un autre dépôt"], RED)
    for i, label in enumerate(["DÉVELOPPEMENT", "RECETTE", "PRODUCTION"]):
        y = 190 + i * 150
        d.zone(1010, y, 540, 140, label)
        d.box(1035, y + 50, 250, 78, "FluxCD", ["Vérifie la signature"], AMBER)
        d.box(1345, y + 50, 180, 78, "Services", ["Appliqués"], GREEN)
        d.arrow((1285, y + 89), (1345, y + 89), color=GREEN)
        d.arrow((850, 525), (945, 525), (945, y + 89), (1035, y + 89), color=GREEN)
    d.arrow((850, 765), (1035, 765), color=RED, dash=True)
    d.box(1035, 700, 490, 130, "Refusé", ["Le cluster garde la dernière version vérifiée"], RED)
    d.save()


def cves():
    d = Diagram("5-cve", "CVE critiques : vers une correction sans attente",
                "Architecture cible : fusion automatique pour le critique, décision humaine pour le reste")
    d.box(60, 400, 220, 150, "Analyse", ["Images, charts,", "2 fois par jour"])
    d.box(370, 220, 330, 150, "CVE critique", ["Version corrigée proposée", "sans délai"], RED)
    d.box(370, 580, 330, 150, "Autres mises à jour", ["Moins urgentes,", "7 jours de prudence"])
    d.arrow((170, 400), (170, 295), (370, 295), color=RED)
    d.arrow((170, 550), (170, 655), (370, 655))
    d.box(790, 220, 330, 150, "Fusion automatique", ["Seulement si tous", "les contrôles passent"], GREEN)
    d.box(790, 580, 330, 150, "Décision humaine", ["Une personne relit", "et choisit le moment"], AMBER)
    d.arrow((700, 295), (790, 295), color=RED)
    d.arrow((700, 655), (790, 655))
    d.arrow((955, 370), (955, 580), color=AMBER, dash=True)
    d.text(975, 482, "Contrôle en échec", 21, AMBER, False, "start")
    d.zone(1210, 180, 340, 580, "PUBLICATION", GREEN)
    for i, (title, line) in enumerate([("Signature", "Qui l'a publié"), ("SBOM", "Ce qu'il contient"),
                                       ("Provenance", "D'où il vient"), ("Registre interne", "Source commune")]):
        d.box(1235, 240 + i * 126, 290, 106, title, [line], GREEN)
    d.arrow((1120, 295), (1210, 295), color=GREEN)
    d.arrow((1120, 655), (1210, 655), color=GREEN)
    d.text(60, 850, "En rouge : le circuit court des CVE critiques", 23, RED, True, "start")
    d.text(60, 925, "Les chiffres ci-dessous : aujourd'hui, sans la fusion automatique", 23, INK, True, "start")
    d.save()


def azure():
    d = Diagram("6-azure", "Un socle Azure privé par défaut",
                "Un réseau central, des environnements isolés, des règles automatiques")
    d.rect(60, 180, 1490, 100, TINT[VIOLET], VIOLET)
    d.text(805, 220, "Règles appliquées à tous les abonnements", 24, VIOLET, True)
    d.text(805, 255, "Accès publics  ·  tailles de machines  ·  étiquettes  ·  budgets avec alertes", 21)
    d.box(60, 350, 280, 120, "Administrateurs", ["Accès par VPN"], AMBER)
    d.box(60, 540, 280, 120, "Autres sites", ["Liaison site à site"], AMBER)
    d.box(60, 730, 280, 120, "Internet", ["Refusé par défaut"], RED)
    d.zone(520, 340, 340, 520, "HUB", BLUE)
    for i, (title, line) in enumerate([("Passerelle VPN", "Pour administrer"), ("Filtrage", "Flux contrôlés"),
                                       ("DNS privé", "Noms internes")]):
        d.box(550, 405 + i * 145, 280, 115, title, [line])
    d.arrow((340, 410), (430, 410), (430, 462), (520, 462), color=AMBER)
    d.arrow((340, 600), (430, 600), (430, 490), (520, 490), color=AMBER)
    d.arrow((340, 790), (480, 790), color=RED, dash=True)
    d.text(498, 802, "×", 46, RED, True)
    for i, (label, color) in enumerate([("SPOKE DÉVELOPPEMENT", GREEN), ("SPOKE PRODUCTION", GREEN),
                                       ("SPOKE OUTILS", GREEN)]):
        y = 340 + i * 180
        d.zone(1010, y, 540, 160, label, color)
        d.box(1035, y + 55, 225, 85, "Applications", ["Kubernetes"], GREEN)
        d.box(1300, y + 55, 225, 85, "Données", ["Accès privé"], GREEN)
        d.arrow((1260, y + 97), (1300, y + 97), color=GREEN)
        d.arrow((860, y + 97), (1010, y + 97), color=MUTED)
    d.text(805, 925, "Un accès public demande une exception justifiée", 23, RED, True)
    d.save()


def airgap():
    d = Diagram("7-airgap", "AIRGAP : livrer sur un site déconnecté",
                "Prototype : une livraison modulable, installée et mise à jour sans Internet")
    d.zone(60, 180, 480, 640, "À LA CARTE, SELON LE CLIENT", VIOLET)
    for i, (title, line) in enumerate([("Cluster Kubernetes", "Fourni (RKE2, K3s) ou celui du client"),
                                       ("GitOps", "FluxCD par défaut, Argo CD en option"),
                                       ("Registre d'images", "Fourni ou celui du client"),
                                       ("Connexion", "Coupée ou partielle"),
                                       ("Sécurité", "Durcissement CIS en option")]):
        d.box(85, 240 + i * 114, 430, 98, title, [line])
    d.box(620, 270, 400, 160, "Construction", ["Refuse les choix incompatibles", "et vérifie les signatures"], AMBER)
    d.arrow((540, 350), (620, 350))
    d.box(620, 520, 400, 160, "Livraison signée", ["Archive, script d'installation", "et mode d'emploi"], GREEN)
    d.arrow((820, 430), (820, 520), color=GREEN)
    d.arrow((1020, 600), (1100, 600), color=GREEN)
    d.text(820, 725, "Transport physique", 22, MUTED, True)
    d.zone(1100, 180, 450, 640, "SITE DÉCONNECTÉ", RED)
    for i, (title, line, color) in enumerate([("Installation", "Images et outils déjà dans l'archive", GREEN),
                                              ("Applications", "Isolées, une zone par équipe", GREEN),
                                              ("Mise à jour", "De la version N-1 à N", BLUE),
                                              ("Contrôle avant d'agir", "Mauvaise version : refusée", AMBER)]):
        d.box(1130, 245 + i * 140, 390, 110, title, [line], color)
    d.text(1325, 870, "Aucune connexion vers l'extérieur", 23, RED, True)
    d.save()


def sre():
    d = Diagram("8-agent-sre", "Un agent IA SRE dans le cluster",
                "Aujourd'hui, l'agent propose. La cible : il intervient lui-même")
    d.zone(50, 170, 860, 470, "CLUSTER KUBERNETES", MUTED)
    d.box(75, 235, 240, 110, "Alerte", ["Un service va mal"], RED)
    d.box(75, 490, 240, 120, "Services", ["Bases, files, caches,", "réseau, secrets, applis"], GREEN)
    d.arrow((195, 490), (195, 345), color=RED)
    d.box(385, 235, 230, 375, "Agent SRE", ["Rassemble les indices", "Cherche la cause", "Propose le remède", "", "Lecture seule", "pour l'instant"], AMBER)
    d.arrow((315, 290), (385, 290), color=RED)
    for i, (title, line) in enumerate([("Journaux", "Que dit l'erreur ?"), ("Métriques", "Depuis quand ?"),
                                       ("État du cluster", "Où ça bloque ?")]):
        d.box(680, 235 + i * 130, 205, 115, title, [line])
        d.arrow((680, 292 + i * 130), (615, 292 + i * 130), color=MUTED)
    d.box(990, 170, 560, 90, "LLM Gateway (LiteLLM)", ["Un seul accès, modèle interchangeable"], GREEN)
    d.arrow((500, 235), (500, 205), (990, 205), color=GREEN)
    d.box(990, 290, 560, 110, "Diagnostic et correctif proposé", ["Cause probable, preuves, remède", "Aujourd'hui, l'agent s'arrête ici"], AMBER)
    d.arrow((500, 610), (500, 625), (950, 625), (950, 355), (990, 355))
    d.box(990, 450, 560, 120, "Cible : l'agent intervient", ["Une fois sa fiabilité prouvée",
                                                 "et dans les limites de son cadre"], AMBER)
    d.arrow((1270, 400), (1270, 450), dash=True)
    d.box(990, 650, 260, 110, "Commande ciblée", ["Débloque le service"], BLUE)
    d.box(1290, 650, 260, 110, "Correctif durable", ["Modifié dans Git"], GREEN)
    d.arrow((1120, 570), (1120, 650), dash=True)
    d.arrow((1420, 570), (1420, 650), color=GREEN, dash=True)
    d.arrow((990, 705), (245, 705), (245, 610), dash=True)
    d.text(620, 742, "Réparer, resynchroniser, relancer", 21, BLUE)
    d.box(1290, 820, 260, 110, "Dépôt Git", ["Correctif fusionné"], GREEN)
    d.arrow((1420, 760), (1420, 820), color=GREEN, dash=True)
    d.box(640, 820, 270, 110, "FluxCD", ["Applique"], GREEN)
    d.arrow((1290, 875), (910, 875), color=GREEN, dash=True)
    d.arrow((640, 875), (145, 875), (145, 610), color=GREEN, dash=True)
    d.text(190, 800, "Flèches en pointillés : la cible, pas encore active", 21, AMBER, True, "start")
    d.save()


def hermes():
    d = Diagram("9-hermes", "Une équipe d'agents IA pour le DevOps",
                "Aujourd'hui, les agents proposent. La cible : agir seuls sur les tâches fiables")
    for i, (title, line) in enumerate([("Demande", "Un message suffit"), ("Planification", "Tâche régulière"),
                                       ("Événement", "Alerte ou pipeline")]):
        d.box(60, 255 + i * 145, 250, 110, title, [line])
        d.arrow((310, 310 + i * 145), (400, 310 + i * 145))
    d.box(400, 255, 230, 400, "Hermes", ["Comprend la tâche", "Choisit l'agent", "Suit le résultat"], GREEN)
    d.zone(720, 190, 400, 500, "AGENTS SPÉCIALISÉS", MUTED)
    for i, (title, line) in enumerate([("Dépôts", "Conformité et mises à jour"), ("Pipelines", "Échecs et lenteurs"),
                                       ("Diagnostic", "Journaux et état")]):
        d.box(750, 255 + i * 145, 340, 110, title, [line])
        d.arrow((630, 310 + i * 145), (750, 310 + i * 145), color=GREEN)
    d.box(720, 750, 400, 110, "AGENTS.md", ["Règles, limites, façon de travailler"], AMBER)
    d.arrow((920, 750), (920, 690), color=AMBER)
    d.zone(1220, 190, 330, 500, "LLM GATEWAY (LITELLM)", GREEN)
    for i, (title, line) in enumerate([("Accès", "Un seul point d'entrée"), ("Suivi", "Usage visible"),
                                       ("Modèles", "Interchangeables")]):
        d.box(1245, 255 + i * 145, 280, 110, title, [line], GREEN)
    d.arrow((1120, 455), (1220, 455), color=GREEN)
    d.box(60, 750, 570, 110, "Aujourd'hui : proposition", ["Une personne relit, décide et applique"], AMBER)
    d.box(1220, 750, 330, 110, "Cible : action directe", ["Tâches jugées fiables"], GREEN)
    d.arrow((1120, 620), (1170, 620), (1170, 805), (1220, 805), color=GREEN, dash=True)
    d.text(1550, 905, "Flèche en pointillés : la cible, pas encore active", 21, AMBER, True, "end")
    d.arrow((515, 655), (515, 750), color=AMBER)
    d.save()


for draw in (costs, ai, autonomy, livraison, gitops, cves, azure, airgap, sre, hermes):
    draw()
