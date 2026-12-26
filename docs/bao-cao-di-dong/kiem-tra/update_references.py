"""Replace TÀI LIỆU THAM KHẢO with concise external official references + Git/Figma links only, and keep TOC cleanly on 2 pages (54 pages total)."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.dom import minidom as M
import hashlib
import json
import re
import subprocess
import unicodedata

OUT = Path(__file__).resolve().parent.parent
DOCX = OUT / 'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
PDF = DOCX.with_suffix('.pdf')
CONVERT_XML = Path('/tmp/evesense-mobile-report/convert-final.xml')
REL_HYPERLINK = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink'


def el(doc, tag, attrs=None, parent=None):
    n = doc.createElement(tag)
    if attrs:
        for k, v in attrs.items():
            n.setAttribute(k, str(v))
    if parent is not None:
        parent.appendChild(n)
    return n


def node_text(n):
    return ''.join(t.firstChild.data if t.firstChild else '' for t in n.getElementsByTagName('w:t'))


def add_run(doc, parent, text, bold=False, italic=False, size=22, color=None, underline=False):
    r = el(doc, 'w:r', parent=parent)
    rPr = el(doc, 'w:rPr', parent=r)
    if bold:
        el(doc, 'w:b', parent=rPr)
        el(doc, 'w:bCs', parent=rPr)
    if italic:
        el(doc, 'w:i', parent=rPr)
        el(doc, 'w:iCs', parent=rPr)
    if color:
        el(doc, 'w:color', {'w:val': color}, parent=rPr)
    if underline:
        el(doc, 'w:u', {'w:val': 'single'}, parent=rPr)
    el(doc, 'w:sz', {'w:val': size}, parent=rPr)
    el(doc, 'w:szCs', {'w:val': size}, parent=rPr)
    t = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=r)
    t.appendChild(doc.createTextNode(text))


def ensure_rel(rels_doc, rel_map, url):
    if url in rel_map:
        return rel_map[url]
    existing = {r.getAttribute('Id') for r in rels_doc.getElementsByTagName('Relationship')}
    idx = 1
    while f'rIdRefExt{idx}' in existing:
        idx += 1
    rid = f'rIdRefExt{idx}'
    el(rels_doc, 'Relationship', {
        'Id': rid,
        'Type': REL_HYPERLINK,
        'Target': url,
        'TargetMode': 'External',
    }, parent=rels_doc.documentElement)
    rel_map[url] = rid
    return rid


def make_para(doc, rels_doc, rel_map, parts, space_before=0, space_after=65, line=245, align='left', left=0, hanging=0, keep_next=False, size=22):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    el(doc, 'w:spacing', {'w:before': space_before, 'w:after': space_after, 'w:line': line, 'w:lineRule': 'auto'}, parent=pPr)
    if left or hanging:
        attrs = {}
        if left:
            attrs['w:left'] = left
        if hanging:
            attrs['w:hanging'] = hanging
        el(doc, 'w:ind', attrs, parent=pPr)
    el(doc, 'w:jc', {'w:val': align}, parent=pPr)
    if keep_next:
        el(doc, 'w:keepNext', parent=pPr)
    for item in parts:
        if item[0] == 'text':
            _, txt, b, it = item
            add_run(doc, p, txt, bold=b, italic=it, size=size)
        elif item[0] == 'link':
            _, label, url = item
            rid = ensure_rel(rels_doc, rel_map, url)
            h = el(doc, 'w:hyperlink', {'r:id': rid, 'w:history': '1'}, parent=p)
            add_run(doc, h, label, size=size, color='0563C1', underline=True)
    return p


def make_table(doc, rels_doc, rel_map, rows, widths):
    tbl = el(doc, 'w:tbl')
    tblPr = el(doc, 'w:tblPr', parent=tbl)
    el(doc, 'w:tblW', {'w:w': sum(widths), 'w:type': 'dxa'}, parent=tblPr)
    el(doc, 'w:tblLayout', {'w:type': 'fixed'}, parent=tblPr)
    el(doc, 'w:tblLook', {'w:val': '04A0', 'w:firstRow': '1', 'w:lastRow': '0', 'w:firstColumn': '0', 'w:lastColumn': '0', 'w:noHBand': '0', 'w:noVBand': '1'}, parent=tblPr)
    grid = el(doc, 'w:tblGrid', parent=tbl)
    for w in widths:
        el(doc, 'w:gridCol', {'w:w': w}, parent=grid)
    for r_i, cells in enumerate(rows):
        is_hdr = (r_i == 0)
        tr = el(doc, 'w:tr', parent=tbl)
        trPr = el(doc, 'w:trPr', parent=tr)
        el(doc, 'w:cantSplit', parent=trPr)
        if is_hdr:
            el(doc, 'w:tblHeader', parent=trPr)
        for c_i, spec in enumerate(cells):
            tc = el(doc, 'w:tc', parent=tr)
            tcPr = el(doc, 'w:tcPr', parent=tc)
            el(doc, 'w:tcW', {'w:w': widths[c_i], 'w:type': 'dxa'}, parent=tcPr)
            borders = el(doc, 'w:tcBorders', parent=tcPr)
            for s in ('top', 'left', 'bottom', 'right'):
                el(doc, f'w:{s}', {'w:val': 'single', 'w:sz': '4', 'w:space': '0', 'w:color': '000000'}, parent=borders)
            if is_hdr:
                el(doc, 'w:shd', {'w:val': 'clear', 'w:color': 'auto', 'w:fill': 'F2F4F8'}, parent=tcPr)
            mar = el(doc, 'w:tcMar', parent=tcPr)
            for s, v in (('top', 55), ('bottom', 55), ('left', 100), ('right', 100)):
                el(doc, f'w:{s}', {'w:w': v, 'w:type': 'dxa'}, parent=mar)
            el(doc, 'w:vAlign', {'w:val': 'center'}, parent=tcPr)
            tc.appendChild(make_para(
                doc, rels_doc, rel_map, spec,
                space_before=0, space_after=0, line=235,
                align='center' if is_hdr else 'left',
                keep_next=is_hdr, size=21,
            ))
    return tbl


REFS = [
    [('text', '[1] Meta Platforms, Inc. ', False, False), ('text', 'React Native Documentation', False, True), ('text', ' (v0.87.1). ', False, False), ('link', 'reactnative.dev/docs', 'https://reactnative.dev/docs/getting-started')],
    [('text', '[2] Meta Platforms, Inc. ', False, False), ('text', 'React Documentation', False, True), ('text', ' (v19.2.3). ', False, False), ('link', 'react.dev', 'https://react.dev/')],
    [('text', '[3] Microsoft. ', False, False), ('text', 'TypeScript Documentation', False, True), ('text', '. ', False, False), ('link', 'typescriptlang.org/docs', 'https://www.typescriptlang.org/docs/')],
    [('text', '[4] React Navigation. ', False, False), ('text', 'React Navigation Documentation', False, True), ('text', ' (v7.x). ', False, False), ('link', 'reactnavigation.org/docs', 'https://reactnavigation.org/docs/getting-started')],
    [('text', '[5] Poimandres & Community. ', False, False), ('text', 'Zustand', False, True), ('text', ' (v5.x) & ', False, False), ('text', 'AsyncStorage', False, True), ('text', ' (v3.x). ', False, False), ('link', 'zustand.docs.pmnd.rs', 'https://zustand.docs.pmnd.rs/'), ('text', ' · ', False, False), ('link', 'react-native-async-storage.github.io', 'https://react-native-async-storage.github.io/async-storage/')],
    [('text', '[6] NestJS. ', False, False), ('text', 'NestJS Framework Documentation', False, True), ('text', ' (v10.x). ', False, False), ('link', 'docs.nestjs.com', 'https://docs.nestjs.com/')],
    [('text', '[7] Brad Frost. ', False, False), ('text', 'Atomic Design', False, True), ('text', '. ', False, False), ('link', 'atomicdesign.bradfrost.com', 'https://atomicdesign.bradfrost.com/')],
    [('text', '[8] OpenJS Foundation. ', False, False), ('text', 'Jest', False, True), ('text', ' (v29.x) & ', False, False), ('text', 'ESLint Documentation', False, True), ('text', '. ', False, False), ('link', 'jestjs.io/docs', 'https://jestjs.io/docs/getting-started'), ('text', ' · ', False, False), ('link', 'eslint.org/docs', 'https://eslint.org/docs/latest/')],
    [('text', '[9] OpenAI. ', False, False), ('text', 'OpenAI API Documentation', False, True), ('text', ' (Chat Completions & Structured Outputs). ', False, False), ('link', 'platform.openai.com/docs', 'https://platform.openai.com/docs/')],
    [('text', '[10] Google. ', False, False), ('text', 'OAuth 2.0', False, True), ('text', ' & ', False, False), ('text', 'Firebase Authentication', False, True), ('text', '. ', False, False), ('link', 'developers.google.com/identity', 'https://developers.google.com/identity/protocols/oauth2'), ('text', ' · ', False, False), ('link', 'firebase.google.com/docs/auth', 'https://firebase.google.com/docs/auth')],
    [('text', '[11] Object Management Group, Make & n8n. ', False, False), ('text', 'BPMN 2.0', False, True), ('text', '; ', False, False), ('text', 'Make Help', False, True), ('text', '; ', False, False), ('text', 'n8n Docs', False, True), ('text', '. ', False, False), ('link', 'omg.org/spec/BPMN/2.0', 'https://www.omg.org/spec/BPMN/2.0/'), ('text', ' · ', False, False), ('link', 'make.com/en/help', 'https://www.make.com/en/help/'), ('text', ' · ', False, False), ('link', 'docs.n8n.io', 'https://docs.n8n.io/')],
]

PROJECT_TABLE_ROWS = [
    [[('text', 'Tài nguyên dự án', True, False)], [('text', 'Liên kết', True, False)]],
    [[('text', 'Kho mã điều phối (Workspace)', True, False)], [('link', 'https://github.com/Tunhoclaptrinh/EveSense-Workspace', 'https://github.com/Tunhoclaptrinh/EveSense-Workspace')]],
    [[('text', 'Kho mã ứng dụng (React Native)', True, False)], [('link', 'https://github.com/Tunhoclaptrinh/App-CrossPlatform', 'https://github.com/Tunhoclaptrinh/App-CrossPlatform')]],
    [[('text', 'Kho mã Gateway & Workflows', True, False)], [('link', 'https://github.com/Tunhoclaptrinh/EveSense-Gateway', 'https://github.com/Tunhoclaptrinh/EveSense-Gateway')]],
    [[('text', 'Thiết kế Figma (Wireframe, Design System & UI)', True, False)], [('link', 'https://www.figma.com/design/AAEet1jOHk0SVZAaZUEaPs/EveSense?node-id=0-1', 'https://www.figma.com/design/AAEet1jOHk0SVZAaZUEaPs/EveSense?node-id=0-1')]],
]


def update_docx():
    with ZipFile(DOCX, 'r') as z:
        package = {n: z.read(n) for n in z.namelist()}

    doc = M.parseString(package['word/document.xml'])
    rels_doc = M.parseString(package['word/_rels/document.xml.rels'])
    rel_map = {
        r.getAttribute('Target'): r.getAttribute('Id')
        for r in rels_doc.getElementsByTagName('Relationship')
        if r.getAttribute('TargetMode') == 'External'
    }
    body = doc.getElementsByTagName('w:body')[0]
    children = list(body.childNodes)

    # 0. Remove accidental reference blocks previously inserted inside TOC (between TOC row TÀI LIỆU THAM KHẢO and TOC row PHỤ LỤC)
    is_h1 = lambda n: n.nodeName == 'w:p' and any(s.getAttribute('w:val') == 'Heading1' for s in n.getElementsByTagName('w:pStyle'))
    toc_ref_idx = next((i for i, ch in enumerate(children) if ch.nodeName == 'w:p' and not is_h1(ch) and 'TÀI LIỆU THAM KHẢO' in node_text(ch) and ch.getElementsByTagName('w:tab')), None)
    toc_pl_idx = next((i for i, ch in enumerate(children) if ch.nodeName == 'w:p' and not is_h1(ch) and node_text(ch).strip().startswith('PHỤ LỤC. TỔNG HỢP') and ch.getElementsByTagName('w:tab')), None)
    if toc_ref_idx is not None and toc_pl_idx is not None and toc_pl_idx > toc_ref_idx + 1:
        for ch in children[toc_ref_idx + 1:toc_pl_idx]:
            body.removeChild(ch)
        print(f'Cleaned {toc_pl_idx - toc_ref_idx - 1} misplaced nodes from TOC.')

    children = list(body.childNodes)
    # 1. Replace real Heading1 TÀI LIỆU THAM KHẢO body cleanly
    ref_start = next(i for i, ch in enumerate(children) if is_h1(ch) and node_text(ch).strip() == 'TÀI LIỆU THAM KHẢO')
    pl_start = next(i for i, ch in enumerate(children) if is_h1(ch) and node_text(ch).strip().startswith('PHỤ LỤC. TỔNG HỢP'))
    anchor = children[pl_start]
    for ch in children[ref_start + 1:pl_start]:
        body.removeChild(ch)

    for spec in REFS:
        body.insertBefore(make_para(doc, rels_doc, rel_map, spec, space_after=65, line=245, left=420, hanging=420, align='left', size=21), anchor)
    body.insertBefore(make_para(doc, rels_doc, rel_map, [('text', 'Liên kết mã nguồn và thiết kế dự án', True, False)], space_before=180, space_after=80, line=255, align='left', keep_next=True, size=24), anchor)
    body.insertBefore(make_table(doc, rels_doc, rel_map, PROJECT_TABLE_ROWS, widths=[3200, 6200]), anchor)
    body.insertBefore(make_para(doc, rels_doc, rel_map, [
        ('text', 'Ghi chú: ', True, True),
        ('text', 'Toàn bộ mã nguồn, tài liệu kỹ thuật, bộ thiết kế và workflow mẫu của dự án được quản lý tập trung tại các kho Git nêu trên (nếu kho đang ở chế độ riêng tư, cần cấp quyền truy cập để mở).', False, True),
    ], space_before=75, space_after=0, line=235, align='left', size=20), anchor)

    # 2. Tighten TOC row spacing so all 48 entries fit cleanly on 2 pages (printed 2-3)
    for p in [c for c in body.childNodes if c.nodeName == 'w:p']:
        if any(t.getAttribute('w:leader') == 'dot' for t in p.getElementsByTagName('w:tab')):
            pPr = p.getElementsByTagName('w:pPr')[0]
            sps = pPr.getElementsByTagName('w:spacing')
            sp = sps[0] if sps else el(doc, 'w:spacing', parent=pPr)
            is_bold = bool(p.getElementsByTagName('w:b'))
            sp.setAttribute('w:before', '35' if is_bold else '10')
            sp.setAttribute('w:after', '30' if is_bold else '10')
            sp.setAttribute('w:line', '250')

    # 3. Prune unreferenced external relationships
    used_rids = {h.getAttribute('r:id') for h in doc.getElementsByTagName('w:hyperlink') if h.hasAttribute('r:id')}
    pruned = 0
    for r in list(rels_doc.getElementsByTagName('Relationship')):
        if r.getAttribute('TargetMode') == 'External' and r.getAttribute('Id') not in used_rids:
            r.parentNode.removeChild(r)
            pruned += 1

    package['word/document.xml'] = doc.toxml(encoding='utf-8')
    package['word/_rels/document.xml.rels'] = rels_doc.toxml(encoding='utf-8')
    with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
        for n, data in package.items():
            z.writestr(n, data)
    print(f'Updated References ({len(REFS)} external refs + 4 Git/Figma rows), tightened TOC, pruned {pruned} unused external rels.')


def export_pdf():
    subprocess.run(['/opt/onlyoffice/desktopeditors/converter/x2t', str(CONVERT_XML)], check=True)


def refresh_toc():
    layout = subprocess.check_output(['pdftotext', '-layout', str(PDF), '-'], text=True)
    pages = layout.split('\f')
    normalize = lambda s: ''.join(c for c in unicodedata.normalize('NFKC', s).casefold() if c.isalnum())
    with ZipFile(DOCX, 'r') as z:
        package = {n: z.read(n) for n in z.namelist()}
    d = M.parseString(package['word/document.xml'])
    body = d.getElementsByTagName('w:body')[0]

    old_ids = {
        n.getAttribute('w:id')
        for n in d.getElementsByTagName('w:bookmarkStart')
        if n.getAttribute('w:name').startswith('MobileReportRef')
    }
    for n in list(d.getElementsByTagName('w:bookmarkStart')):
        if n.getAttribute('w:id') in old_ids:
            n.parentNode.removeChild(n)
    for n in list(d.getElementsByTagName('w:bookmarkEnd')):
        if n.getAttribute('w:id') in old_ids:
            n.parentNode.removeChild(n)

    ps = [p for p in body.childNodes if p.nodeName == 'w:p']
    results = []
    for row in ps:
        for h in list(row.getElementsByTagName('w:hyperlink')):
            if h.hasAttribute('w:anchor') and h.getAttribute('w:anchor').startswith('MobileReportRef'):
                for child in list(h.childNodes):
                    row.insertBefore(child, h)
                row.removeChild(h)
        ts = list(row.getElementsByTagName('w:t'))
        if not ts or not row.getElementsByTagName('w:tab') or not ts[-1].firstChild:
            continue
        if not ts[-1].firstChild.data.isdigit():
            continue
        if not any(t.getAttribute('w:leader') == 'dot' for t in row.getElementsByTagName('w:tab')):
            continue
        label = ''.join(t.firstChild.data if t.firstChild else '' for t in ts[:-1])
        candidates = []
        for idx, page in enumerate(pages):
            lines = [s.strip() for s in page.splitlines() if s.strip()]
            if any(normalize(' '.join(lines[a:a + k])) == normalize(label) for a in range(len(lines)) for k in range(1, 4)):
                candidates.append(idx)
        assert candidates, label
        page_index = max(candidates)
        targets = [p for p in ps if normalize(node_text(p)) == normalize(label) and p is not row]
        assert len(targets) == 1, (label, len(targets))
        target = targets[0]
        ts[-1].firstChild.data = str(page_index)
        bid = 40000 + len(results)
        name = f'MobileReportRef{bid}'
        begin = d.createElement('w:bookmarkStart')
        begin.setAttribute('w:id', str(bid))
        begin.setAttribute('w:name', name)
        target.insertBefore(begin, next((n for n in target.childNodes if n.nodeName != 'w:pPr'), None))
        end = d.createElement('w:bookmarkEnd')
        end.setAttribute('w:id', str(bid))
        target.appendChild(end)
        link = d.createElement('w:hyperlink')
        link.setAttribute('w:anchor', name)
        link.setAttribute('w:history', '1')
        for n in list(row.childNodes):
            if n.nodeName == 'w:r':
                link.appendChild(n)
        row.appendChild(link)
        results.append({'label': label, 'page': page_index, 'physical_page': page_index + 1, 'bookmark': name})

    package['word/document.xml'] = d.toxml(encoding='utf-8')
    app = M.parseString(package['docProps/app.xml'])
    app.getElementsByTagName('Pages')[0].firstChild.data = str(len([p for p in pages if p.strip()]))
    package['docProps/app.xml'] = app.toxml(encoding='UTF-8')
    with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
        for n, data in package.items():
            z.writestr(n, data)
    (OUT / 'kiem-tra/toc-pages.json').write_text(json.dumps(results, ensure_ascii=False, indent=2))
    print(f'Refreshed TOC: {len(results)} linked entries.')


def verify_and_render():
    with ZipFile(DOCX, 'r') as z:
        assert z.testzip() is None
        for n in z.namelist():
            if n.endswith('.xml') or n.endswith('.rels'):
                M.parseString(z.read(n))
        d = M.parseString(z.read('word/document.xml'))
        rels = M.parseString(z.read('word/_rels/document.xml.rels'))
        media_map = {n: z.read(n) for n in z.namelist() if n.startswith('word/media/')}
    bookmarks = {n.getAttribute('w:name') for n in d.getElementsByTagName('w:bookmarkStart')}
    rel_ids = {r.getAttribute('Id'): r for r in rels.getElementsByTagName('Relationship')}
    for h in d.getElementsByTagName('w:hyperlink'):
        if h.hasAttribute('w:anchor'):
            assert h.getAttribute('w:anchor') in bookmarks
        if h.hasAttribute('r:id'):
            assert h.getAttribute('r:id') in rel_ids and rel_ids[h.getAttribute('r:id')].getAttribute('TargetMode') == 'External'
    pics = len(d.getElementsByTagName('wp:inline'))
    layout = subprocess.check_output(['pdftotext', '-layout', str(PDF), '-'], text=True)
    pages = [p for p in layout.split('\f') if p.strip()]
    (OUT / 'kiem-tra/pdf-text.txt').write_text(layout)
    rows = json.loads((OUT / 'kiem-tra/toc-pages.json').read_text())
    normalize = lambda s: ''.join(c for c in s.casefold() if c.isalnum())
    for row in rows:
        lines = [s.strip() for s in pages[row['physical_page'] - 1].splitlines() if s.strip()]
        assert any(normalize(' '.join(lines[a:a + k])) == normalize(row['label']) for a in range(len(lines)) for k in range(1, 4)), row
    assert all([x.strip() for x in page.splitlines() if x.strip()][-1] == str(i) for i, page in enumerate(pages) if i > 0)
    assert len(pages) == 54, f'Expected 54 pages, got {len(pages)}'
    assert '[1] Meta Platforms' not in pages[2] and '[1] Meta Platforms' not in pages[3], 'References leaked into TOC!'
    ref_page = pages[44]
    assert 'TÀI LIỆU THAM KHẢO' in ref_page and '[1] Meta Platforms' in ref_page, 'References not on physical page 45!'
    for forbidden in ('.md', '.docx', 'doc_BA', 'kiem-tra', 'README', 'Pitch.pdf', 'Hồ sơ kiểm kê'):
        assert forbidden not in ref_page, f'Found internal path {forbidden!r} on ref page!'
    assert 'Thạc sĩ' not in layout and 'Product Owner' not in layout and '(BA)' not in layout
    assert 'ThS. Trần Quang Đại' in layout
    assets = json.loads((OUT / 'kiem-tra/appendix-assets.json').read_text())
    for a in assets:
        assert hashlib.sha256(media_map['word/media/' + a['media']]).hexdigest() == a['sha256']
    pl_caps = [l.strip() for l in layout.splitlines() if re.match(r'^Hình PL\.\d+ –', l.strip())]
    ch_caps = [l.strip() for l in layout.splitlines() if re.match(r'^Hình \d+\.\d+ –', l.strip())]
    pdf_uris = set(re.findall(rb'/URI\s*\(([^)]+)\)', PDF.read_bytes()))
    ext_rels = [r.getAttribute('Target') for r in rels.getElementsByTagName('Relationship') if r.getAttribute('TargetMode') == 'External']
    print(f'VERIFIED: {len(pages)} pages, {len(rows)}/48 TOC links match, {pics} inline images, {len(ch_caps)}+{len(pl_caps)} captions, {len(ext_rels)} external rels, {len(pdf_uris)} unique PDF URIs, 0 internal paths in References.')
    for pnum in (3, 4, 45):
        subprocess.run(['pdftoppm', '-f', str(pnum), '-l', str(pnum), '-r', '105', '-png', '-singlefile', str(PDF), f'/tmp/evesense-mobile-report/final-p{pnum}'], check=True)


if __name__ == '__main__':
    update_docx()
    export_pdf()
    refresh_toc()
    export_pdf()
    verify_and_render()
