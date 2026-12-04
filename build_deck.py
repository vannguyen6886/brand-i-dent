#!/usr/bin/env python3
"""Dựng deck I-Dent (Slides artifact) từ file spec JSON.   v2

    python3 build_deck.py spec.json OUT_DIR

OUT_DIR có project/deck.json, project/deck.css, project/slides/*.html.
Logo: upload logo vàng (nền xanh) bằng upload_asset rồi điền url vào spec ("logo_gold"). Logo nhiều màu không dùng trong slide.
Mục lục và thanh tiến độ ở slide chuyển phần TỰ SINH từ các slide type "section".
Eyebrow ("02 · LỘ TRÌNH") của slide nội dung TỰ SINH từ slide "section" gần nhất phía trước.
Loại slide: cover, agenda, section, stats, statement, timeline, cards, compare, bars, table, split, closing, thanks.
"""
import json, sys, os, re, html, shutil, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
NBH = '‑'

def esc(s):
    s = str(s).replace('I-Dent', 'I' + NBH + 'Dent').replace('I-DENT', 'I' + NBH + 'DENT')
    s = html.escape(s, quote=False)
    s = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', s)
    s = re.sub(r'\[\[(.+?)\]\]', r'<span>\1</span>', s)
    return s

class Ctx: pass

def logo_d(c):
    src = f' src="{c.gold}"' if c.gold else ''
    return f'<img class="logo-d"{src} alt="Nha khoa I{NBH}Dent" width="220" height="130">'
def notes(sl): return f'<aside>{esc(sl["notes"])}</aside>' if sl.get('notes') else ''
def foot(c, dark=False):
    return f'<p class="foot">{esc(c.foot)}</p><p class="pg"></p>'

import math
import math
# ---------- Vân I-Dent v3.2: "I" + các viền chữ "D" lồng nhau (tĩnh, nét mảnh). KHÔNG dùng biểu tượng răng. ----------
# ---------- Vân chính I-Dent (đã duyệt 03/12/2026): PA1 "Vòng Chuẩn Xác" ----------
# Vòng đồng tâm nét mảnh; vòng 3 có thang vạch như mặt đồng hồ đo; 1 cung vàng trên vòng 4 kết thúc bằng điểm sáng.
RADII = [70, 130, 205, 290, 385, 490, 610, 745]
def precision(cx, cy, k=1.0, color='#FFFFFF', a=1.0, arc=(-70, 8), gold=True, core=True, hline=None, vline=True, n=8):
    """hline: (x0, x1) để giới hạn đường chuẩn ngang (tránh chạy qua chữ); None = không vẽ."""
    s = ''
    if hline:
        s += f'<line x1="{hline[0]}" y1="{cy:.0f}" x2="{hline[1]}" y2="{cy:.0f}" stroke="{color}" stroke-opacity="{.10*a:.2f}" stroke-width="1"/>'
    if vline:
        s += f'<line x1="{cx:.0f}" y1="0" x2="{cx:.0f}" y2="1080" stroke="{color}" stroke-opacity="{.10*a:.2f}" stroke-width="1"/>'
    for i, r in enumerate(RADII[:n]):
        r *= k; o = (.55 - i * .055) * a
        if i == 2:
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="none" stroke="{color}" stroke-opacity="{o*.5:.2f}" stroke-width="1"/>'
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r - 9*k:.1f}" fill="none" stroke="{color}" stroke-opacity="{o:.2f}" stroke-width="{14*k:.1f}" pathLength="360" stroke-dasharray="0.35 2.65"/>'
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r - 9*k:.1f}" fill="none" stroke="{color}" stroke-opacity="{o:.2f}" stroke-width="{26*k:.1f}" pathLength="360" stroke-dasharray="0.6 29.4"/>'
        elif i == 4:
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="none" stroke="{color}" stroke-opacity="{o:.2f}" stroke-width="1.2" stroke-dasharray="{2*k:.1f} {7*k:.1f}"/>'
        else:
            s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{r:.1f}" fill="none" stroke="{color}" stroke-opacity="{o:.2f}" stroke-width="{1.4 if i < 4 else 1.1}"/>'
    if gold:
        r = RADII[3] * k; t0, t1 = math.radians(arc[0]), math.radians(arc[1])
        x0, y0, x1, y1 = cx + r*math.cos(t0), cy + r*math.sin(t0), cx + r*math.cos(t1), cy + r*math.sin(t1)
        s += f'<path d="M{x0:.1f} {y0:.1f} A{r:.1f} {r:.1f} 0 0 1 {x1:.1f} {y1:.1f}" fill="none" stroke="url(#gg)" stroke-width="{max(2.5, 4*k):.1f}" stroke-linecap="round"/>'
        s += f'<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{18*k:.1f}" fill="#FBF08D" fill-opacity=".18"/><circle cx="{x1:.1f}" cy="{y1:.1f}" r="{max(4, 7*k):.1f}" fill="url(#gg)"/>'
    if core:
        s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="{max(3, 6*k):.1f}" fill="{color}" fill-opacity="{.9*a:.2f}"/>'
    return s

