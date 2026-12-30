"""Builds the animated profile SVGs. Run: python3 tools/build.py  (then bump ?v= in README.md)"""
import base64, math, random, re
from pathlib import Path
A = Path(__file__).parent / 'assets'; OUT = Path(__file__).parent.parent
# ---- numbers to refresh by hand (public GitHub data, Dec 2026) ----
REPOS, FOLLOWERS, STARS, SINCE, CONTRIB, NLANG = 94, 8, 1, 2022, 32, 13
LANGS = [('JavaScript', 18, '#f7c948'), ('HTML', 14, '#ff6a2b'), ('TypeScript', 11, '#4cc9ff'), ('CSS', 10, '#d7263d'), ('Java', 4, '#b08968')]
WITH_LANG = 69   # own repos that have a detected language

BG, EM, CR, EL, INK, MUT = '#07151c', '#ff8a5c', '#f0525f', '#2dd4bf', '#f7fbf8', '#9db4b8'
PANEL = '#0f232c'
b64 = lambda f: base64.b64encode((A / f).read_bytes()).decode()
FONT = ''.join(f"@font-face{{font-family:'{n}';src:url(data:font/woff2;base64,{b64(f)}) format('woff2')}}" for n, f in (('D', 'display.woff2'), ('M', 'mono.woff2')))
CSS = FONT + """
.d{font-family:'D',sans-serif}.m{font-family:'M',monospace}
@keyframes up{from{opacity:0;transform:translateY(16px)}}@keyframes blink{50%{opacity:0}}@keyframes pulse{50%{opacity:.35}}
@keyframes grow{from{transform:scaleX(0)}}@keyframes pop{from{opacity:0;transform:scale(.2)}60%{transform:scale(1.15)}}
.up{animation:up .8s ease-out both}.blink{animation:blink 1.1s steps(1) infinite}.pulse{animation:pulse 2s ease-in-out infinite}
.grow{animation:grow 1.1s cubic-bezier(.2,.8,.2,1) both}.pop{animation:pop .55s ease-out both;transform-box:fill-box;transform-origin:center}
@media (prefers-reduced-motion:reduce){*{animation:none!important}}
"""
esc = lambda s: s.replace('&', '&amp;').replace('<', '&lt;')
def T(x, y, s, size=14, fill=INK, cls='m', extra=''):
    return f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" fill="{fill}" {extra}>{esc(s)}</text>'
END, MID = 'text-anchor="end"', 'text-anchor="middle"'
def card(x, y, w, h, r=20):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{BG}"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="url(#dots)"/>'
            f'<rect x="{x+.75}" y="{y+.75}" width="{w-1.5}" height="{h-1.5}" rx="{r}" fill="none" stroke="url(#ramp)" stroke-opacity=".7" stroke-width="1.5"/>')
def svg(name, w, h, title, body, defs='', css=''):
    s = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>
