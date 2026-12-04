#!/usr/bin/env python3
"""Kiểm tra một sản phẩm theo bộ nhận diện Nha khoa I-Dent.

Cách dùng:
    python3 brand_check.py <file> [--mode noi-bo|doi-ngoai|quang-cao] [--json]

Hỗ trợ: .docx .pptx .xlsx .html .htm .md .txt

Báo cáo chia 3 nhóm:
  LỖI      : sai dữ kiện, sai hình thức bắt buộc -> sửa trong sản phẩm.
  CẢNH BÁO : tuyên bố rủi ro (từ tuyệt đối, cam kết kết quả) -> KHÔNG sửa tự động,
             đưa vào khối "Lưu ý tuyên bố" trong câu trả lời, không ghi vào sản phẩm.
  THÔNG TIN: màu/font ngoài bảng chuẩn, gợi ý.
Mã thoát 1 nếu có LỖI.
"""
import argparse, html, json, re, sys, zipfile
from collections import Counter
from pathlib import Path

NBH = '‑'  # non-breaking hyphen

PALETTE = {
    '025899', 'DFAA23', 'FBF08D', 'FFFFFF', '000000', 'E4F4FF', 'EAF6FF', '2B2B2B', '6B7785',
    'D5DCE3', 'BD0000', 'FF1F1F', 'A87C12', '1B8A7A', '7A8B99', '3A7DC0', 'C5CDD5', 'E6EBF0',
    '1F7A4D', 'E8F5EE', 'B7791F', 'FFF4D6', 'C62828', 'FDECEA', 'D6E6F0', '005897',
}
FONT_OK = {'inter', 'arial', 'symbol', 'wingdings', 'cambria math', '+mn-lt', '+mj-lt', '+mn-ea', '+mj-ea', '+mn-cs', '+mj-cs'}

# ---- lỗi dữ kiện (claims.md mục 2)
FACT_ERRORS = [
    (r'(hơn|trên)\s*15\+?\s*tiến\s*sĩ|15\+\s*tiến\s*sĩ', 'Sai dữ kiện đội ngũ', 'Hơn 15 bác sĩ, phần lớn là bác sĩ chuyên khoa'),
    (r'ISO\s*(của\s*)?(Vương quốc\s*)?Anh\b|UKAS\s*chứng nhận', 'Sai cách nói chứng nhận ISO', 'ISO 9001 do BSI – Vương quốc Anh chứng nhận'),
    (r'chính phủ (Mỹ|Hoa Kỳ)|AACI\s*chứng nhận\s*bác sĩ', 'Sai bản chất AACI', 'Kiểm định AACI (Hoa Kỳ) dành cho tổ chức nha khoa'),
    (r'đầu tiên\s*(tại Việt Nam\s*)?đạt\s*(chứng nhận\s*|kiểm định\s*)?(AACI|ISO)', 'Tách riêng tuyên bố "đầu tiên"', 'Nha khoa đầu tiên tại Việt Nam đồng thời đạt ISO 9001 và AACI'),
    (r'đối tác (chiến lược\s*)?duy nhất của (Straumann|Nobel|MIS|imes|Align)', 'Sai phạm vi "duy nhất"', 'Duy nhất tại Việt Nam ký kết đối tác chiến lược đồng thời với 5 thương hiệu (tính đến tháng 10/2026)'),
    (r'top\s*5\s*(nha khoa\s*)?(implant\s*)?(tốt nhất|uy tín)', 'Sai nguyên văn Top 5 Straumann®', 'Top 5 nha khoa tại Việt Nam về số lượng trụ Implant Straumann® được cấy ghép'),
    (r'(hơn|trên)\s*22[.,]?000\s*ca\s*(cấy ghép\s*)?implant(?!\s*và)', 'Số 22.000 gồm cả răng sứ', 'Hơn 22.000 ca cấy ghép Implant và răng sứ'),
]
VOICE_ERRORS = [
    (r'\bsales\b|gói bán|\bcombo\b', 'Từ ngữ không đúng giọng I-Dent', 'Tư vấn viên / kế hoạch điều trị'),
]
INTERNAL_NAMES = r'\b(Dentmark|I-?Tech\s*Lab|Metadent)\b'

# ---- tuyên bố rủi ro (chỉ cảnh báo, không sửa)
APPROVED = [
    r'đầu tiên tại Việt Nam\s*đồng thời đạt',
    r'duy nhất tại Việt Nam\s*ký kết đối tác chiến lược\s*đồng thời với\s*5',
]
MED_PROMISE = [r'không đau', r'100\s*%', r'tuyệt đối', r'không biến chứng', r'sai số bằng 0',
               r'tỷ lệ thành công vượt trội', r'cam kết thành công', r'thành công 100', r'vĩnh viễn']
