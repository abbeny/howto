#!/usr/bin/env python3
"""Génère les visuels du site « Générale Protection » (SVG -> PNG via Playwright/Chromium).

Usage : python3 generate.py && node render.js   (logo.png dans le même dossier)
"""
import base64
import os
import json

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "images")
os.makedirs(OUT, exist_ok=True)

LOGO = "data:image/png;base64," + base64.b64encode(open(os.path.join(HERE, "logo.png"), "rb").read()).decode()

NAVY = "#0f1b3d"
NAVY2 = "#16264f"
BRAND = "#ffffff"      # même couleur pour « GÉNÉRALE » et « PROTECTION »
ACCENT = "#c9a227"     # or, pour les filets / détails
FONT = "Inter, 'DejaVu Sans', sans-serif"


def name_text(x, y, size, anchor="middle", color=BRAND):
    """Nom de la société : les deux mots dans la même couleur."""
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-family="{FONT}" font-weight="900" '
            f'font-size="{size}" letter-spacing="{size*0.08:.1f}" fill="{color}">GÉNÉRALE PROTECTION</text>')


def skyline(y, color, seed=1, width=1920, h=260):
    import random
    r = random.Random(seed)
    x, parts = 0, []
    while x < width:
        w = r.randint(50, 140)
        bh = r.randint(int(h * 0.3), h)
        parts.append(f'<rect x="{x}" y="{y-bh}" width="{w}" height="{bh+400}" fill="{color}"/>')
        # fenêtres allumées
        for wy in range(y - bh + 18, y - 10, 26):
            for wx in range(x + 10, x + w - 14, 22):
                if r.random() < 0.18:
                    parts.append(f'<rect x="{wx}" y="{wy}" width="8" height="12" fill="#f4d27a" opacity="{r.uniform(.25,.7):.2f}"/>')
        x += w + r.randint(0, 12)
    return "".join(parts)