<style>{CSS}{css}</style><defs>
<linearGradient id="ramp" x1="0" y1="0" x2="1" y2="1"><stop stop-color="{EM}"/><stop offset=".55" stop-color="{CR}"/><stop offset="1" stop-color="{EL}"/></linearGradient>
<linearGradient id="flow" x1="0" x2="500" y1="0" y2="0" gradientUnits="userSpaceOnUse" spreadMethod="reflect"><stop stop-color="#ffb347"/><stop offset=".5" stop-color="{EM}"/><stop offset="1" stop-color="{CR}"/><animateTransform attributeName="gradientTransform" type="translate" values="0;1000" dur="8s" repeatCount="indefinite"/></linearGradient>
<linearGradient id="dusk" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#0d3a4a"/><stop offset=".55" stop-color="#2c7f86"/><stop offset="1" stop-color="#ffb07a"/></linearGradient>
<linearGradient id="moon" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#ffe08a"/><stop offset="1" stop-color="{EM}"/></linearGradient>
<linearGradient id="hair" gradientUnits="userSpaceOnUse" x1="96" y1="60" x2="190" y2="80"><stop stop-color="{EM}"/><stop offset=".45" stop-color="#2a1a22"/><stop offset="1" stop-color="#16121b"/></linearGradient>
<pattern id="dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#fff" opacity=".05"/></pattern>{defs}</defs>{body}</svg>"""
    (OUT / name).write_text(s); print(name, len(s) // 1024, 'KB')
def icon(n, x, y, size, fill):
    d = re.search(r' d="([^"]+)"', (A / f'{n}.svg').read_text()).group(1)
    return f'<path transform="translate({x} {y}) scale({size/24})" d="{d}" fill="{fill}"/>'

# ---- hero character (PNG cut-outs of Saroj's own illustration, in tools/assets) ----
def pic(f, x, y, w, extra='', h=None): return f'<image href="data:image/png;base64,{b64(f)}" x="{x}" y="{y}" width="{w}" height="{h or w}" {extra}/>'

# ---- scenery ----
def cliffs(seed, y, amp, fill, x0, x1, step, base):
    r = random.Random(seed); x = x0 - 20; d = f'M{x} {base}'
    while x < x1 + step:
        h = y - r.uniform(.2, 1) * amp; w = step * r.uniform(.5, 1.1); d += f'L{x:.0f} {h:.0f}L{x+w*.6:.0f} {h-r.uniform(-8,8):.0f}L{x+w*.75:.0f} {h+amp*.35:.0f}'; x += w
    return f'<path d="{d}L{x:.0f} {base}Z" fill="{fill}"/>'
def houses(seed, y, x0, x1, fill, win, s=1):
    r = random.Random(seed); g = ''; x = x0
    while x < x1:
        w = r.uniform(34, 62) * s; h = r.uniform(24, 70) * s
        g += f'<path d="M{x:.0f} {y}V{y-h:.0f}L{x-8*s:.0f} {y-h:.0f}L{x+w*.3:.0f} {y-h-16*s:.0f}H{x+w*.7:.0f}L{x+w+8*s:.0f} {y-h:.0f}H{x+w:.0f}V{y}Z" fill="{fill}"/>'
        for _ in range(2): g += f'<rect class="pulse" style="animation-duration:{r.uniform(3,7):.1f}s" x="{x+r.uniform(.15,.7)*w:.0f}" y="{y-h+r.uniform(5,14)*s:.0f}" width="{5*s:.0f}" height="{8*s:.0f}" fill="{win}"/>'
        x += w + r.uniform(0, 14) * s
    return g
def embers(w, h, n, cols, seed=3, x0=0):
    r = random.Random(seed); g = ''
    for _ in range(n):
        x, y, d = r.uniform(x0, w), r.uniform(0, h), r.uniform(5, 11)
        g += f'<path d="M0 -4L3 0L0 4L-3 0Z" transform="translate({x:.0f} {y:.0f}) scale({r.uniform(.5,1.5):.1f})" fill="{r.choice(cols)}" opacity=".8"><animateMotion path="M0 {h-y:.0f}Q{r.uniform(-90,40):.0f} {-y/2+h/4:.0f} {r.uniform(-140,-30):.0f} {-y-10:.0f}" dur="{d:.1f}s" begin="-{r.uniform(0,d):.1f}s" repeatCount="indefinite"/></path>'
    return g
def cloud(x, y, s, c, o, d):
    return f'<g opacity="{o}"><animateTransform attributeName="transform" type="translate" values="0 0;{d} 0;0 0" dur="{16+abs(d)/4:.0f}s" repeatCount="indefinite"/><path transform="translate({x} {y}) scale({s})" d="M0 40Q-6 18 22 18Q30 -8 62 0Q84 -22 112 0Q146 -6 150 18Q186 18 180 40Z" fill="{c}"/></g>'
def island(seed, x, y, s, rock, home, win, d):
    return f'<g transform="translate({x} {y}) scale({s})"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -9;0 0" dur="{d}s" repeatCount="indefinite"/>{houses(seed,2,14,150,home,win,.9)}<path d="M-12 0H196L176 22L150 26L128 58L104 44L84 82L62 48L34 40L20 18Z" fill="{rock}"/></g></g>'
def scroll(x, y, s, rot, d):
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><g><animateTransform attributeName="transform" type="translate" values="0 0;8 -12;0 0" dur="{d}s" repeatCount="indefinite"/><path d="M-22 -11H22V11H-22Z" fill="#fff3d6"/><path d="M-14 -4H12M-14 3H5" stroke="#e8505b" stroke-width="2.5"/><rect x="-27" y="-14" width="7" height="28" rx="3" fill="#ffc65c"/><rect x="20" y="-14" width="7" height="28" rx="3" fill="#ffc65c"/></g></g>'

# ---- banner, dark and light ----
GLYPH = {'S': 0.924, 'A': 0.943, 'R': 0.883, 'O': 0.971, 'J': 0.884, 'B': 0.894, 'T': 0.939, ' ': 0.2}  # letter widths in the display font, in em
def banner(name, light):
    W, H = 1280, 740
    bg, tx, mu, pan, ln = ('#ffffff', '#0d2a33', '#4d666c', '#f3fbf9', '#bfe0da') if light else (BG, INK, '#b9aea9', '#0f232c', '#21424d')
    em, el = ('#c73a35', '#0b7a75') if light else (EM, EL)
    sky = '<linearGradient id="bsky" x1="0" y1="0" x2="0" y2="1">' + ('<stop stop-color="#fff"/><stop offset=".55" stop-color="#d9f3f0"/><stop offset="1" stop-color="#ffd3b0"/>' if light else '<stop stop-color="#07202b"/><stop offset=".5" stop-color="#145261"/><stop offset=".8" stop-color="#d9826b"/><stop offset="1" stop-color="#ffc07f"/>') + '</linearGradient>'
    rock, home, win = ('#5f9ea0', '#2f6f78', '#fff1c9') if light else ('#0c3440', '#0a2630', '#ffd27a')
    cl = '#ffffff' if light else '#ffd9c2'
    lines = ''.join(f'<path d="M{990+math.cos(a)*250:.0f} {340+math.sin(a)*250:.0f}L{990+math.cos(a)*900:.0f} {340+math.sin(a)*900:.0f}" stroke="{em}" stroke-width="{2+i%3}" opacity=".13"/>' for i, a in enumerate(k * 2 * math.pi / 40 for k in range(40)))
    scene = f"""<rect width="{W}" height="{H}" fill="url(#bsky)"/><g class="pulse" style="animation-duration:3s">{lines}</g><circle cx="990" cy="340" r="232" fill="{EM}" opacity=".12" class="pulse"/><circle cx="990" cy="340" r="196" fill="url(#moon)"/>