def marks(pts, color='#FFFFFF', a=1.0, m=9):
    return ''.join(f'<path d="M{x-m} {y} H{x+m} M{x} {y-m} V{y+m}" stroke="{color}" stroke-opacity="{.35*a:.2f}" stroke-width="1.5"/>' for x, y in pts)

def dot_grid(x, y, cols, rows, step=30, color='#FFFFFF', op=.30, r=1.8, fade=True):
    s = ''
    for gx in range(cols):
        for gy in range(rows):
            o = op * (1 - gx / cols * .8) if fade else op
            s += f'<circle cx="{x - gx*step}" cy="{y + gy*step}" r="{r}" fill="{color}" fill-opacity="{o:.2f}"/>'
    return s

DEFS = ('<defs><radialGradient id="g1"><stop offset="0" stop-color="#5CC2FF" stop-opacity="0.32"/><stop offset="1" stop-color="#5CC2FF" stop-opacity="0"/></radialGradient>'
        '<linearGradient id="gg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FBF08D"/><stop offset="1" stop-color="#DFAA23"/></linearGradient></defs>')
def _svg(inner, w=1920, h=1080, cls='bg'):
    return f'<svg class="{cls}" viewBox="0 0 {w} {h}" width="{w}" height="{h}" xmlns="http://www.w3.org/2000/svg">{DEFS}{inner}</svg>'

def chip_icon():
    """Chip phần: viên tròn xanh, 2 vòng trắng mảnh + cung vàng (thu nhỏ của vân Vòng Chuẩn Xác)."""
    return ('<svg class="chip-ic" viewBox="0 0 40 40" width="40" height="40" xmlns="http://www.w3.org/2000/svg">' + DEFS +
            '<circle cx="20" cy="20" r="20" fill="#025899"/><circle cx="20" cy="20" r="6" fill="none" stroke="#FFFFFF" stroke-opacity=".8" stroke-width="1.6"/>'
            '<circle cx="20" cy="20" r="12" fill="none" stroke="#FFFFFF" stroke-opacity=".45" stroke-width="1.4"/>'
            '<path d="M24.1 8.7 A12 12 0 0 1 31.9 21.7" fill="none" stroke="url(#gg)" stroke-width="2.6" stroke-linecap="round"/>'
            '<circle cx="20" cy="20" r="1.8" fill="#FFFFFF"/></svg>')

def bg_dark(kind='section'):
    if kind == 'cover':
        inner = ('<ellipse cx="1500" cy="540" rx="640" ry="520" fill="url(#g1)"/>'
                 + precision(1500, 540, 1.0, hline=(1040, 1920)) + marks([(1060, 150), (1840, 130), (1780, 960)]))
    elif kind == 'thanks':
        inner = ('<ellipse cx="1540" cy="540" rx="560" ry="460" fill="url(#g1)"/>'
                 + precision(1540, 540, .85, hline=(1100, 1920), n=7) + marks([(1840, 150), (1180, 930)]))
    elif kind == 'closing':
        inner = ('<ellipse cx="1800" cy="120" rx="640" ry="420" fill="url(#g1)"/>'
                 + precision(1850, 20, .8, a=.55, gold=False, core=False, vline=False, n=6))
    else:
        inner = ('<ellipse cx="1760" cy="200" rx="700" ry="520" fill="url(#g1)"/>'
                 + precision(1800, 130, 1.0, arc=(115, 175), vline=False, n=7) + marks([(1120, 120), (1840, 900)]))
    return _svg(inner)

def bg_light():
    """Nền sáng: chỉ lưới chấm mờ góc trên phải (dành trọn diện tích cho nội dung)."""
    return _svg(dot_grid(1860, 48, 12, 4, color='#1E88D8', op=.22))

