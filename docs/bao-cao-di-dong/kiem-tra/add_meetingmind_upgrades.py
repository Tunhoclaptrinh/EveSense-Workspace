"""Add strictly verified, high-impact MeetingMind-inspired upgrades to the EveSense report:
- Ch 3.2: Design principles + Typography table (from app/src/constants/theme.ts)
- Ch 3.3: Navigation Map diagram (from AppNavigator.tsx & MainTabs.tsx)
- Ch 4.1: Cross-platform comparison table + Android vs iOS native differences table
- Ch 4.2: 5-layer internal architecture diagram (from app/src/)
- Ch 5.1: Jest 191-suite breakdown table (exact count from jest-visuals-retry.log) + Real bugs fixed table (from git fix commits)
- Appendix A.6: Setup & 6-step demo guide (from app/package.json)
Then auto-renumber chapter captions/tables sequentially, refresh all TOC links, export PDF, verify everything, and render review sheets.
"""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.dom import minidom as M
from io import BytesIO
from PIL import Image, ImageDraw
import hashlib
import json
import re
import subprocess
import unicodedata

OUT = Path(__file__).resolve().parent.parent
DOCX = OUT / 'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
PDF = DOCX.with_suffix('.pdf')
ARCH_DIR = OUT / 'architecture-diagrams/preview'
CONVERT_XML = Path('/tmp/evesense-mobile-report/convert-final.xml')

NS_W = 'http://schemas.openxmlformats.org/wordprocessingml/2006/main'
NS_WP = 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing'
NS_A = 'http://schemas.openxmlformats.org/drawingml/2006/main'
NS_PIC = 'http://schemas.openxmlformats.org/drawingml/2006/picture'
NS_R = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships'
REL_IMAGE = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'
EMU_PER_IN = 914400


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


def set_para_text(p, new_text):
    ts = p.getElementsByTagName('w:t')
    if not ts:
        return
    ts[0].setAttribute('xml:space', 'preserve')
    while ts[0].firstChild:
        ts[0].removeChild(ts[0].firstChild)
    ts[0].appendChild(p.ownerDocument.createTextNode(new_text))
    for extra in ts[1:]:
        while extra.firstChild:
            extra.removeChild(extra.firstChild)


def add_run(doc, parent, text, bold=False, italic=False, size=22):
    r = el(doc, 'w:r', parent=parent)
    rPr = el(doc, 'w:rPr', parent=r)
    if bold:
        el(doc, 'w:b', parent=rPr)
        el(doc, 'w:bCs', parent=rPr)
    if italic:
        el(doc, 'w:i', parent=rPr)
        el(doc, 'w:iCs', parent=rPr)
    el(doc, 'w:sz', {'w:val': size}, parent=rPr)
    el(doc, 'w:szCs', {'w:val': size}, parent=rPr)
    t = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=r)
    t.appendChild(doc.createTextNode(text))


def make_para(doc, parts, space_before=0, space_after=60, line=240, align='both', left=0, hanging=0, keep_next=False, size=22, page_break=False):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    if page_break:
        el(doc, 'w:pageBreakBefore', parent=pPr)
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
    if isinstance(parts, str):
        add_run(doc, p, parts, size=size)
    else:
        for txt, b, it in parts:
            add_run(doc, p, txt, bold=b, italic=it, size=size)
    return p


def make_heading(doc, text, level=2, page_break=False, space_before=120, space_after=70):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    el(doc, 'w:pStyle', {'w:val': f'Heading{level}'}, parent=pPr)
    if page_break:
        el(doc, 'w:pageBreakBefore', parent=pPr)
    el(doc, 'w:keepNext', parent=pPr)
    el(doc, 'w:spacing', {'w:before': space_before, 'w:after': space_after, 'w:line': 250, 'w:lineRule': 'auto'}, parent=pPr)
    el(doc, 'w:jc', {'w:val': 'left'}, parent=pPr)
    r = el(doc, 'w:r', parent=p)
    t = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=r)
    t.appendChild(doc.createTextNode(text))
    return p


def make_caption(doc, text, is_table=False):
    return make_para(
        doc, [(text, False, True)],
        space_before=80 if is_table else 35,
        space_after=45 if is_table else 90,
        line=225, align='center', keep_next=is_table, size=21,
    )