SUPERLATIVE = [r'đầu tiên', r'duy nhất', r'số\s*1\b', r'số một', r'hàng đầu', r'dẫn đầu', r'tốt nhất',
               r'uy tín nhất', r'rẻ nhất', r'giỏi nhất', r'hiện đại nhất', r'lớn nhất', r'đẹp nhất',
               r'an toàn nhất', r'chuẩn nhất', r'cao cấp nhất', r'nhất Việt Nam', r'\bbest\b', r'\bfirst\b',
               r'\bonly\b', r'\bleading\b', r'\bno\.?\s*1\b', r'\bcheapest\b']


def _xml_text(xml):
    xml = xml.replace('<w:noBreakHyphen/>', NBH).replace('<w:tab/>', ' ')
    xml = re.sub(r'</w:p>|</a:p>|</si>|<w:br/>', '\n', xml)
    parts = re.findall(r'<(?:w:t|a:t|t)(?:\s[^>]*)?>([^<]*)</(?:w:t|a:t|t)>|(\n)', xml)
    return html.unescape(''.join(a or b for a, b in parts))


def extract(path):
    """Trả về (text, raw_xml_or_html, kind)."""
    ext = path.suffix.lower()
    if ext in ('.docx', '.pptx', '.xlsx'):
        z = zipfile.ZipFile(path)
        names = z.namelist()
        if ext == '.docx':
            parts = [n for n in names if re.match(r'word/(document|header\w*|footer\w*)\.xml$', n)]
        elif ext == '.pptx':
            parts = sorted([n for n in names if re.match(r'ppt/slides/slide\d+\.xml$', n)],
                           key=lambda s: int(re.findall(r'\d+', s)[0]))
        else:
            parts = [n for n in names if n in ('xl/sharedStrings.xml',) or re.match(r'xl/worksheets/sheet\d+\.xml$', n)]
        raw = {n: z.read(n).decode('utf8', 'ignore') for n in names if n.endswith('.xml')}
        text = '\n'.join(_xml_text(raw[n]) for n in parts if n in raw)
        return text, raw, ext
    data = path.read_text(encoding='utf8', errors='ignore')
    if ext in ('.html', '.htm'):
        body = re.sub(r'<(script|style)[^>]*>.*?</\1>', ' ', data, flags=re.S | re.I)
        body = re.sub(r'<br\s*/?>|</p>|</div>|</h\d>|</li>', '\n', body, flags=re.I)
        text = html.unescape(re.sub(r'<[^>]+>', ' ', body))
        return text, {'index.html': data}, ext
    return data, {}, ext


def context(text, m, w=40):
    s = text[max(0, m.start() - w):m.end() + w].replace('\n', ' ')
    return '…' + s.strip() + '…'