{island(4,1090,560,.95,rock,home,win,7)}{island(9,672,590,.8,rock,home,win,9)}{cloud(560,650,2.6,cl,.55,-26)}{cloud(930,656,2.3,cl,.6,30)}{cloud(1100,684,1.7,cl,.7,-20)}
<rect width="860" height="{H}" fill="url(#bshade)"/>"""
    char = f"""<g clip-path="url(#form)"><g><animateTransform attributeName="transform" type="translate" values="0 0;0 -12;0 0" dur="5s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".4 0 .6 1;.4 0 .6 1"/>{pic('hero-glow.png',724,-30,568,'class="pulse"',798)}{pic('hero.png',778,24,460,'',690)}{embers(1270,600,16,['#fff0b8','#ffc65c',EM],8,720)}</g></g>{scroll(806,150,.9,-18,6)}{scroll(1222,470,.8,16,7)}{scroll(738,540,.7,12,5)}
<rect x="700" width="560" height="4" y="620" fill="{el}" opacity="0"><animate attributeName="y" values="130;620;620" keyTimes="0;.4;1" dur="6s" fill="freeze"/><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.38;.42;1" dur="6s" fill="freeze"/></rect>"""
    x = 54; nm = ''
    for i, c in enumerate('SAROJ BATA'):
        if c != ' ': nm += f'<g class="pop" style="animation-delay:{.9+i*.09:.2f}s">{T(round(x,1),170,c,82,"url(#flow)","d")}</g>'
        x += GLYPH[c] * 82
    typed = lambda i, x, y, h, w, t0, t1, D: f'<clipPath id="{i}"><rect x="{x}" y="{y}" width="{w}" height="{h}"><animate attributeName="width" values="0;0;{w};{w}" keyTimes="0;{t0/D:.4f};{t1/D:.4f};1" dur="{D}s" fill="freeze"/></rect></clipPath>'
    defs = sky + f'<linearGradient id="bshade"><stop stop-color="{bg}" stop-opacity=".96"/><stop offset=".7" stop-color="{bg}" stop-opacity=".88"/><stop offset="1" stop-color="{bg}" stop-opacity="0"/></linearGradient><clipPath id="round"><rect width="{W}" height="{H}" rx="28"/></clipPath><clipPath id="form"><rect x="640" y="0" width="640" height="740"><animate attributeName="height" values="130;620;740" keyTimes="0;.96;1" dur="2.5s" fill="freeze"/></rect></clipPath>'
    defs += f'<linearGradient id="scan" x1="0" y1="0" x2="0" y2="1"><stop stop-color="{el}" stop-opacity="0"/><stop offset="1" stop-color="{el}" stop-opacity=".22"/></linearGradient>' + typed('t0', 90, 30, 60, 400, .1, 1, 10) + typed('tq', 70, 236, 60, 600, 1.8, 3.4, 10)
    roles = ['Frontend & Full-Stack Developer', 'Next.js and React shinobi', 'Building maps and e-signatures', 'Available for freelance missions']
    rl = ''
    for i, r in enumerate(roles):
        a = i / 4; w = len(r) * 14.4 + 36; k = f'0;{a:.3f};{a+.07:.3f};{a+.225:.3f};{a+.249:.3f};1'
        defs += f'<clipPath id="r{i}"><rect x="50" y="180" width="{w if i==0 else 0:.0f}" height="60"><animate attributeName="width" values="0;0;{w:.0f};{w:.0f};0;0" keyTimes="{k}" dur="16s" repeatCount="indefinite"/></rect></clipPath>'
        rl += f'<g clip-path="url(#r{i})">{T(56,216,"> "+r,24,em)}</g>'
    pills = [('Next.js', 'nextdotjs'), ('React', 'react'), ('TypeScript', 'typescript'), ('Node.js', 'nodedotjs'), ('Prisma', 'prisma')]
    px, ps = 56, ''
    for i, (l, ic) in enumerate(pills):
        w = 50 + len(l) * 10.3; ps += f'<g class="up" style="animation-delay:{2+i*.12:.2f}s"><rect x="{px:.0f}" y="312" width="{w:.0f}" height="38" rx="19" fill="{pan}" stroke="{em}" stroke-opacity=".6"/>{icon(ic,round(px)+13,322,18,em)}{T(round(px)+38,337,l,17,tx)}</g>'; px += w + 9
    ab = ''.join(f'<g class="up" style="animation-delay:{2.4+i*.15:.2f}s"><path d="M58 {380+i*28}L68 {374+i*28}L64 {387+i*28}Z" fill="{CR}"/>{T(80,387+i*28,t,18,tx)}</g>' for i, t in enumerate(('Beyond pixels. Beyond code.', 'Latest missions: TrekAtlas and SignFlow', 'Training: advanced TypeScript, Docker, local LLMs')))
    sb = f'<g class="up" style="animation-delay:2.9s"><rect x="56" y="462" width="600" height="68" rx="14" fill="{pan}" stroke="{ln}"/>' + ''.join(T(80+i*148, 494, str(v), 25, em, 'd') + T(80+i*148, 517, l, 14, mu) for i, (v, l) in enumerate(((REPOS, 'public repos'), (NLANG, 'languages'), (SINCE, 'since'), (FOLLOWERS, 'followers')))) + '</g>'
    code = [[('const ', CR), ('buildDreams', em), (' = () => (', tx)], [('  <Shinobi', el), (' weapon', em), ('="dawn brush"', tx)], [('    focus', em), ('={["design", "code"]}', tx)], [('    onBug', em), ('={() => trainHarder()}', tx)], [('  />', el)], [(');', tx)]]
    cc = f'<rect x="56" y="546" width="600" height="170" rx="14" fill="{pan}" stroke="{ln}"/>' + ''.join(f'<circle cx="{612+i*13}" cy="564" r="4" fill="{c}"/>' for i, c in enumerate((CR, '#ffb347', '#3fb27f')))
    for i, l in enumerate(code):
        y = 578 + i * 24; defs += typed(f'c{i}', 70, y - 26, 44, 560, 3.2 + i * .5, 3.7 + i * .5, 12)
        cc += f'<g clip-path="url(#c{i})">{T(76,y,str(i+1),16,mu)}<text x="104" y="{y}" class="m" font-size="17" xml:space="preserve">' + ''.join(f'<tspan fill="{c}">{esc(t)}</tspan>' for t, c in l) + '</text></g>'
    neon = f'<g transform="translate(84 0)"><animate attributeName="opacity" values="0;0;1;.2;1;.4;1;1" keyTimes="0;.3;.32;.35;.38;.41;.44;1" dur="8s" fill="freeze"/><rect x="846" y="652" width="312" height="70" rx="14" fill="#0b0a0d" fill-opacity=".85" stroke="{EL}" stroke-width="3"/><rect x="840" y="646" width="324" height="82" rx="18" fill="none" stroke="{EL}" stroke-width="6" opacity=".25" class="pulse"/>{T(1002,682,"KEEP CODING",23,"#ffb347","d",MID)}{T(1002,710,"KEEP GROWING",23,EL,"d",MID)}</g>'
    body = f"""<g clip-path="url(#round)">{scene}{char}{embers(W,H,34,[EM,'#ffb347',CR],5,300)}{neon}
{T(56,68,'$',20,CR)}<g clip-path="url(#t0)">{T(90,68,'cat ninja-scroll.md',20,tx)}</g><rect x="322" y="50" width="11" height="22" fill="{em}" class="blink"/>{T(652,68,'MR.BATA',18,mu,'d',END)}
{nm}{rl}<rect x="56" y="242" width="600" height="50" rx="10" fill="{pan}" stroke="{ln}"/><rect x="56" y="242" width="5" height="50" fill="{CR}"/><g clip-path="url(#tq)">{T(78,274,'"Every bug is a rival that makes you stronger."',19,tx)}</g>
{ps}{ab}{sb}{cc}<g><animateTransform attributeName="transform" type="translate" values="0 -90;0 760" dur="3.5s" repeatCount="indefinite"/><rect y="-90" width="{W}" height="80" fill="url(#scan)"/><rect y="-11" width="{W}" height="2" fill="{el}" opacity=".6"/></g></g>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="28" fill="none" stroke="url(#ramp)" stroke-width="2" stroke-opacity=".8"/>"""
    svg(name, W, H, 'Saroj Bata, also known as MR.Bata: Frontend and Full-Stack Developer', body, defs)