def make_table(doc, headers, rows, widths, font_size=19, line=220, pad_v=48):
    tbl = el(doc, 'w:tbl')
    tblPr = el(doc, 'w:tblPr', parent=tbl)
    el(doc, 'w:tblW', {'w:w': sum(widths), 'w:type': 'dxa'}, parent=tblPr)
    el(doc, 'w:tblLayout', {'w:type': 'fixed'}, parent=tblPr)
    el(doc, 'w:tblLook', {'w:val': '04A0', 'w:firstRow': '1', 'w:lastRow': '0', 'w:firstColumn': '0', 'w:lastColumn': '0', 'w:noHBand': '0', 'w:noVBand': '1'}, parent=tblPr)
    grid = el(doc, 'w:tblGrid', parent=tbl)
    for w in widths:
        el(doc, 'w:gridCol', {'w:w': w}, parent=grid)

    def build_row(cells, is_hdr=False):
        tr = el(doc, 'w:tr', parent=tbl)
        trPr = el(doc, 'w:trPr', parent=tr)
        el(doc, 'w:cantSplit', parent=trPr)
        if is_hdr:
            el(doc, 'w:tblHeader', parent=trPr)
        for ci, val in enumerate(cells):
            tc = el(doc, 'w:tc', parent=tr)
            tcPr = el(doc, 'w:tcPr', parent=tc)
            el(doc, 'w:tcW', {'w:w': widths[ci], 'w:type': 'dxa'}, parent=tcPr)
            borders = el(doc, 'w:tcBorders', parent=tcPr)
            for s in ('top', 'left', 'bottom', 'right'):
                el(doc, f'w:{s}', {'w:val': 'single', 'w:sz': '4', 'w:space': '0', 'w:color': '000000'}, parent=borders)
            if is_hdr:
                el(doc, 'w:shd', {'w:val': 'clear', 'w:color': 'auto', 'w:fill': 'F2F4F8'}, parent=tcPr)
            mar = el(doc, 'w:tcMar', parent=tcPr)
            for s, v in (('top', pad_v), ('bottom', pad_v), ('left', 85), ('right', 85)):
                el(doc, f'w:{s}', {'w:w': v, 'w:type': 'dxa'}, parent=mar)
            el(doc, 'w:vAlign', {'w:val': 'center'}, parent=tcPr)
            if isinstance(val, str):
                parts = [(val, is_hdr, False)]
            else:
                parts = val
            tc.appendChild(make_para(
                doc, parts, space_before=0, space_after=0, line=line,
                align='center' if is_hdr else 'left',
                keep_next=is_hdr, size=font_size,
            ))

    build_row(headers, is_hdr=True)
    for r in rows:
        build_row(r, is_hdr=False)
    return tbl


def make_image_para(doc, rels_doc, package, img_bytes, media_name, descr, width_in, max_h_in, docpr_counter, page_break=False):
    im = Image.open(BytesIO(img_bytes))
    w_in = width_in
    h_in = w_in * im.height / im.width
    if h_in > max_h_in:
        h_in = max_h_in
        w_in = h_in * im.width / im.height
    cx, cy = int(w_in * EMU_PER_IN), int(h_in * EMU_PER_IN)
    existing_ids = {r.getAttribute('Id') for r in rels_doc.getElementsByTagName('Relationship')}
    idx = 1
    while f'rIdArchImg{idx}' in existing_ids:
        idx += 1
    rid = f'rIdArchImg{idx}'
    el(rels_doc, 'Relationship', {'Id': rid, 'Type': REL_IMAGE, 'Target': f'media/{media_name}'}, parent=rels_doc.documentElement)
    package['word/media/' + media_name] = img_bytes

    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    if page_break:
        el(doc, 'w:pageBreakBefore', parent=pPr)
    el(doc, 'w:keepNext', parent=pPr)
    el(doc, 'w:spacing', {'w:before': 55, 'w:after': 20, 'w:line': 230, 'w:lineRule': 'auto'}, parent=pPr)
    el(doc, 'w:jc', {'w:val': 'center'}, parent=pPr)
    pid = docpr_counter[0]
    docpr_counter[0] += 1
    inline_xml = (
        f'<w:r xmlns:w="{NS_W}" xmlns:wp="{NS_WP}" xmlns:a="{NS_A}" xmlns:pic="{NS_PIC}" xmlns:r="{NS_R}">'
        f'<w:drawing><wp:inline><wp:extent cx="{cx}" cy="{cy}"/>'
        f'<wp:docPr id="{pid}" name="{media_name}" descr="{descr}"/>'
        f'<wp:cNvGraphicFramePr/>'
        f'<a:graphic><a:graphicData uri="{NS_PIC}">'
        f'<pic:pic><pic:nvPicPr><pic:cNvPr id="0" name="{media_name}"/><pic:cNvPicPr/></pic:nvPicPr>'
        f'<pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
        f'<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm>'
        f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
        f'</a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'
    )
    p.appendChild(doc.importNode(M.parseString(inline_xml).documentElement, True))
    return p


def make_toc_row(doc, label, left=300, page_placeholder='57'):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    tabs = el(doc, 'w:tabs', parent=pPr)
    el(doc, 'w:tab', {'w:val': 'right', 'w:leader': 'dot', 'w:pos': '9185'}, parent=tabs)
    el(doc, 'w:spacing', {'w:before': '10', 'w:after': '10', 'w:line': '250', 'w:lineRule': 'auto'}, parent=pPr)
    el(doc, 'w:ind', {'w:left': str(left)}, parent=pPr)
    r1 = el(doc, 'w:r', parent=p)
    t1 = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=r1)
    t1.appendChild(doc.createTextNode(label))
    r2 = el(doc, 'w:r', parent=p)
    el(doc, 'w:tab', parent=r2)
    t2 = el(doc, 'w:t', parent=r2)
    t2.appendChild(doc.createTextNode(page_placeholder))
    return p