def _panel():
    inner = ('<rect width="720" height="1080" fill="url(#pb)"/><ellipse cx="620" cy="150" rx="500" ry="400" fill="url(#g1)"/>'
             + precision(600, 150, .8, arc=(100, 170), vline=False, n=7) + marks([(90, 120), (640, 980)]))
    return ('<svg class="panel" viewBox="0 0 720 1080" width="720" height="1080" xmlns="http://www.w3.org/2000/svg">'
            + DEFS.replace('</defs>', '<linearGradient id="pb" x1="0" y1="0" x2="0.6" y2="1"><stop offset="0" stop-color="#0B72C2"/><stop offset="0.55" stop-color="#025899"/><stop offset="1" stop-color="#024C88"/></linearGradient></defs>')
            + inner + '</svg>')

def content(c, sl, inner, cls=''):
    return (f'<section id="{sl["id"]}" class="{cls}" data-transition="{sl.get("transition","fade")}">\n{bg_light()}\n'
            f'<div class="head"><div class="chip">{chip_icon()}<p>{esc(c.eyebrow(sl))}</p></div>'
            f'<h2>{esc(sl["title"])}</h2></div>\n<div class="body">\n{inner}\n</div>\n{foot(c)}\n{notes(sl)}\n</section>')

def b_cover(c, sl):
    tags = ''.join(f'<p class="tag">{esc(p)}</p>' for p in sl.get('pills', []))
    meta = f'<p class="meta">{esc(sl["meta"])}</p>' if sl.get('meta') else ''
    return (f'<section id="{sl["id"]}" class="dark" data-transition="push">\n{bg_dark('cover')}\n{logo_d(c)}\n'
            f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center"><div class="col">'
            f'<div class="eyebrow rise" style="--i:0"><div class="ln"></div><p>{esc(sl.get("eyebrow",""))}</p></div>'
            f'<h1 class="cover-title rise" style="--i:1">{esc(sl["title"])}</h1><p class="cover-sub rise" style="--i:2">{esc(sl.get("subtitle",""))}</p>'
            f'<div class="tags rise" style="--i:3">{tags}</div></div></div>\n{meta}<div class="grad"></div>\n{notes(sl)}\n</section>')

def b_agenda(c, sl):
    rows = ''
    for i, s in enumerate(c.sections):
        rows += (f'<div class="rule rise" style="--i:{i}"><p class="rule-n">{i+1:02d}</p><div class="rule-x"><p class="rule-t">{esc(s["title"])}</p>'
                 f'<p class="rule-d">{esc(s.get("subtitle",""))}</p></div><p class="rule-p">Trang {s["page"]}</p></div>')
    return (f'<section id="{sl["id"]}" class="split" data-transition="push">\n{_panel()}\n'
            f'<p class="panel-tag">{esc(sl.get("tag","MỤC LỤC"))}</p><p class="panel-title">{esc(sl.get("title","Nội dung chương trình"))}</p>'
            f'<p class="panel-sub">{esc(sl.get("subtitle",""))}</p>\n<div class="rules">{rows}</div>\n{foot(c)}\n{notes(sl)}\n</section>')

def b_section(c, sl):
    n = sl['_sec']; tr = ''
    for i, s in enumerate(c.sections, 1):
        on = ' on' if i == n else ''
        tr += f'<div class="trk-i{on}"><div class="trk-dot"></div><p class="trk-n">{i:02d}</p><p class="trk-t">{esc(s["title"])}</p></div>'
    return (f'<section id="{sl["id"]}" class="dark" data-transition="push">\n{bg_dark('section')}\n'
            f'<div class="sec-wrap"><div><p class="sec-num rise" style="--i:0">{n:02d}</p><h1 class="sec-title rise" style="--i:1">{esc(sl["title"])}</h1>'
            f'<p class="sec-sub rise" style="--i:2">{esc(sl.get("subtitle",""))}</p></div><div class="trk rise" style="--i:3">{tr}</div></div>\n'
            f'{foot(c, True)}<div class="grad"></div>\n{notes(sl)}\n</section>')

def b_stats(c, sl):
    cols = ''
    for i, it in enumerate(sl['items']):
        cols += (f'<div class="stat rise" style="--i:{i}"><p class="stat-num">{esc(it["number"])}</p>'
                 f'<p class="stat-unit">{esc(it.get("unit",""))}</p><p class="stat-text">{esc(it.get("text",""))}</p></div>')
    src = f'<p class="src">{esc(sl["source"])}</p>' if sl.get('source') else ''
    return content(c, sl, f'<div class="stats">{cols}</div>{src}')

