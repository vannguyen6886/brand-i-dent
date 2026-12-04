"""Bộ vân nền I-Dent – 4 phương án. Mỗi hàm trả SVG (W×H) cho nền 'dark' (xanh thương hiệu) hoặc 'light' (trắng)."""
import math, random, sys, os
GOLD = '<linearGradient id="gd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#DFAA23"/><stop offset="0.5" stop-color="#FBF08D"/><stop offset="1" stop-color="#DFAA23"/></linearGradient>'
def bg(W, H, theme):
    if theme == 'dark':
        return ('<linearGradient id="bgd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0B72C2"/><stop offset="0.55" stop-color="#025899"/><stop offset="1" stop-color="#024C88"/></linearGradient>',
                f'<rect width="{W}" height="{H}" fill="url(#bgd)"/>')
    return ('', f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
def ink(theme): return '#FFFFFF' if theme == 'dark' else '#025899'
def wrap(W, H, theme, defs, body):
    d, rect = bg(W, H, theme)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">'
            f'<defs>{GOLD}{d}{defs}</defs>{rect}{body}</svg>')

# ---------- PA1: VÂN CHUẨN XÁC – vòng đo chính xác (precision dial) ----------
def p1(W, H, theme, cx=None, cy=None, k=None):
    portrait = H > W * 1.1
    k = k or min(W, H) / 1080 * (1.15 if portrait else 1)
    if cx is None: cx = W * (.62 if portrait else .70)
    if cy is None: cy = H * (.30 if portrait else .52)
    c = ink(theme); a = 1 if theme == 'dark' else .75
    s = ''
    s += f'<line x1="0" y1="{cy:.0f}" x2="{W}" y2="{cy:.0f}" stroke="{c}" stroke-opacity="{.10*a:.2f}" stroke-width="1"/>'
    s += f'<line x1="{cx:.0f}" y1="0" x2="{cx:.0f}" y2="{H}" stroke="{c}" stroke-opacity="{.10*a:.2f}" stroke-width="1"/>'
    R = [70, 130, 205, 290, 385, 490, 610, 745]
    for i, r in enumerate(R):
        r *= k; o = (.55 - i * .055) * a
        if i == 2:
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="none" stroke="{c}" stroke-opacity="{o*.5:.2f}" stroke-width="1"/>'
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r - 9*k:.1f}" fill="none" stroke="{c}" stroke-opacity="{o:.2f}" stroke-width="{14*k:.1f}" pathLength="360" stroke-dasharray="0.35 2.65"/>'
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r - 9*k:.1f}" fill="none" stroke="{c}" stroke-opacity="{o:.2f}" stroke-width="{26*k:.1f}" pathLength="360" stroke-dasharray="0.6 29.4"/>'
        elif i == 4:
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="none" stroke="{c}" stroke-opacity="{o:.2f}" stroke-width="1.2" stroke-dasharray="{2*k:.1f} {7*k:.1f}"/>'
        else:
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="none" stroke="{c}" stroke-opacity="{o:.2f}" stroke-width="{1.4 if i < 4 else 1.1}"/>'
    # cung vàng trên vòng 4 + điểm vàng
    r = R[3] * k; t0, t1 = math.radians(-70), math.radians(8)
    x0, y0, x1, y1 = cx + r*math.cos(t0), cy + r*math.sin(t0), cx + r*math.cos(t1), cy + r*math.sin(t1)
    s += f'<path d="M{x0:.1f} {y0:.1f} A{r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="url(#gd)" stroke-width="{4*k:.1f}" stroke-linecap="round"/>'
    s += f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{18*k:.1f}" fill="#FBF08D" fill-opacity=".18"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="{7*k:.1f}" fill="url(#gd)"/>'
    # lõi
    s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{6*k:.1f}" fill="{c}" fill-opacity="{.9*a:.2f}"/>'
    # dấu + định vị
    for fx, fy in ((.10, .14), (.93, .12), (.88, .90)):
        x, y, m = W*fx, H*fy, 9*min(W, H)/1080
        s += f'<path d="M{x-m:.0f} {y:.0f} H{x+m:.0f} M{x:.0f} {y-m:.0f} V{y+m:.0f}" stroke="{c}" stroke-opacity="{.35*a:.2f}" stroke-width="1.5"/>'
    return s

# ---------- PA2: ĐƯỜNG CONG I-DENT – chùm đường cong mảnh (signature curve) ----------
def p2(W, H, theme, n=30):
    c = ink(theme); a = 1 if theme == 'dark' else .8
    defs = (f'<linearGradient id="fl" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{c}" stop-opacity="0"/>'
            f'<stop offset="0.45" stop-color="{c}" stop-opacity="{.75*a:.2f}"/><stop offset="1" stop-color="{c}" stop-opacity="{.15*a:.2f}"/></linearGradient>'
            '<linearGradient id="fg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#DFAA23" stop-opacity="0"/><stop offset="0.5" stop-color="#FBF08D"/><stop offset="1" stop-color="#DFAA23" stop-opacity=".3"/></linearGradient>')
    s = ''
    gap = H * .016
    for i in range(n):
        y0 = H * .98 + i * gap * .2; ym = H * .62 + i * gap; y1 = H * .02 + i * gap * 1.6
        d = f'M{W*.18:.0f} {y0:.0f} C{W*.42:.0f} {ym + H*.18:.0f} {W*.66:.0f} {ym:.0f} {W*1.04:.0f} {y1:.0f}'
        gold = (i == 11)
        op = .25 + .75 * math.sin(math.pi * (i + .5) / n)
        s += f'<path d="{d}" fill="none" stroke="url(#{"fg" if gold else "fl"})" stroke-opacity="{1 if gold else op:.2f}" stroke-width="{2.6 if gold else 1.2}"/>'
    return defs, s