def insert_before_list(body, anchor, nodes):
    for n in nodes:
        body.insertBefore(n, anchor)


def find_node(body, predicate):
    for ch in body.childNodes:
        if predicate(ch):
            return ch
    raise RuntimeError('Anchor node not found')


def renumber_chapter_figures_and_tables(body):
    """Ensure sequential Hình X.Y – and Bảng X.Y – captions within Chapters 1–6."""
    cur_ch = 0
    fig_cnt = 0
    tbl_cnt = 0
    for ch in body.childNodes:
        if ch.nodeName != 'w:p':
            continue
        t = node_text(ch).strip()
        if t.startswith('TÀI LIỆU THAM KHẢO') or t.startswith('PHỤ LỤC.'):
            st = ch.getElementsByTagName('w:pStyle')
            if st and st[0].getAttribute('w:val') == 'Heading1':
                break
        st = ch.getElementsByTagName('w:pStyle')
        if st and st[0].getAttribute('w:val') == 'Heading1':
            m = re.match(r'^CHƯƠNG\s+(\d+)\.', t)
            if m:
                cur_ch = int(m.group(1))
                fig_cnt = 0
                tbl_cnt = 0
            continue
        if cur_ch == 0:
            continue
        mf = re.match(r'^Hình\s+\d+\.\d+\s*–\s*(.+)$', t)
        if mf:
            fig_cnt += 1
            set_para_text(ch, f'Hình {cur_ch}.{fig_cnt} – {mf.group(1)}')
            continue
        mt = re.match(r'^Bảng\s+\d+\.\d+\s*–\s*(.+)$', t)
        if mt:
            tbl_cnt += 1
            set_para_text(ch, f'Bảng {cur_ch}.{tbl_cnt} – {mt.group(1)}')