# ---- story arcs ----
def arcs():
    P = [('初', 'ARC I', '2022-23', 'First Ink', 'C, Java, HTML, CSS'), ('試', 'ARC II', '2024', 'Trial Gates', 'MERN full stack'), ('旅', 'ARC III', '2025', 'Long Road', 'Next.js, TypeScript'), ('戦', 'ARC IV', '2026', 'Summit Duel', 'TrekAtlas, SignFlow')]
    fig = lambda x, y, w: f'<g><animateTransform attributeName="transform" type="translate" values="0 0;0 -5;0 0" dur="4s" repeatCount="indefinite"/><use href="#hm" transform="translate({x} {y}) scale({w/300})"/></g>'
    R, HM, W = '#0c3440', '#0a2630', '#ffd27a'
    extra = [
        f'<circle cx="160" cy="104" r="26" fill="url(#moon)"/>{cloud(20,84,.5,"#fff",.4,14)}{houses(3,240,-6,212,HM,W,.9)}' + fig(40, 60, 178),
        f'<circle cx="104" cy="150" r="66" fill="url(#moon)" opacity=".7" class="pulse"/><path d="M22 240V100H4V80Q104 96 203 80V100H185V240H163V118H44V240Z" fill="{CR}"/><path d="M44 134H163V146H44Z" fill="{CR}"/>' + fig(44, 62, 176),
        f'<circle cx="150" cy="116" r="40" fill="url(#moon)"/>{cliffs(5,206,50,"#1d5f6b",0,212,54,240)}<path d="M120 170Q150 190 104 206T60 240H200Q176 216 146 204T132 170Z" fill="#ffd9a8" opacity=".8"/>' + fig(24, 60, 178),
        f'<path d="M-10 240L70 118L96 146L140 76L220 240Z" fill="{R}"/><path d="M140 76L118 111L132 106L142 118L152 104L160 117Z" fill="#fff"/>{cloud(110,196,.7,"#fff",.7,-16)}{cloud(-20,206,.7,"#fff",.6,16)}' + fig(34, 60, 178)]
    b = card(0, 0, 900, 350) + T(24, 38, 'STORY ARCS', 20, INK, 'd') + T(876, 38, 'the training never stops', 13, MUT, 'm', END); defs = pic('hero-small.png',0,0,200,'id="hm"',300) + '<clipPath id="pn"><rect width="207" height="184" y="56" rx="14"/></clipPath>'
    for i, (k, arc, yr, nm, sk) in enumerate(P):
        x = 24 + i * 215
        b += f'<g transform="translate({x} 0)"><g clip-path="url(#pn)"><rect y="56" width="207" height="184" fill="url(#dusk)"/>{extra[i]}{embers(207,240,7,[EM,"#ffb347"],i+1)}<path d="M-60 56H-10L-60 240H-110Z" fill="#fff" opacity=".14"><animateTransform attributeName="transform" type="translate" values="0;0;340;340" keyTimes="0;{i*.2+.01};{i*.2+.15};1" dur="7s" repeatCount="indefinite"/></path></g><rect y="56" width="207" height="184" rx="14" fill="none" stroke="{EM}" stroke-opacity=".5"/><rect x="10" y="66" width="32" height="32" rx="7" fill="{CR}"/>{T(26,90,k,21,"#fff","d",MID)}{T(2,266,arc,14,EM)}{T(205,266,yr,14,MUT,"m",END)}{T(2,294,nm,18,INK,"d")}{T(2,318,sk,14,"#c9dadb")}</g>'
    svg('arcs.svg', 900, 350, 'Story arcs: First Ink, Trial Gates, Long Road and Summit Duel, 2022 to 2026', b, defs)