def check(path, mode):
    text, raw, kind = extract(path)
    errors, warns, infos = [], [], []
    low = text

    for pat, title, fix in FACT_ERRORS + VOICE_ERRORS:  # có thể báo nhầm khi văn bản đang trích dẫn quy tắc: đọc ngữ cảnh
        for m in re.finditer(pat, low, re.I):
            errors.append({'loai': title, 'tim_thay': context(text, m), 'sua_thanh': fix})

    # I-Dent ngắt dòng
    plain = list(re.finditer(r'\bI-(Dent|DENT)\b', text))
    if plain:
        if kind in ('.docx', '.pptx', '.html', '.htm'):
            errors.append({'loai': f'"I-Dent" dùng gạch nối thường ({len(plain)} chỗ), có thể bị ngắt dòng',
                           'tim_thay': context(text, plain[0]),
                           'sua_thanh': 'Word: <w:noBreakHyphen/> (scripts/apply_brand_docx.py tự sửa) · PPT: U+2011 · HTML: I&#8209;Dent'})
        else:
            infos.append(f'Có {len(plain)} chỗ "I-Dent" gạch nối thường; khi đưa vào Word/PPT/HTML cần đổi sang gạch nối không ngắt.')

    # nội bộ lộ ra ngoài
    if mode in ('doi-ngoai', 'quang-cao'):
        for m in re.finditer(INTERNAL_NAMES, text, re.I):
            errors.append({'loai': 'Tên đơn vị nội bộ trong nội dung đối ngoại', 'tim_thay': context(text, m),
                           'sua_thanh': 'Chỉ dùng "Nha khoa I-Dent"; labo gọi "Labo nha khoa I-Dent"'})
        for m in re.finditer(r'nha tặc', text, re.I):
            warns.append({'cum_tu': m.group(0), 'rui_ro': 'Bộ định vị: không dùng chữ "nha tặc" trên kênh quảng cáo, không hù dọa',
                          'tim_thay': context(text, m), 'phuong_an': 'Hướng dẫn khách tự kiểm tra giấy phép, chứng chỉ, nguồn gốc vật liệu'})
        for m in re.finditer(r'tuyên bố định vị|dùng nội bộ, không đăng', text, re.I):
            errors.append({'loai': 'Có thể lộ nội dung chỉ dùng nội bộ', 'tim_thay': context(text, m), 'sua_thanh': 'Bỏ khỏi bản đối ngoại'})

    # tuyên bố rủi ro
    approved_spans = [m.span() for p in APPROVED for m in re.finditer(p, text, re.I)]
    def in_approved(m):
        return any(a <= m.start() < b for a, b in approved_spans)

    def benign(m):
        before = text[max(0, m.start() - 12):m.start()].lower()
        after = text[m.end():m.end() + 12].lower()
        tok = m.group(0).lower()
        if tok.startswith('số') and re.search(r'(chỉ|mã|bước|phụ lục|bảng|hình|mục|phần|lần|năm)\s*$', before):
            return True          # "Chỉ số 1", "Bước số 1"...
        if '100' in tok and (before.rstrip().endswith(('≥', '>', '<', '=', '≤')) or re.match(r'\s*(đạt|mục tiêu|kế hoạch|kpi)', after)):
            return True          # ngưỡng KPI, không phải cam kết y khoa
        return False
    for p in MED_PROMISE:
        for m in re.finditer(p, text, re.I):
            if benign(m):
                continue
            warns.append({'cum_tu': m.group(0), 'muc': 'Cao – cam kết kết quả y khoa', 'tim_thay': context(text, m),
                          'phuong_an': '"An tâm trong từng bước điều trị" / mô tả quy trình, bằng chứng cụ thể'})
    for p in SUPERLATIVE:
        for m in re.finditer(p, text, re.I):
            if in_approved(m) or benign(m):
                continue
            warns.append({'cum_tu': m.group(0), 'muc': 'Trung bình – từ tuyệt đối cần tài liệu chứng minh (TT 12/2026)',
                          'tim_thay': context(text, m), 'phuong_an': 'Dùng câu chuẩn trong claims.md (đầu tiên đồng thời ISO×AACI / Top 5 Straumann® / duy nhất đồng thời 5 đối tác)'})
    for m in re.finditer(APPROVED[1], text, re.I):
        if not re.search(r'tính đến tháng\s*10/2026', text[m.start():m.end() + 250], re.I):
            warns.append({'cum_tu': 'duy nhất … 5 thương hiệu', 'muc': 'Thiếu mốc thời gian',
                          'tim_thay': context(text, m), 'phuong_an': 'Thêm "tính đến tháng 10/2026"'})
    if approved_spans:
        infos.append(f'Có {len(approved_spans)} câu chuẩn đã duyệt ("đầu tiên … đồng thời", "duy nhất … đồng thời với 5"). Quảng cáo cần hồ sơ chứng minh theo TT 12/2026.')

    # thông tin bắt buộc khi quảng cáo
    if mode == 'quang-cao':
        need = {'Số giấy phép hoạt động': r'GPHĐ|giấy phép hoạt động',
                'Địa chỉ cơ sở': r'Nguyễn Hữu Cảnh|Hùng Vương|Cityland|Đường số 3',
                'Thời gian hoạt động': r'\b8[:h]00\b|giờ làm việc|thời gian hoạt động',
                'Phạm vi chuyên môn': r'phạm vi (hoạt động )?chuyên môn'}
        miss = [k for k, p in need.items() if not re.search(p, text, re.I)]
        if miss:
            warns.append({'cum_tu': 'Thiếu thông tin bắt buộc', 'muc': 'Pháp lý – NĐ 342/2025 Điều 9',
                          'tim_thay': ', '.join(miss), 'phuong_an': 'Chèn khối thông tin bắt buộc (claims.md mục 3, business-info.md)'})

    # chỗ trống chưa điền
    ph = sorted(set(re.findall(r'\[[^\]\n]{2,60}\]', text)))
    if ph:
        infos.append('Còn chỗ trống cần điền trước khi phát hành: ' + ', '.join(ph[:10]))

    # màu & font
    colors, fonts = Counter(), Counter()
    scan = {n: x for n, x in raw.items()
            if re.match(r'(word/(document|header\d*|footer\d*|header_ident\w*|footer_ident\w*)\.xml|ppt/slides/slide\d+\.xml|xl/(styles|worksheets/sheet\d+)\.xml|index\.html)$', n)}
    for name, x in scan.items():
        for c in re.findall(r'w:(?:color|fill)\s+w:val="([0-9A-Fa-f]{6})"|w:fill="([0-9A-Fa-f]{6})"|w:color="([0-9A-Fa-f]{6})"|srgbClr val="([0-9A-Fa-f]{6})"|rgb="(?:FF)?([0-9A-Fa-f]{6})"|#([0-9A-Fa-f]{6})\b', x):
            v = next(filter(None, c)).upper()
            colors[v] += 1
        for f in re.findall(r'w:ascii="([^"]+)"|typeface="([^"]+)"|<name val="([^"]+)"|font-family:\s*([^;"}]+)', x):
            v = next(filter(None, f)).split(',')[0].strip().strip('\'"')
            fonts[v] += 1
    off = {c: n for c, n in colors.items() if c not in PALETTE}
    if off:
        infos.append('Màu ngoài bảng chuẩn: ' + ', '.join(f'#{c}×{n}' for c, n in sorted(off.items(), key=lambda t: -t[1])[:12]))
    badf = {f: n for f, n in fonts.items() if f.lower() not in FONT_OK}
    if badf:
        warns_font = ', '.join(f'{f}×{n}' for f, n in sorted(badf.items(), key=lambda t: -t[1])[:8])
        infos.append(f'Font khác Inter: {warns_font}')

    # đặc thù Word
    if kind == '.docx':
        doc = raw.get('word/document.xml', '')
        settings = raw.get('word/settings.xml', '')
        m = re.search(r'<w:pgSz w:w="(\d+)" w:h="(\d+)"', doc)
        if m and (abs(int(m.group(1)) - 11906) > 20 or abs(int(m.group(2)) - 16838) > 20):
            errors.append({'loai': 'Khổ giấy không phải A4', 'tim_thay': f'{m.group(1)}×{m.group(2)} dxa', 'sua_thanh': 'A4 11906×16838 (apply_brand_docx.py)'})
        if 'embedTrueTypeFonts' not in settings:
            infos.append('Chưa nhúng font Inter: máy không cài Inter sẽ hiển thị font khác (apply_brand_docx.py tự nhúng).')
        rows = doc.count('<w:tr>') + doc.count('<w:tr ')
        cs = doc.count('<w:cantSplit/>')
        if rows and cs < rows:
            infos.append(f'{rows - cs}/{rows} dòng bảng có thể bị cắt ngang trang (thiếu cantSplit).')
        if 'word/media/' not in ' '.join(raw.keys()) and not any(n.startswith('word/media/') for n in zipfile.ZipFile(path).namelist()):
            infos.append('Không thấy ảnh nào trong file: kiểm tra đã chèn logo chưa.')

    return {'file': str(path), 'mode': mode, 'loi': errors, 'canh_bao': warns, 'thong_tin': infos}