def kangoo(x, y, scale=1.0, lights=False, uid="k"):
    """Renault Kangoo Van (vue de profil, avant à gauche), noir, avec logo et nom de la société.
    Repère local : 1000 x 440, sol à y=430."""
    defs = f'''
    <defs>
      <linearGradient id="body{uid}" x1="0" y1="0" x2="0" y2="1">
        <stop offset="0" stop-color="#2a2d33"/><stop offset=".18" stop-color="#121316"/>
        <stop offset=".6" stop-color="#0a0a0c"/><stop offset="1" stop-color="#1b1c20"/>
      </linearGradient>
      <linearGradient id="glass{uid}" x1="0" y1="0" x2="1" y2="1">
        <stop offset="0" stop-color="#3b4a66"/><stop offset=".5" stop-color="#111827"/><stop offset="1" stop-color="#26324a"/>
      </linearGradient>
      <radialGradient id="rim{uid}"><stop offset="0" stop-color="#d9dde3"/><stop offset=".7" stop-color="#8a9099"/><stop offset="1" stop-color="#3d4148"/></radialGradient>
      <linearGradient id="beam{uid}" x1="1" y1="0" x2="0" y2="0">
        <stop offset="0" stop-color="#fff6d8" stop-opacity=".55"/><stop offset="1" stop-color="#fff6d8" stop-opacity="0"/>
      </linearGradient>
    </defs>'''

    def wheel(cx):
        spokes = "".join(
            f'<rect x="{cx-4}" y="372" width="8" height="40" rx="3" fill="#5b6068" transform="rotate({a} {cx} 372)"/>'
            for a in range(0, 360, 72))
        return (f'<circle cx="{cx}" cy="372" r="60" fill="#0b0b0c"/>'
                f'<circle cx="{cx}" cy="372" r="56" fill="none" stroke="#1d1e21" stroke-width="6"/>'
                f'<circle cx="{cx}" cy="372" r="38" fill="url(#rim{uid})"/>{spokes}'
                f'<circle cx="{cx}" cy="372" r="10" fill="#2b2e33"/>')

    beam = (f'<path d="M78,262 L-520,180 L-520,420 L78,292 Z" fill="url(#beam{uid})"/>' if lights else "")
    body = f'''
    {beam}
    <ellipse cx="500" cy="432" rx="470" ry="14" fill="#000" opacity=".55"/>
    <!-- carrosserie -->
    <path d="M70,262 Q58,272 58,305 L60,352 Q62,372 88,374 L160,374 A72,72 0 0 1 304,374 L688,374 A72,72 0 0 1 832,374
             L922,374 Q944,372 944,350 L944,138 Q942,104 908,102 L372,100 Q344,100 324,116 L222,200 Q206,212 184,216
             L104,234 Q78,242 70,262 Z" fill="url(#body{uid})" stroke="#000" stroke-width="2"/>
    <!-- passages de roue (plastique) -->
    <path d="M150,374 A82,82 0 0 1 314,374" fill="none" stroke="#050506" stroke-width="12"/>
    <path d="M678,374 A82,82 0 0 1 842,374" fill="none" stroke="#050506" stroke-width="12"/>
    <!-- bas de caisse / pare-chocs -->
    <path d="M314,360 L678,360 L678,376 L314,376 Z" fill="#050506"/>
    <path d="M58,322 L150,322 L150,374 L88,374 Q62,372 60,352 Z" fill="#070708"/>
    <path d="M842,350 L944,350 Q944,372 922,374 L842,374 Z" fill="#070708"/>
    <!-- vitrages -->
    <path d="M340,122 Q350,116 364,116 L456,116 L456,204 L246,204 Z" fill="url(#glass{uid})"/>
    <path d="M246,204 L340,122" stroke="#000" stroke-width="5"/>
    <path d="M300,130 L320,118" stroke="#9fb3d1" stroke-width="3" opacity=".4"/>
    <!-- montants / portes -->
    <line x1="462" y1="104" x2="462" y2="372" stroke="#000" stroke-width="4"/>
    <line x1="470" y1="104" x2="470" y2="372" stroke="#26282d" stroke-width="2"/>
    <line x1="702" y1="104" x2="702" y2="360" stroke="#000" stroke-width="4"/>
    <line x1="472" y1="206" x2="702" y2="206" stroke="#000" stroke-width="2" opacity=".6"/>
    <line x1="240" y1="206" x2="244" y2="370" stroke="#000" stroke-width="3"/>
    <!-- ligne de caisse lumineuse -->
    <path d="M190,228 L940,226" stroke="#3a3d44" stroke-width="2"/>
    <!-- poignées -->
    <rect x="412" y="232" width="34" height="9" rx="4" fill="#2e3036"/>
    <rect x="486" y="232" width="34" height="9" rx="4" fill="#2e3036"/>
    <!-- rétroviseur -->
    <path d="M250,186 L224,182 Q212,182 212,196 L214,212 Q216,220 228,218 L252,212 Z" fill="#0b0b0d" stroke="#000"/>
    <!-- optique avant -->
    <path d="M76,250 Q96,236 150,226 L176,224 Q160,248 120,262 L80,268 Z" fill="{'#fff7dc' if lights else '#c9ced6'}"/>
    <path d="M90,252 L160,232" stroke="#ffffff" stroke-width="3" opacity=".8"/>
    <!-- calandre -->
    <path d="M60,286 L104,280 L104,300 L60,306 Z" fill="#1d1f24"/>
    <!-- feu arrière -->
    <rect x="930" y="128" width="14" height="80" rx="4" fill="#9b1111"/>
    <!-- reflet de toit -->
    <path d="M380,106 L900,106" stroke="#5c6270" stroke-width="3" opacity=".7"/>
    <!-- antenne -->
    <line x1="420" y1="100" x2="436" y2="78" stroke="#111" stroke-width="3"/>
    <!-- flocage : bande, logo, nom -->
    <rect x="472" y="292" width="470" height="8" fill="{ACCENT}"/>
    <image href="{LOGO}" x="482" y="214" width="76" height="77"/>
    <text x="572" y="248" font-family="{FONT}" font-weight="900" font-size="30" letter-spacing="2" fill="{BRAND}">GÉNÉRALE</text>
    <text x="572" y="282" font-family="{FONT}" font-weight="900" font-size="30" letter-spacing="2" fill="{BRAND}">PROTECTION</text>
    <text x="484" y="326" font-family="{FONT}" font-weight="600" font-size="17" letter-spacing="4" fill="{BRAND}" opacity=".9">SÉCURITÉ PRIVÉE</text>
    <image href="{LOGO}" x="300" y="248" width="56" height="57" opacity=".95"/>
    {wheel(232)}{wheel(760)}
    '''
    return f'<g transform="translate({x} {y}) scale({scale})">{defs}{body}</g>'


