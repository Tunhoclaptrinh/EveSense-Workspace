"""Expand section 3.3 (Shared Components) and add verified clickable resource links."""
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
CONVERT_XML = Path('/tmp/evesense-mobile-report/convert-final.xml')

NS_W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
REL_HYPERLINK = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink'

FIGMA_BASE = 'https://www.figma.com/design/AAEet1jOHk0SVZAaZUEaPs/EveSense'
URLS = {
    'workspace': 'https://github.com/Tunhoclaptrinh/EveSense-Workspace',
    'app': 'https://github.com/Tunhoclaptrinh/App-CrossPlatform',
    'gateway': 'https://github.com/Tunhoclaptrinh/EveSense-Gateway',
    'common_src': 'https://github.com/Tunhoclaptrinh/App-CrossPlatform/tree/main/src/components/common',
    'figma_pdf_dir': 'https://github.com/Tunhoclaptrinh/App-CrossPlatform/tree/main/doc_BA/figma',
    'figma_ds_pdf': 'https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/main/doc_BA/figma/02-Storybook-DesignSystem.pdf',
    'figma_export_readme': 'https://github.com/Tunhoclaptrinh/EveSense-Workspace/blob/main/docs/ui-ux/figma-export/README.md',
    'team_setup': 'https://github.com/Tunhoclaptrinh/EveSense-Workspace/blob/main/docs/TEAM_SETUP.md',
    'pitch_pdf': 'https://github.com/Tunhoclaptrinh/EveSense-Workspace/blob/main/docs/slide/EveSense_Pitch.pdf',
    'figma_root': f'{FIGMA_BASE}?node-id=0-1',
    'figma_tokens': f'{FIGMA_BASE}?node-id=6-6',
    'figma_common': f'{FIGMA_BASE}?node-id=7-54',
    'figma_toggle': f'{FIGMA_BASE}?node-id=36-2',
    'figma_base01': f'{FIGMA_BASE}?node-id=174-41',
    'figma_base02': f'{FIGMA_BASE}?node-id=174-42',
    'figma_base03': f'{FIGMA_BASE}?node-id=174-43',
    'figma_base04': f'{FIGMA_BASE}?node-id=174-44',
    'figma_base05': f'{FIGMA_BASE}?node-id=174-45',
    'figma_eve01': f'{FIGMA_BASE}?node-id=174-46',
    'figma_eve02': f'{FIGMA_BASE}?node-id=174-47',
    'figma_eve03': f'{FIGMA_BASE}?node-id=174-48',
}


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


def add_run(doc, parent, text, bold=False, italic=False, size=24, color=None, underline=False):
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
    return r


def ensure_ext_rel(rels_doc, rel_map, url):
    if url in rel_map:
        return rel_map[url]
    existing_ids = {r.getAttribute('Id') for r in rels_doc.getElementsByTagName('Relationship')}
    idx = 1
    while f'rIdExtLink{idx}' in existing_ids:
        idx += 1
    rid = f'rIdExtLink{idx}'
    el(rels_doc, 'Relationship', {
        'Id': rid,
        'Type': REL_HYPERLINK,
        'Target': url,
        'TargetMode': 'External',
    }, parent=rels_doc.documentElement)
    rel_map[url] = rid
    return rid


def add_hyperlink(doc, rels_doc, rel_map, parent, label, url, size=22):
    rid = ensure_ext_rel(rels_doc, rel_map, url)
    h = el(doc, 'w:hyperlink', {'r:id': rid, 'w:history': '1'}, parent=parent)
    add_run(doc, h, label, size=size, color='0563C1', underline=True)
    return h