def report_md(r):
    out = [f"# Kiểm tra thương hiệu I-Dent: {Path(r['file']).name} (chế độ: {r['mode']})", '']
    out.append(f"## ❌ Lỗi cần sửa trong sản phẩm ({len(r['loi'])})")
    out.append('_Đọc ngữ cảnh: nếu câu đang trích dẫn chính quy tắc cấm (tài liệu hướng dẫn nội bộ) thì bỏ qua._')
    for e in r['loi']:
        out.append(f"- **{e['loai']}**: {e['tim_thay']} → *{e['sua_thanh']}*")
    if not r['loi']:
        out.append('- Không có')
    out += ['', f"## ⚠ Cảnh báo tuyên bố ({len(r['canh_bao'])}): đưa vào câu trả lời, KHÔNG ghi vào sản phẩm"]
    seen = set()
    for w in r['canh_bao']:
        key = (w['cum_tu'].lower(), w.get('muc', ''))
        if key in seen:
            continue
        seen.add(key)
        out.append(f"- \"{w['cum_tu']}\" [{w.get('muc', w.get('rui_ro', ''))}]: {w['tim_thay']} → gợi ý: {w['phuong_an']}")
    if not r['canh_bao']:
        out.append('- Không có')
    out += ['', '## ℹ Thông tin']
    out += [f'- {i}' for i in r['thong_tin']] or ['- Không có']
    return '\n'.join(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('file')
    ap.add_argument('--mode', default='noi-bo', choices=['noi-bo', 'doi-ngoai', 'quang-cao'])
    ap.add_argument('--json', action='store_true')
    a = ap.parse_args()
    r = check(Path(a.file), a.mode)
    print(json.dumps(r, ensure_ascii=False, indent=2) if a.json else report_md(r))
    sys.exit(1 if r['loi'] else 0)


if __name__ == '__main__':
    main()
