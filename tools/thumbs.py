"""Portfolio thumbnails: one symbol, a few words. Run: uv run --with resvg-py python tools/thumbs.py"""
from html import escape
from pathlib import Path

import resvg_py

OUT = Path(__file__).parent.parent / "public/assets/miniatures"
FONTS = Path("/mnt/c/Windows/Fonts")
G, W, S, O, R, C, L = "#5fdb6a", "#edf2f0", "#81909a", "#f0a55a", "#ff8f80", "#1a2228", "#53626c"


def rect(x, y, w, h, fill="none", stroke="none", r=16, sw=14):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def circle(x, y, r, fill="none", stroke="none", sw=14):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'


def line(d, color=W, sw=16):
    return (f'<path d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" stroke-linecap="round" '
            'stroke-linejoin="round"/>')


def robot(x, y, k, color=G):
    return (f'<g transform="translate({x} {y}) scale({k})">' + line("M0 -100V-150", color) + circle(0, -160, 16, color)
            + rect(-130, -100, 260, 200, C, color, 44) + circle(-52, -15, 22, W) + circle(52, -15, 22, W)
            + line("M-45 48H45", color) + "</g>")


# All symbols are centred on 600,330 and fit in a 400 px square.
tetris = rect(410, 140, 380, 380, C, L, 24) + "".join(
    f'<path d="{d}" fill="{c}"/>' for d, c in [
        ("M430 160H684V244H514V328H430Z", G), ("M690 160H770V500H690Z", W),
        ("M520 250H684V414H520Z", S), ("M430 334H514V420H684V500H430Z", O)])
steps = (rect(400, 410, 120, 110, C, L) + rect(540, 320, 120, 200, C, L) + rect(680, 230, 120, 290, C, G)
         + line("M420 340 560 240 700 150", G) + line("M640 145H706V211", G))
shield = (f'<path d="M600 130 770 190V330C770 430 700 495 600 535 500 495 430 430 430 330V190Z" fill="{C}" '
          f'stroke="{G}" stroke-width="16" stroke-linejoin="round"/>') + line("M520 330 580 390 690 270", W, 26)
bug = (line("M500 270 420 220M490 350H400M500 430 420 485M700 270 780 220M710 350H800M700 430 780 485", R)
       + line("M560 190 525 140M640 190 675 140", R)
       + f'<ellipse cx="600" cy="350" rx="112" ry="160" fill="{C}" stroke="{R}" stroke-width="16"/>'
       + line("M540 355 585 400 665 310", G, 26))
spokes = [(420, 180), (780, 180), (420, 480), (780, 480)]
hub = ("".join(line(f"M600 330 {x} {y}", L) + circle(x, y, 50, C, G) for x, y in spokes) + circle(600, 330, 100, C, W)
       + rect(555, 320, 90, 68, G, r=12) + line("M573 318V295A27 27 0 0 1 627 295V318", G, 14))
offline = (circle(600, 490, 24, W) + line("M520 410A113 113 0 0 1 680 410", W, 26)
           + line("M460 335A198 198 0 0 1 740 335", S, 26) + line("M400 260A283 283 0 0 1 800 260", L, 26)
           + line("M430 510 770 150", R, 26))
pulse = rect(390, 150, 420, 360, C, L, 32) + line("M420 340H500L545 230 610 440 655 340H780", G, 22)
team = (line("M600 270V350M420 400V350H780V400M600 350V400", L) + robot(600, 215, .62)
        + robot(420, 460, .42, W) + robot(600, 460, .42, W) + robot(780, 460, .42, W))

cloud = (f'<path d="M480 480A95 95 0 0 1 470 292A140 140 0 0 1 738 262A110 110 0 0 1 730 480Z" fill="{C}" '
         f'stroke="{G}" stroke-width="16" stroke-linejoin="round"/>') + line("M520 375H680M625 320 680 375 625 430", W, 22)

lock = (line("M510 320V240A90 90 0 0 1 690 240V320", W, 26) + rect(440, 310, 320, 220, C, G, 32)
        + line("M530 420 580 470 675 370", G, 26))

THUMBS = [("1-couts", "Clusters resserrés", tetris), ("2-ia", "Des agents IA cadrés", robot(600, 370, 1.35)),
          ("3-scaleway", "Option cloud français", cloud),
          ("10-livraison", "Infra sécurisée", lock), ("4-gitops", "Gitless GitOps", shield),
          ("5-cve", "CVE critiques", bug), ("6-azure", "Azure privé", hub),
          ("7-airgap", "Livraison AIRGAP", offline), ("8-agent-sre", "Agent IA SRE", pulse),
          ("9-hermes", "Agents IA DevOps", team)]
KEY = {"10-livraison": "Modèles validés en amont", "1-couts": "Stockage inutile supprimé", "2-ia": "Plus de 150 cas testés", "3-scaleway": "-28 % estimés, petite taille",
       "4-gitops": "Signature en cible", "5-cve": "Architecture cible", "6-azure": "-45 % de trafic, un cluster",
       "8-agent-sre": "Validé par une personne", "9-hermes": "Validés par une personne", "7-airgap": "Prototype testé"}
for name, label, symbol in THUMBS:
    key = (f'<text x="600" y="735" font-family="Segoe UI" font-weight="bold" font-size="56" fill="{G}" '
           f'text-anchor="middle">{escape(KEY[name])}</text>' if name in KEY else
           f'<rect x="540" y="720" width="120" height="14" rx="7" fill="{G}"/>')
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="800"><rect width="1200" height="800" '
           f'fill="#10161a"/>{symbol}<text x="600" y="650" font-family="Segoe UI" font-weight="bold" font-size="84" '
           f'fill="{W}" text-anchor="middle">{escape(label)}</text>{key}</svg>')
    png = resvg_py.svg_to_bytes(svg_string=svg, skip_system_fonts=True, font_files=[str(FONTS / "segoeuib.ttf")])
    (OUT / f"{name}.png").write_bytes(bytes(png))

# Link preview of the site (LinkedIn, Slack...): the icon and the job, no portrait.
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630"><rect width="1200" height="630" fill="#10161a"/>'
       '<g transform="translate(90 195) scale(3.75)" fill="none" stroke-width="7" stroke-linecap="round" '
       'stroke-linejoin="round"><rect x="1" y="1" width="62" height="62" rx="15" fill="#1b2329" stroke="#2d3941" '
       'stroke-width="1"/><path d="M29 17 44 32 38 38" stroke="#767b7f"/><path d="M14 17 29 32 14 47" stroke="#fff"/>'
       '<path d="M36 47H50" stroke="#4fd15a"/></g><g font-family="Segoe UI" font-weight="bold">'
       f'<text x="390" y="270" font-size="76" fill="{W}">Corentin REGNIER</text>'
       f'<text x="390" y="350" font-size="50" fill="{G}">Architecte cloud et DevOps</text>'
       f'<text x="390" y="425" font-size="36" fill="{S}">Coûts, Kubernetes, GitOps, agents IA</text></g></svg>')
png = resvg_py.svg_to_bytes(svg_string=svg, skip_system_fonts=True, font_files=[str(FONTS / "segoeuib.ttf")])
(OUT.parent / "partage.png").write_bytes(bytes(png))