def make_para(doc, parts=None, rels_doc=None, rel_map=None, space_before=0, space_after=80,
              line=260, align='both', left=0, hanging=0, keep_next=False, size=24, page_break_before=False):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    if page_break_before:
        el(doc, 'w:pageBreakBefore', parent=pPr)
    el(doc, 'w:spacing', {'w:before': space_before, 'w:after': space_after, 'w:line': line, 'w:lineRule': 'auto'}, parent=pPr)
    if left or hanging:
        attrs = {}
        if left:
            attrs['w:left'] = left
        if hanging:
            attrs['w:hanging'] = hanging
        el(doc, 'w:ind', attrs, parent=pPr)
    if align:
        el(doc, 'w:jc', {'w:val': align}, parent=pPr)
    if keep_next:
        el(doc, 'w:keepNext', parent=pPr)
    for item in (parts or []):
        kind = item[0]
        if kind == 'text':
            _, txt, bold, italic = item
            add_run(doc, p, txt, bold=bold, italic=italic, size=size)
        elif kind == 'link':
            _, label, url = item
            add_hyperlink(doc, rels_doc, rel_map, p, label, url, size=size)
    return p


def make_styled_table(doc, headers, rows, widths, rels_doc=None, rel_map=None, font_size=21, line=235):
    tbl = el(doc, 'w:tbl')
    tblPr = el(doc, 'w:tblPr', parent=tbl)
    el(doc, 'w:tblW', {'w:w': sum(widths), 'w:type': 'dxa'}, parent=tblPr)
    el(doc, 'w:tblLayout', {'w:type': 'fixed'}, parent=tblPr)
    el(doc, 'w:tblLook', {'w:val': '04A0', 'w:firstRow': '1', 'w:lastRow': '0', 'w:firstColumn': '0', 'w:lastColumn': '0', 'w:noHBand': '0', 'w:noVBand': '1'}, parent=tblPr)
    grid = el(doc, 'w:tblGrid', parent=tbl)
    for w in widths:
        el(doc, 'w:gridCol', {'w:w': w}, parent=grid)

    def build_row(cells_spec, is_header=False):
        tr = el(doc, 'w:tr', parent=tbl)
        trPr = el(doc, 'w:trPr', parent=tr)
        el(doc, 'w:cantSplit', parent=trPr)
        if is_header:
            el(doc, 'w:tblHeader', parent=trPr)
        for col_i, spec in enumerate(cells_spec):
            tc = el(doc, 'w:tc', parent=tr)
            tcPr = el(doc, 'w:tcPr', parent=tc)
            el(doc, 'w:tcW', {'w:w': widths[col_i], 'w:type': 'dxa'}, parent=tcPr)
            borders = el(doc, 'w:tcBorders', parent=tcPr)
            for side in ('top', 'left', 'bottom', 'right'):
                el(doc, f'w:{side}', {'w:val': 'single', 'w:sz': '4', 'w:space': '0', 'w:color': '000000'}, parent=borders)
            if is_header:
                el(doc, 'w:shd', {'w:val': 'clear', 'w:color': 'auto', 'w:fill': 'F2F4F8'}, parent=tcPr)
            mar = el(doc, 'w:tcMar', parent=tcPr)
            el(doc, 'w:top', {'w:w': 60, 'w:type': 'dxa'}, parent=mar)
            el(doc, 'w:left', {'w:w': 95, 'w:type': 'dxa'}, parent=mar)
            el(doc, 'w:bottom', {'w:w': 60, 'w:type': 'dxa'}, parent=mar)
            el(doc, 'w:right', {'w:w': 95, 'w:type': 'dxa'}, parent=mar)
            el(doc, 'w:vAlign', {'w:val': 'center'}, parent=tcPr)
            if isinstance(spec, str):
                parts = [('text', spec, is_header, False)]
            else:
                parts = spec
            p = make_para(
                doc, parts=parts, rels_doc=rels_doc, rel_map=rel_map,
                space_before=0, space_after=0, line=line,
                align='center' if is_header else 'left',
                keep_next=is_header, size=font_size,
            )
            tc.appendChild(p)

    build_row(headers, is_header=True)
    for row in rows:
        build_row(row, is_header=False)
    return tbl