def b_statement(c, sl):
    sub = f'<p class="state-sub">{esc(sl["subtitle"])}</p>' if sl.get('subtitle') else ''
    return (f'<section id="{sl["id"]}" class="tint" data-transition="fade">\n{bg_light()}\n'
            f'<div class="chip">{chip_icon()}<p>{esc(c.eyebrow(sl))}</p></div>\n'
            f'<div class="body"><p class="statement fade">{esc(sl["statement"])}</p>{sub}</div>\n{foot(c)}\n{notes(sl)}\n</section>')

def b_timeline(c, sl):
    items = sl['items']; n = len(items); w = (1664 + 28) // n; top = row = ''
    for i, it in enumerate(items):
        line = '<div class="tl-line"></div>' if i < n - 1 else ''
        top += f'<div class="tl-col" style="width:{w}px"><div class="node"><p>{i+1}</p></div>{line}</div>'
        row += (f'<div class="tl-item rise" style="--i:{i}"><p class="tl-k">{esc(it.get("k",""))}</p><p class="tl-date">{esc(it.get("date",""))}</p>'
                f'<p class="tl-title">{esc(it["title"])}</p><p class="tl-text">{esc(it.get("text",""))}</p></div>')
    return content(c, sl, f'<div class="tl"><div class="tl-top">{top}</div><div class="tl-row">{row}</div></div>')

def b_cards(c, sl):
    cards = ''
    for i, it in enumerate(sl['items']):
        icon = f'<div class="icon"><x-icon name="{it.get("icon","Star")}" style="width:48px;height:48px;color:#FFFFFF"></x-icon></div>'
        cards += f'<div class="card rise" style="--i:{i}">{icon}<h3>{esc(it["title"])}</h3><p>{esc(it.get("text",""))}</p></div>'
    return content(c, sl, f'<div class="cards">{cards}</div>', 'tint')