# ---- lanyard ----
def lanyard():
    r = random.Random(7); x = 0; bars = ''
    while x < 110:
        w = r.choice((1.5, 2.5, 4)); bars += f'<rect x="{66+x}" y="452" width="{w}" height="30" fill="{INK}"/>'; x += w + r.choice((1.5, 3))
    b = card(0, 0, 400, 540) + f"""<g clip-path="url(#left)"><g style="animation:drop 1s cubic-bezier(.2,.9,.3,1.15) both"><g>
<animateTransform attributeName="transform" type="rotate" values="6 200 -40;-4.500 200 -40;3 200 -40;-1.800 200 -40;1.200 200 -40;-1.200 200 -40;1.200 200 -40" keyTimes="0;.1;.2;.3;.4;.7;1" dur="12s" repeatCount="1" fill="freeze" calcMode="spline" keySplines="{';'.join(['.4 0 .6 1']*6)}"/>
<animateTransform attributeName="transform" type="rotate" values="1.200 200 -40;-1.200 200 -40;1.200 200 -40" begin="12s" dur="6s" repeatCount="indefinite" calcMode="spline" keyTimes="0;.5;1" keySplines=".4 0 .6 1;.4 0 .6 1"/>
<rect x="184" y="-80" width="32" height="172" fill="{CR}"/><path d="M188 -80V92M212 -80V92" stroke="#ffb347" stroke-width="1.5"/><text transform="translate(206 84) rotate(-90)" class="d" font-size="15" fill="#fff">MR.BATA</text>
<rect x="188" y="90" width="24" height="16" rx="4" fill="#cfc7c4"/><rect x="194" y="102" width="12" height="20" rx="5" fill="none" stroke="#cfc7c4" stroke-width="4"/>
<g clip-path="url(#idc)"><rect x="50" y="114" width="300" height="392" rx="20" fill="{PANEL}"/><rect x="50" y="114" width="300" height="50" fill="url(#moon)"/>{T(68,147,'NINJA REGISTRY',19,'#07202b','d')}{T(332,148,'風',24,'#07202b','d',END)}</g>
<circle cx="200" cy="260" r="80" fill="url(#dusk)"/><circle cx="200" cy="262" r="58" fill="url(#moon)" opacity=".8"/><g clip-path="url(#av)">{pic('hero-face.png',116,176,168)}</g>
<circle cx="200" cy="260" r="81" fill="none" stroke="{EM}" stroke-opacity=".35" stroke-width="5"/><circle cx="200" cy="260" r="81" fill="none" stroke="#ffb347" stroke-width="5" stroke-linecap="round" pathLength="100" stroke-dasharray="22 78"><animate attributeName="stroke-dashoffset" values="100;0" dur="3s" repeatCount="indefinite"/></circle>
{T(200,378,'SAROJ BATA',27,INK,'d',MID)}{T(200,402,'Frontend & Full-Stack Dev',15,EM,'m',MID)}{T(200,424,'@mrbata-dev',14,MUT,'m',MID)}{bars}{T(334,464,'element: dawn',13,'#c9dadb','m',END)}{T(334,482,'est. 2022',13,MUT,'m',END)}
<g clip-path="url(#idc)"><path d="M-80 114H-10L-90 506H-160Z" fill="url(#ramp)" opacity=".28"><animateTransform attributeName="transform" type="translate" values="0;560;560" keyTimes="0;.35;1" dur="5s" repeatCount="indefinite"/></path></g><rect x="51" y="115" width="298" height="390" rx="20" fill="none" stroke="url(#ramp)" stroke-width="2"/></g></g></g>"""
    svg('lanyard.svg', 400, 540, 'Ninja registry badge: Saroj Bata, Frontend and Full-Stack Developer', b, '<clipPath id="left"><rect width="400" height="540" rx="20"/></clipPath><clipPath id="idc"><rect x="50" y="114" width="300" height="392" rx="20"/></clipPath><clipPath id="av"><circle cx="200" cy="260" r="78"/></clipPath>', '@keyframes drop{from{transform:translateY(-560px)}}')