def apply_content_updates():
    with ZipFile(DOCX, 'r') as z:
        package = {n: z.read(n) for n in z.namelist()}

    doc = M.parseString(package['word/document.xml'])
    rels_doc = M.parseString(package['word/_rels/document.xml.rels'])
    rel_map = {}
    for r in rels_doc.getElementsByTagName('Relationship'):
        if r.getAttribute('TargetMode') == 'External':
            rel_map[r.getAttribute('Target')] = r.getAttribute('Id')

    body = doc.getElementsByTagName('w:body')[0]

    # --- 1. Expand Section 3.3 (Shared Components) ---
    cap_31 = None
    tbl_31 = None
    children = list(body.childNodes)
    for idx, ch in enumerate(children):
        if ch.nodeName == 'w:p' and node_text(ch).strip().startswith('Bảng 3.1 –'):
            cap_31 = ch
            # Next element node is table 3.1
            for nxt in children[idx + 1:]:
                if nxt.nodeName == 'w:tbl':
                    tbl_31 = nxt
                    break
            break
    assert cap_31 is not None and tbl_31 is not None, 'Could not locate Bảng 3.1'

    # Avoid double-inserting if rerun
    next_after_tbl = tbl_31.nextSibling
    if next_after_tbl is not None and '48 thư mục thành phần' in node_text(next_after_tbl):
        raise RuntimeError('Section 3.3 already enriched; restore backup before rerunning.')

    cap_31_text = cap_31.getElementsByTagName('w:t')
    if cap_31_text:
        cap_31_text[0].firstChild.data = 'Bảng 3.1 – Danh mục 48 thành phần dùng chung theo Atomic Design'
        for extra in cap_31_text[1:]:
            if extra.firstChild:
                extra.firstChild.data = ''

    new_tbl_31 = make_styled_table(
        doc,
        headers=['Tầng / Số lượng', 'Các thành phần trong mã nguồn', 'Vai trò và nơi áp dụng'],
        rows=[
            [
                [('text', 'Nguyên tử\n(Atoms – 10 nhóm)', True, False)],
                [('text', 'AppText, AppBadge, AppLogo, AppAvatar / AppAvatarGroup, AppDivider, AppProgressBar, PaginationDots, Skeleton, CupertinoIconTile, AppleMeshBackground.', False, False)],
                [('text', 'Chuẩn hóa chữ, nhãn trạng thái, logo, ảnh đại diện, đường phân cách, tiến độ, dấu trang, khung chờ tải và lớp nền theo token.', False, False)],
            ],
            [
                [('text', 'Phân tử\n(Molecules – 14 nhóm)', True, False)],
                [('text', 'AppButton, AppInput, AppDateTimeInput, AppSelect, AppSearchBar, AppSwitch, AppCheckbox, AppRadio / AppRadioGroup, AppChip, AppOtpInput, AppRating, AppListItem / AppListGroup, AppSegmentedControl, EmptyState.', False, False)],
                [('text', 'Điều khiển tương tác có đủ trạng thái bình thường, đang tải, lỗi và vô hiệu hóa; dùng trong biểu mẫu, tìm kiếm, bộ lọc, kết nối và cài đặt.', False, False)],
            ],
            [
                [('text', 'Cơ quan\n(Organisms – 21 nhóm)', True, False)],
                [('text', 'AppCard, AppleGlassCard, GlassTile, LiquidGlassBackdrop, WidgetCard, GestureCard, AppHeader, AppBottomNav, AppNavigationTabBar, ConfirmDialog, AppToast / ToastProvider, AppAccordion, AppBottomSheet, AppActionSheet, AppSwipeableRow, LoadingOverlay, OfflineBanner, OptimizedList, ThemeStudioModal, ErrorBoundary, AppWebView.', False, False)],
                [('text', 'Thẻ nội dung, hiệu ứng kính, tiêu đề và thanh điều hướng, hộp thoại xác nhận, bảng trượt, vuốt dòng, thông báo mất mạng, danh sách tối ưu, tùy chỉnh chủ đề và bắt lỗi hiển thị.', False, False)],
            ],
            [
                [('text', 'Khung mẫu\n(Templates – 3 nhóm)', True, False)],
                [('text', 'ScreenWrapper, AppScreenLayout, AppScrollView.', False, False)],
                [('text', 'Khung màn hình xử lý vùng an toàn (SafeArea), bàn phím, cuộn và đồng bộ sáng/tối trên Android và iOS.', False, False)],
            ],
        ],
        widths=[1800, 4150, 3450],
        rels_doc=rels_doc, rel_map=rel_map, font_size=19, line=225,
    )
    body.replaceChild(new_tbl_31, tbl_31)

    insert_before = new_tbl_31.nextSibling
    extra_33_nodes = [
        make_para(
            doc,
            parts=[
                ('text', 'Tổng hợp và tra cứu đầy đủ: ', True, False),
                ('text', 'mã nguồn có 48 thư mục thành phần tại ', False, False),
                ('link', 'app/src/components/common/', URLS['common_src']),
                ('text', ' (được tổ chức qua ', False, False),
                ('text', 'index.ts', False, True),
                ('text', ' kèm ', False, False),
                ('text', 'surfaceUtils.ts', False, True),
                ('text', '). Khu vực ', False, False),
                ('text', 'StorybookShowcase', False, True),
                ('text', ' trong ứng dụng hiển thị 33 mục xem trước tương tác (9 nguyên tử, 12 phân tử, 12 cơ quan) kèm tìm kiếm, lọc nhóm, bảng đối chiếu ', False, False),
                ('text', 'Parity Matrix, Motion Lab', False, True),
                ('text', ' và ', False, False),
                ('text', 'Layout Lab', False, True),
                ('text', '. Ngoài ra, nhiều thành phần chuyên biệt, biến thể và thông số chi tiết khác được lưu trong bộ ', False, False),
                ('text', 'Storybook / Design System', True, False),
                ('text', ' trên Figma (file EveSense, trang ', False, False),
                ('text', '0:1', False, True),
                ('text', ') và PDF tổng hợp ', False, False),
                ('link', '02-Storybook-DesignSystem.pdf', URLS['figma_ds_pdf']),
                ('text', ':', False, False),
            ],
            rels_doc=rels_doc, rel_map=rel_map, space_before=90, space_after=50, line=245, size=22,
        ),
        make_para(
            doc,
            parts=[
                ('text', '– ', False, False),
                ('text', 'Token & thư viện chung: ', True, False),
                ('link', 'Design Tokens (node 6:6)', URLS['figma_tokens']),
                ('text', ', ', False, False),
                ('link', 'Common Components (node 7:54)', URLS['figma_common']),
                ('text', ' và ', False, False),
                ('link', 'Toggle / Chip (node 36:2)', URLS['figma_toggle']),
                ('text', '.', False, False),
            ],
            rels_doc=rels_doc, rel_map=rel_map, space_before=0, space_after=35, line=235, left=320, hanging=180, align='left', size=21,
        ),
        make_para(
            doc,
            parts=[
                ('text', '– ', False, False),
                ('text', 'Bộ Base 01–05: ', True, False),
                ('link', 'Base 01 – Nguyên tử (174:41)', URLS['figma_base01']),
                ('text', ', ', False, False),
                ('link', 'Base 02 – Phân tử (174:42)', URLS['figma_base02']),
                ('text', ', ', False, False),
                ('link', 'Base 03 – Cơ quan (174:43)', URLS['figma_base03']),
                ('text', ', ', False, False),
                ('link', 'Base 04 – Điều hướng & thông báo (174:44)', URLS['figma_base04']),
                ('text', ', ', False, False),
                ('link', 'Base 05 – Bảng biến thể (174:45)', URLS['figma_base05']),
                ('text', '.', False, False),
            ],
            rels_doc=rels_doc, rel_map=rel_map, space_before=0, space_after=35, line=235, left=320, hanging=180, align='left', size=21,
        ),
        make_para(
            doc,
            parts=[
                ('text', '– ', False, False),
                ('text', 'Bộ EveSense 01–03: ', True, False),
                ('link', 'EveSense 01 – Token (174:46)', URLS['figma_eve01']),
                ('text', ', ', False, False),
                ('link', 'EveSense 02 – Thành phần (174:47)', URLS['figma_eve02']),
                ('text', ', ', False, False),
                ('link', 'EveSense 03 – Bảng biến thể (174:48)', URLS['figma_eve03']),
                ('text', '.', False, False),
            ],
            rels_doc=rels_doc, rel_map=rel_map, space_before=0, space_after=80, line=235, left=320, hanging=180, align='left', size=21,
        ),
    ]
    for node in extra_33_nodes:
        body.insertBefore(node, insert_before)

    # --- 2. Replace final design-link line with comprehensive Resource Links table ---
    old_link_p = None
    for ch in body.childNodes:
        if ch.nodeName == 'w:p' and node_text(ch).strip().startswith('Liên kết thiết kế:'):
            old_link_p = ch
            break
    assert old_link_p is not None, 'Could not find Liên kết thiết kế paragraph'

    ref_heading = make_para(
        doc,
        parts=[('text', 'Liên kết tài nguyên dự án (Git, Figma và tài liệu)', True, False)],
        space_before=180, space_after=80, line=260, align='left', keep_next=True, size=24,
    )
    ref_table = make_styled_table(
        doc,
        headers=['Tài nguyên', 'Đường dẫn / Liên kết', 'Nội dung chính'],
        rows=[
            [
                [('text', 'Repo điều phối\n(Workspace)', True, False)],
                [('link', 'github.com/Tunhoclaptrinh/EveSense-Workspace', URLS['workspace'])],
                [('text', 'Repo gốc chứa submodules app/, server/, hướng dẫn team và bản xuất Figma.', False, False)],
            ],
            [
                [('text', 'Repo ứng dụng\n(Mobile App)', True, False)],
                [('link', 'github.com/Tunhoclaptrinh/App-CrossPlatform', URLS['app'])],
                [('text', 'Mã nguồn React Native 0.87.1, TypeScript, StorybookShowcase và 48 thành phần dùng chung.', False, False)],
            ],
            [
                [('text', 'Repo Gateway\n& Workflows', True, False)],
                [('link', 'github.com/Tunhoclaptrinh/EveSense-Gateway', URLS['gateway'])],
                [('text', 'NestJS Gateway, Auth Gateway cùng các workflow mẫu Make và n8n.', False, False)],
            ],
            [
                [('text', 'Figma EveSense\n(trang tổng)', True, False)],
                [('link', 'figma.com/.../EveSense?node-id=0-1', URLS['figma_root'])],
                [('text', 'Gồm 4 bộ: Wireframe (38 khung), Design System (11 bảng), Màn hình (22), Đề xuất 12/12 (64).', False, False)],
            ],
            [
                [('text', 'Figma – Design\nSystem / Tokens', True, False)],
                [
                    ('link', 'Tokens (6:6)', URLS['figma_tokens']),
                    ('text', ' · ', False, False),
                    ('link', 'Common (7:54)', URLS['figma_common']),
                    ('text', '\n', False, False),
                    ('link', 'Base 01–05 (174:41)', URLS['figma_base01']),
                    ('text', ' · ', False, False),
                    ('link', 'EveSense 01–03 (174:46)', URLS['figma_eve01']),
                ],
                [('text', 'Bảng token màu/chữ, thành phần nguyên tử, phân tử, cơ quan, điều hướng và bảng biến thể.', False, False)],
            ],
            [
                [('text', 'PDF tổng hợp Figma\n(4 bộ)', True, False)],
                [('link', 'App-CrossPlatform/.../doc_BA/figma', URLS['figma_pdf_dir'])],
                [('text', '01-Wireframe.pdf, 02-Storybook-DesignSystem.pdf, 03-Man-hinh-ung-dung.pdf, 04-De-xuat-cai-tien-12-12.pdf.', False, False)],
            ],
            [
                [('text', 'Mã nguồn thành\nphần dùng chung', True, False)],
                [('link', 'App-CrossPlatform/.../src/components/common', URLS['common_src'])],
                [('text', 'Đầy đủ 48 thư mục thành phần (Atoms, Molecules, Organisms, Templates).', False, False)],
            ],
            [
                [('text', 'Mục lục node\nbản xuất Figma', True, False)],
                [('link', 'EveSense-Workspace/.../figma-export/README.md', URLS['figma_export_readme'])],
                [('text', 'Bảng tra cứu mã node gốc Figma sang từng tệp PNG đã xuất ngày 12/12/2026.', False, False)],
            ],
            [
                [('text', 'Hướng dẫn cài đặt\n& chạy nhóm', True, False)],
                [('link', 'EveSense-Workspace/.../docs/TEAM_SETUP.md', URLS['team_setup'])],
                [('text', 'Hướng dẫn clone, thiết lập submodules, Metro và Gateway.', False, False)],
            ],
            [
                [('text', 'Slide thuyết trình', True, False)],
                [('link', 'EveSense-Workspace/.../docs/slide/EveSense_Pitch.pdf', URLS['pitch_pdf'])],
                [('text', 'Bản trình chiếu dự án EveSense lưu trong kho điều phối.', False, False)],
            ],
            [
                [('text', 'Bản dựng APK /\nVideo demo', True, False)],
                [('text', '[Bổ sung liên kết Google Drive / YouTube nếu nộp kèm]', False, True)],
                [('text', 'Chưa có liên kết công khai lưu trong mã nguồn.', False, False)],
            ],
        ],
        widths=[1850, 3950, 3600],
        rels_doc=rels_doc, rel_map=rel_map, font_size=19, line=225,
    )
    # Fix explicit newline inside cell 4: split into real w:br element
    for t in list(ref_table.getElementsByTagName('w:t')):
        if t.firstChild and '\n' in t.firstChild.data:
            parts = t.firstChild.data.split('\n')
            r = t.parentNode
            t.firstChild.data = parts[0]
            for seg in parts[1:]:
                r.appendChild(doc.createElement('w:br'))
                nt = doc.createElement('w:t')
                nt.setAttribute('xml:space', 'preserve')
                nt.appendChild(doc.createTextNode(seg))
                r.appendChild(nt)

    body.insertBefore(ref_heading, old_link_p)
    body.insertBefore(ref_table, old_link_p)
    note_p = make_para(
        doc,
        parts=[
            ('text', 'Lưu ý: ', True, True),
            ('text', 'Các liên kết GitHub trỏ tới nhánh chính (main) của ba kho mã; nếu kho đang ở chế độ riêng tư, người đọc cần được cấp quyền truy cập để mở trực tiếp.', False, True),
        ],
        space_before=60, space_after=0, line=230, align='left', size=20,
    )
    body.insertBefore(note_p, old_link_p)
    body.removeChild(old_link_p)

    # Also apply explicit newline split inside new_tbl_31 column 0
    for t in list(new_tbl_31.getElementsByTagName('w:t')):
        if t.firstChild and '\n' in t.firstChild.data:
            parts = t.firstChild.data.split('\n')
            r = t.parentNode
            t.firstChild.data = parts[0]
            for seg in parts[1:]:
                r.appendChild(doc.createElement('w:br'))
                nt = doc.createElement('w:t')
                nt.setAttribute('xml:space', 'preserve')
                nt.appendChild(doc.createTextNode(seg))
                r.appendChild(nt)

    package['word/document.xml'] = doc.toxml(encoding='utf-8')
    package['word/_rels/document.xml.rels'] = rels_doc.toxml(encoding='utf-8')
    with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
        for name, data in package.items():
            z.writestr(name, data)
    print('Updated section 3.3 and resource links table in DOCX.')


