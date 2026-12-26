"""Resolve existing, styled TOC rows against the report's rendered PDF."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.dom import minidom as M
import json
import re
import subprocess
import unicodedata

OUT = Path(__file__).resolve().parent.parent
DOCX = OUT / 'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
PDF = DOCX.with_suffix('.pdf')
layout = subprocess.check_output(['pdftotext', '-layout', str(PDF), '-'], text=True)
pages = layout.split('\f')
normalize = lambda s: ''.join(c for c in unicodedata.normalize('NFKC', s).casefold() if c.isalnum())
covers = {}
for idx, page in enumerate(pages):
    if 'DỰ ÁN EVESENSE' in page:
        found = re.search(r'^\s*PHẦN ([1-9])\s*$', page, re.M)
        if found:
            covers[int(found.group(1))] = idx
assert len(covers) == 9, covers
with ZipFile(DOCX) as z:
    package = {n: z.read(n) for n in z.namelist()}
doc = M.parseString(package['word/document.xml'])
body = doc.getElementsByTagName('w:body')[0]
ps = [n for n in body.childNodes if n.nodeName == 'w:p']
get_text = lambda n: ''.join(t.firstChild.data if t.firstChild else '' for t in n.getElementsByTagName('w:t'))
heading_nodes = {}
section = 0
for p in ps:
    s = get_text(p)
    m = re.fullmatch(r'PHẦN ([1-9])', s)
    if m:
        section = int(m.group(1))
        heading_nodes[(section, normalize(s))] = p
    if p.getElementsByTagName('w:pStyle') and p.getElementsByTagName('w:pStyle')[0].getAttribute('w:val').startswith('Heading'):
        heading_nodes[(section, normalize(s))] = p

section = 0
results = []
for row in ps:
    ts = list(row.getElementsByTagName('w:t'))
    s = get_text(row)
    m = re.fullmatch(r'PHẦN ([1-9])', s)
    if m:
        section = int(m.group(1))
    if not ts or not row.getElementsByTagName('w:tab'):
        continue
    if not any(n.getAttribute('w:leader') == 'dot' for n in row.getElementsByTagName('w:tab')):
        continue
    number = ts[-1].firstChild.data if ts[-1].firstChild else ''
    if not number.isdigit():
        continue
    label = ''.join(t.firstChild.data if t.firstChild else '' for t in ts[:-1])
    if section == 0:
        part = re.match(r'Phần ([1-9])\.', label)
        if part:
            target_section = int(part.group(1))
            physical_index = covers[target_section]
            target_node = heading_nodes[(target_section, normalize('PHẦN ' + part.group(1)))]
        else:
            assert label == 'Bảng phân công công việc', label
            physical_index = 1
            target_node = next(p for p in ps if get_text(p) == 'BẢNG PHÂN CÔNG CÔNG VIỆC')
    else:
        lo = covers[section] + 1
        hi = covers.get(section + 1, len(pages))
        matches = []
        for idx in range(lo, hi):
            lines = [s.strip() for s in pages[idx].splitlines() if s.strip()]
            if any(normalize(' '.join(lines[a:a+k])) == normalize(label)
                   for a in range(len(lines)) for k in range(1, 4)):
                matches.append(idx)
        assert matches, (section, label)
        # A wrapped TOC label can match its own line; the body heading is later.
        physical_index = matches[-1]
        target_node = heading_nodes[(section, normalize(label))]
    # Cover page is unnumbered; numbering starts at the following physical page.
    ts[-1].firstChild.data = str(physical_index)
    bookmark_id = 20000 + len(results)
    name = f'MobileReportRef{bookmark_id}'
    start = doc.createElement('w:bookmarkStart')
    start.setAttribute('w:id', str(bookmark_id))
    start.setAttribute('w:name', name)
    target_node.insertBefore(start, next((n for n in target_node.childNodes if n.nodeName != 'w:pPr'), None))
    end = doc.createElement('w:bookmarkEnd')
    end.setAttribute('w:id', str(bookmark_id))
    target_node.appendChild(end)
    link = doc.createElement('w:hyperlink')
    link.setAttribute('w:anchor', name)
    link.setAttribute('w:history', '1')
    # Retain all original run formatting and dotted tab leaders.
    for n in list(row.childNodes):
        if n.nodeName == 'w:r':
            link.appendChild(n)
    row.appendChild(link)
    results.append({'part': section, 'label': label, 'page': physical_index,
                    'physical_page': physical_index + 1, 'bookmark': name})

package['word/document.xml'] = doc.toxml(encoding='UTF-8')
with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
    for name, data in package.items():
        z.writestr(name, data)
(OUT / 'kiem-tra/toc-pages.json').write_text(json.dumps(results, ensure_ascii=False, indent=2))
print('Updated and linked TOC rows:', len(results))
print('Part covers (printed page):', covers)
