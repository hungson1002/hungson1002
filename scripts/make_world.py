"""One tall animated SVG: space -> neon city -> the stack (underground) -> open channel."""
import math, random, sys, os
from xml.sax.saxutils import escape

random.seed(2280)
OUT = sys.argv[1]
W, H = 1200, 3150
MONO = "ui-monospace,SFMono-Regular,Consolas,'Liberation Mono',Menlo,monospace"
DISP = "'Segoe UI Black','Arial Black','Helvetica Neue',Arial,sans-serif"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
o = []
A = o.append
R = random.uniform


def anim_op(vals, dur, begin=0, calc=""):
    c = f' calcMode="{calc}"' if calc else ""
    return f'<animate attributeName="opacity" values="{vals}" dur="{dur:.2f}s" begin="{begin:.2f}s" repeatCount="indefinite"{c}/>'


# ------------------------------------------------------------------ defs
A(f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
 <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
  <stop offset="0" stop-color="#03020c"/><stop offset=".18" stop-color="#070722"/>
  <stop offset=".30" stop-color="#140b3a"/><stop offset=".40" stop-color="#3a0f55"/>
  <stop offset=".50" stop-color="#7a1d6b"/><stop offset=".545" stop-color="#ff4f9a"/>
  <stop offset=".548" stop-color="#14051f"/><stop offset=".66" stop-color="#05040d"/>
  <stop offset=".90" stop-color="#070a12"/><stop offset="1" stop-color="#0d1117"/>
 </linearGradient>
 <radialGradient id="planet" cx=".35" cy=".3" r=".8">
  <stop offset="0" stop-color="#c4b5fd"/><stop offset=".35" stop-color="#7c3aed"/><stop offset=".75" stop-color="#2e1065"/><stop offset="1" stop-color="#0b0420"/>
 </radialGradient>
 <linearGradient id="ring" x1="0" x2="1"><stop offset="0" stop-color="#f0abfc" stop-opacity="0"/><stop offset=".3" stop-color="#f0abfc" stop-opacity=".8"/><stop offset=".7" stop-color="#67e8f9" stop-opacity=".8"/><stop offset="1" stop-color="#67e8f9" stop-opacity="0"/></linearGradient>
 <linearGradient id="name" x1="0" x2="1" spreadMethod="reflect">
  <stop offset="0" stop-color="#ffffff"/><stop offset=".45" stop-color="#c7d2fe"/><stop offset=".7" stop-color="#f0abfc"/><stop offset="1" stop-color="#67e8f9"/>
  <animateTransform attributeName="gradientTransform" type="translate" values="0 0;1 0;0 0" dur="10s" repeatCount="indefinite"/>
 </linearGradient>
 <linearGradient id="sun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ffe066"/><stop offset=".45" stop-color="#ff7a59"/><stop offset=".8" stop-color="#ff2f9a"/><stop offset="1" stop-color="#b012e0"/></linearGradient>
 <linearGradient id="trail" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".9"/></linearGradient>
 <linearGradient id="trailc" x1="0" x2="1"><stop offset="0" stop-color="#67e8f9" stop-opacity="0"/><stop offset="1" stop-color="#67e8f9" stop-opacity=".9"/></linearGradient>
 <linearGradient id="trailp" x1="1" x2="0"><stop offset="0" stop-color="#ff4fd8" stop-opacity="0"/><stop offset="1" stop-color="#ff4fd8" stop-opacity=".9"/></linearGradient>
 <linearGradient id="gridfade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".35" stop-color="#fff" stop-opacity=".8"/><stop offset=".85" stop-color="#fff" stop-opacity=".6"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
 <mask id="gridmask"><rect x="0" y="1720" width="{W}" height="300" fill="url(#gridfade)"/></mask>
 <radialGradient id="core" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="#e0f2fe"/><stop offset=".3" stop-color="#38bdf8"/><stop offset=".7" stop-color="#6d28d9" stop-opacity=".5"/><stop offset="1" stop-color="#6d28d9" stop-opacity="0"/></radialGradient>
 <filter id="glow" x="-30%" y="-30%" width="160%" height="160%"><feGaussianBlur stdDeviation="5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
 <filter id="soft" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="50"/></filter>
 <filter id="soft2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="18"/></filter>
 <clipPath id="planetclip"><circle cx="1030" cy="250" r="175"/></clipPath>
 <clipPath id="ringfront"><rect x="0" y="250" width="{W}" height="400"/></clipPath>
 <clipPath id="ringback"><rect x="0" y="0" width="{W}" height="250"/></clipPath>
 <mask id="sunmask"><rect x="300" y="1330" width="600" height="420" fill="#fff"/>
  <clipPath id="sunlow"><rect x="300" y="1560" width="600" height="200"/></clipPath>
  <g clip-path="url(#sunlow)"><g>''')
for i in range(12):
    y = 1520 + i * 22
    th = 3 + i * 0.9
    A(f'<rect x="300" y="{y}" width="600" height="{th:.1f}" fill="#000"/>')
A('''<animateTransform attributeName="transform" type="translate" values="0 0;0 22" dur="2.4s" repeatCount="indefinite"/></g></g>
 </mask>
</defs>''')

A(f'<rect width="{W}" height="{H}" fill="url(#sky)"/>')

# ------------------------------------------------------------------ SCENE 1: space
A('<g>')
A('<ellipse cx="300" cy="250" rx="420" ry="180" fill="#4c1d95" opacity=".35" filter="url(#soft)">'
  '<animateTransform attributeName="transform" type="translate" values="0 0;60 30;0 0" dur="30s" repeatCount="indefinite"/></ellipse>')
A('<ellipse cx="800" cy="650" rx="380" ry="160" fill="#0e7490" opacity=".22" filter="url(#soft)"/>')
A('<ellipse cx="200" cy="900" rx="360" ry="140" fill="#9d174d" opacity=".22" filter="url(#soft)"/>')
for _ in range(260):
    x, y = R(0, W), R(0, 1250) ** 1.0
    r = random.choice([0.5, 0.7, 0.9, 1.1, 1.4, 1.8]) if y < 1000 else R(0.4, 0.9)
    col = random.choice(["#ffffff"] * 6 + ["#c7d2fe", "#fbcfe8", "#a5f3fc"])
    if random.random() < 0.45:
        d = R(2, 6)
        A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}">{anim_op("1;.15;1", d, R(0, d))}</circle>')
    else:
        A(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="{col}" opacity="{R(.35, .9):.2f}"/>')
# shooting stars
for i, (x0, y0, beg) in enumerate([(150, 80, 0), (520, 40, 3.5), (900, 160, 7.2)]):
    A(f'<g opacity="0"><line x1="0" y1="0" x2="160" y2="0" stroke="url(#trail)" stroke-width="2" stroke-linecap="round" transform="translate({x0} {y0}) rotate(28)"/>'
      f'<animateTransform attributeName="transform" type="translate" values="0 0;420 225" dur="1.3s" begin="{beg}s;ss{i}.end+{9 - i}s" id="ss{i}" fill="freeze"/>'
      f'<animate attributeName="opacity" values="0;1;1;0" keyTimes="0;.1;.7;1" dur="1.3s" begin="{beg}s;ss{i}.end+{9 - i}s"/></g>')
# planet + rings
PX, PY, PR = 1030, 250, 175
A(f'<g transform="rotate(-16 {PX} {PY})">')
A(f'<ellipse cx="{PX}" cy="{PY}" rx="330" ry="58" fill="none" stroke="url(#ring)" stroke-width="10" opacity=".55" clip-path="url(#ringback)"/>')
A(f'<ellipse cx="{PX}" cy="{PY}" rx="360" ry="66" fill="none" stroke="url(#ring)" stroke-width="2" opacity=".45" clip-path="url(#ringback)"/>')
A('</g>')
A(f'<circle cx="{PX}" cy="{PY}" r="{PR + 40}" fill="#7c3aed" opacity=".25" filter="url(#soft2)"/>')
A(f'<circle cx="{PX}" cy="{PY}" r="{PR}" fill="url(#planet)"/>')
for k in range(5):  # bands
    A(f'<ellipse cx="{PX}" cy="{PY - 90 + k * 42}" rx="{PR * 0.98:.0f}" ry="7" fill="#e9d5ff" opacity=".07"/>')
A(f'<circle cx="{PX + 60}" cy="{PY + 50}" r="{PR}" fill="#050214" opacity=".45" clip-path="url(#planetclip)"/>')
A(f'<circle cx="{PX}" cy="{PY}" r="{PR}" fill="none" stroke="#c4b5fd" stroke-opacity=".35" stroke-width="2"/>')
A(f'<g transform="rotate(-16 {PX} {PY})">')
A(f'<ellipse cx="{PX}" cy="{PY}" rx="330" ry="58" fill="none" stroke="url(#ring)" stroke-width="10" opacity=".8" clip-path="url(#ringfront)" stroke-dasharray="40 12">'
  f'<animate attributeName="stroke-dashoffset" values="0;-520" dur="12s" repeatCount="indefinite"/></ellipse>')
A(f'<ellipse cx="{PX}" cy="{PY}" rx="360" ry="66" fill="none" stroke="url(#ring)" stroke-width="2" opacity=".7" clip-path="url(#ringfront)"/>')
A('</g>')
# moon orbit
A(f'<circle r="16" fill="#e2e8f0"><animateMotion dur="26s" repeatCount="indefinite" path="M{PX - 440},{PY + 210} A440,150 -16 1,1 {PX + 440},{PY - 40} A440,150 -16 1,1 {PX - 440},{PY + 210}"/></circle>')
# satellite
A('<g><g transform="translate(560 660) rotate(-12)">'
  '<rect x="-12" y="-8" width="24" height="16" rx="2" fill="#cbd5e1"/><rect x="-52" y="-6" width="36" height="12" fill="#1d4ed8" stroke="#93c5fd" stroke-width="1"/>'
  '<rect x="16" y="-6" width="36" height="12" fill="#1d4ed8" stroke="#93c5fd" stroke-width="1"/><line x1="0" y1="-8" x2="0" y2="-22" stroke="#cbd5e1" stroke-width="2"/>'
  f'<circle cx="0" cy="-24" r="3" fill="#f43f5e">{anim_op("1;0;1", 1.4, 0, "discrete")}</circle>'
  '<animateTransform attributeName="transform" type="rotate" values="-12;12;-12" dur="14s" additive="sum" repeatCount="indefinite"/></g>'
  '<animateTransform attributeName="transform" type="translate" values="-80 10;140 -40;-80 10" dur="40s" repeatCount="indefinite"/></g>')
# identity
A(f'<g font-family="{MONO}" font-size="16" fill="#8b93b8"><circle cx="86" cy="104" r="5" fill="#3fb950">{anim_op("1;.2;1", 1.6)}</circle>'
  f'<text x="102" y="110" letter-spacing="2">SECTOR HCMC  /  10.82N 106.63E  /  SIGNAL LOCKED</text></g>')
A(f'<text x="72" y="300" font-family="{DISP}" font-weight="900" font-size="138" letter-spacing="2" fill="url(#name)">NGUYEN</text>')
A(f'<text x="72" y="440" font-family="{DISP}" font-weight="900" font-size="138" letter-spacing="2" fill="url(#name)">HUNG SON</text>')
A(f'<text x="78" y="512" font-family="{MONO}" font-size="26" fill="#c7d2fe">backend &amp; full-stack developer</text>')
A(f'<text x="78" y="552" font-family="{MONO}" font-size="20" fill="#8b93b8">cloud  /  real-time  /  tools for ai agents</text>')
# descend cue
A(f'<g font-family="{MONO}" text-anchor="middle"><text x="600" y="820" font-size="15" letter-spacing="8" fill="#a5b4fc">DESCEND</text>')
for k in range(3):
    A(f'<path d="M586 {842 + k * 16} l14 10 l14 -10" fill="none" stroke="#a5b4fc" stroke-width="2.5" stroke-linecap="round" opacity=".2">'
      f'{anim_op(".15;1;.15", 1.8, k * 0.3)}</path>')
A('</g></g>')

# ------------------------------------------------------------------ SCENE 2: atmosphere + city
# cloud bands
for band, (y, op, dur, col) in enumerate([(1010, .18, 70, "#a78bfa"), (1090, .14, 50, "#f0abfc"), (1180, .12, 38, "#fb7185")]):
    A(f'<g opacity="{op}"><g>')
    for rep in (0, W):
        for c in range(5):
            A(f'<ellipse cx="{rep + c * 260 + R(0, 80):.0f}" cy="{y + R(-20, 20):.0f}" rx="{R(160, 260):.0f}" ry="{R(18, 34):.0f}" fill="{col}" filter="url(#soft2)"/>')
    A(f'<animateTransform attributeName="transform" type="translate" values="0 0;-{W} 0" dur="{dur}s" repeatCount="indefinite"/></g></g>')

# holo panels (about + status)
def holo(x, y, w, title, lines, color, delay):
    A(f'<g opacity=".95"><rect x="{x}" y="{y}" width="{w}" height="{58 + len(lines) * 34}" rx="6" fill="#0b0720" fill-opacity=".72" stroke="{color}" stroke-opacity=".7"/>')
    A(f'<path d="M{x} {y + 14} v-14 h14 M{x + w - 14} {y} h14 v14" fill="none" stroke="{color}" stroke-width="3"/>')
    A(f'<text x="{x + 20}" y="{y + 34}" font-family="{MONO}" font-size="15" letter-spacing="3" fill="{color}">{escape(title)}</text>')
    for i, ln in enumerate(lines):
        A(f'<text x="{x + 20}" y="{y + 72 + i * 34}" font-family="{SANS}" font-size="21" fill="#e9e5ff">{ln}</text>')
    A(f'<rect x="{x}" y="{y}" width="{w}" height="2" fill="{color}" opacity=".5"><animate attributeName="y" values="{y};{y + 58 + len(lines) * 34};{y}" dur="5s" begin="{delay}s" repeatCount="indefinite"/></rect>')
    A(f'{anim_op("1;.92;1;1;.7;1", 4, delay)}</g>')


holo(60, 1050, 520, "LOG 01  /  ABOUT", [
    'Software Engineering @ <tspan font-weight="700">HUTECH</tspan>, class of 2026',
    'Ships <tspan fill="#67e8f9" font-weight="700">serverless</tspan> backends on AWS',
    'Builds <tspan fill="#f0abfc" font-weight="700">real-time</tspan> apps with WebSocket',
    'Makes <tspan fill="#fde68a" font-weight="700">tools for AI coding agents</tspan>',
], "#67e8f9", 0)
holo(760, 1110, 380, "LOG 02  /  STATUS", [
    "<tspan fill=\"#3fb950\">open</tspan> to backend / full-stack",
    "internship &amp; fresher roles",
], "#f0abfc", 1.5)

# synthwave sun
A('<circle cx="600" cy="1560" r="250" fill="#ff4f9a" opacity=".35" filter="url(#soft)"/>')
A('<circle cx="600" cy="1560" r="210" fill="url(#sun)" mask="url(#sunmask)"/>')

# mountains
def ridge(base, amp, seed, col, stroke):
    rnd = random.Random(seed)
    pts, x = [f"0,{base}"], 0
    while x <= W:
        pts.append(f"{x},{base - rnd.uniform(.2, 1) * amp:.0f}")
        x += rnd.randint(50, 110)
    pts.append(f"{W},{base}")
    A(f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="{stroke}" stroke-width="2" stroke-linejoin="round"/>')


ridge(1730, 130, 7, "#2a0f45", "#ff4fd8")
ridge(1730, 80, 11, "#1a0830", "#8b5cf6")

# far city
x = 0
while x < W:
    w = random.randint(30, 70)
    gap = abs((x + w / 2) - 600) < 230
    h = random.randint(40, 120) if gap else random.randint(110, 230)
    A(f'<rect x="{x}" y="{1730 - h}" width="{w}" height="{h}" fill="#1b0b33"/>')
    x += w + random.randint(0, 6)

# near city (hand-tuned landmarks)
near = [(0, 90, 280), (95, 70, 250), (170, 150, 330), (325, 60, 200), (390, 80, 140), (475, 60, 90),
        (720, 70, 110), (795, 80, 170), (880, 60, 230), (945, 150, 320), (1100, 100, 250)]
signs = {170: ("BACKEND", "#67e8f9"), 945: ("CLOUD", "#ff4fd8"), 0: ("RT", "#fde68a")}
for bx, bw, bh in near:
    top = 1730 - bh
    A(f'<rect x="{bx}" y="{top}" width="{bw}" height="{bh}" fill="#0c0518"/>')
    A(f'<rect x="{bx}" y="{top}" width="{bw}" height="2" fill="#ff4fd8" opacity=".35"/>')
    for wy in range(top + 18, 1720, 16):
        for wx in range(bx + 8, bx + bw - 8, 13):
            if random.random() < 0.28:
                col = random.choice(["#fde68a", "#fbcfe8", "#a5f3fc", "#fde68a"])
                if random.random() < 0.12:
                    A(f'<rect x="{wx}" y="{wy}" width="6" height="8" fill="{col}">{anim_op("1;1;.1;1", R(3, 9), R(0, 6), "discrete")}</rect>')
                else:
                    A(f'<rect x="{wx}" y="{wy}" width="6" height="8" fill="{col}" opacity="{R(.35, .9):.2f}"/>')
    if bx in signs and bx != 0:
        t, c = signs[bx]
        cx = bx + bw / 2
        A(f'<rect x="{bx - 22}" y="{top - 62}" width="{bw + 44}" height="48" rx="6" fill="#0b0418" stroke="{c}" stroke-width="2.5" filter="url(#glow)"/>')
        flick = anim_op("1;1;.25;1;.4;1;1", 6, 2 if t == "CLOUD" else 0, "discrete") if t == "CLOUD" else ""
        A(f'<text x="{cx}" y="{top - 28}" text-anchor="middle" font-family="{DISP}" font-weight="900" font-size="26" letter-spacing="4" fill="{c}" filter="url(#glow)">{t}{flick}</text>')
        A(f'<line x1="{cx}" y1="{top - 14}" x2="{cx}" y2="{top}" stroke="{c}" stroke-opacity=".6" stroke-width="2"/>')
# antenna blinkers
for ax, ay in [(60, 1450), (1150, 1480)]:
    A(f'<line x1="{ax}" y1="{ay}" x2="{ax}" y2="{ay - 40}" stroke="#2a1745" stroke-width="3"/>'
      f'<circle cx="{ax}" cy="{ay - 42}" r="4" fill="#f43f5e">{anim_op("1;.1;1", 1.2, R(0, 1))}</circle>')

# flying cars
for i, (y, dur, beg, rev, tr) in enumerate([(1470, 9, 0, False, "trailc"), (1520, 12, 3, True, "trailp"), (1590, 7, 1.5, False, "trailc"),
                                            (1440, 15, 6, True, "trailp"), (1630, 10, 4.5, True, "trailp")]):
    if not rev:
        A(f'<g><rect x="-90" y="{y}" width="80" height="3" fill="url(#{tr})"/><rect x="-14" y="{y - 3}" width="22" height="8" rx="4" fill="#1e1b4b" stroke="#67e8f9" stroke-width="1"/>'
          f'<circle cx="8" cy="{y + 1}" r="2.5" fill="#fff"/>'
          f'<animateTransform attributeName="transform" type="translate" values="-100 0;{W + 200} 0" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/></g>')
    else:
        A(f'<g><rect x="{W + 10}" y="{y}" width="80" height="3" fill="url(#{tr})"/><rect x="{W - 8}" y="{y - 3}" width="22" height="8" rx="4" fill="#1e1b4b" stroke="#ff4fd8" stroke-width="1"/>'
          f'<circle cx="{W - 8}" cy="{y + 1}" r="2.5" fill="#fff"/>'
          f'<animateTransform attributeName="transform" type="translate" values="100 0;-{W + 200} 0" dur="{dur}s" begin="{beg}s" repeatCount="indefinite"/></g>')

# horizon line + perspective grid
HY, BY = 1730, 2010
A(f'<rect x="0" y="{HY - 2}" width="{W}" height="4" fill="#ff7ad9" filter="url(#glow)"/>')
A(f'<rect x="0" y="{HY}" width="{W}" height="{BY - HY}" fill="#12041e"/>')
A('<g mask="url(#gridmask)" stroke="#ff4fd8" stroke-width="1.6">')
for k in range(-14, 15):
    xb = 600 + k * 130
    A(f'<line x1="{600 + k * 14}" y1="{HY}" x2="{xb}" y2="{BY}"/>')
N = 10
ys = [HY + (BY - HY) * (i / N) ** 2 for i in range(N + 1)]
for i in range(N):
    a, b = ys[i], ys[i + 1]
    A(f'<line x1="0" x2="{W}" y1="{a:.1f}" y2="{a:.1f}"><animate attributeName="y1" values="{a:.1f};{b:.1f}" dur="1.2s" repeatCount="indefinite"/>'
      f'<animate attributeName="y2" values="{a:.1f};{b:.1f}" dur="1.2s" repeatCount="indefinite"/></line>')
A('</g>')

# ------------------------------------------------------------------ SCENE 3: the stack
TOP = 2040
A(f'<rect x="0" y="{BY}" width="{W}" height="60" fill="#05040d"/>')
for k in range(4):  # strata
    A(f'<path d="M0 {BY + 8 + k * 12} Q300 {BY + k * 12} 600 {BY + 10 + k * 12} T1200 {BY + 6 + k * 12}" fill="none" stroke="#2a1745" stroke-opacity="{.8 - k * .15}"/>')
# circuit traces
for _ in range(26):
    x0, y0 = R(20, 1180), R(TOP + 120, 2840)
    pts = [(x0, y0)]
    for s in range(3):
        if s % 2 == 0:
            x0 += R(-200, 200)
        else:
            y0 += R(-80, 80)
        pts.append((x0, y0))
    d = "M" + " L".join(f"{a:.0f},{b:.0f}" for a, b in pts)
    A(f'<path d="{d}" fill="none" stroke="#1e2a4a" stroke-width="1.5"/>')
    if random.random() < .5:
        A(f'<path d="{d}" fill="none" stroke="#38bdf8" stroke-width="2" stroke-dasharray="10 400" opacity=".7">'
          f'<animate attributeName="stroke-dashoffset" values="410;0" dur="{R(2.5, 5):.1f}s" repeatCount="indefinite"/></path>')

A(f'<text x="72" y="{TOP + 110}" font-family="{MONO}" font-size="15" letter-spacing="4" fill="#38bdf8">LAYER -1</text>')
A(f'<text x="70" y="{TOP + 160}" font-family="{DISP}" font-weight="900" font-size="48" letter-spacing="2" fill="#e0f2fe">THE STACK</text>')
A(f'<text x="72" y="{TOP + 196}" font-family="{MONO}" font-size="18" fill="#7d8fb3">what runs underneath everything above</text>')

CX, CY = 600, 2560
nodes = [("Node.js", "#3fb950"), ("Express", "#e5e7eb"), ("TypeScript", "#3b82f6"), ("React", "#61dafb"),
         ("Next.js", "#f8fafc"), ("Socket.IO", "#a3e635"), ("AWS Lambda", "#ff9900"), ("DynamoDB", "#4f8df7"),
         ("MongoDB", "#22c55e"), ("MySQL", "#00a3d9"), ("Docker", "#2496ed"), ("GitHub Actions", "#c084fc")]
RX, RY = 430, 230
for i, (name, col) in enumerate(nodes):
    ang = -math.pi / 2 + i * 2 * math.pi / len(nodes)
    nx, ny = CX + RX * math.cos(ang), CY + RY * math.sin(ang)
    sx, sy = CX + 70 * math.cos(ang), CY + 70 * math.sin(ang)
    path = f"M{sx:.0f},{sy:.0f} L{nx:.0f},{ny:.0f}"
    A(f'<path d="{path}" stroke="{col}" stroke-opacity=".28" stroke-width="2" stroke-dasharray="2 6"/>')
    d = R(1.6, 3.2)
    for rep in range(2):
        rev = (i + rep) % 2 == 1
        A(f'<circle r="4" fill="{col}" filter="url(#glow)"><animateMotion dur="{d:.1f}s" begin="{rep * d / 2:.1f}s" repeatCount="indefinite" '
          f'path="{path}"{" keyPoints=\"1;0\" keyTimes=\"0;1\" calcMode=\"linear\"" if rev else ""}/></circle>')
    w = len(name) * 11.5 + 44
    A(f'<g><rect x="{nx - w / 2:.0f}" y="{ny - 24:.0f}" width="{w:.0f}" height="48" rx="10" fill="#0a1020" stroke="{col}" stroke-opacity=".75" stroke-width="1.5"/>'
      f'<circle cx="{nx - w / 2 + 20:.0f}" cy="{ny:.0f}" r="5" fill="{col}">{anim_op("1;.35;1", R(1.5, 3), R(0, 2))}</circle>'
      f'<text x="{nx - w / 2 + 34:.0f}" y="{ny + 7:.0f}" font-family="{MONO}" font-size="19" fill="#e2e8f0">{name}</text></g>')
# core
A(f'<circle cx="{CX}" cy="{CY}" r="150" fill="url(#core)" opacity=".55"><animate attributeName="r" values="130;160;130" dur="3s" repeatCount="indefinite"/></circle>')
for r_, dash, dur, col in [(92, "4 10", 18, "#38bdf8"), (78, "60 20", 10, "#a78bfa"), (106, "1 14", 26, "#f0abfc")]:
    A(f'<circle cx="{CX}" cy="{CY}" r="{r_}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="{dash}" opacity=".8">'
      f'<animateTransform attributeName="transform" type="rotate" values="0 {CX} {CY};{360 if r_ != 78 else -360} {CX} {CY}" dur="{dur}s" repeatCount="indefinite"/></circle>')
A(f'<circle cx="{CX}" cy="{CY}" r="56" fill="#0a0f1f" stroke="#7dd3fc" stroke-width="2"/>')
A(f'<text x="{CX}" y="{CY - 2}" text-anchor="middle" font-family="{DISP}" font-weight="900" font-size="22" letter-spacing="2" fill="#e0f2fe">SON</text>')
A(f'<text x="{CX}" y="{CY + 20}" text-anchor="middle" font-family="{MONO}" font-size="12" letter-spacing="3" fill="#38bdf8">CORE</text>')

# ------------------------------------------------------------------ SCENE 4: open channel
FY = 2900
A(f'<line x1="72" y1="{FY - 20}" x2="1128" y2="{FY - 20}" stroke="#1f2a44"/>')
A(f'<text x="72" y="{FY + 20}" font-family="{MONO}" font-size="15" letter-spacing="4" fill="#3fb950">CHANNEL OPEN</text>')
A(f'<text x="70" y="{FY + 74}" font-family="{MONO}" font-size="34" fill="#e6edf3">hungson100204@gmail.com</text>')
A(f'<rect x="548" y="{FY + 48}" width="16" height="32" fill="#3fb950">{anim_op("1;0", 1, 0, "discrete")}</rect>')
A(f'<text x="72" y="{FY + 116}" font-family="{MONO}" font-size="18" fill="#7d8590">say hi, or send a role you think fits. link below.</text>')
for k in range(5):
    h = 12 + k * 10
    A(f'<rect x="{1000 + k * 22}" y="{FY + 84 - h}" width="14" height="{h}" rx="2" fill="#3fb950">{anim_op("1;.25;1", 2, k * .2)}</rect>')
A('</svg>')
open(os.path.join(OUT, "world.svg"), "w", encoding="utf-8").write("\n".join(o))
print("ok", sum(len(s) for s in o) // 1024, "KB")
