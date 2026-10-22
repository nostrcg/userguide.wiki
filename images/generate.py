"""Run: python3 images/generate.py  (rewrites every SVG in this folder)

Generate all wiki SVG assets with one shared look: gradient cards, drawn line icons, phone-legible text.

Rule of thumb: GitHub shows images ~358px wide on phones, so the smallest text should be
>= 11px * (canvas width / 358).
"""
import os
from html import escape as X

OUT = os.path.dirname(os.path.abspath(__file__))
FONT = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, monospace"
PURPLE = ('#2a0b4d', '#4c1590', '#7a2fe0')

# one accent per section; tiles and page strips share it so they pair visually
ACCENT = {
    'Getting_Started': ('#2a0b4d', '#5b1aa8', '#8e3ff0'),
    'Keys-and-Security': ('#052e22', '#0b6b49', '#12a06c'),
    'Clients': ('#0b1a4a', '#1d4ed8', '#3b82f6'),
    'Tips': ('#3b1405', '#b4400c', '#ea7a23'),
    'Zaps-and-Wallets': ('#3a2104', '#a35a06', '#e3a008'),
    'FAQ': ('#3d0726', '#a3164f', '#e2457e'),
    'Glossary': ('#062a33', '#0e6f86', '#14a3b8'),
    'Resources': ('#1a1450', '#3f37c9', '#6d64f0'),
}


def defs(stops=PURPLE, gid='bg'):
    a, b, c = stops
    return f'''<defs>
    <linearGradient id="{gid}" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{a}"/><stop offset="0.55" stop-color="{b}"/><stop offset="1" stop-color="{c}"/>
    </linearGradient>
    <marker id="arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#e6dafc"/></marker>
    <marker id="arrg" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" fill="#6ee7b7"/></marker>
  </defs>
  <style>text{{font-family:{FONT};fill:#fff}} .mono{{font-family:{MONO}}}</style>'''


# ---------- line icons, drawn in a ~64px box centred on 0,0 ----------
ICONS = {
    'key': '<circle cx="-12" cy="0" r="14"/><path d="M2 0 H30 M22 0 V12 M30 0 V9"/>',
    'rocket': '<path d="M0 -30 C14 -18 14 6 8 18 H-8 C-14 6 -14 -18 0 -30 Z"/><circle cx="0" cy="-8" r="6"/>'
              '<path d="M-9 6 L-19 20 L-8 18 M9 6 L19 20 L8 18 M-4 25 L0 32 L4 25"/>',
    'shield': '<path d="M0 -30 L24 -20 V0 C24 16 12 26 0 32 C-12 26 -24 16 -24 0 V-20 Z"/><path d="M-10 0 L-3 8 L12 -8"/>',
    'phone': '<rect x="-16" y="-30" width="32" height="60" rx="7"/><path d="M-5 21 H5"/>',
    'bulb': '<path d="M-10 12 C-10 4 -20 -2 -20 -12 A20 20 0 0 1 20 -12 C20 -2 10 4 10 12 Z"/><path d="M-8 20 H8 M-5 28 H5"/>',
    'bolt': '<path d="M6 -32 L-15 4 H1 L-6 32 L15 -4 H-1 Z" stroke-linejoin="round"/>',
    'question': '<circle r="29"/><path d="M-9 -8 C-9 -21 10 -21 10 -9 C10 -1 0 1 0 10"/><circle cx="0" cy="19" r="1.5"/>',
    'book': '<path d="M0 -18 C-10 -25 -22 -25 -30 -21 V24 C-22 20 -10 20 0 26 C10 20 22 20 30 24 V-21 C22 -25 10 -25 0 -18 Z M0 -18 V26"/>',
    'compass': '<circle r="29"/><path d="M11 -11 L4 4 L-11 11 L-4 -4 Z" stroke-linejoin="round"/>',
    'wallet': '<rect x="-28" y="-20" width="56" height="42" rx="8"/><path d="M-28 -8 H20 M28 -2 H14 A6 6 0 0 0 14 10 H28"/>',
    'person': '<circle cx="0" cy="-12" r="12"/><path d="M-24 28 C-24 8 24 8 24 28"/>',
}