def agent_back(x, y, s=1.0):
    """Agent de sécurité vu de dos, tenue noire, « SÉCURITÉ » + logo."""
    return f'''<g transform="translate({x} {y}) scale({s})">
      <ellipse cx="0" cy="560" rx="150" ry="16" fill="#000" opacity=".5"/>
      <path d="M-70,330 L-80,555 L-12,555 L-6,360 L6,360 L12,555 L80,555 L70,330 Z" fill="#0c0d10"/>
      <path d="M-120,95 Q-150,105 -152,150 L-160,330 Q-158,345 -140,345 L-120,340 L-118,180 L-108,350 L108,350 L118,180 L120,340
               L140,345 Q158,345 160,330 L152,150 Q150,105 120,95 L40,72 L-40,72 Z" fill="#111317"/>
      <path d="M-40,72 Q0,92 40,72 L36,60 L-36,60 Z" fill="#08090b"/>
      <rect x="-26" y="30" width="52" height="38" rx="14" fill="#c99e7f"/>
      <ellipse cx="0" cy="0" rx="46" ry="54" fill="#1c1410"/>
      <ellipse cx="-44" cy="6" rx="8" ry="14" fill="#b88a6a"/><ellipse cx="44" cy="6" rx="8" ry="14" fill="#b88a6a"/>
      <path d="M44,10 Q60,30 52,60" stroke="#2b2b2b" stroke-width="3" fill="none"/>
      <rect x="-108" y="300" width="216" height="18" fill="#050506"/>
      <image href="{LOGO}" x="-34" y="120" width="68" height="69"/>
      <text x="0" y="230" text-anchor="middle" font-family="{FONT}" font-weight="900" font-size="38" letter-spacing="4" fill="{BRAND}">SÉCURITÉ</text>
      <text x="0" y="262" text-anchor="middle" font-family="{FONT}" font-weight="700" font-size="15" letter-spacing="2" fill="{BRAND}">GÉNÉRALE PROTECTION</text>
    </g>'''


def svg(w, h, inner):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">{inner}</svg>'


def night_bg(w, h, ground=None, seed=3):
    ground = ground or int(h * .78)
    return f'''
    <defs><linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#050a1c"/><stop offset=".65" stop-color="{NAVY2}"/><stop offset="1" stop-color="#2d3b66"/></linearGradient>
      <linearGradient id="road" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1a1d24"/><stop offset="1" stop-color="#07080a"/></linearGradient></defs>
    <rect width="{w}" height="{h}" fill="url(#sky)"/>
    {skyline(ground, "#0b1430", seed, w, int(h*.38))}
    {skyline(ground, "#070d20", seed+7, w, int(h*.22))}
    <rect y="{ground}" width="{w}" height="{h-ground}" fill="url(#road)"/>
    <rect y="{ground}" width="{w}" height="3" fill="#2a3352"/>'''


scenes = {}

# 1. Bannière principale (hero)
W, H = 1920, 1080
scenes["01_banniere_hero.png"] = (W, H, svg(W, H, f'''
  {night_bg(W, H, 860)}
  <rect width="{W}" height="{H}" fill="{NAVY}" opacity=".45"/>
  <circle cx="960" cy="380" r="240" fill="{NAVY}" stroke="{ACCENT}" stroke-width="4"/>
  <image href="{LOGO}" x="790" y="208" width="340" height="346"/>
  {name_text(960, 750, 104)}
  <rect x="760" y="790" width="400" height="4" fill="{ACCENT}"/>
  <text x="960" y="860" text-anchor="middle" font-family="{FONT}" font-weight="500" font-size="36" letter-spacing="6" fill="#d7deef">SÉCURITÉ PRIVÉE · GARDIENNAGE · SURVEILLANCE</text>
'''))

# 2. Renault Kangoo noir, profil, au crépuscule
W, H = 1920, 1080
scenes["02_kangoo_profil.png"] = (W, H, svg(W, H, f'''
  {night_bg(W, H, 820, seed=11)}
  <rect x="0" y="905" width="{W}" height="6" fill="#d9d9d9" opacity=".25"/>
  {kangoo(330, 390, 1.28, lights=True, uid="a")}
  {name_text(1880, 120, 54, anchor="end")}
  <text x="1880" y="170" text-anchor="end" font-family="{FONT}" font-weight="500" font-size="26" letter-spacing="4" fill="#d7deef">PATROUILLES ET INTERVENTIONS 24H/24</text>
'''))

# 3. Flotte de véhicules
W, H = 1920, 1080
scenes["03_flotte_kangoo.png"] = (W, H, svg(W, H, f'''
  {night_bg(W, H, 700, seed=21)}
  {kangoo(1010, 532, .6, uid="b")}
  {kangoo(560, 557, .75, uid="c")}
  {kangoo(40, 610, .9, lights=True, uid="d")}
  <rect width="{W}" height="150" fill="{NAVY}" opacity=".85"/>
  <image href="{LOGO}" x="60" y="25" width="100" height="102"/>
  {name_text(190, 98, 60, anchor="start")}
  <text x="1860" y="95" text-anchor="end" font-family="{FONT}" font-weight="600" font-size="30" letter-spacing="4" fill="#d7deef">NOTRE FLOTTE</text>
'''))