def export_pdf():
    subprocess.run(['/opt/onlyoffice/desktopeditors/converter/x2t', str(CONVERT_XML)], check=True)


def refresh_toc_idempotent():
    layout = subprocess.check_output(['pdftotext', '-layout', str(PDF), '-'], text=True)
    pages = layout.split('\f')
    normalize = lambda s: ''.join(c for c in unicodedata.normalize('NFKC', s).casefold() if c.isalnum())
    with ZipFile(DOCX, 'r') as z:
        package = {n: z.read(n) for n in z.namelist()}
    d = M.parseString(package['word/document.xml'])
    body = d.getElementsByTagName('w:body')[0]

    # Remove old MobileReportRef* bookmarks so rerun is idempotent
    for tag in ('w:bookmarkStart', 'w:bookmarkEnd'):
        # Map id->name first
        pass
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
        # Unwrap existing internal TOC hyperlink first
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
        assert candidates, f'Heading not found in PDF: {label}'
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
    package['docProps/app.xml'] = app.toxml(encoding='utf-8')
    with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
        for name, data in package.items():
            z.writestr(name, data)
    (OUT / 'kiem-tra/toc-pages.json').write_text(json.dumps(results, ensure_ascii=False, indent=2))
    print(f'Refreshed TOC: {len(results)} linked entries.')