def icon(name, cx, cy, size=64, disc=True, color='#ffffff', sw=7):
    """A line icon centred at cx,cy, optionally on a translucent disc."""
    s = size / 64
    d = f'<circle cx="{cx}" cy="{cy}" r="{size * 0.78:.0f}" fill="#ffffff" fill-opacity=".14" stroke="#ffffff" stroke-opacity=".35" stroke-width="2"/>' if disc else ''
    return (d + f'<g transform="translate({cx} {cy}) scale({s:.3f})" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</g>')


def constellation(tx, ty, sc=1.0, op=.3):
    return (f'<g transform="translate({tx} {ty}) scale({sc})">'
            f'<g stroke="#ffffff" stroke-opacity="{op}" stroke-width="2.5" fill="none"><path d="M0 20 L100 0 L190 44 L120 98 L30 92 Z M100 0 L120 98 M30 92 L190 44"/></g>'
            f'<g fill="#ffffff" fill-opacity="{op + .3}"><circle cx="0" cy="20" r="7"/><circle cx="100" cy="0" r="9"/><circle cx="190" cy="44" r="7"/><circle cx="120" cy="98" r="10"/><circle cx="30" cy="92" r="6"/></g></g>')


def write(name, body):
    open(os.path.join(OUT, name), 'w').write(body)


# ---------- banner ----------
write('banner.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="360" viewBox="0 0 1200 360" role="img" aria-label="Nostr User Guide: own your identity, pick any app">
  {defs()}
  <rect width="1200" height="360" rx="26" fill="url(#bg)"/>
  <g stroke="#ffffff" stroke-opacity="0.3" stroke-width="2.5" fill="none">
    <path d="M850 90 L970 66 L1100 120 L1030 250 L890 262 L850 90 L1030 250 M970 66 L890 262 M970 66 L1030 250 M1100 120 L1150 290 L1030 250 M890 262 L800 312"/>
  </g>
  <g fill="#ffffff"><circle cx="850" cy="90" r="10" fill-opacity=".9"/><circle cx="970" cy="66" r="12"/><circle cx="1100" cy="120" r="10" fill-opacity=".9"/>
    <circle cx="1030" cy="250" r="13"/><circle cx="890" cy="262" r="10" fill-opacity=".85"/><circle cx="1150" cy="290" r="8" fill-opacity=".7"/><circle cx="800" cy="312" r="7" fill-opacity=".6"/></g>
  <circle cx="972" cy="170" r="64" fill="#ffffff"/>
  {icon('key', 972, 170, size=72, disc=False, color='#5b1aa8', sw=8)}
  <text x="64" y="170" font-size="88" font-weight="800" letter-spacing="-2">Nostr User Guide</text>
  <text x="68" y="246" font-size="46" font-weight="500" fill-opacity=".92">Own your identity. Pick any app.</text>
</svg>
''')

# ---------- page header strips (1200x200 -> ~60px tall, ~20px text on phones) ----------
STRIPS = {
    'Getting_Started': ('rocket', 'First post in 10 minutes'),
    'Clients': ('phone', 'One account, many apps'),
    'Keys-and-Security': ('shield', 'Your key is your account'),
    'Zaps-and-Wallets': ('bolt', 'Tips in bitcoin (optional)'),
    'Tips': ('bulb', 'A better Nostr, fast'),
    'FAQ': ('question', 'Quick, plain answers'),
    'Glossary': ('book', 'Nostr words, decoded'),
    'Resources': ('compass', 'Places to learn more'),
}
for page, (ic, tag) in STRIPS.items():
    fs = min(64, int(64 * 25 / len(tag)))
    write(f'hdr-{page}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="200" viewBox="0 0 1200 200" role="img" aria-label="{X(tag)}">
  {defs(ACCENT[page])}
  <rect width="1200" height="200" rx="24" fill="url(#bg)"/>
  {constellation(985, 52, .8, .25)}
  {icon(ic, 112, 100, size=64)}
  <text x="208" y="122" font-size="{fs}" font-weight="800" letter-spacing="-1">{X(tag)}</text>
</svg>
''')