# 4. Agents de sécurité
W, H = 1920, 1080
scenes["04_agents_securite.png"] = (W, H, svg(W, H, f'''
  {night_bg(W, H, 900, seed=31)}
  {kangoo(980, 470, 0.95, uid="e")}
  {agent_back(560, 300, 1.15)}
  {agent_back(860, 360, 1.0)}
  <rect x="0" y="0" width="{W}" height="{H}" fill="url(#vig)"/>
  <defs><radialGradient id="vig" cx=".5" cy=".55" r=".75"><stop offset=".6" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".55"/></radialGradient></defs>
  {name_text(60, 110, 58, anchor="start")}
  <text x="60" y="160" font-family="{FONT}" font-weight="500" font-size="28" letter-spacing="4" fill="#d7deef">DES AGENTS QUALIFIÉS À VOTRE SERVICE</text>
'''))

# 5. Centre de télésurveillance
W, H = 1920, 1080
screens = []
import random
rr = random.Random(5)
for row in range(3):
    for col in range(4):
        sx, sy = 260 + col * 360, 120 + row * 210
        scr = [f'<rect x="{sx}" y="{sy}" width="340" height="190" rx="6" fill="#0a1a22" stroke="#26303f" stroke-width="6"/>']
        for i in range(5):
            bx = sx + rr.randint(10, 260); bh = rr.randint(40, 120)
            scr.append(f'<rect x="{bx}" y="{sy+190-bh-10}" width="{rr.randint(30,70)}" height="{bh}" fill="#1d3a44" opacity=".8"/>')
        scr.append(f'<text x="{sx+12}" y="{sy+24}" font-family="JetBrains Mono, monospace" font-size="15" fill="#7cf29b">CAM {row*4+col+1:02d}  ● REC</text>')
        screens.append("".join(scr))
scenes["05_telesurveillance.png"] = (W, H, svg(W, H, f'''
  <rect width="{W}" height="{H}" fill="#070b16"/>
  <rect y="0" width="{W}" height="780" fill="#0b1224"/>
  {''.join(screens)}
  <rect x="1000" y="330" width="0" height="0"/>
  <path d="M0,800 L1920,800 L1920,1080 L0,1080 Z" fill="#14161c"/>
  <path d="M120,800 L1800,800 L1880,880 L40,880 Z" fill="#1f232c"/>
  <path d="M860,900 Q866,800 960,792 Q1054,800 1060,900 Z" fill="#111317"/>
  <rect x="938" y="770" width="44" height="34" rx="12" fill="#b88a6a"/>
  <circle cx="960" cy="740" r="50" fill="#1c1410"/>
  <path d="M846,1080 L852,860 Q856,830 890,828 L1030,828 Q1064,830 1068,860 L1074,1080 Z" fill="#0b0c0f" stroke="#22252c" stroke-width="3"/>
  <image href="{LOGO}" x="910" y="880" width="100" height="102" opacity=".9"/>
  {name_text(960, 70, 44)}
'''))

# 6. Logo horizontal (fond transparent) pour l'en-tête du site
W, H = 1400, 300
scenes["06_logo_horizontal_transparent.png"] = (W, H, svg(W, H, f'''
  <image href="{LOGO}" x="20" y="20" width="256" height="260"/>
  {name_text(310, 175, 92, anchor="start")}
'''))
scenes["07_logo_horizontal_marine.png"] = (W, H, svg(W, H, f'''
  <rect width="{W}" height="{H}" fill="{NAVY}"/>
  <image href="{LOGO}" x="20" y="20" width="256" height="260"/>
  {name_text(310, 175, 92, anchor="start")}
'''))

SVG_DIR = os.path.join(HERE, "svg")
os.makedirs(SVG_DIR, exist_ok=True)
manifest = []
for name, (w, h, s) in scenes.items():
    path = os.path.join(SVG_DIR, name.replace(".png", ".svg"))
    open(path, "w").write(s)
    manifest.append({"svg": path, "png": os.path.join(OUT, name), "w": w, "h": h})
json.dump(manifest, open(os.path.join(HERE, "manifest.json"), "w"), indent=1)
print("SVG écrits ; lancer : node render.js")
