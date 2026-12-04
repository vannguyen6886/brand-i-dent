#!/usr/bin/env python3
"""Áp chuẩn trình bày Nha khoa I-Dent cho một file Word có sẵn.

    python3 apply_brand_docx.py input.docx output.docx --title "TÊN TÀI LIỆU" \
        [--footer "Tài liệu nội bộ – Không phát hành ra bên ngoài"] [--cover] [--keep-size] [--no-embed]

Làm gì:
  - Khổ A4, lề chuẩn; co giãn độ rộng bảng theo vùng chữ mới (trừ khi --keep-size)
  - Header mới: logo nhiều màu bên trái, tên tài liệu bên phải, dải gradient vàng đồng
  - Footer mới: "Nha khoa I-Dent | <footer>" bên trái, "Trang X / Y" bên phải
  - --cover: trang đầu không có header/footer (dùng khi trang 1 là bìa)
  - "I-Dent"/"I-DENT" dùng gạch nối không ngắt dòng
  - Mọi dòng bảng không bị cắt ngang trang (cantSplit)
  - Heading 1-4, Title màu #025899; font mặc định Inter; theme accent theo thương hiệu
  - Nhúng font Inter (TrueType, obfuscated theo ECMA-376) trừ khi --no-embed
Không làm: không đổi nội dung chữ, không dựng bìa/khối nhấn (xem references/format-word.md).
"""
import argparse, os, re, shutil, tempfile, uuid, zipfile
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
ASSETS = SKILL / 'assets'
EMU = 635
A4_W, A4_H = 11906, 16838
MAR = dict(top=1247, right=992, bottom=1134, left=992, header=454, footer=454)
TEXT_W = A4_W - MAR['left'] - MAR['right']  # 9922
XMLDECL = "<?xml version='1.0' encoding='UTF-8' standalone='yes'?>\n"
NS = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
      'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
      'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
      'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
      'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')
REL_IMG = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'
REL_HDR = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/header'
REL_FTR = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer'
REL_FONT = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/font'
CT_HDR = 'application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml'
CT_FTR = 'application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml'
_docpr = [9000]


def pic(rid, cx, cy, name):
    _docpr[0] += 1
    return (f'<w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{_docpr[0]}" name="{name} {_docpr[0]}"/><wp:cNvGraphicFramePr/>'
            '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            f'<pic:pic><pic:nvPicPr><pic:cNvPr id="0" name="{name}.png"/><pic:cNvPicPr/></pic:nvPicPr>'
            f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic>'
            '</wp:inline></w:drawing>')


NB = re.compile(r'(?<=\bI)-(?=Dent|DENT)')


def nobreak(xml):
    def fix(m):
        txt = m.group(2)
        if not NB.search(txt):
            return m.group(0)
        return '<w:noBreakHyphen/>'.join(f'<w:t xml:space="preserve">{p}</w:t>' for p in NB.split(txt))
    return re.sub(r'<w:t((?: [^>]*)?)>([^<]*)</w:t>', fix, xml)


def nb_text(s):
    """Text for a header/footer run, with I-Dent kept together."""
    return '<w:noBreakHyphen/>'.join(f'<w:t xml:space="preserve">{p}</w:t>' for p in NB.split(s))


def rpr(color, size, bold=False, extra=''):
    return ('<w:rPr><w:rFonts w:ascii="Inter" w:hAnsi="Inter" w:eastAsia="Inter" w:cs="Inter"/>'
            + ('<w:b/>' if bold else '') + f'<w:color w:val="{color}"/>{extra}<w:sz w:val="{size}"/><w:szCs w:val="{size}"/></w:rPr>')