# ---- stat cards ----
def stats():
    pc = round((LANGS[0][1] + LANGS[2][1]) / WITH_LANG * 100); C = 2 * math.pi * 50
    b = card(0, 0, 480, 260) + T(24, 40, 'SHINOBI STATS', 19, INK, 'd') + T(456, 40, 'Dec 2026', 13, MUT, 'm', END)
    for i, (k, l, v) in enumerate((('書', 'Public repos', REPOS), ('力', 'Contributions, last year', CONTRIB), ('友', 'Followers', FOLLOWERS), ('星', 'Stars earned', STARS), ('年', 'On GitHub since', SINCE))):
        y = 78 + i * 36; b += f'<g class="up" style="animation-delay:{.2+i*.12:.2f}s">{T(24,y+2,k,18,EM,"d")}{T(52,y,l,14.5,"#c9dadb")}{T(318,y+1,str(v),17,INK,"d",END)}</g>'
    b += f'<g transform="translate(400 140)"><circle r="50" fill="none" stroke="#fff" stroke-opacity=".1" stroke-width="10"/><circle r="50" fill="none" stroke="url(#moon)" stroke-width="10" stroke-linecap="round" transform="rotate(-90)" stroke-dasharray="{C*pc/100:.1f} {C:.1f}"><animate attributeName="stroke-dasharray" values="0 {C:.1f};{C*pc/100:.1f} {C:.1f}" dur="1.6s" fill="freeze"/></circle>{T(0,9,f"{pc}%",25,INK,"d",MID)}{T(0,78,"JS + TS repos",13,MUT,"m",MID)}</g>'
    svg('stats.svg', 480, 260, f'{REPOS} public repos, {CONTRIB} contributions in the last year, {FOLLOWERS} followers, on GitHub since {SINCE}', b)