ARROW = ('<svg class="cmp-arrow" viewBox="0 0 144 96" width="144" height="96" xmlns="http://www.w3.org/2000/svg">'
         '<defs><linearGradient id="ar" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#BFD6EA"/><stop offset="1" stop-color="#1E88D8"/></linearGradient></defs>'
         '<path d="M22 48 H112 M90 26 L114 48 L90 70" fill="none" stroke="url(#ar)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
def b_compare(c, sl):
    def col(side, d, icon, color):
        rows = ''.join(f'<div class="cmp-row"><x-icon name="{icon}" style="width:44px;height:44px;color:{color}"></x-icon><p>{esc(t)}</p></div>' for t in d['items'])
        return f'<div class="cmp-col {side} rise" style="--i:{0 if side=="l" else 2}"><p class="cmp-h">{esc(d["title"].upper())}</p>{rows}</div>'
    return content(c, sl, f'<div class="cmp">{col("l", sl["left"], "Warning", "#9AA8B6")}<div class="rise" style="--i:1">{ARROW}</div>{col("r", sl["right"], "CheckCircle", "#FBF08D")}</div>')

def b_bars(c, sl):
    mx = max(float(i['value']) for i in sl['items']); rows = ''
    for k, it in enumerate(sl['items']):
        w = max(24, int(900 * float(it['value']) / mx)); hl = ' hl' if it.get('hl') else ''
        rows += (f'<div class="bar-r rise" style="--i:{k}"><p class="bar-l">{esc(it["label"])}</p><div class="bar-t"><div class="bar-f{hl}" style="width:{w}px"></div></div>'
                 f'<p class="bar-v">{esc(it.get("display", it["value"]))}</p></div>')
    src = f'<p class="src">{esc(sl["source"])}</p>' if sl.get('source') else ''
    return content(c, sl, f'<div class="bars">{rows}</div>{src}')

def b_table(c, sl):
    n = len(sl['header']); ws = sl.get('widths') or [100 / n] * n
    px = [round(1662 * w / 100) for w in ws]
    def row(vals, cls, key):
        return f'<div class="gr{cls}">' + ''.join(
            f'<p class="gc{" k" if key and j == 0 else ""}" style="width:{px[j]}px">{esc(v)}</p>' for j, v in enumerate(vals)) + '</div>'
    rows = row([h.upper() for h in sl['header']], ' h', False) + ''.join(row(r, '', True) for r in sl['rows'])
    return content(c, sl, f'<div class="grid rise" style="--i:0">{rows}</div>')

def b_split(c, sl):
    rows = ''
    for i, it in enumerate(sl['items']):
        rows += (f'<div class="rule rise" style="--i:{i}"><p class="rule-n">{i+1:02d}</p><div class="rule-x"><p class="rule-t">{esc(it["title"])}</p>'
                 f'<p class="rule-d">{esc(it.get("text",""))}</p></div></div>')
    return (f'<section id="{sl["id"]}" class="split" data-transition="fade">\n{_panel()}\n'
            f'<p class="panel-tag">{esc(c.eyebrow(sl))}</p><p class="panel-title">{esc(sl["title"])}</p>'
            f'<p class="panel-sub">{esc(sl.get("subtitle",""))}</p>\n<div class="rules">{rows}</div>\n{foot(c)}\n{notes(sl)}\n</section>')

def b_closing(c, sl):
    rows = ''
    for i, it in enumerate(sl['items']):
        rows += (f'<div class="cl-row rise" style="--i:{i}"><p class="cl-n">{i+1:02d}</p><p class="cl-t">{esc(it["title"])}</p>'
                 f'<p class="cl-d">{esc(it.get("text",""))}</p></div>')
    return (f'<section id="{sl["id"]}" class="dark lg" data-transition="fade">\n{bg_dark('closing')}\n{logo_d(c)}\n'
            f'<h2 class="cl-title">{esc(sl["title"])}</h2>\n<div class="cl-rows">{rows}</div>\n{foot(c, True)}<div class="grad"></div>\n{notes(sl)}\n</section>')

def b_thanks(c, sl):
    ct = ''.join(f'<p><b>{esc(k)}</b>  {esc(v)}</p>' for k, v in sl.get('contact', []))
    return (f'<section id="{sl["id"]}" class="dark" data-transition="fade">\n{bg_dark('thanks')}\n{logo_d(c)}\n'
            f'<div style="flex:1;display:flex;flex-direction:column;justify-content:center"><div class="col">'
            f'<h1 class="thx rise" style="--i:0">{esc(sl.get("title","Xin cảm ơn"))}</h1><p class="thx-sub rise" style="--i:1">{esc(sl.get("subtitle",""))}</p>'
            f'<div class="ct rise" style="--i:2">{ct}</div></div></div>\n<div class="grad"></div>\n{notes(sl)}\n</section>')

B = dict(cover=b_cover, agenda=b_agenda, section=b_section, stats=b_stats, statement=b_statement, timeline=b_timeline,
         cards=b_cards, compare=b_compare, bars=b_bars, table=b_table, split=b_split, closing=b_closing, thanks=b_thanks)

def main():
    spec = json.load(open(sys.argv[1], encoding='utf8')); out = sys.argv[2]
    c = Ctx(); c.gold = spec.get('logo_gold', ''); c.foot = spec.get('footer', 'Nha khoa I-Dent  |  Tài liệu nội bộ')
    slides = spec['slides']
    for n, sl in enumerate(slides, 1):
        sl.setdefault('id', f's{n}-{sl["type"]}'); sl['_page'] = n
    c.sections = []
    for sl in slides:
        if sl['type'] == 'section':
            c.sections.append(dict(title=sl['title'], subtitle=sl.get('subtitle', ''), page=sl['_page'], id=sl['id']))
            sl['_sec'] = len(c.sections)
    def eyebrow(sl):
        k = sl.get('_cur')
        return f'{k[0]:02d}  ·  {k[1].upper()}' if k else sl.get('tag', '')
    c.eyebrow = eyebrow
    sd = os.path.join(out, 'project', 'slides'); os.makedirs(sd, exist_ok=True)
    for f in os.listdir(sd): os.remove(os.path.join(sd, f))
    cur = None
    for sl in slides:
        if sl['type'] == 'section': cur = (sl['_sec'], sl['title'])
        elif cur: sl['_cur'] = cur
        open(os.path.join(sd, sl['id'] + '.html'), 'w', encoding='utf8').write(B[sl['type']](c, sl))
    shutil.copy(os.path.join(HERE, 'deck.css'), os.path.join(out, 'project', 'deck.css'))
    order = [s['id'] for s in slides]
    secs = {f's{i}': {'description': s['subtitle'] or s['title'], 'start': s['id']} for i, s in enumerate(c.sections, 1)}
    if secs: secs = {'s0': {'description': 'Mở đầu và mục lục', 'start': order[0]}, **secs}
    deck = {"v": 5, "createdOnFiles": {"v": 1, "at": datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')},
            "lists": "css", "format": {"v": 1, "shared": ["project/deck.css"]}, "title": spec['title'], "order": order,
            "sections": secs or {"s1": {"description": spec['title'], "start": order[0]}},
            "faces": {"inter": {"family": "Inter", "href": "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap"}},
            "designSystems": []}
    json.dump(deck, open(os.path.join(out, 'project', 'deck.json'), 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('slides:', len(order), '->', out)

if __name__ == '__main__': main()