# ---------- PA3: KHUNG I-D – viền chữ D lồng nhau + vạch vàng chữ I ----------
def p3(W, H, theme, C=None, cy=None, k=None, n=10):
    k = k or H / 1080; C = W * .80 if C is None else C; cy = H * .5 if cy is None else cy
    c = ink(theme); a = 1 if theme == 'dark' else .8
    s = ''
    a0, r0, rc0, g = 130*k, 96*k, 24*k, 46*k
    for i in range(n):
        A, r, rc = a0 + i*g, r0 + i*g, rc0 + i*g; xl = C - A
        o = (.62 - i * .055) * a
        fill = f' fill="{c}" fill-opacity="{.08*a:.2f}"' if i == 0 else ' fill="none"'
        dash = f' stroke-dasharray="{2*k:.1f} {7*k:.1f}"' if i == 5 else ''
        s += (f'<path d="M{xl+rc:.1f} {cy-r:.1f} H{C:.1f} A{r:.1f} {r:.1f} 0 0 1 {C:.1f} {cy+r:.1f} H{xl+rc:.1f} '
              f'A{rc:.1f} {rc:.1f} 0 0 1 {xl:.1f} {cy+r-rc:.1f} V{cy-r+rc:.1f} A{rc:.1f} {rc:.1f} 0 0 1 {xl+rc:.1f} {cy-r:.1f} Z"{fill} '
              f'stroke="{c}" stroke-opacity="{max(o,.06):.2f}" stroke-width="1.4"{dash}/>')
    x = C - a0 - g/2
    s += f'<rect x="{x-7*k:.1f}" y="{cy-r0:.1f}" width="{14*k:.1f}" height="{2*r0:.1f}" rx="{7*k:.1f}" fill="url(#gd)"/>'
    return s

# ---------- PA4: LƯỚI KẾT TINH – lưới tam giác low-poly (scan mesh / CAD) ----------
def p4(W, H, theme, seed=7):
    rnd = random.Random(seed); c = ink(theme); a = 1 if theme == 'dark' else .8
    cols, rows = 11, 7; x0 = W * .38
    pts = {}
    for j in range(rows + 1):
        for i in range(cols + 1):
            x = x0 + (W * 1.05 - x0) * i / cols + rnd.uniform(-.35, .35) * (W*.7/cols)
            y = -H*.04 + H * 1.08 * j / rows + rnd.uniform(-.35, .35) * (H/rows)
            pts[i, j] = (x, y)
    def op(x): return max(0, min(1, (x - x0) / (W - x0))) ** 1.2
    s = ''
    for j in range(rows):
        for i in range(cols):
            p, q, r_, t = pts[i, j], pts[i+1, j], pts[i, j+1], pts[i+1, j+1]
            for tri in ((p, q, t), (p, t, r_)):
                cxm = sum(v[0] for v in tri) / 3; o = op(cxm)
                f = rnd.random()
                fill = f'{c}" fill-opacity="{(.09 if f > .88 else 0)*o*a:.3f}'
                s += (f'<path d="M{tri[0][0]:.0f} {tri[0][1]:.0f} L{tri[1][0]:.0f} {tri[1][1]:.0f} L{tri[2][0]:.0f} {tri[2][1]:.0f} Z" '
                      f'fill="{fill}" stroke="{c}" stroke-opacity="{.34*o*a:.3f}" stroke-width="1"/>')
    golds = [(7, 2), (9, 5)]
    for (i, j), (x, y) in pts.items():
        o = op(x)
        if (i, j) in golds:
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{H*.022:.1f}" fill="#FBF08D" fill-opacity=".16"/><circle cx="{x:.0f}" cy="{y:.0f}" r="{H*.0075:.1f}" fill="url(#gd)"/>'
        elif o > .05:
            s += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{H*.0028:.1f}" fill="{c}" fill-opacity="{.7*o*a:.2f}"/>'
    return s

def make(pa, W, H, theme):
    if pa == 1: return wrap(W, H, theme, '', p1(W, H, theme))
    if pa == 2:
        d, b = p2(W, H, theme); return wrap(W, H, theme, d, b)
    if pa == 3: return wrap(W, H, theme, '', p3(W, H, theme))
    return wrap(W, H, theme, '', p4(W, H, theme))

if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    for pa in (1, 2, 3, 4):
        for th in ('dark', 'light'):
            svg = make(pa, 1600, 900, th)
            open(f'{out}/pa{pa}-{th}.svg', 'w').write(svg)
            print(pa, th, len(svg))