# ---------- home tiles (2 per row; ~170px wide on phones) ----------
TILES = {
    'Getting_Started': ('rocket', 'Get started', 'First post in 10 min'),
    'Keys-and-Security': ('shield', 'Stay safe', 'Back up your key'),
    'Clients': ('phone', 'Pick an app', 'Phone, web, desktop'),
    'Tips': ('bulb', 'Tips', 'Better feed, less spam'),
    'Zaps-and-Wallets': ('bolt', 'Zaps', 'Tip creators (optional)'),
    'FAQ': ('question', 'Questions', 'FAQ &amp; glossary'),
}
for page, (ic, title, sub) in TILES.items():
    write(f'tile-{page}.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="480" height="240" viewBox="0 0 480 240" role="img" aria-label="{X(title)}: {sub}">
  {defs(ACCENT[page], 't')}
  <rect width="480" height="240" rx="24" fill="url(#t)"/>
  {icon(ic, 402, 70, size=52)}
  <text x="36" y="160" font-size="54" font-weight="800" letter-spacing="-1">{X(title)}</text>
  <text x="38" y="206" font-size="32" fill-opacity=".92">{sub}</text>
</svg>
''')

# ---------- call-to-action button ----------
write('btn-start.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="560" height="96" viewBox="0 0 560 96" role="img" aria-label="Start the guide">
  {defs()}
  <rect width="560" height="96" rx="48" fill="url(#bg)"/>
  <text x="280" y="61" font-size="36" font-weight="800" text-anchor="middle">Start the guide  →</text>
</svg>
''')


# ---------- shared diagram bits ----------
def pill(x, y, w, h, label, r=None):
    r = h / 2 if r is None else r
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#ffffff" fill-opacity=".12" stroke="#e6dafc" stroke-opacity=".7" stroke-width="2"/>'
            f'<text x="{x + w / 2}" y="{y + h / 2 + 8}" font-size="23" font-weight="700" text-anchor="middle">{label}</text>')


def lab(y, t, x=32):
    return f'<text x="{x}" y="{y}" font-size="20" font-weight="700" fill="#e6dafc" style="fill:#e6dafc" letter-spacing="2">{t}</text>'


A = 'stroke="#e6dafc" stroke-width="3" fill="none" marker-end="url(#arr)"'
AG = 'stroke="#6ee7b7" stroke-width="3" fill="none" marker-end="url(#arrg)"'

# ---------- how it works (vertical, phone-first) ----------
hw = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="660" viewBox="0 0 640 660" role="img" aria-label="How Nostr works: your key signs posts in any app; the app sends them to several relays; your followers read them from those relays in whatever app they like.">
  {defs()}
  <rect width="640" height="660" rx="24" fill="url(#bg)"/>''']
hw.append(lab(50, '1 · YOU'))
hw.append('<circle cx="320" cy="100" r="40" fill="#ffffff"/>' + icon('key', 320, 100, size=48, disc=False, color='#5b1aa8', sw=8))
hw.append('<text x="376" y="108" font-size="24" font-weight="700">Your key</text>')
for d in ('M300 146 L140 194', 'M320 146 V194', 'M340 146 L500 194'):
    hw.append(f'<path d="{d}" {A}/>')
hw.append(lab(232, '2 · ANY APP'))
for i, t in enumerate(['Phone', 'Web', 'Desktop']):
    hw.append(pill(32 + i * 196, 248, 184, 58, t, r=14))
for i in range(3):
    hw.append(f'<path d="M{124 + i * 196} 312 V352" {A}/>')
hw.append(lab(390, '3 · RELAYS'))
for i, t in enumerate(['Relay A', 'Relay B', 'Relay C']):
    hw.append(pill(32 + i * 196, 406, 184, 58, t))
for d in ('M124 470 L284 528', 'M320 470 V520', 'M516 470 L356 528'):
    hw.append(f'<path d="{d}" {A}/>')
hw.append(lab(552, '4 · EVERYONE'))
hw.append('<g transform="translate(320 600)"><circle cx="-36" cy="0" r="28" fill="#e4d4fd"/><circle cx="36" cy="0" r="28" fill="#b48af5"/><circle cx="0" cy="0" r="30" fill="#ffffff"/></g>')
hw.append('<text x="410" y="608" font-size="24" font-weight="700">Followers</text>')
hw.append('</svg>\n')
write('how-it-works.svg', '\n  '.join(hw))

# ---------- keys (stacked cards) ----------
write('keys.svg', f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="440" viewBox="0 0 640 440" role="img" aria-label="Your two keys. npub, the public key, is like your username: share it freely. nsec, the private key, is like a password that can never be reset: keep it secret and back it up.">
  <style>text{{font-family:{FONT};fill:#fff}} .mono{{font-family:{MONO}}}</style>
  <rect x="0" y="0" width="640" height="210" rx="22" fill="#0b7a53"/>
  <text x="34" y="56" font-size="32" font-weight="800">npub · public key</text>
  <text x="34" y="92" font-size="21" class="mono" fill-opacity=".9">npub1x7q3… (yours is longer)</text>
  <text x="34" y="138" font-size="24" font-weight="700">Like your username</text>
  <text x="34" y="178" font-size="22">✓ Share it anywhere  ✓ Friends find you</text>
  <rect x="0" y="230" width="640" height="210" rx="22" fill="#b3203a"/>
  <text x="34" y="286" font-size="32" font-weight="800">nsec · private key</text>
  <text x="34" y="322" font-size="21" class="mono" fill-opacity=".9">nsec1 ••••••••••••••••••</text>
  <text x="34" y="368" font-size="24" font-weight="700">Like a password that can't be reset</text>
  <text x="34" y="408" font-size="22">✗ Never share it  ✓ Back it up today</text>
</svg>
''')