def add_rel(rels, rid, typ, target):
    return rels.replace('</Relationships>', f'<Relationship Id="{rid}" Type="{typ}" Target="{target}"/></Relationships>')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('input'); ap.add_argument('output')
    ap.add_argument('--title', required=True, help='Tên tài liệu hiển thị ở header (nên viết hoa)')
    ap.add_argument('--footer', default='Tài liệu nội bộ – Không phát hành ra bên ngoài')
    ap.add_argument('--cover', action='store_true', help='Trang đầu là bìa: không header/footer')
    ap.add_argument('--keep-size', action='store_true', help='Giữ khổ giấy và lề gốc')
    ap.add_argument('--no-embed', action='store_true', help='Không nhúng font Inter')
    a = ap.parse_args()

    tmp = Path(tempfile.mkdtemp())
    with zipfile.ZipFile(a.input) as z:
        for n in z.namelist():  # extract without following links (untrusted input)
            dest = (tmp / n).resolve()
            if not str(dest).startswith(str(tmp.resolve())):
                continue
            if n.endswith('/'):
                dest.mkdir(parents=True, exist_ok=True); continue
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(z.read(n))
    W = tmp / 'word'
    (W / 'media').mkdir(exist_ok=True)
    (W / '_rels').mkdir(exist_ok=True)
    shutil.copy(ASSETS / 'logo' / 'logo-i-dent-nhieu-mau-cat-sat.png', W / 'media' / 'ident_logo_color.png')
    shutil.copy(ASSETS / 'gold-gradient.png', W / 'media' / 'ident_gold_gradient.png')

    doc = (W / 'document.xml').read_text(encoding='utf8')
    rels_p = W / '_rels' / 'document.xml.rels'
    rels = rels_p.read_text(encoding='utf8')
    report = []

    # 1) page size + table scaling
    if not a.keep_size:
        m = re.search(r'<w:pgSz w:w="(\d+)"[^>]*/>', doc); mm = re.search(r'<w:pgMar ([^>]*)/>', doc)
        old_w = TEXT_W
        if m and mm:
            g = dict(re.findall(r'w:(\w+)="(\d+)"', mm.group(1)))
            old_w = int(m.group(1)) - int(g.get('left', 1440)) - int(g.get('right', 1440))
        scale = TEXT_W / old_w if old_w > 0 else 1
        if abs(scale - 1) > 0.01:
            sc = lambda v: str(round(int(v) * scale))
            doc = re.sub(r'(<w:gridCol w:w=")(\d+)(")', lambda x: x.group(1) + sc(x.group(2)) + x.group(3), doc)
            doc = re.sub(r'(<w:tcW w:type="dxa" w:w=")(\d+)(")|(<w:tcW w:w=")(\d+)(" w:type="dxa")',
                         lambda x: (x.group(1) + sc(x.group(2)) + x.group(3)) if x.group(1) else (x.group(4) + sc(x.group(5)) + x.group(6)), doc)
            doc = re.sub(r'(<w:tblW w:type="dxa" w:w=")(\d+)(")|(<w:tblW w:w=")(\d+)(" w:type="dxa")',
                         lambda x: (x.group(1) + sc(x.group(2)) + x.group(3)) if x.group(1) else (x.group(4) + sc(x.group(5)) + x.group(6)), doc)
            report.append(f'Co giãn bảng ×{scale:.3f} theo vùng chữ A4')
        doc = re.sub(r'<w:pgSz [^>]*/>', f'<w:pgSz w:w="{A4_W}" w:h="{A4_H}"/>', doc)
        doc = re.sub(r'<w:pgMar [^>]*/>', '<w:pgMar w:top="{top}" w:right="{right}" w:bottom="{bottom}" w:left="{left}" '
                     'w:header="{header}" w:footer="{footer}" w:gutter="0"/>'.format(**MAR), doc)
        report.append('Khổ A4, lề chuẩn')

    # 2) header/footer parts
    rels = add_rel(rels, 'rIdIDentHdr', REL_HDR, 'header_ident.xml')
    rels = add_rel(rels, 'rIdIDentFtr', REL_FTR, 'footer_ident.xml')
    tabs = ('<w:tabs><w:tab w:val="clear" w:pos="4680"/><w:tab w:val="clear" w:pos="9360"/>'
            f'<w:tab w:val="right" w:pos="{TEXT_W}"/></w:tabs>')
    lw = 792000                       # logo rộng 22 mm = cỡ tối thiểu (visual.md)
    lh = round(lw * 1184 / 2004)      # ~13 mm cao
    title_rpr = rpr('025899', 15, True, '<w:spacing w:val="10"/><w:position w:val="14"/>')
    hdr = (XMLDECL + f'<w:hdr {NS}>'
           f'<w:p><w:pPr><w:pStyle w:val="Header"/>{tabs}<w:spacing w:after="80"/></w:pPr>'
           f'<w:r>{pic("rIdLogo", lw, lh, "ident_logo")}</w:r><w:r><w:tab/></w:r>'
           f'<w:r>{title_rpr}{nb_text(a.title.upper())}</w:r></w:p>'
           '<w:p><w:pPr><w:pStyle w:val="Header"/><w:spacing w:before="0" w:after="0" w:line="28" w:lineRule="exact"/></w:pPr>'
           f'<w:r>{pic("rIdGold", TEXT_W * EMU, 28 * EMU, "ident_gold")}</w:r></w:p></w:hdr>')
    (W / 'header_ident.xml').write_text(hdr, encoding='utf8')
    (W / '_rels' / 'header_ident.xml.rels').write_text(
        XMLDECL + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
        f'<Relationship Id="rIdLogo" Type="{REL_IMG}" Target="media/ident_logo_color.png"/>'
        f'<Relationship Id="rIdGold" Type="{REL_IMG}" Target="media/ident_gold_gradient.png"/></Relationships>', encoding='utf8')
    grey, blue = rpr('6B7785', 15), rpr('025899', 15, True)
    left = f'<w:r>{blue}{nb_text("Nha khoa I-Dent")}</w:r>'
    if a.footer:
        left += f'<w:r>{grey}{nb_text("  |  " + a.footer)}</w:r>'
    ftr = (XMLDECL + f'<w:ftr {NS}><w:p><w:pPr><w:pStyle w:val="Footer"/>'
           f'<w:pBdr><w:top w:val="single" w:sz="4" w:space="6" w:color="D5DCE3"/></w:pBdr>{tabs}</w:pPr>{left}'
           f'<w:r>{grey}<w:tab/><w:t xml:space="preserve">Trang </w:t></w:r>'
           f'<w:fldSimple w:instr=" PAGE "><w:r>{blue}<w:t>1</w:t></w:r></w:fldSimple>'
           f'<w:r>{grey}<w:t xml:space="preserve"> / </w:t></w:r>'
           f'<w:fldSimple w:instr=" NUMPAGES "><w:r>{grey}<w:t>1</w:t></w:r></w:fldSimple></w:p></w:ftr>')
    (W / 'footer_ident.xml').write_text(ftr, encoding='utf8')
    if a.cover:
        (W / 'header_ident_first.xml').write_text(XMLDECL + f'<w:hdr {NS}><w:p><w:pPr><w:pStyle w:val="Header"/></w:pPr></w:p></w:hdr>', encoding='utf8')
        (W / 'footer_ident_first.xml').write_text(XMLDECL + f'<w:ftr {NS}><w:p><w:pPr><w:pStyle w:val="Footer"/></w:pPr></w:p></w:ftr>', encoding='utf8')
        rels = add_rel(rels, 'rIdIDentHdr1', REL_HDR, 'header_ident_first.xml')
        rels = add_rel(rels, 'rIdIDentFtr1', REL_FTR, 'footer_ident_first.xml')

    sect_i = [0]
    def fix_sect(m):
        s = m.group(0)
        s = re.sub(r'<w:(header|footer)Reference [^>]*/>', '', s)
        refs = '<w:headerReference w:type="default" r:id="rIdIDentHdr"/><w:footerReference w:type="default" r:id="rIdIDentFtr"/>'
        if a.cover and sect_i[0] == 0:
            refs += '<w:headerReference w:type="first" r:id="rIdIDentHdr1"/><w:footerReference w:type="first" r:id="rIdIDentFtr1"/>'
            if '<w:titlePg/>' not in s:
                s = re.sub(r'(<w:textDirection|<w:bidi|<w:rtlGutter|<w:docGrid|</w:sectPr>)', r'<w:titlePg/>\1', s, count=1)
        else:
            s = s.replace('<w:titlePg/>', '')
        sect_i[0] += 1
        return re.sub(r'(<w:sectPr[^>]*>)', r'\1' + refs, s, count=1)
    doc = re.sub(r'<w:sectPr\b[^>]*>.*?</w:sectPr>', fix_sect, doc, flags=re.S)
    report.append(f'Header/footer mới cho {sect_i[0]} section' + (' (trang bìa để trống)' if a.cover else ''))

    # 3) I-Dent + cantSplit
    n0 = len(re.findall(r'I-(?:Dent|DENT)', doc))
    doc = nobreak(doc)
    n1 = len(re.findall(r'I-(?:Dent|DENT)', doc))
    report.append(f'"I-Dent" không ngắt dòng: {n0 - n1} chỗ' + (f' (còn {n1} chỗ bị tách run, cần sửa tay)' if n1 else ''))
    doc = re.sub(r'<w:tr>(?!<w:trPr>)', '<w:tr><w:trPr><w:cantSplit/></w:trPr>', doc)
    doc = re.sub(r'(<w:tr [^>]*>)(?!<w:trPr>)', r'\1<w:trPr><w:cantSplit/></w:trPr>', doc)
    doc = re.sub(r'<w:trPr>(?!<w:cantSplit/>)', '<w:trPr><w:cantSplit/>', doc)
    doc = doc.replace('<w:shd w:fill=', '<w:shd w:val="clear" w:color="auto" w:fill=')  # schema: val bắt buộc
    (W / 'document.xml').write_text(doc, encoding='utf8')
    rels = add_rel(rels, 'rIdIDentGold', REL_IMG, 'media/ident_gold_gradient.png')
    rels_p.write_text(rels, encoding='utf8')

    # 4) styles + theme
    sp = W / 'styles.xml'
    if sp.exists():
        s = sp.read_text(encoding='utf8')
        for sid in ['Heading1', 'Heading2', 'Heading3', 'Heading4', 'Title']:
            m = re.search(r'<w:style [^>]*w:styleId="' + sid + r'".*?</w:style>', s, re.S)
            if not m:
                continue
            blk = m.group(0)
            if '<w:color ' in blk:
                blk2 = re.sub(r'<w:color [^/]*/>', '<w:color w:val="025899"/>', blk)
            elif '<w:rPr>' in blk:
                blk2 = blk.replace('<w:rPr>', '<w:rPr><w:color w:val="025899"/>', 1)
            else:
                blk2 = blk.replace('</w:style>', '<w:rPr><w:color w:val="025899"/></w:rPr></w:style>')
            s = s.replace(blk, blk2)
        if re.search(r'<w:rPrDefault>\s*<w:rPr>', s):
            s = re.sub(r'(<w:rPrDefault>\s*<w:rPr>)(.*?)(</w:rPr>)',
                       lambda m: m.group(1) + '<w:rFonts w:ascii="Inter" w:hAnsi="Inter" w:eastAsia="Inter" w:cs="Inter"/>'
                       + re.sub(r'<w:rFonts [^>]*/>', '', m.group(2)) + m.group(3), s, count=1, flags=re.S)
        sp.write_text(s, encoding='utf8')
    tp = W / 'theme' / 'theme1.xml'
    if tp.exists():
        t = tp.read_text(encoding='utf8')
        t = re.sub(r'(<a:accent1>\s*<a:srgbClr val=")[0-9A-Fa-f]{6}', r'\g<1>025899', t)
        t = re.sub(r'(<a:accent2>\s*<a:srgbClr val=")[0-9A-Fa-f]{6}', r'\g<1>DFAA23', t)
        tp.write_text(t, encoding='utf8')
    report.append('Màu heading/theme, font mặc định Inter')

    # 5) content types
    cp = tmp / '[Content_Types].xml'
    ct = cp.read_text(encoding='utf8')
    if 'Extension="png"' not in ct:
        ct = ct.replace('</Types>', '<Default Extension="png" ContentType="image/png"/></Types>')
    parts = [('header_ident.xml', CT_HDR), ('footer_ident.xml', CT_FTR)]
    if a.cover:
        parts += [('header_ident_first.xml', CT_HDR), ('footer_ident_first.xml', CT_FTR)]
    for name, typ in parts:
        ct = ct.replace('</Types>', f'<Override PartName="/word/{name}" ContentType="{typ}"/></Types>')

    # 6) embed Inter
    if not a.no_embed:
        (W / 'fonts').mkdir(exist_ok=True)
        embeds, frels = [], []
        for i, (style, tag) in enumerate([('Regular', 'embedRegular'), ('Bold', 'embedBold'),
                                          ('Italic', 'embedItalic'), ('BoldItalic', 'embedBoldItalic')], 1):
            key = '{' + str(uuid.uuid4()).upper() + '}'
            kb = bytes.fromhex(key[1:-1].replace('-', ''))[::-1]
            data = bytearray((ASSETS / 'fonts' / f'Inter-{style}.ttf').read_bytes())
            for j in range(32):
                data[j] ^= kb[j % 16]
            (W / 'fonts' / f'ident_inter{i}.odttf').write_bytes(data)
            embeds.append(f'<w:{tag} r:id="rIdIF{i}" w:fontKey="{key}"/>')
            frels.append(f'<Relationship Id="rIdIF{i}" Type="{REL_FONT}" Target="fonts/ident_inter{i}.odttf"/>')
        fp = W / 'fontTable.xml'
        ft = fp.read_text(encoding='utf8')
        if 'xmlns:r=' not in ft[:2000]:
            ft = re.sub(r'<w:fonts ', '<w:fonts xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" ', ft, count=1)
        ft = re.sub(r'<w:font w:name="Inter">.*?</w:font>', '', ft, flags=re.S)
        ft = ft.replace('</w:fonts>', '<w:font w:name="Inter"><w:charset w:val="00"/><w:family w:val="swiss"/>'
                        '<w:pitch w:val="variable"/>' + ''.join(embeds) + '</w:font></w:fonts>')
        fp.write_text(ft, encoding='utf8')
        frp = W / '_rels' / 'fontTable.xml.rels'
        if frp.exists():
            fr = frp.read_text(encoding='utf8').replace('</Relationships>', ''.join(frels) + '</Relationships>')
        else:
            fr = XMLDECL + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + ''.join(frels) + '</Relationships>'
        frp.write_text(fr, encoding='utf8')
        stp = W / 'settings.xml'
        st = stp.read_text(encoding='utf8')
        st = re.sub(r'<w:zoom w:val="bestFit"/>', '<w:zoom w:val="bestFit" w:percent="100"/>', st)
        if '<w:embedTrueTypeFonts/>' not in st:
            if '<w:zoom' in st:
                st = re.sub(r'(<w:zoom[^>]*/>)', r'\1<w:embedTrueTypeFonts/>', st, count=1)
            else:
                st = re.sub(r'(<w:settings[^>]*>)', r'\1<w:embedTrueTypeFonts/>', st, count=1)
        stp.write_text(st, encoding='utf8')
        if 'Extension="odttf"' not in ct:
            ct = ct.replace('</Types>', '<Default Extension="odttf" ContentType="application/vnd.openxmlformats-officedocument.obfuscatedFont"/></Types>')
        report.append('Nhúng font Inter (4 kiểu)')
    cp.write_text(ct, encoding='utf8')

    # 7) zip (no directory entries)
    out = Path(a.output)
    if out.exists():
        out.unlink()
    with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(cp, '[Content_Types].xml')
        for root, _, files in os.walk(tmp):
            for f in files:
                p = Path(root) / f
                arc = str(p.relative_to(tmp))
                if arc != '[Content_Types].xml':
                    z.write(p, arc)
    shutil.rmtree(tmp, ignore_errors=True)
    print('Đã áp chuẩn I-Dent →', out)
    for r in report:
        print(' -', r)


if __name__ == '__main__':
    main()
