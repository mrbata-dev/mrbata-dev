"""Builds the animated profile SVGs. Run: python3 tools/build.py  (then bump ?v= in README.md)"""
import base64, math, random, re
from pathlib import Path
A = Path(__file__).parent / 'assets'; OUT = Path(__file__).parent.parent
# ---- numbers and text to refresh by hand ----
KPIS = [('94', 'public repos'), ('2022', 'on GitHub since'), ('8', 'followers')]
LANGS = [('JavaScript', 18), ('HTML', 14), ('TypeScript', 11), ('CSS', 10), ('Java', 4)]
NOW = ['Advanced TypeScript', 'Drizzle ORM', 'Better Auth', 'Docker', 'Local LLMs (Ollama)']

BG, CY, VI, PK, GOLD, RED, INK, MUT = '#0d0e16', '#22d3ee', '#a78bfa', '#f472b6', '#fbbf24', '#e5484d', '#f4f4fb', '#a3a6bd'
b64 = lambda f: base64.b64encode((A / f).read_bytes()).decode()
FONT = ''.join(f"@font-face{{font-family:'{n}';src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}" for n, f in (('D', 'display.woff2'), ('M', 'mono.woff2')))
CSS = FONT + """
.d{font-family:'D',sans-serif}.m{font-family:'M',monospace}
@keyframes up{from{opacity:0;transform:translateY(16px)}}
@keyframes blink{50%{opacity:0}}
@keyframes pulse{50%{opacity:.35}}
@keyframes bob{50%{transform:translateY(-7px)}}
@keyframes nudge{50%{transform:translateX(6px)}}
@keyframes grow{from{transform:scaleX(0)}}
.up{animation:up .8s ease-out both}.blink{animation:blink 1.1s steps(1) infinite}.pulse{animation:pulse 2s ease-in-out infinite}
.bob{animation:bob 4s ease-in-out infinite}.nudge{animation:nudge 1.6s ease-in-out infinite}.grow{animation:grow 1.1s cubic-bezier(.2,.8,.2,1) both}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""
def T(x, y, s, size=14, fill=INK, cls='m', extra=''):
    s = s.replace('&', '&amp;').replace('<', '&lt;')
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" {extra}>{s}</text>'
def card(x, y, w, h, r=20):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{BG}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>'
            f'<rect x="{x+.75}" y="{y+.75}" width="{w-1.5}" height="{h-1.5}" rx="{r}" fill="none" stroke="url(#ramp)" stroke-opacity=".6" stroke-width="1.5"/>')
def svg(name, w, h, title, body, defs='', css=''):
    s = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>
<style>{CSS}{css}</style><defs>
<linearGradient id="ramp" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/></linearGradient>
<linearGradient id="flow" x1="0" x2="600" y1="0" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect"><stop stop-color="{CY}"/><stop offset=".5" stop-color="{VI}"/><stop offset="1" stop-color="{PK}"/><animateTransform attributeName="gradientTransform" type="translate" values="0;1200" dur="9s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#10122a"/><stop offset=".55" stop-color="#3b2a63"/><stop offset="1" stop-color="#b4527f"/></linearGradient>
<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" opacity=".05"/></pattern>
<pattern id="dhaka" width="12" height="12" patternUnits="userSpaceOnUse"><rect width="12" height="12" fill="#b3263a"/><path d="M6 0L12 6L6 12L0 6Z" fill="{GOLD}"/><path d="M6 3L9 6L6 9L3 6Z" fill="#14162b"/></pattern>{defs}</defs>{body}</svg>'''
    (OUT / name).write_text(s); print(name, len(s) // 1024, 'KB')
def icon(n, x, y, size, fill):
    d = re.search(r' d="([^"]+)"', (A / f'{n}.svg').read_text()).group(1)
    return f'<path transform="translate({x} {y}) scale({size/24})" d="{d}" fill="{fill}"/>'

# ---- original character: a Himalayan shinobi with a Dhaka topi and a long teal scarf ----
O = 'stroke="#090a13" stroke-width="2.6" stroke-linejoin="round" stroke-linecap="round"'
def head():
    return f'''<path d="M66 62Q60 100 74 112H126Q140 100 134 62Z" fill="#17182c" {O}/>
<path d="M71 66Q70 112 100 116Q130 112 129 66Z" fill="#dda274" {O}/>
<path d="M70 62H130L127 80L119 68L111 79L102 67L92 80L85 68L74 83Z" fill="#17182c"/>
<path d="M68 63Q66 38 82 26Q104 18 126 30Q135 42 132 63Q100 54 68 63Z" fill="url(#dhaka)" {O}/><path d="M68 63Q100 54 132 63" fill="none" stroke="{GOLD}" stroke-width="3"/>
<g fill="#11121f"><ellipse cx="87" cy="87" rx="3.8" ry="5.4"/><ellipse cx="113" cy="87" rx="3.8" ry="5.4"/><animateTransform attributeName="transform" type="translate" values="0 0;0 0" dur="4s"/><animate attributeName="opacity" values="1;1;0;1" keyTimes="0;.95;.97;1" dur="4s" repeatCount="indefinite"/></g>
<circle cx="88.4" cy="85" r="1.4" fill="#fff"/><circle cx="114.4" cy="85" r="1.4" fill="#fff"/>
<path d="M80 78L92 80M120 78L108 80" stroke="#17182c" stroke-width="3" stroke-linecap="round"/>
<path d="M68 96Q100 106 132 96L136 120Q100 138 64 120Z" fill="#14b8a6" {O}/><path d="M72 108Q100 118 128 108" fill="none" stroke="#0b7f74" stroke-width="2.4"/>'''
def tails():
    a = 'M126 112C160 100 176 128 206 112C220 106 232 112 244 104L240 124C214 134 196 130 178 138C156 146 140 130 124 126Z'
    b = 'M126 112C156 122 180 100 206 118C222 128 232 118 246 122L238 140C214 142 200 122 178 126C158 130 142 136 124 126Z'
    return f'<path d="{a}" fill="#0f9a8b" {O}><animate attributeName="d" values="{a};{b};{a}" dur="2.6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".4 0 .6 1;.4 0 .6 1"/></path>'
def torso():
    return f'''<path d="M62 126Q100 112 138 126L144 206H56Z" fill="#2b2f63" {O}/><path d="M80 120L112 172M120 120L88 172" stroke="{GOLD}" stroke-width="4" fill="none"/>
<path d="M57 184H143L145 202H55Z" fill="#b3263a" {O}/><path d="M132 130L70 196" stroke="#6b4327" stroke-width="7"/><path d="M132 130L70 196" stroke="#8b5a36" stroke-width="3"/>
<g><rect x="46" y="190" width="44" height="31" rx="5" fill="#6b4327" {O}/><text x="68" y="211" text-anchor="middle" class="m" font-size="15" fill="{CY}">&lt;/&gt;</text></g>'''
def legs():
    return f'''<path d="M58 202H142L138 262H108L100 226L92 262H62Z" fill="#1c1f42" {O}/>
<path d="M64 258H92L90 292H66ZM108 258H136L134 292H110Z" fill="#cbb58e" {O}/><path d="M65 268H91M66 279H90M109 268H135M110 279H134" stroke="#8d7a58" stroke-width="2"/>
<path d="M60 290H92V302H54ZM108 290H140L146 302H108Z" fill="#14162b" {O}/>'''
def arm_down(side):
    m = '' if side == 'l' else 'transform="translate(200 0) scale(-1 1)"'
    return f'<g {m}><path d="M66 126Q46 130 42 158L36 192L54 197L70 160Z" fill="#353a78" {O}/><path d="M36 190L54 195L53 206Q42 212 35 202Z" fill="#dda274" {O}/></g>'
def arm_wave():
    return f'''<g><animateTransform attributeName="transform" type="rotate" values="0 60 136;-9 60 136;5 60 136;-9 60 136;0 60 136;0 60 136" keyTimes="0;.12;.24;.36;.48;1" dur="4s" repeatCount="indefinite"/>
<path d="M72 126Q50 128 36 104L24 72L42 64L56 94L78 142Z" fill="#353a78" {O}/><path d="M23 72L42 64Q46 48 38 40Q26 38 20 50Q16 62 23 72Z" fill="#dda274" {O}/></g>'''
def arm_point():
    return f'''<g class="nudge"><path d="M126 126Q150 122 186 128L188 146Q150 152 132 150Z" fill="#353a78" {O}/><path d="M186 129L204 128L228 130Q234 134 228 138L208 139L204 147L188 146Z" fill="#dda274" {O}/></g>'''
def hero_fig(): return tails() + legs() + arm_down('r') + torso() + arm_wave() + head()
def point_fig(): return tails().replace('<path', '<path transform="translate(200 0) scale(-1 1)"', 1) + legs() + arm_down('l') + torso() + arm_point() + head()
def bust(): return tails() + arm_down('l') + arm_down('r') + torso() + head()

# ---- scenery ----
def ridge(seed, y, amp, fill, x0=0, x1=900, step=60, snow=False, base=430):
    r = random.Random(seed); pts = []; x = x0 - step; hi = True
    while x < x1 + step: pts.append((x, y - (r.uniform(.6, 1) if hi else r.uniform(0, .3)) * amp)); x += step * r.uniform(.7, 1.2); hi = not hi
    s = f'<path d="M{pts[0][0]:.0f} {base}L' + 'L'.join(f'{a:.0f} {b:.0f}' for a, b in pts) + f'L{pts[-1][0]:.0f} {base}Z" fill="{fill}"/>'
    if snow:
        for i in range(1, len(pts) - 1):
            (ax, ay), (px, py), (cx, cy) = pts[i-1:i+2]
            if py < ay and py < cy:
                l = lambda t, qx, qy: (px + (qx - px) * t, py + (qy - py) * t)
                a, c = l(.42, ax, ay), l(.42, cx, cy); m = py + (min(a[1], c[1]) - py) * .7
                s += f'<path d="M{px:.0f} {py:.0f}L{a[0]:.0f} {a[1]:.0f}L{px-6:.0f} {m:.0f}L{px+4:.0f} {m+9:.0f}L{c[0]:.0f} {c[1]:.0f}Z" fill="#e9e6ff" opacity=".85"/>'
    return s
def pagoda(x, y, s, tiers=3, fill='#15132b'):
    g = ''
    for i in range(tiers):
        w = 88 - i * 22; ty = -34 * i
        g += f'<rect x="{-w*.3:.0f}" y="{ty-24}" width="{w*.6:.0f}" height="26" fill="{fill}"/><path d="M{-w*.62:.0f} {ty-20}Q{-w*.36:.0f} {ty-26} {-w*.24:.0f} {ty-38}H{w*.24:.0f}Q{w*.36:.0f} {ty-26} {w*.62:.0f} {ty-20}Z" fill="{fill}" stroke="#7a3454" stroke-width="1.2"/>'
        for k in (-1, 1): g += f'<rect class="pulse" style="animation-delay:-{(i*3+k)%5*.6:.1f}s;animation-duration:5s" x="{k*w*.14-3:.0f}" y="{ty-15}" width="6" height="9" fill="{GOLD}"/>'
    top = -34 * (tiers - 1) - 38
    return f'<g transform="translate({x} {y}) scale({s})">{g}<path d="M-3 {top}L0 {top-20}L3 {top}Z" fill="{GOLD}"/></g>'
def flags(x1, y1, x2, y2, sag, n):
    cols = ['#3b82f6', '#f4f4fb', '#e5484d', '#22c55e', '#facc15']; q = lambda t, a, c, b: (1-t)**2*a + 2*t*(1-t)*c + t*t*b
    mx, my = (x1+x2)/2, (y1+y2)/2 + sag; s = f'<path d="M{x1} {y1}Q{mx} {my} {x2} {y2}" fill="none" stroke="#d8d3ea" stroke-width="1" opacity=".7"/>'
    for i in range(n):
        t = (i + .5) / n; x, y = q(t, x1, mx, x2), q(t, y1, my, y2)
        s += f'<g transform="translate({x:.1f} {y:.1f})"><path d="M-6 0H6L5 15L-5 14Z" fill="{cols[i%5]}" opacity=".9"><animateTransform attributeName="transform" type="skewX" values="-7;11;-7" dur="{1.8+i%4*.3}s" repeatCount="indefinite"/></path></g>'
    return s
def snowfall(w, h, n, seed=4):
    r = random.Random(seed); s = ''
    for _ in range(n):
        x, d = r.uniform(0, w), r.uniform(7, 14); y = r.uniform(0, h)
        s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r.uniform(.8,2.2):.1f}" fill="#fff" opacity=".55"><animateTransform attributeName="transform" type="translate" values="0 {-y-5:.0f};{r.uniform(-60,-20):.0f} {h-y+5:.0f}" dur="{d:.1f}s" begin="-{r.uniform(0,d):.1f}s" repeatCount="indefinite"/></circle>'
    return s
def lantern(x, y, s, d):
    return f'<g transform="translate({x} {y}) scale({s})"><g class="bob" style="animation-delay:-{d}s"><circle r="26" fill="{GOLD}" opacity=".13"/><path d="M-9 -12H9L12 0L9 12H-9L-12 0Z" fill="#ff9d4d"/><path d="M-9 -12H9M-9 12H9M0 12V20" stroke="#7a2b24" stroke-width="2.4"/></g></g>'

# ---- 1 hero ----
def hero():
    W, H = 900, 430
    scene = f'''<rect width="{W}" height="{H}" fill="url(#sky)"/><circle cx="700" cy="118" r="110" fill="#ffd9c2" opacity=".1"/><circle cx="700" cy="118" r="66" fill="#ffe9d6"/>
{ridge(11,285,190,'#54417f',snow=True,step=85)}{ridge(5,330,110,'#35275c',step=60)}{ridge(8,372,60,'#211a40',step=46)}
{pagoda(520,388,1.0,3)}{pagoda(846,392,1.15,4)}{pagoda(594,398,.7,2)}{flags(520,268,846,234,70,21)}
{lantern(560,170,.8,0)}{lantern(812,92,.6,1.5)}{lantern(480,110,.5,2.6)}
<path d="M-10 402Q300 384 910 404V440H-10Z" fill="#100f22"/>{snowfall(W,H,34)}<rect width="620" height="{H}" fill="url(#shade)"/>
<path d="M618 400Q710 376 812 400L830 430H598Z" fill="#0b0b18" stroke="#7a3454"/><g transform="translate(618 110) scale(.96)">{hero_fig()}</g>'''
    corners = ''.join(f'<path d="M{x} {y+k*26}V{y}H{x+j*26}" fill="none" stroke="{INK}" stroke-width="2.5" stroke-dasharray="52" style="animation:draw 1s ease-out both"/>' for x, y, j, k in ((520,28,1,1),(872,28,-1,1),(520,402,1,-1),(872,402,-1,-1)))
    roles = ['Frontend & Full-Stack Developer', 'Next.js and React shinobi', 'Mapping treks across Nepal', 'Available for freelance']
    rl = ''.join(f'<g opacity="{1 if i==0 else 0}"><animate attributeName="opacity" dur="12s" repeatCount="indefinite" calcMode="linear" values="{v}" keyTimes="{k}"/>{T(44,254,"> "+r,17,CY)}</g>'
        for i, r in enumerate(roles) for v, k in [('1;1;0;0;1', '0;.22;.25;.97;1') if i == 0 else ('0;0;1;1;0;0', f'0;{i*.25-.02:.2f};{i*.25+.02:.2f};{i*.25+.21:.2f};{min(i*.25+.24,.99):.2f};1')])
    body = f'''<g clip-path="url(#round)">{scene}</g>{corners}
<circle cx="540" cy="48" r="5" fill="{RED}" class="blink"/>{T(552,53,'REC',12)}{T(856,53,'shinobi_arc.svg',12,INK,'m','text-anchor="end"')}
<rect x="540" y="388" width="312" height="3" rx="1.5" fill="#fff" opacity=".25"/><rect x="540" y="388" width="312" height="3" rx="1.5" fill="url(#ramp)"><animate attributeName="width" values="0;312" dur="4s" repeatCount="indefinite"/></rect>
<g class="up"><rect x="44" y="44" width="226" height="30" rx="15" fill="#0d0e16" fill-opacity=".7" stroke="{CY}" stroke-opacity=".5"/><circle cx="62" cy="59" r="4.5" fill="#34d399" class="pulse"/>{T(76,64,'available for freelance',13)}</g>
<g clip-path="url(#type)">{T(44,118,"Hi there, I'm",20,'#d5d6e8')}</g><g clip-path="url(#rise)"><g style="animation:rise 1s .5s cubic-bezier(.2,.8,.2,1) both">{T(40,184,'SAROJ BATA',58,'url(#flow)','d')}</g></g>
{T(44,216,'aka MR.Bata, the shinobi of the high passes',14,MUT)}{rl}
<g class="up" style="animation-delay:.8s">{T(44,298,'Beyond pixels. Beyond code.',16)}{T(44,322,'I build digital experiences that work',14,'#c6c8dc')}{T(44,342,'beautifully and scale intelligently.',14,'#c6c8dc')}</g>
<g class="up" style="animation-delay:1.1s">{icon('github',44,372,16,INK)}{T(68,385,'mrbata-dev',13)}{icon('nextdotjs',172,372,16,INK)}{T(196,385,'Next.js',13)}<path d="M276 387L285 373L290 380L294 375L302 387Z" fill="{INK}"/>{T(310,385,'94 public repos',13)}</g>
<rect x=".75" y=".75" width="{W-1.5}" height="{H-1.5}" rx="22" fill="none" stroke="url(#ramp)" stroke-width="1.5" stroke-opacity=".7"/>'''
    defs = f'''<clipPath id="round"><rect width="{W}" height="{H}" rx="22"/></clipPath><clipPath id="rise"><rect x="30" y="128" width="500" height="72"/></clipPath>
<clipPath id="type"><rect x="40" y="96" width="200" height="32"><animate attributeName="width" values="0;200;200" keyTimes="0;.12;1" dur="12s" calcMode="linear" fill="freeze"/></rect></clipPath>
<linearGradient id="shade"><stop stop-color="{BG}" stop-opacity=".97"/><stop offset=".62" stop-color="{BG}" stop-opacity=".84"/><stop offset="1" stop-color="{BG}" stop-opacity="0"/></linearGradient>'''
    svg('hero.svg', W, H, 'Saroj Bata, Frontend and Full-Stack Developer', body, defs, '@keyframes draw{from{stroke-dashoffset:52}}@keyframes rise{from{transform:translateY(74px)}}')

# ---- 2 what I build + story arcs ----
ARCS = [('ARC I', '2022-2023', 'The Academy', 'C, Java, HTML and CSS. First', 'pages, first bugs, first wins.', '#6d8bff', 1),
        ('ARC II', '2024', 'The MERN Trials', 'E-commerce, a bookstore, food', 'delivery: full stack in JavaScript.', '#34d399', 2),
        ('ARC III', '2025', 'The Next.js Path', 'TypeScript, Prisma, dashboards', 'and apps shipped to production.', VI, 3),
        ('ARC IV', '2026', 'The High Passes', 'TrekAtlas and SignFlow: maps,', 'e-signatures and bigger systems.', PK, 4)]
def about():
    caps = [('Live collaboration', 'LiveCode: a shared editor, no signup', CY), ('Maps and discovery', 'TrekAtlas: hiking routes in Nepal', VI), ('Documents and signing', 'SignFlow: e-signatures by email', PK)]
    glyph = ['M-9 -5L-3 0L-9 5M1 6H9', 'M-10 8L-2 -8L3 1L6 -4L11 8Z', 'M-8 8C-2 -14 3 -8 -1 2C-4 9 3 4 9 2']
    L = card(0, 0, 440, 440) + T(26, 40, 'WHAT I BUILD', 18, INK, 'd') + T(414, 40, 'missions', 12, MUT, 'm', 'text-anchor="end"')
    L += f'''<g clip-path="url(#win)"><rect x="26" y="58" width="388" height="176" fill="url(#sky)"/><g transform="translate(0 -152)">{ridge(3,350,110,'#4b3a78',26,414,50,True)}{ridge(9,372,50,'#271e4a',26,414,40)}{pagoda(110,386,.8,3)}{pagoda(336,386,.7,2)}</g>
<g transform="translate(166 84) scale(.72)">{bust()}</g>{snowfall(430,234,14,2)}<rect x="26" y="58" width="388" height="28" fill="#191b2b"/></g>
<rect x="26" y="58" width="388" height="176" rx="12" fill="none" stroke="#fff" stroke-opacity=".14"/>''' + ''.join(f'<circle cx="{42+i*14}" cy="72" r="4" fill="{c}"/>' for i, c in enumerate((RED, GOLD, '#34d399')))
    L += f'<rect x="92" y="63" width="306" height="18" rx="9" fill="{BG}"/>{T(104,76,"sarojbata.com.np",11,"#c6c8dc")}<rect x="212" y="67" width="1.6" height="10" fill="{CY}" class="blink"/>'
    for i, (a, b, c) in enumerate(caps):
        y = 254 + i * 58
        L += f'<g class="up" style="animation-delay:{.2+i*.15}s"><rect x="26" y="{y}" width="42" height="42" rx="11" fill="{c}" fill-opacity=".14" stroke="{c}" stroke-opacity=".5"/><path transform="translate(47 {y+21})" d="{glyph[i]}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/>{T(82,y+18,a,15)}{T(82,y+36,b,12,MUT)}</g>'
    R = card(460, 0, 440, 440) + T(486, 40, 'STORY ARCS', 18, INK, 'd')
    n = 4
    for i, (arc, yr, name, l1, l2, c, tiers) in enumerate(ARCS):
        a, z = i / n, (i + 1) / n
        R += f'<rect x="{486+i*98}" y="56" width="92" height="4" rx="2" fill="#fff" opacity=".16"/><rect x="{486+i*98}" y="56" width="92" height="4" rx="2" fill="{c}"><animate attributeName="width" values="0;0;92;92" keyTimes="0;{a};{z};1" dur="16s" repeatCount="indefinite"/></rect>'
        e = .025
        if i == 0: v, k, tv = '1;1;0;0;1', f'0;{z-e};{z};{1-e};1', '0 0;0 0;-50 0;50 0;0 0'
        else: v, k, tv = '0;0;1;1;0' + ('' if i == 3 else ';0'), f'0;{a-e:.3f};{a:.3f};{z-e:.3f};{z:.3f}' + ('' if i == 3 else ';1'), '50 0;50 0;0 0;0 0;-50 0' + ('' if i == 3 else ';-50 0')
        hills = f'<g transform="translate(460 -148)">{ridge(20+i*3,352,40+24*tiers,"#4b3a78",26,414,54,True)}{ridge(30+i,384,36,"#241c46",26,414,40)}' + ''.join(pagoda(100+j*78, 394, .62+.06*tiers, tiers if j == tiers//2 else max(1, tiers-1)) for j in range(tiers)) + '</g>'
        R += f'<g clip-path="url(#slide)"><g opacity="{1 if i==0 else 0}"><animate attributeName="opacity" values="{v}" keyTimes="{k}" dur="16s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="{tv}" keyTimes="{k}" dur="16s" repeatCount="indefinite"/><g clip-path="url(#pic)"><rect x="430" y="74" width="500" height="172" fill="url(#sky)"/><circle cx="{560+i*80}" cy="{122-i*5}" r="20" fill="#ffe9d6"/>{hills}</g>{T(486,282,arc,13,c)}{T(874,282,yr,13,MUT,"m",chr(116)+"ext-anchor=\"end\"")}{T(486,308,name,21,INK,"d")}{T(486,332,l1,13,"#c6c8dc")}{T(486,350,l2,13,"#c6c8dc")}</g></g>'
    R += '<rect x="486" y="74" width="388" height="172" rx="12" fill="none" stroke="#fff" stroke-opacity=".14"/>'
    for i, (t, c) in enumerate((('Build', CY), ('Learn', VI), ('Teach', PK))):
        x = 510 + i * 130; C = 2 * math.pi * 17
        R += f'<g transform="translate({x} 396)"><circle r="17" fill="none" stroke="#fff" stroke-opacity=".12" stroke-width="5"/><circle r="17" fill="none" stroke="{c}" stroke-width="5" stroke-linecap="round" transform="rotate(-90)" stroke-dasharray="{C:.1f}"><animate attributeName="stroke-dashoffset" values="{C:.1f};0;0" keyTimes="0;{.5+i*.15:.2f};1" dur="6s" repeatCount="indefinite"/></circle>{T(28,5,t,14)}</g>'
    svg('about-life.svg', 900, 440, 'What I build, and my story arcs from 2022 to 2026', L + R, '<clipPath id="win"><rect x="26" y="58" width="388" height="176" rx="12"/></clipPath><clipPath id="pic"><rect x="436" y="74" width="488" height="172"/></clipPath><clipPath id="slide"><path d="M498 74H862Q874 74 874 86V234Q874 246 862 246H874V360H486V246H498Q486 246 486 234V86Q486 74 498 74Z"/></clipPath>')

# ---- 3 tech orbit ----
BR = dict(nextdotjs='#ffffff', react='#61DAFB', typescript='#5b9bea', javascript='#F7DF1E', nodedotjs='#6cc24a', express='#ffffff', mongodb='#4faa41', mysql='#6ba4c4', postgresql='#7ea6dc', prisma='#b8c4dc', tailwindcss='#38bdf8', nestjs='#ea4f6b', python='#5a9fd4', git='#F05032', docker='#4aa8f0')
def stack():
    cx, cy = 225, 220
    def orbit(rx, ry, rot, items, dur):
        p = math.radians(rot); at = lambda t: (rx*math.cos(t)*math.cos(p)-ry*math.sin(t)*math.sin(p), rx*math.cos(t)*math.sin(p)+ry*math.sin(t)*math.cos(p))
        s = f'<ellipse rx="{rx}" ry="{ry}" transform="translate({cx} {cy}) rotate({rot})" fill="none" stroke="url(#ramp)" stroke-opacity=".45" stroke-width="1.4"/>'
        for i, n in enumerate(items):
            x, y = at(2 * math.pi * i / len(items) + .5); r = 23 if n == 'react' else 18
            path = f'M0 0A{rx} {ry} {rot} 0 1 {-2*x:.1f} {-2*y:.1f}A{rx} {ry} {rot} 0 1 0 0'
            moons = ''
            if n == 'react':
                for j, m in enumerate(('typescript', 'tailwindcss')):
                    q = 35 * (1 if j == 0 else -1)
                    moons += f'<g transform="translate({q} 0)"><g><animateMotion dur="5s" repeatCount="indefinite" path="M0 0A35 35 0 0 1 {-2*q} 0A35 35 0 0 1 0 0"/><circle r="10" fill="#191b2b" stroke="{BR[m]}"/>{icon(m,-6,-6,12,BR[m])}</g></g>'
            s += f'<g transform="translate({cx+x:.1f} {cy+y:.1f})"><g><animateMotion dur="{dur}s" repeatCount="indefinite" path="{path}"/><circle r="{r}" fill="#151727" stroke="{BR[n]}" stroke-opacity=".7" stroke-width="1.4"/>{icon(n,-r*.55,-r*.55,r*1.1,BR[n])}{moons}</g></g>'
        return s
    b = card(0, 0, 900, 440) + f'<circle cx="{cx}" cy="{cy}" r="90" fill="url(#glow)" class="pulse"/>'
    b += orbit(178, 128, 0, ['react', 'mongodb', 'nestjs'], 34) + orbit(186, 84, 62, ['nextdotjs', 'prisma', 'git'], 27) + orbit(186, 84, -62, ['nodedotjs', 'python', 'postgresql'], 30)
    b += f'<circle cx="{cx}" cy="{cy}" r="33" fill="{BG}" stroke="url(#flow)" stroke-width="3"/>{T(cx,cy+13,"技",36,"url(#ramp)","d","text-anchor=\"middle\"")}'
    b += T(470, 52, 'TECHNIQUES', 22, INK, 'd') + T(470, 74, 'the tools in my scroll', 13, MUT)
    groups = [('Frontend', [('nextdotjs','Next.js'),('react','React'),('typescript','TypeScript'),('javascript','JavaScript'),('tailwindcss','Tailwind')]), ('Backend', [('nodedotjs','Node.js'),('express','Express'),('nestjs','NestJS')]), ('Data', [('mongodb','MongoDB'),('mysql','MySQL'),('postgresql','PostgreSQL'),('prisma','Prisma')]), ('Tools', [('git','Git'),('docker','Docker (learning)'),('python','Python')])]
    y, k = 104, 0
    for g, items in groups:
        b += T(470, y, g, 12, VI); x = 470; y += 10
        for n, l in items:
            w = 40 + len(l) * 7.9
            if x + w > 876: x = 470; y += 38
            b += f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="9" fill="#151727" stroke="#fff" stroke-opacity=".12"/><rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="9" fill="none" stroke="{BR[n]}" stroke-width="1.6" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{k/16+.001:.3f};{k/16+.03:.3f};{k/16+.1 if k<14 else .99:.3f};1" dur="9s" repeatCount="indefinite"/></rect>{icon(n,round(x)+10,y+7.5,15,BR[n])}{T(round(x)+31,y+20,l,13)}'
            x += w + 8; k += 1
        y += 58
    svg('stack.svg', 900, 440, 'Tech stack: Next.js, React, TypeScript, JavaScript, Tailwind, Node.js, Express, NestJS, MongoDB, MySQL, PostgreSQL, Prisma, Git, Python', b, f'<radialGradient id="glow"><stop stop-color="{VI}" stop-opacity=".55"/><stop offset="1" stop-color="{VI}" stop-opacity="0"/></radialGradient>')

# ---- 4 ID badge + dashboard ----
def badge():
    r = random.Random(7); x = 0; bars = ''
    while x < 92:
        w = r.choice((1.5, 2.5, 4)); bars += f'<rect x="{58+x}" y="374" width="{w}" height="26" fill="{INK}"/>'; x += w + r.choice((1.5, 3))
    b = card(0, 0, 320, 470) + f'''<g clip-path="url(#left)"><g style="animation:drop 1s cubic-bezier(.2,.9,.3,1.2) both"><g><animateTransform attributeName="transform" type="rotate" values="0 160 -30;4 160 -30;-3.2 160 -30;2.4 160 -30;-1.6 160 -30;.8 160 -30;0 160 -30;0 160 -30" keyTimes="0;.08;.2;.32;.44;.56;.68;1" dur="9s" repeatCount="indefinite" calcMode="spline" keySplines="{';'.join(['.4 0 .6 1']*7)}"/>
<rect x="147" y="-60" width="26" height="142" fill="#b3263a"/><rect x="147" y="-60" width="26" height="142" fill="url(#dhaka)" opacity=".55"/><text transform="translate(165 72) rotate(-90)" class="m" font-size="12" fill="#fff" stroke="#14162b" stroke-width="3" paint-order="stroke">MR.BATA</text>
<rect x="150" y="80" width="20" height="16" rx="4" fill="#c9cbd8"/><rect x="155" y="92" width="10" height="16" rx="4" fill="none" stroke="#c9cbd8" stroke-width="3"/>
<g clip-path="url(#idc)"><rect x="40" y="102" width="240" height="322" rx="18" fill="#171930"/><rect x="40" y="102" width="240" height="44" fill="url(#ramp)"/>{T(58,130,'SHINOBI ID',16,'#0d0e16','d')}
<rect x="58" y="160" width="136" height="136" rx="12" fill="url(#sky)"/><g clip-path="url(#ph)"><g transform="translate(26 146) scale(1)">{bust()}</g></g></g>
<rect x="58" y="160" width="136" height="136" rx="12" fill="none" stroke="#fff" stroke-opacity=".2" stroke-width="2"/><rect x="58" y="160" width="136" height="136" rx="12" fill="none" stroke="{CY}" stroke-width="3" stroke-linecap="round" pathLength="100" stroke-dasharray="16 84"><animate attributeName="stroke-dashoffset" values="100;0" dur="3.5s" repeatCount="indefinite"/></rect>
<rect x="212" y="164" width="46" height="36" rx="6" fill="{GOLD}"/><path d="M212 176H228V188H212M258 176H242V188H258M228 164V200M242 164V200" fill="none" stroke="#8a6410" stroke-width="1.5"/>{T(235,262,'忍',40,VI,'d','text-anchor="middle"')}
{T(58,326,'SAROJ BATA',22,INK,'d')}{T(58,346,'Frontend & Full-Stack Dev',12.5,CY)}{T(58,364,'github.com/mrbata-dev',11,MUT)}{bars}{T(262,394,'EST. 2022',11,MUT,'m','text-anchor="end"')}
<g clip-path="url(#idc)"><path d="M-80 102H-20L-90 424H-150Z" fill="url(#ramp)" opacity=".22"><animateTransform attributeName="transform" type="translate" values="0;460;460" keyTimes="0;.35;1" dur="5s" repeatCount="indefinite"/></path></g><rect x="40.8" y="102.8" width="238.4" height="320.4" rx="18" fill="none" stroke="url(#ramp)" stroke-width="1.6"/></g></g></g>'''
    b += card(340, 0, 560, 470) + T(366, 42, 'MISSION LOG', 20, INK, 'd') + T(874, 42, 'snapshot: Dec 2026', 12, MUT, 'm', 'text-anchor="end"')
    css = '@keyframes drop{from{transform:translateY(-470px)}}'
    for i, (num, lab) in enumerate(KPIS):
        x = 366 + i * 172; b += f'<rect x="{x}" y="60" width="164" height="84" rx="14" fill="#151727" stroke="#fff" stroke-opacity=".1"/><g clip-path="url(#k{i})">'
        for j, c in enumerate(num):
            css += f'@keyframes c{i}{j}{{from{{transform:translateY(0)}}}}'
            b += f'<g style="transform:translateY({-40*int(c)}px);animation:c{i}{j} {1.2+j*.25}s cubic-bezier(.2,.8,.2,1) both">' + ''.join(T(x+16+j*25, 104+40*q, str(q), 32, (CY, VI, PK)[i], 'd') for q in range(10)) + '</g>'
        b += f'</g>{T(x+16,130,lab,12,MUT)}'
    b += T(366, 178, 'Public repos by main language', 14)
    for i, (l, n) in enumerate(LANGS):
        y = 194 + i * 28; w = n / LANGS[0][1] * 340
        b += f'{T(366,y+15,l,13,"#c6c8dc")}<rect class="grow" style="transform-origin:466px 0;animation-delay:{.2+i*.1:.1f}s" x="466" y="{y}" width="{w:.0f}" height="20" rx="4" fill="{VI}"/>{T(round(466+w+10),y+15,str(n),13)}'
    b += f'<rect x="366" y="346" width="508" height="100" rx="14" fill="#151727" stroke="#fff" stroke-opacity=".1"/><circle cx="386" cy="368" r="4.5" fill="#34d399" class="pulse"/>{T(400,373,"Now training",14)}'
    x, y = 384, 386
    for t in NOW:
        w = 20 + len(t) * 7.3
        if x + w > 862: x = 384; y += 29
        b += f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="23" rx="11.5" fill="{CY}" fill-opacity=".1" stroke="{CY}" stroke-opacity=".4"/>{T(round(x)+10,y+16,t,12)}'; x += w + 8
    svg('id-dashboard.svg', 900, 470, 'ID badge for Saroj Bata and a dashboard: 94 public repos, on GitHub since 2022', b, '<clipPath id="left"><rect width="320" height="470" rx="20"/></clipPath><clipPath id="idc"><rect x="40" y="102" width="240" height="322" rx="18"/></clipPath><clipPath id="ph"><rect x="58" y="160" width="136" height="136" rx="12"/></clipPath>' + ''.join(f'<clipPath id="k{i}"><rect x="{366+i*172}" y="74" width="164" height="36"/></clipPath>' for i in range(3)), css)

# ---- 5 connect footer ----
def connect():
    li = '<path d="M0 0H24V24H0Z" fill="none"/><path d="M4 9H8V21H4ZM6 3A2.2 2.2 0 1 1 5.9 3ZM10.5 9H14.3V10.7C15 9.5 16.3 8.700 18 8.700C21 8.700 22 10.700 22 14V21H18V14.800C18 13 17.500 12 16.300 12C15 12 14.500 13 14.500 14.800V21H10.500Z" fill="#5aa9f0"/>'
    globe = f'<g fill="none" stroke="{CY}" stroke-width="2"><circle cx="12" cy="12" r="10"/><ellipse cx="12" cy="12" rx="4.500" ry="10"/><path d="M2 12H22"/></g>'
    rows = [(globe, 'Portfolio', 'sarojbata.com.np', CY), (li, 'LinkedIn', 'Saroj Bata', '#5aa9f0'), (icon('gmail', 0, 0, 24, '#f2695f'), 'Email', 'batasaroj772@gmail.com', '#f2695f')]
    b = f'''<g clip-path="url(#round)"><rect width="900" height="350" fill="{BG}"/><rect width="440" height="350" fill="url(#sky)"/><circle cx="96" cy="84" r="34" fill="#ffe9d6"/><g transform="translate(0 -70)">{ridge(14,340,150,'#54417f',0,440,70,True)}{ridge(6,372,70,'#2b2150',0,440,48)}{pagoda(66,396,.9,3)}</g>{flags(66,214,420,60,60,17)}
<path d="M0 326Q220 310 460 328V350H0Z" fill="#100f22"/><rect x="250" width="200" height="350" fill="url(#fade)"/><rect x="440" width="460" height="350" fill="{BG}"/><rect width="900" height="350" fill="url(#dots)"/>{snowfall(430,350,16,9)}<g transform="translate(140 24)">{point_fig()}</g></g>
{T(450,58,'JOIN THE SQUAD',26,'url(#flow)','d')}{T(450,82,'Got a mission? Links are just below.',13,MUT)}'''
    for i, (ic, a, t, c) in enumerate(rows):
        y = 102 + i * 74
        b += f'<g class="up" style="animation-delay:{.2+i*.15:.2f}s"><rect x="450" y="{y}" width="422" height="62" rx="14" fill="#151727" stroke="{c}" stroke-opacity=".45"/><g transform="translate(470 {y+19})">{ic}</g>{T(512,y+27,a,15)}{T(512,y+46,t,12.5,MUT)}<path class="nudge" d="M834 {y+31}H850M843 {y+24}L850 {y+31}L843 {y+38}" fill="none" stroke="{c}" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></g>'
    b += '<rect x=".75" y=".75" width="898.5" height="348.5" rx="22" fill="none" stroke="url(#ramp)" stroke-width="1.5" stroke-opacity=".7"/>'
    svg('connect.svg', 900, 350, 'Connect with Saroj Bata: portfolio, LinkedIn and email', b, f'<clipPath id="round"><rect width="900" height="350" rx="22"/></clipPath><linearGradient id="fade"><stop stop-color="{BG}" stop-opacity="0"/><stop offset="1" stop-color="{BG}"/></linearGradient>')
hero(); about(); stack(); badge(); connect()