# ---------- signer ----------
sg = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="400" viewBox="0 0 640 400" role="img" aria-label="How a signer works: each app asks the signer to approve an action; the signer holds your key and sends back only a signature, so your key never leaves it.">
  {defs()}
  <rect width="640" height="400" rx="24" fill="url(#bg)"/>''']
sg.append(lab(52, 'APPS ASK · YOUR KEY STAYS PUT'))
for i, t in enumerate(['Primal', 'Amethyst', 'Any app']):
    sg.append(pill(32, 98 + i * 92, 196, 60, t, r=14))
sg.append('<rect x="380" y="100" width="228" height="236" rx="22" fill="#ffffff"/>')
sg.append('<circle cx="494" cy="178" r="44" fill="#5b1aa8"/>' + icon('key', 494, 178, size=52, disc=False, sw=8))
sg.append('<text x="494" y="262" font-size="28" font-weight="800" text-anchor="middle" style="fill:#2a0b4d">Signer</text>')
sg.append('<text x="494" y="296" font-size="20" text-anchor="middle" style="fill:#4c1590">Amber · Alby · Aegis</text>')
for i in range(3):
    y = 128 + i * 92
    sg.append(f'<path d="M236 {y - 8} H370" {A}/>')
    sg.append(f'<path d="M370 {y + 12} H236" {AG}/>')
sg.append('<text x="303" y="106" font-size="17" text-anchor="middle" style="fill:#e6dafc">OK to post?</text>')
sg.append('<text x="303" y="164" font-size="17" text-anchor="middle" style="fill:#6ee7b7">✓ signed</text>')
sg.append('</svg>\n')
write('signer.svg', '\n  '.join(sg))

# ---------- zap flow ----------
zf = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="640" height="300" viewBox="0 0 640 300" role="img" aria-label="How a zap works: tap the lightning button on a post, your connected wallet pays, and the sats arrive with the creator in seconds.">
  {defs(ACCENT['Zaps-and-Wallets'])}
  <rect width="640" height="300" rx="24" fill="url(#bg)"/>''']
for i, (ic, a, b) in enumerate([('bolt', 'Tap zap', 'on a post'), ('wallet', 'Your wallet', 'pays'), ('person', 'Creator', 'gets sats')]):
    cx = 110 + i * 210
    zf.append(icon(ic, cx, 110, size=64))
    zf.append(f'<text x="{cx}" y="214" font-size="26" font-weight="800" text-anchor="middle">{a}</text>')
    zf.append(f'<text x="{cx}" y="250" font-size="22" text-anchor="middle" fill-opacity=".9">{b}</text>')
for i in range(2):
    x = 172 + i * 210
    zf.append(f'<path d="M{x} 110 H{x + 84}" {A}/>')
zf.append('<text x="215" y="92" font-size="19" text-anchor="middle" style="fill:#fff3d6">21 sats</text>')
zf.append('<text x="425" y="92" font-size="19" text-anchor="middle" style="fill:#fff3d6">~2 sec</text>')
zf.append('</svg>\n')
write('zap-flow.svg', '\n  '.join(zf))
print('ok')