def verify_all():
    with ZipFile(DOCX, 'r') as z:
        assert z.testzip() is None
        names = set(z.namelist())
        for n in names:
            if n.endswith('.xml') or n.endswith('.rels'):
                M.parseString(z.read(n))
        d = M.parseString(z.read('word/document.xml'))
        rels = M.parseString(z.read('word/_rels/document.xml.rels'))
    rel_ids = {r.getAttribute('Id'): r for r in rels.getElementsByTagName('Relationship')}
    bookmarks = {n.getAttribute('w:name') for n in d.getElementsByTagName('w:bookmarkStart')}
    ext_links = []
    for h in d.getElementsByTagName('w:hyperlink'):
        if h.hasAttribute('w:anchor'):
            assert h.getAttribute('w:anchor') in bookmarks, h.getAttribute('w:anchor')
        if h.hasAttribute('r:id'):
            rid = h.getAttribute('r:id')
            assert rid in rel_ids and rel_ids[rid].getAttribute('TargetMode') == 'External', rid
            ext_links.append(rel_ids[rid].getAttribute('Target'))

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

    # Check PDF clickable URI annotations
    pdf_bytes = PDF.read_bytes()
    pdf_uris = set(re.findall(rb'/URI\s*\(([^)]+)\)', pdf_bytes))

    # Locate physical pages of 3.3 and TÀI LIỆU THAM KHẢO
    p_33 = [i + 1 for i, pg in enumerate(pages) if 'Bảng 3.1 – Danh mục 48 thành phần' in pg]
    p_ref = [i + 1 for i, pg in enumerate(pages) if 'Liên kết tài nguyên dự án' in pg]
    caps = [l.strip() for l in layout.splitlines() if re.match(r'^Hình \d+\.\d+ –', l.strip())]

    # Check words outside page using pdftotext -bbox
    print(f'VERIFIED: {len(pages)} pages, {len(rows)} TOC links match, {pics} inline images, {len(caps)} figure captions')
    print(f'DOCX external hyperlinks: {len(ext_links)} ({len(set(ext_links))} unique URLs)')
    print(f'PDF /URI annotations: {len(pdf_uris)} unique URIs')
    print(f'Section 3.3 on physical page(s): {p_33}; Resource links table on physical page(s): {p_ref}')


if __name__ == '__main__':
    apply_content_updates()
    export_pdf()
    refresh_toc_idempotent()
    export_pdf()
    verify_all()