def apply_upgrades():
    with ZipFile(DOCX, 'r') as z:
        package = {n: z.read(n) for n in z.namelist()}

    doc = M.parseString(package['word/document.xml'])
    rels_doc = M.parseString(package['word/_rels/document.xml.rels'])
    body = doc.getElementsByTagName('w:body')[0]
    assert not any('A.6 Cài đặt và kịch bản chạy thử' in node_text(p) for p in body.childNodes if p.nodeName == 'w:p')

    existing_docpr = [int(n.getAttribute('id')) for n in doc.getElementsByTagName('wp:docPr') if n.getAttribute('id').isdigit()]
    docpr_counter = [max(existing_docpr, default=25000) + 100]

    # --- 1. Ch 3.2: 5 Design Principles + Typography table (from app/src/constants/theme.ts) ---
    fig_32 = find_node(body, lambda n: n.nodeName == 'w:p' and 'Token giao diện EveSense trong bộ thiết kế Figma' in node_text(n))
    # Insert before the image paragraph immediately preceding fig_32 caption
    anchor_32 = fig_32.previousSibling
    nodes_32 = [
        make_para(doc, [('Nguyên tắc thiết kế cốt lõi:', True, False)], space_before=80, space_after=35, line=235, keep_next=True, size=22),
        make_para(doc, '– Thao tác nhanh bằng ngón cái: các hành động ghi nhận chính (ảnh, giọng nói, văn bản) và thanh tab nổi nằm ở nửa dưới màn hình.', space_after=25, line=230, left=280, hanging=160, size=21, align='left'),
        make_para(doc, '– Trạng thái trung thực, không báo hoàn tất giả: tách biệt rõ Đã tiếp nhận, Chờ xác nhận, Đang gửi lại, Lỗi và Hoàn tất; luôn kèm chữ và màu.', space_after=25, line=230, left=280, hanging=160, size=21, align='left'),
        make_para(doc, '– An toàn dữ liệu khi mất mạng: lưu bản nháp và hàng đợi cục bộ trước khi gửi; hỏi xác nhận trước khi bỏ bản nháp hoặc xóa dữ liệu.', space_after=25, line=230, left=280, hanging=160, size=21, align='left'),
        make_para(doc, '– Thống nhất bằng token và thành phần dùng chung: mọi màu, cỡ chữ, bo góc và bóng lấy từ theme.ts để đổi sáng/tối, Flat/Glass đồng bộ.', space_after=25, line=230, left=280, hanging=160, size=21, align='left'),
        make_para(doc, '– Phân biệt rõ thao tác nhạy cảm và nội dung AI: yêu cầu bổ sung (hỏi lại) luôn cho người dùng xem và xác nhận trước khi chốt.', space_after=50, line=230, left=280, hanging=160, size=21, align='left'),
        make_caption(doc, 'Bảng 3.0 – Thang kiểu chữ (Typography) trong mã nguồn app/src/constants/theme.ts', is_table=True),
        make_table(
            doc,
            headers=['Token', 'Cỡ / Độ đậm', 'Line height', 'Mục đích sử dụng'],
            rows=[
                [[('display', True, False)], '34 px / 800', '42 px', 'Tiêu đề nhấn mạnh lớn nhất'],
                [[('h1 / header', True, False)], '28 / 26 px · 700', '36 / 34 px', 'Tiêu đề màn hình và đầu trang'],
                [[('h2', True, False)], '24 px / 700', '32 px', 'Tiêu đề khối nội dung lớn'],
                [[('h3 / title', True, False)], '20 px / 600', '28 / 26 px', 'Tiêu đề mục và thẻ quan trọng'],
                [[('h4 / subtitle', True, False)], '18 / 16 px · 600/500', '24 / 22 px', 'Tiêu đề phụ và nhóm lựa chọn'],
                [[('subtitle2 / body', True, False)], '14 px / 500–400', '20 px', 'Nội dung chính, biểu mẫu và trò chuyện'],
                [[('body2', True, False)], '13 px / 400', '18 px', 'Mô tả ngắn và dòng thông tin phụ'],
                [[('caption', True, False)], '12 px / 400', '16 px', 'Mốc thời gian, chú thích và ghi chú'],
                [[('overline', True, False)], '10 px / 700 (chữ hoa)', '14 px (giãn 1,2)', 'Nhãn nhóm nhỏ phía trên thẻ/mục'],
            ],
            widths=[1850, 1950, 1450, 4150],
            font_size=18, line=210, pad_v=36,
        ),
    ]
    insert_before_list(body, anchor_32, nodes_32)

    # --- 2. Ch 3.3: Navigation Map diagram (right before 3.4) ---
    h_34 = find_node(body, lambda n: n.nodeName == 'w:p' and node_text(n).strip().startswith('3.4 Ghi nhận và trò chuyện'))
    nav_bytes = (ARCH_DIR / '01-01-so-do-dieu-huong-evesense.png').read_bytes()
    nodes_nav = [
        make_para(doc, [('Sơ đồ điều hướng ứng dụng', True, False)], space_before=60, space_after=40, line=235, keep_next=True, size=22, page_break=True),
        make_para(doc, 'Ứng dụng mở mặc định tại tab Ghi nhận trong thanh tab nổi (MainTabs gồm 4 tab chính). Các màn chi tiết, cấu hình nâng cao và tài khoản Gateway mở theo ngăn xếp (stack); màn trò chuyện ghi nhận và chọn cách gửi mở dưới dạng bảng trượt để giữ ngữ cảnh. Các màn gỡ lỗi và StorybookShowcase chỉ bật khi phát triển (__DEV__).', size=21, space_after=60, line=235),
        make_image_para(doc, rels_doc, package, nav_bytes, 'arch_01_navigation_map.png', 'So do dieu huong ung dung EveSense', 6.45, 5.2, docpr_counter),
        make_caption(doc, 'Hình 3.0 – Sơ đồ điều hướng ứng dụng EveSense (từ AppNavigator và MainTabs)'),
    ]
    insert_before_list(body, h_34, nodes_nav)

    # --- 3. Ch 4.1: Cross-platform comparison + Android vs iOS differences (right before 4.2) ---
    h_42 = find_node(body, lambda n: n.nodeName == 'w:p' and node_text(n).strip().startswith('4.2 Tổ chức ứng dụng'))
    nodes_41 = [
        make_caption(doc, 'Bảng 4.0 – So sánh các hướng phát triển ứng dụng di động đa nền tảng', is_table=True),
        make_table(
            doc,
            headers=['Tiêu chí', 'React Native CLI (đã chọn)', 'Flutter', 'Native (Kotlin / Swift)'],
            rows=[
                [[('Ngôn ngữ', True, False)], 'TypeScript (dùng chung hệ sinh thái JS/TS)', 'Dart', 'Kotlin (Android) và Swift (iOS)'],
                [[('Thành phần UI', True, False)], 'Ánh xạ thành phần gốc hệ điều hành', 'Tự vẽ bằng engine đồ họa riêng', 'Thành phần gốc của từng nền tảng'],
                [[('Tái sử dụng mã', True, False)], 'Phần lớn UI, điều hướng, store, dịch vụ', 'Phần lớn mã giao diện và logic', 'Không dùng chung tầng UI'],
                [[('Tích hợp native', True, False)], 'Viết module Kotlin/Swift khi cần (widget, share, crypto)', 'Dùng plugin hoặc platform channel', 'Truy cập API hệ điều hành trực tiếp'],
                [[('Phù hợp nhóm', True, False)], 'Tái dụng được kiến thức React/TypeScript và Jest', 'Cần học thêm Dart và hệ widget riêng', 'Phải duy trì song song hai codebase'],
            ],
            widths=[1750, 2950, 2300, 2400],
            font_size=18, line=215, pad_v=40,
        ),
        make_caption(doc, 'Bảng 4.0 – Khác biệt mã gốc giữa Android và iOS trong kho mã hiện tại', is_table=True),
        make_table(
            doc,
            headers=['Hạng mục', 'Android (Kotlin / Gradle)', 'iOS (Xcode / Swift)'],
            rows=[
                [[('Widget màn hình chính', True, False)], 'Đã có CaptureWidgetProvider.kt và WidgetActionActivity.kt', 'Chưa có target/module Widget tương đương'],
                [[('Nhận chia sẻ (Share Inbox)', True, False)], 'Đã có ShareReceiverActivity.kt, ShareInbox.kt, EveSenseShareModule.kt', 'Chưa có Share Extension tương đương'],
                [[('Nhắc việc & lưu trữ/mã hóa', True, False)], 'Có EveSenseReminderModule.kt, ReminderReceivers.kt, EveSenseCryptoModule.kt', 'Mới có cấu hình khung Xcode (AppDelegate.swift)'],
                [[('Cầu nối thiết bị & ghi nhận', True, False)], 'Có EveSenseDeviceModule.kt và EveSenseCaptureModule.kt', 'Đã khai báo quyền Camera, Photo, Speech, Micro trong Info.plist'],
                [[('Bằng chứng chạy thử', True, False)], 'Có ảnh giao diện Android và quy trình chạy emulator/máy thật', 'Có cấu hình dự án Xcode; chưa có bằng chứng build/UAT iOS'],
            ],
            widths=[2150, 3850, 3400],
            font_size=18, line=215, pad_v=40,
        ),
    ]
    insert_before_list(body, h_42, nodes_41)

    # --- 4. Ch 4.2: 5-layer internal architecture diagram (right before 4.3) ---
    h_43 = find_node(body, lambda n: n.nodeName == 'w:p' and node_text(n).strip().startswith('4.3 Luồng gửi và xử lý thông minh'))
    arch_bytes = (ARCH_DIR / '02-02-kien-truc-phan-lop-evesense.png').read_bytes()
    nodes_42 = [
        make_para(doc, [('Kiến trúc phân lớp bên trong ứng dụng', True, False)], space_before=60, space_after=40, line=235, keep_next=True, size=22, page_break=True),
        make_para(doc, 'Bên trong kho mã app/src/, mã nguồn được tách thành 5 tầng rõ ràng để phần giao diện không gọi mạng trực tiếp và các khác biệt hệ điều hành được cô lập ở tầng thấp nhất.', size=21, space_after=60, line=235),
        make_image_para(doc, rels_doc, package, arch_bytes, 'arch_02_layered_architecture.png', 'Kien truc phan lop ben trong ung dung EveSense', 6.45, 5.2, docpr_counter),
        make_caption(doc, 'Hình 4.0 – Kiến trúc 5 tầng bên trong ứng dụng EveSense (app/src/)'),
    ]
    insert_before_list(body, h_43, nodes_42)

    # --- 5. Ch 5.1: Jest 191-suite breakdown + Real bugs fixed (right before 5.2) ---
    h_52 = find_node(body, lambda n: n.nodeName == 'w:p' and node_text(n).strip().startswith('5.2 Giới hạn và kiểm tra tiếp theo'))
    # Re-verify exact Jest bucket counts directly from jest-visuals-retry.log
    jlog = (OUT / 'kiem-tra/jest-visuals-retry.log').read_text(encoding='utf-8')
    suites = re.findall(r'^PASS\s+(__tests__/[^\s]+)', jlog, re.M)
    assert len(suites) == 191, len(suites)
    def jbucket(s):
        n = s.lower()
        if any(k in n for k in ('router','cloud-router','local-parser','local-model','local-runtime','on-device-ai','ai-','preprocess','capture-detection','intent','duplicate','feedback-reply')):
            return 'AI, chọn luồng & xử lý đầu vào'
        if any(k in n for k in ('gateway','device','pairing','auth','crypto','security','biometric','permission','policy','connection','api-client','socket','webhook','evidence','archive','backup','account')):
            return 'Gateway, kết nối, bảo mật & lưu trữ'
        if any(k in n for k in ('queue','dispatch','history','retry','sync','hitl','send','recording','voice','speech','hands-free','media','file-attach','image','photo','ocr','shake','widget','reminder','share','notification','update','mic-','capture','recent-captures','local-item')):
            return 'Ghi nhận, hàng đợi, gửi lại & thiết bị'
        if any(k in n for k in ('template','workflow','blueprint','make-','n8n','field','task','library')):
            return 'Mẫu tác vụ, thư viện & blueprint'
        return 'Giao diện, thành phần chung, điều hướng & tiện ích'
    from collections import Counter
    jcnt = Counter(jbucket(s) for s in suites)
    assert sum(jcnt.values()) == 191

    nodes_51 = [
        make_caption(doc, 'Bảng 5.0 – Phân nhóm 191 bộ kiểm thử tự động Jest (3.871 ca đạt)', is_table=True),
        make_table(
            doc,
            headers=['Nhóm kiểm thử', 'Số bộ', 'Phạm vi tiêu biểu'],
            rows=[
                ['Giao diện, thành phần chung, điều hướng & tiện ích', str(jcnt['Giao diện, thành phần chung, điều hướng & tiện ích']), 'Component dùng chung, layout, tab/sheet, theme, tương phản màu, store và i18n'],
                ['Ghi nhận, hàng đợi, gửi lại & thiết bị', str(jcnt['Ghi nhận, hàng đợi, gửi lại & thiết bị']), 'Chụp/ghi âm/tệp, hàng đợi ngoại tuyến, thử lại, HITL, widget, nhắc việc và chia sẻ'],
                ['Gateway, kết nối, bảo mật & lưu trữ', str(jcnt['Gateway, kết nối, bảo mật & lưu trữ']), 'Đăng nhập/ghép QR, quản trị thiết bị, chính sách kết nối, mã hóa, sao lưu và kho hồ sơ'],
                ['AI, chọn luồng & xử lý đầu vào', str(jcnt['AI, chọn luồng & xử lý đầu vào']), 'Bộ chọn luồng, viết lại yêu cầu, đồ thị trạng thái, phân tích cục bộ và chống trùng'],
                ['Mẫu tác vụ, thư viện & blueprint', str(jcnt['Mẫu tác vụ, thư viện & blueprint']), 'Trình soạn mẫu, trường dữ liệu, kiểm tra blueprint và tùy chỉnh tác vụ'],
                [[('Tổng cộng', True, False)], [(str(sum(jcnt.values())), True, False)], [('191/191 bộ đạt (3.871/3.871 ca) trong lần chạy lại --runInBand', True, False)]],
            ],
            widths=[3550, 950, 4900],
            font_size=18, line=215, pad_v=38,
        ),
        make_caption(doc, 'Bảng 5.0 – Một số lỗi thực tế đã phát hiện và xử lý (ghi nhận từ lịch sử mã nguồn)', is_table=True),
        make_table(
            doc,
            headers=['Lỗi ghi nhận', 'Cách khắc phục'],
            rows=[
                ['Nút Gửi bị đổi sang kiểu viền, giảm độ nổi bật khi thao tác', 'Khôi phục kiểu tô màu chính cho nút Gửi và bổ sung kiểm thử hồi quy giao diện (PR #32).'],
                ['Số tiền đọc từ ảnh không được giữ lại trong bản nháp', 'Cập nhật luồng trích xuất để giữ nguyên giá trị số tiền trên bản nháp trước khi gửi (PR #12).'],
                ['Tiêu đề màn trò chuyện chưa hiển thị đúng tên tác vụ đã cài', 'Đồng bộ tiêu đề chat theo tên tác vụ thực tế của người dùng (PR #13).'],
                ['Nút quay lại trên thanh tìm kiếm bị ẩn và bo góc chưa đồng nhất', 'Khôi phục nút quay lại và chuẩn hóa bán kính bo tròn dạng pill ở header.'],
                ['Thẻ kính trên Android bị lem bóng đổ (elevation shadow bleed)', 'Điều chỉnh cách dựng nền/elevation và tách lớp thẻ ở thư viện mẫu.'],
            ],
            widths=[4050, 5350],
            font_size=18, line=215, pad_v=38,
        ),
    ]
    insert_before_list(body, h_52, nodes_51)

    # --- 6. Appendix A.6: Setup & 6-step Demo guide ---
    final_sect = next(ch for ch in reversed(body.childNodes) if ch.nodeName == 'w:sectPr')
    nodes_a6 = [
        make_heading(doc, 'A.6 Cài đặt và kịch bản chạy thử trình diễn', level=2, page_break=True),
        make_para(doc, [('Yêu cầu môi trường (theo app/package.json): ', True, False), ('Node.js ≥ 22.11.0, JDK và Android SDK để chạy máy ảo hoặc thiết bị Android (cài đặt chi tiết và cách chạy cùng Gateway có trong hướng dẫn tại kho EveSense-Workspace).', False, False)], size=21, space_after=60, line=235),
        make_caption(doc, 'Bảng PL.1 – Các lệnh chạy và kiểm tra chính trong thư mục app/', is_table=True),
        make_table(
            doc,
            headers=['Lệnh', 'Tác dụng'],
            rows=[
                ['npm install', 'Cài đặt các gói phụ thuộc của ứng dụng di động'],
                ['npm start', 'Khởi động Metro Bundler phục vụ phát triển'],
                ['npm run android', 'Biên dịch và chạy ứng dụng trên máy ảo/thiết bị Android'],
                ['npm run android:fast / android:device', 'Chạy nhanh theo kiến trúc x86_64 (emulator) hoặc arm64-v8a (máy thật)'],
                ['npm run lint', 'Kiểm tra quy tắc mã nguồn bằng ESLint'],
                ['npx tsc --noEmit', 'Kiểm tra kiểu TypeScript trên toàn bộ mã nguồn'],
                ['npm test', 'Chạy bộ kiểm thử tự động Jest (191 bộ, 3.871 ca)'],
            ],
            widths=[3550, 5850],
            font_size=19, line=225, pad_v=45,
        ),
        make_para(doc, [('Kịch bản trình diễn gợi ý (6 bước):', True, False)], space_before=140, space_after=50, line=235, keep_next=True, size=22),
        make_para(doc, '1. Mở ứng dụng tại tab Ghi nhận; giới thiệu thanh tab nổi (Ghi nhận, Hoạt động, Thư viện mẫu, Cài đặt) và hàng tác vụ nhanh.', space_after=35, line=235, left=300, hanging=200, size=21, align='left'),
        make_para(doc, '2. Chạm một mẫu tác vụ hoặc mở bảng trượt trò chuyện; nhập văn bản, chụp/đính kèm ảnh hoặc ghi âm và kiểm tra bản nháp xem lại trước khi gửi.', space_after=35, line=235, left=300, hanging=200, size=21, align='left'),
        make_para(doc, '3. Minh họa chọn nơi nhận và luồng hỏi lại khi thông tin chưa rõ (chọn phương án gợi ý hoặc bổ sung câu trả lời).', space_after=35, line=235, left=300, hanging=200, size=21, align='left'),
        make_para(doc, '4. Gửi bản ghi và chuyển sang tab Hoạt động để xem trạng thái lần gửi, hồ sơ và dữ liệu lưu trên máy.', space_after=35, line=235, left=300, hanging=200, size=21, align='left'),
        make_para(doc, '5. Mở tab Cài đặt → Giao diện của tôi để đổi màu chủ đề, chế độ sáng/tối và bề mặt; mở mục kết nối/tài khoản để trình diễn cấu hình Gateway và quản lý thiết bị.', space_after=35, line=235, left=300, hanging=200, size=21, align='left'),
        make_para(doc, '6. Ở chế độ phát triển (__DEV__), mở StorybookShowcase để minh họa 33 mục xem trước thành phần dùng chung và đổi biến thể trực tiếp.', space_after=35, line=235, left=300, hanging=200, size=21, align='left'),
    ]
    insert_before_list(body, final_sect, nodes_a6)

    # Add A.6 to TOC right after A.5
    a5_toc = find_node(body, lambda n: n.nodeName == 'w:p' and 'A.5 Biểu đồ tuần tự App – Gateway' in node_text(n) and n.getElementsByTagName('w:tab'))
    body.insertBefore(make_toc_row(doc, 'A.6 Cài đặt và kịch bản chạy thử trình diễn'), a5_toc.nextSibling)

    # Sequential renumbering of all chapter Hình X.Y – and Bảng X.Y – captions!
    renumber_chapter_figures_and_tables(body)

    # Save assets log
    arch_log = [
        {'source': 'architecture-diagrams/preview/01-01-so-do-dieu-huong-evesense.png', 'media': 'arch_01_navigation_map.png', 'sha256': hashlib.sha256(nav_bytes).hexdigest(), 'bytes': len(nav_bytes)},
        {'source': 'architecture-diagrams/preview/02-02-kien-truc-phan-lop-evesense.png', 'media': 'arch_02_layered_architecture.png', 'sha256': hashlib.sha256(arch_bytes).hexdigest(), 'bytes': len(arch_bytes)},
    ]
    (OUT / 'kiem-tra/architecture-assets.json').write_text(json.dumps(arch_log, ensure_ascii=False, indent=2))

    package['word/document.xml'] = doc.toxml(encoding='utf-8')
    package['word/_rels/document.xml.rels'] = rels_doc.toxml(encoding='utf-8')
    with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
        for n, data in package.items():
            z.writestr(n, data)
    print('Applied all MeetingMind-inspired upgrades and renumbered chapter captions.')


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

    old_ids = {n.getAttribute('w:id') for n in d.getElementsByTagName('w:bookmarkStart') if n.getAttribute('w:name').startswith('MobileReportRef')}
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
                for c in list(h.childNodes):
                    row.insertBefore(c, h)
                row.removeChild(h)
        ts = list(row.getElementsByTagName('w:t'))
        if not ts or not row.getElementsByTagName('w:tab') or not ts[-1].firstChild or not ts[-1].firstChild.data.isdigit():
            continue
        if not any(t.getAttribute('w:leader') == 'dot' for t in row.getElementsByTagName('w:tab')):
            continue
        label = ''.join(t.firstChild.data if t.firstChild else '' for t in ts[:-1])
        candidates = []
        for idx, pg in enumerate(pages):
            lines = [s.strip() for s in pg.splitlines() if s.strip()]
            if any(normalize(' '.join(lines[a:a + k])) == normalize(label) for a in range(len(lines)) for k in range(1, 4)):
                candidates.append(idx)
        assert candidates, f'Heading missing in PDF: {label}'
        page_index = max(candidates)
        targets = [p for p in ps if normalize(node_text(p)) == normalize(label) and p is not row]
        assert len(targets) == 1, (label, len(targets))
        target = targets[0]
        ts[-1].firstChild.data = str(page_index)
        bid = 40000 + len(results)
        name = f'MobileReportRef{bid}'
        b1 = d.createElement('w:bookmarkStart')
        b1.setAttribute('w:id', str(bid))
        b1.setAttribute('w:name', name)
        target.insertBefore(b1, next((n for n in target.childNodes if n.nodeName != 'w:pPr'), None))
        b2 = d.createElement('w:bookmarkEnd')
        b2.setAttribute('w:id', str(bid))
        target.appendChild(b2)
        lk = d.createElement('w:hyperlink')
        lk.setAttribute('w:anchor', name)
        lk.setAttribute('w:history', '1')
        for n in list(row.childNodes):
            if n.nodeName == 'w:r':
                lk.appendChild(n)
        row.appendChild(lk)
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
        pics = len(d.getElementsByTagName('wp:inline'))
    bookmarks = {n.getAttribute('w:name') for n in d.getElementsByTagName('w:bookmarkStart')}
    rel_ids = {r.getAttribute('Id'): r for r in rels.getElementsByTagName('Relationship')}
    for h in d.getElementsByTagName('w:hyperlink'):
        if h.hasAttribute('w:anchor'):
            assert h.getAttribute('w:anchor') in bookmarks
        if h.hasAttribute('r:id'):
            assert h.getAttribute('r:id') in rel_ids

    layout = subprocess.check_output(['pdftotext', '-layout', str(PDF), '-'], text=True)
    pages = [p for p in layout.split('\f') if p.strip()]
    (OUT / 'kiem-tra/pdf-text.txt').write_text(layout)
    rows = json.loads((OUT / 'kiem-tra/toc-pages.json').read_text())
    normalize = lambda s: ''.join(c for c in s.casefold() if c.isalnum())
    for row in rows:
        lines = [s.strip() for s in pages[row['physical_page'] - 1].splitlines() if s.strip()]
        assert any(normalize(' '.join(lines[a:a + k])) == normalize(row['label']) for a in range(len(lines)) for k in range(1, 4)), row
    assert all([x.strip() for x in pg.splitlines() if x.strip()][-1] == str(i) for i, pg in enumerate(pages) if i > 0)
    assert 'Thạc sĩ' not in layout and 'Product Owner' not in layout and '(BA)' not in layout
    assert 'ThS. Trần Quang Đại' in layout

    ch_figs = [l.strip() for l in layout.splitlines() if re.match(r'^Hình \d+\.\d+ –', l.strip())]
    pl_figs = [l.strip() for l in layout.splitlines() if re.match(r'^Hình PL\.\d+ –', l.strip())]
    ch_tbls = [l.strip() for l in layout.splitlines() if re.match(r'^Bảng \d+\.\d+ –', l.strip())]
    pdf_uris = set(re.findall(rb'/URI\s*\(([^)]+)\)', PDF.read_bytes()))
    print(f'VERIFIED: {len(pages)} pages, {len(rows)}/50 TOC links match, {pics} inline images, {len(ch_figs)}+{len(pl_figs)} figures, {len(ch_tbls)} chapter tables, {len(pdf_uris)} unique PDF URIs.')

    # Find pages containing our newly added sections to visually inspect
    key_markers = [
        'Nguyên tắc thiết kế cốt lõi:',
        'Sơ đồ điều hướng ứng dụng',
        'So sánh các hướng phát triển',
        'Kiến trúc phân lớp bên trong ứng dụng',
        'Phân nhóm 191 bộ kiểm thử',
        'A.6 Cài đặt và kịch bản chạy thử',
    ]
    to_render = []
    for m in key_markers:
        hits = [i + 1 for i, pg in enumerate(pages) if m in pg]
        print(f'  Marker "{m}" -> physical page(s) {hits}')
        to_render.extend(hits)
    to_render = sorted(set([4] + to_render))
    rdir = Path('/tmp/evesense-mobile-report/upgrades-render')
    rdir.mkdir(parents=True, exist_ok=True)
    imgs = []
    for pnum in to_render:
        subprocess.run(['pdftoppm', '-f', str(pnum), '-l', str(pnum), '-r', '85', '-png', '-singlefile', str(PDF), str(rdir / f'p{pnum}')], check=True)
        imgs.append((pnum, Image.open(rdir / f'p{pnum}.png').convert('RGB')))
    for s_idx in range(0, len(imgs), 6):
        chunk = imgs[s_idx:s_idx + 6]
        canvas = Image.new('RGB', (1440, 1380), '#bbb')
        dr = ImageDraw.Draw(canvas)
        for i, (pnum, im) in enumerate(chunk):
            im.thumbnail((464, 650))
            canvas.paste(im, ((i % 3) * 480 + 8, (i // 3) * 690 + 26))
            dr.text(((i % 3) * 480 + 10, (i // 3) * 690 + 6), f'Physical {pnum} (printed {pnum - 1})', fill='black')
        canvas.save(rdir / f'sheet-{s_idx // 6 + 1}.jpg')
    print(f'Rendered upgrade sheets for pages: {to_render}')


if __name__ == '__main__':
    apply_upgrades()
    export_pdf()
    refresh_toc()
    export_pdf()
    verify_and_render()