def langs():
    b = card(0, 0, 480, 260) + T(24, 40, 'TECHNIQUE SCROLLS', 19, INK, 'd') + T(24, 62, 'public repos by main language', 13, MUT)
    for i, (l, n, c) in enumerate(LANGS):
        y = 80 + i * 33; w = n / LANGS[0][1] * 270
        b += f'{T(24,y+16,l,14.5,"#c9dadb")}<rect class="grow" style="transform-origin:130px 0;animation-delay:{.2+i*.12:.2f}s" x="130" y="{y}" width="{w:.0f}" height="21" rx="5" fill="{c}"/>{T(round(140+w),y+16,str(n),15)}'
    svg('langs.svg', 480, 260, 'Repos by language: ' + ', '.join(f'{l} {n}' for l, n, _ in LANGS), b)
def trophies():
    b = card(0, 0, 900, 190); D = ''
    for i, (k, v, l, c) in enumerate((('巻', f'{REPOS}', 'scrolls (repos)', EM), ('語', f'{NLANG}', 'languages used', EL), ('修', f'{2026-SINCE} yrs', 'of training', '#ffb347'), ('星', f'{STARS}', 'first star', CR), ('友', f'{FOLLOWERS}', 'allies', '#9ad14b'))):
        x = 22 + i * 173; D += f'<clipPath id="tr{i}"><rect x="{x}" y="22" width="164" height="146" rx="14"/></clipPath>'
        b += f'<g class="pop" style="animation-delay:{.1+i*.14:.2f}s"><rect x="{x}" y="22" width="164" height="146" rx="14" fill="{PANEL}" stroke="{c}" stroke-opacity=".5"/><circle cx="{x+82}" cy="66" r="33" fill="{c}" opacity=".16" class="pulse"/><path d="M{x+82} 34L{x+108} 50V82L{x+82} 98L{x+56} 82V50Z" fill="none" stroke="{c}" stroke-width="2.5"/>{T(x+82,75,k,26,c,"d",MID)}{T(x+82,130,v,21,INK,"d",MID)}{T(x+82,152,l,13.5,MUT,"m",MID)}<g clip-path="url(#tr{i})"><path d="M{x-70} 22H{x-30}L{x-70} 168H{x-110}Z" fill="#fff" opacity=".13"><animateTransform attributeName="transform" type="translate" values="0;300;300" keyTimes="0;.25;1" dur="5s" begin="-{5-i*.3:.1f}s" repeatCount="indefinite"/></path></g></g>'
    svg('trophies.svg', 900, 190, f'Trophies: {REPOS} repos, {NLANG} languages, {2026-SINCE} years, {STARS} star, {FOLLOWERS} followers', b, D)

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
                    moons += f'<g transform="translate({q} 0)"><g><animateMotion dur="5s" repeatCount="indefinite" path="M0 0A35 35 0 0 1 {-2*q} 0A35 35 0 0 1 0 0"/><circle r="10" fill="#0f232c" stroke="{BR[m]}"/>{icon(m,-6,-6,12,BR[m])}</g></g>'
            s += f'<g transform="translate({cx+x:.1f} {cy+y:.1f})"><g><animateMotion dur="{dur}s" repeatCount="indefinite" path="{path}"/><circle r="{r}" fill="#0f232c" stroke="{BR[n]}" stroke-opacity=".7" stroke-width="1.4"/>{icon(n,-r*.55,-r*.55,r*1.1,BR[n])}{moons}</g></g>'
        return s
    b = card(0, 0, 900, 440) + f'<circle cx="{cx}" cy="{cy}" r="90" fill="url(#glow)" class="pulse"/>'
    b += orbit(178, 128, 0, ['react', 'mongodb', 'nestjs'], 34) + orbit(186, 84, 62, ['nextdotjs', 'prisma', 'git'], 27) + orbit(186, 84, -62, ['nodedotjs', 'python', 'postgresql'], 30)
    b += f'<circle cx="{cx}" cy="{cy}" r="33" fill="{BG}" stroke="url(#flow)" stroke-width="3"/>{T(cx,cy+13,"技",36,"url(#ramp)","d","text-anchor=\"middle\"")}'
    b += T(470, 52, 'TECHNIQUES', 22, INK, 'd') + T(470, 74, 'four elements, one shinobi', 13, MUT)
    groups = [('火 Fire / Frontend', EM, [('nextdotjs','Next.js'),('react','React'),('typescript','TypeScript'),('javascript','JavaScript'),('tailwindcss','Tailwind')]), ('雷 Lightning / Backend', EL, [('nodedotjs','Node.js'),('express','Express'),('nestjs','NestJS')]), ('水 Water / Data', '#5cb8ff', [('mongodb','MongoDB'),('mysql','MySQL'),('postgresql','PostgreSQL'),('prisma','Prisma')]), ('風 Wind / Tools', '#9ad14b', [('git','Git'),('docker','Docker (learning)'),('python','Python')])]
    y, k = 104, 0
    for g, gc, items in groups:
        b += T(470, y, g, 13, gc, 'd'); x = 470; y += 10
        for n, l in items:
            w = 40 + len(l) * 7.9
            if x + w > 876: x = 470; y += 38
            b += f'<rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="9" fill="#0f232c" stroke="#fff" stroke-opacity=".12"/><rect x="{x:.0f}" y="{y}" width="{w:.0f}" height="30" rx="9" fill="none" stroke="{BR[n]}" stroke-width="1.6" opacity="0"><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;{k/16+.001:.3f};{k/16+.03:.3f};{k/16+.1 if k<14 else .99:.3f};1" dur="9s" repeatCount="indefinite"/></rect>{icon(n,round(x)+10,y+7.5,15,BR[n])}{T(round(x)+31,y+20,l,13)}'
            x += w + 8; k += 1
        y += 58
    svg('stack.svg', 900, 440, 'Tech stack: Next.js, React, TypeScript, JavaScript, Tailwind, Node.js, Express, NestJS, MongoDB, MySQL, PostgreSQL, Prisma, Git, Python', b, f'<radialGradient id="glow"><stop stop-color="{EM}" stop-opacity=".6"/><stop offset="1" stop-color="{EM}" stop-opacity="0"/></radialGradient>')

banner('banner.svg', False); banner('banner-light.svg', True); arcs(); lanyard(); stats(); langs(); trophies(); stack()
