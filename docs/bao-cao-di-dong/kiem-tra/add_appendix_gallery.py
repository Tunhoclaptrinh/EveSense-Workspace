"""Append a structured Visual & Diagram Appendix pulling unused images verbatim from the old PTNV report and Figma Design System exports."""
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
ROOT = OUT.parents[2]
OLD_DOCX = ROOT / 'app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx'
DS_DIR = ROOT / 'docs/ui-ux/figma-export/02-storybook-design-system'
DOCX = OUT / 'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
PDF = DOCX.with_suffix('.pdf')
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


def heading(doc, text, level=1, page_break=False, space_before=120, space_after=100):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    el(doc, 'w:pStyle', {'w:val': f'Heading{level}'}, parent=pPr)
    if page_break:
        el(doc, 'w:pageBreakBefore', parent=pPr)
    el(doc, 'w:keepNext', parent=pPr)
    el(doc, 'w:spacing', {'w:before': space_before, 'w:after': space_after, 'w:line': 260, 'w:lineRule': 'auto'}, parent=pPr)
    el(doc, 'w:jc', {'w:val': 'left' if level >= 2 else 'both'}, parent=pPr)
    r = el(doc, 'w:r', parent=p)
    t = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=r)
    t.appendChild(doc.createTextNode(text))
    return p


def body_para(doc, text, italic=False, align='both', size=23, space_before=0, space_after=90, line=250, keep_next=False):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    if keep_next:
        el(doc, 'w:keepNext', parent=pPr)
    el(doc, 'w:spacing', {'w:before': space_before, 'w:after': space_after, 'w:line': line, 'w:lineRule': 'auto'}, parent=pPr)
    el(doc, 'w:jc', {'w:val': align}, parent=pPr)
    r = el(doc, 'w:r', parent=p)
    rPr = el(doc, 'w:rPr', parent=r)
    if italic:
        el(doc, 'w:i', parent=rPr)
        el(doc, 'w:iCs', parent=rPr)
    el(doc, 'w:sz', {'w:val': size}, parent=rPr)
    el(doc, 'w:szCs', {'w:val': size}, parent=rPr)
    t = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=r)
    t.appendChild(doc.createTextNode(text))
    return p


def caption_para(doc, text, space_after=140):
    return body_para(doc, text, italic=True, align='center', size=21, space_before=40, space_after=space_after, line=230)


def build_image_para(doc, rels_doc, package, img_bytes, media_name, descr, width_in, max_height_in, next_docpr_id, keep_next=True, align='center'):
    im = Image.open(BytesIO(img_bytes))
    w_in = width_in
    h_in = w_in * im.height / im.width
    if h_in > max_height_in:
        h_in = max_height_in
        w_in = h_in * im.width / im.height
    cx = int(w_in * EMU_PER_IN)
    cy = int(h_in * EMU_PER_IN)
    return _make_inline_p(doc, rels_doc, package, [(img_bytes, media_name, descr, cx, cy)], next_docpr_id, keep_next=keep_next, align=align)


def build_image_row_para(doc, rels_doc, package, items, total_width_in, gap_in, max_height_in, docpr_counter, keep_next=True):
    """Place multiple images side-by-side in a single centered paragraph (matching original report style)."""
    dims = []
    ratios = []
    for data, _, _ in items:
        im = Image.open(BytesIO(data))
        dims.append((im.width, im.height))
        ratios.append(im.width / im.height)
    # Match heights across the row!
    avail_w = total_width_in - gap_in * (len(items) - 1)
    h_in = min(max_height_in, avail_w / sum(ratios))
    packed = []
    for (data, mname, descr), ratio in zip(items, ratios):
        w_in = h_in * ratio
        packed.append((data, mname, descr, int(w_in * EMU_PER_IN), int(h_in * EMU_PER_IN)))
    return _make_inline_p(doc, rels_doc, package, packed, docpr_counter, keep_next=keep_next, align='center', add_space=True)


def _make_inline_p(doc, rels_doc, package, packed, docpr_counter, keep_next=True, align='center', add_space=False):
    existing_ids = {r.getAttribute('Id') for r in rels_doc.getElementsByTagName('Relationship')}
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    if keep_next:
        el(doc, 'w:keepNext', parent=pPr)
    el(doc, 'w:spacing', {'w:before': 60, 'w:after': 20, 'w:line': 240, 'w:lineRule': 'auto'}, parent=pPr)
    el(doc, 'w:jc', {'w:val': align}, parent=pPr)

    for idx, (img_bytes, media_name, descr, cx, cy) in enumerate(packed):
        if add_space and idx > 0:
            sp_r = el(doc, 'w:r', parent=p)
            sp_t = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=sp_r)
            sp_t.appendChild(doc.createTextNode('  '))
        package['word/media/' + media_name] = img_bytes
        r_idx = 1
        while f'rIdAppImg{r_idx}' in existing_ids:
            r_idx += 1
        rid = f'rIdAppImg{r_idx}'
        existing_ids.add(rid)
        el(rels_doc, 'Relationship', {
            'Id': rid,
            'Type': REL_IMAGE,
            'Target': f'media/{media_name}',
        }, parent=rels_doc.documentElement)

        pic_id = docpr_counter[0]
        docpr_counter[0] += 1
        inline_xml = (
            f'<w:r xmlns:w="{NS_W}" xmlns:wp="{NS_WP}" xmlns:a="{NS_A}" xmlns:pic="{NS_PIC}" xmlns:r="{NS_R}">'
            f'<w:drawing><wp:inline><wp:extent cx="{cx}" cy="{cy}"/>'
            f'<wp:docPr id="{pic_id}" name="{media_name}" descr="{descr.replace("&", "&amp;").replace(chr(34), "&quot;")}"/>'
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


def make_toc_row(doc, label, bold=False, left=0, page_placeholder='45'):
    p = el(doc, 'w:p')
    pPr = el(doc, 'w:pPr', parent=p)
    tabs = el(doc, 'w:tabs', parent=pPr)
    el(doc, 'w:tab', {'w:val': 'right', 'w:leader': 'dot', 'w:pos': '9185'}, parent=tabs)
    el(doc, 'w:spacing', {'w:before': '60' if bold else '20', 'w:after': '60' if bold else '20', 'w:line': '280', 'w:lineRule': 'auto'}, parent=pPr)
    el(doc, 'w:ind', {'w:left': str(left)}, parent=pPr)
    r1 = el(doc, 'w:r', parent=p)
    if bold:
        rPr1 = el(doc, 'w:rPr', parent=r1); el(doc, 'w:b', parent=rPr1); el(doc, 'w:bCs', parent=rPr1)
    t1 = el(doc, 'w:t', {'xml:space': 'preserve'}, parent=r1); t1.appendChild(doc.createTextNode(label))
    r2 = el(doc, 'w:r', parent=p)
    if bold:
        rPr2 = el(doc, 'w:rPr', parent=r2); el(doc, 'w:b', parent=rPr2); el(doc, 'w:bCs', parent=rPr2)
    el(doc, 'w:tab', parent=r2)
    t2 = el(doc, 'w:t', parent=r2); t2.appendChild(doc.createTextNode(page_placeholder))
    return p


def add_appendix():
    with ZipFile(DOCX, 'r') as z:
        package = {n: z.read(n) for n in z.namelist()}
    with ZipFile(OLD_DOCX, 'r') as zold:
        old_media = {n: zold.read(n) for n in zold.namelist() if n.startswith('word/media/')}

    doc = M.parseString(package['word/document.xml'])
    rels_doc = M.parseString(package['word/_rels/document.xml.rels'])
    body = doc.getElementsByTagName('w:body')[0]

    # Guard against double append
    if any('PHỤ LỤC. TỔNG HỢP HÌNH ẢNH' in node_text(p) for p in body.childNodes if p.nodeName == 'w:p'):
        raise RuntimeError('Appendix already exists in DOCX.')

    # Unique docPr counter above all existing IDs
    existing_docpr = [int(n.getAttribute('id')) for n in doc.getElementsByTagName('wp:docPr') if n.getAttribute('id').isdigit()]
    docpr_counter = [max(existing_docpr, default=20000) + 100]

    assets_log = []
    def reg(src_label, data, media_name):
        assets_log.append({
            'source': src_label,
            'media': media_name,
            'sha256': hashlib.sha256(data).hexdigest(),
            'bytes': len(data),
        })
        return data, media_name

    # Load all 19 exact source images
    img4 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/image4.png', old_media['word/media/image4.png'], 'appendix_01_bpmn_as_is.png')
    img6 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/image6.png', old_media['word/media/image6.png'], 'appendix_02_bpmn_to_be_router.png')
    img7 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/image7.png', old_media['word/media/image7.png'], 'appendix_03_bpmn_dn_1.png')
    img8 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/image8.png', old_media['word/media/image8.png'], 'appendix_04_bpmn_dn_2.png')

    fig24 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/fig24.jpg', old_media['word/media/fig24.jpg'], 'appendix_05_figma_wireframe_all.jpg')
    fig25 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/fig25.jpg', old_media['word/media/fig25.jpg'], 'appendix_06_figma_sketch_all.jpg')
    fig26 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/fig26.jpg', old_media['word/media/fig26.jpg'], 'appendix_07_figma_ds_all.jpg')
    fig27 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/fig27.jpg', old_media['word/media/fig27.jpg'], 'appendix_08_figma_hifi_all.jpg')

    ds01 = reg('docs/ui-ux/figma-export/02-storybook-design-system/01-tokens-design-tokens.png', (DS_DIR / '01-tokens-design-tokens.png').read_bytes(), 'appendix_09_ds_tokens.png')
    ds02 = reg('docs/ui-ux/figma-export/02-storybook-design-system/02-tokens-common-components.png', (DS_DIR / '02-tokens-common-components.png').read_bytes(), 'appendix_10_ds_common.png')
    ds07 = reg('docs/ui-ux/figma-export/02-storybook-design-system/07-base-04-dieu-huong-va-thong-bao-header-nav-toast.png', (DS_DIR / '07-base-04-dieu-huong-va-thong-bao-header-nav-toast.png').read_bytes(), 'appendix_11_ds_base04.png')
    ds11 = reg('docs/ui-ux/figma-export/02-storybook-design-system/11-base-05-bang-bien-the.png', (DS_DIR / '11-base-05-bang-bien-the.png').read_bytes(), 'appendix_12_ds_base05.png')
    ds09 = reg('docs/ui-ux/figma-export/02-storybook-design-system/09-evesense-02-thanh-phan.png', (DS_DIR / '09-evesense-02-thanh-phan.png').read_bytes(), 'appendix_13_ds_evesense02.png')
    ds10 = reg('docs/ui-ux/figma-export/02-storybook-design-system/10-evesense-03-bang-bien-the.png', (DS_DIR / '10-evesense-03-bang-bien-the.png').read_bytes(), 'appendix_14_ds_evesense03.png')

    ss6 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/ss6.jpg', old_media['word/media/ss6.jpg'], 'appendix_15_ss_nang_cao.jpg')
    ss15 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/ss15.jpg', old_media['word/media/ss15.jpg'], 'appendix_16_ss_nhap_da_gui.jpg')
    ss16 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/ss16.jpg', old_media['word/media/ss16.jpg'], 'appendix_17_ss_tuy_chon.jpg')
    ss19 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/ss19.jpg', old_media['word/media/ss19.jpg'], 'appendix_18_ss_cu_chi_1.jpg')
    ss20 = reg('app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx#word/media/ss20.jpg', old_media['word/media/ss20.jpg'], 'appendix_19_ss_cu_chi_2.jpg')

    nodes = [
        # --- Page 1 of Appendix: Title + A.1 (BPMN 1 & 2) ---
        heading(doc, 'PHỤ LỤC. TỔNG HỢP HÌNH ẢNH, SƠ ĐỒ VÀ BẢNG THIẾT KẾ', level=1, page_break=True, space_before=0, space_after=100),
        body_para(doc, 'Phụ lục này tập hợp nguyên bản các sơ đồ BPMN, bảng tổng quan Figma, bảng Storybook / Design System và màn hình ứng dụng bổ sung từ báo cáo PTNV gốc cùng kho tài nguyên thiết kế (app/doc_BA/ và docs/ui-ux/), giúp tra cứu nhanh mà không làm nặng phần nội dung chính.', size=22, space_after=100, line=240),
        heading(doc, 'A.1 Sơ đồ quy trình nghiệp vụ bổ sung', level=2, page_break=False, space_before=60, space_after=60),
        build_image_para(doc, rels_doc, package, img4[0], img4[1], 'AS-IS quy trình ghi nhận thủ công', 6.35, 3.0, docpr_counter),
        caption_para(doc, 'Hình PL.1 – AS-IS: thông tin đi vòng qua chat/biểu mẫu và được nhập lại'),
        build_image_para(doc, rels_doc, package, img6[0], img6[1], 'TO-BE bộ định tuyến AI', 6.35, 3.65, docpr_counter),
        caption_para(doc, 'Hình PL.2 – TO-BE: bộ định tuyến AI và câu hỏi bổ sung khi thiếu hoặc chưa chắc thông tin', space_after=40),

        # --- Page 2 of Appendix: A.1 (BPMN 3 & 4) ---
        body_para(doc, 'Hai sơ đồ dưới đây kế thừa nguyên bản luồng doanh nghiệp trong báo cáo PTNV: phát link mời/ghép nối thiết bị và Gateway tiếp nhận bản ghi kèm thu hồi thiết bị.', size=22, space_before=0, space_after=80, line=240, align='both', keep_next=True),
        build_image_para(doc, rels_doc, package, img7[0], img7[1], 'TO-BE Doanh nghiệp phần 1', 6.35, 3.0, docpr_counter),
        caption_para(doc, 'Hình PL.3 – TO-BE Doanh nghiệp (phần 1): phát link mời và ghép nối thiết bị'),
        build_image_para(doc, rels_doc, package, img8[0], img8[1], 'TO-BE Doanh nghiệp phần 2', 6.35, 3.8, docpr_counter),
        caption_para(doc, 'Hình PL.4 – TO-BE Doanh nghiệp (phần 2): Gateway tiếp nhận bản ghi và thu hồi thiết bị', space_after=40),

        # --- Page 3 of Appendix: A.2 (fig24 Wireframe overview) ---
        heading(doc, 'A.2 Toàn cảnh các bộ khung Figma', level=2, page_break=True, space_before=0, space_after=60),
        body_para(doc, 'Các bảng tổng quan dưới đây được giữ nguyên từ báo cáo gốc để người đọc quan sát toàn bộ hệ thống màn hình và thiết kế EveSense; chi tiết từng khung có thể mở trực tiếp qua liên kết Figma ở mục Tài liệu tham khảo.', size=22, space_after=80, line=240),
        build_image_para(doc, rels_doc, package, fig24[0], fig24[1], 'Toàn cảnh Wireframe mức độ thấp WF 01-23', 6.35, 6.4, docpr_counter),
        caption_para(doc, 'Hình PL.5 – Toàn cảnh Wireframe mức độ thấp (low-fidelity) WF 01–23', space_after=40),

        # --- Page 4 of Appendix: A.2 (fig25 Sketch + fig26 Design System overview) ---
        build_image_para(doc, rels_doc, package, fig25[0], fig25[1], 'Toàn cảnh bản vẽ tay và Blueprint WF1-WF16', 6.35, 3.4, docpr_counter),
        caption_para(doc, 'Hình PL.6 – Toàn cảnh bản vẽ tay và Blueprint WF1–WF16', space_after=100),
        build_image_para(doc, rels_doc, package, fig26[0], fig26[1], 'Toàn cảnh Storybook / Design System', 5.8, 4.9, docpr_counter),
        caption_para(doc, 'Hình PL.7 – Toàn cảnh Storybook / Design System: token, thành phần cơ sở và bảng biến thể', space_after=40),

        # --- Page 5 of Appendix: A.2 (fig27 High-fidelity overview) ---
        build_image_para(doc, rels_doc, package, fig27[0], fig27[1], 'Toàn cảnh màn hình ứng dụng thiết kế hoàn thiện', 6.35, 8.15, docpr_counter),
        caption_para(doc, 'Hình PL.8 – Toàn cảnh màn hình ứng dụng thiết kế hoàn thiện (high-fidelity)', space_after=40),

        # --- Page 6 of Appendix: A.3 (DS tokens & common components side-by-side) ---
        heading(doc, 'A.3 Bảng Storybook / Design System bổ sung', level=2, page_break=True, space_before=0, space_after=60),
        body_para(doc, 'Bổ sung các bảng thiết kế còn lại từ thư mục 02-storybook-design-system (xuất ngày 12/12/2026) tương ứng với các node Figma đã dẫn ở mục 3.3.', size=22, space_after=80, line=240),
        build_image_row_para(doc, rels_doc, package, [
            (ds01[0], ds01[1], 'Design Tokens gốc'),
            (ds02[0], ds02[1], 'Common Components gốc'),
        ], total_width_in=6.25, gap_in=0.25, max_height_in=7.2, docpr_counter=docpr_counter),
        caption_para(doc, 'Hình PL.9 – Design Tokens (node 6:6) và Common Components gốc (node 7:54) trong Figma', space_after=40),

        # --- Page 7 of Appendix: A.3 (Base 04 & Base 05 side-by-side) ---
        build_image_row_para(doc, rels_doc, package, [
            (ds07[0], ds07[1], 'Base 04 Điều hướng và thông báo'),
            (ds11[0], ds11[1], 'Base 05 Bảng biến thể'),
        ], total_width_in=6.35, gap_in=0.2, max_height_in=7.5, docpr_counter=docpr_counter),
        caption_para(doc, 'Hình PL.10 – Base 04: điều hướng & thông báo (174:44) và Base 05: bảng biến thể (174:45)', space_after=40),

        # --- Page 8 of Appendix: A.3 (EveSense 02 & EveSense 03 stacked) ---
        build_image_para(doc, rels_doc, package, ds09[0], ds09[1], 'EveSense 02 Thành phần riêng', 6.3, 3.6, docpr_counter),
        caption_para(doc, 'Hình PL.11 – EveSense 02: nhóm thành phần đặc thù của ứng dụng (node 174:47)', space_after=100),
        build_image_para(doc, rels_doc, package, ds10[0], ds10[1], 'EveSense 03 Bảng biến thể', 5.2, 4.6, docpr_counter),
        caption_para(doc, 'Hình PL.12 – EveSense 03: bảng biến thể thành phần EveSense (node 174:48)', space_after=40),

        # --- Page 9 of Appendix: A.4 (Additional UI screens from old report) ---
        heading(doc, 'A.4 Các màn hình ứng dụng bổ sung', level=2, page_break=True, space_before=0, space_after=60),
        body_para(doc, 'Các màn hình Android dưới đây được kế thừa thêm từ báo cáo PTNV gốc để hoàn chỉnh minh họa về cài đặt nâng cao, quản lý nháp/đã gửi, tùy chọn lần gửi và cấu hình cử chỉ, phím tắt.', size=22, space_after=70, line=240),
        build_image_row_para(doc, rels_doc, package, [
            (ss6[0], ss6[1], 'Màn Nâng cao kết nối và mô-đun'),
            (ss15[0], ss15[1], 'Màn Nháp và đã gửi'),
            (ss16[0], ss16[1], 'Màn Tùy chọn lần gửi'),
        ], total_width_in=6.0, gap_in=0.22, max_height_in=3.65, docpr_counter=docpr_counter),
        caption_para(doc, 'Hình PL.13 – Màn Nâng cao, Nháp/đã gửi và Tùy chọn lần gửi (từ trái sang phải)', space_after=90),
        build_image_row_para(doc, rels_doc, package, [
            (ss19[0], ss19[1], 'Cử chỉ và phím tắt phần 1'),
            (ss20[0], ss20[1], 'Cử chỉ và phím tắt phần 2'),
        ], total_width_in=4.0, gap_in=0.28, max_height_in=3.65, docpr_counter=docpr_counter),
        caption_para(doc, 'Hình PL.14 – Giao diện cài đặt cử chỉ, phím tắt, phản hồi rung và giọng đọc (FR-12, FR-13)', space_after=20),
    ]

    # Insert appendix nodes right before final <w:sectPr>
    final_sect = next(ch for ch in reversed(body.childNodes) if ch.nodeName == 'w:sectPr')
    for n in nodes:
        body.insertBefore(n, final_sect)

    # Insert matching TOC rows right after TÀI LIỆU THAM KHẢO TOC row
    toc_ref_row = None
    for ch in body.childNodes:
        if ch.nodeName == 'w:p' and 'TÀI LIỆU THAM KHẢO' in node_text(ch) and ch.getElementsByTagName('w:tab'):
            toc_ref_row = ch
            break
    assert toc_ref_row is not None, 'Could not find TÀI LIỆU THAM KHẢO TOC row'
    toc_insert_before = toc_ref_row.nextSibling
    new_toc_entries = [
        ('PHỤ LỤC. TỔNG HỢP HÌNH ẢNH, SƠ ĐỒ VÀ BẢNG THIẾT KẾ', True, 0),
        ('A.1 Sơ đồ quy trình nghiệp vụ bổ sung', False, 300),
        ('A.2 Toàn cảnh các bộ khung Figma', False, 300),
        ('A.3 Bảng Storybook / Design System bổ sung', False, 300),
        ('A.4 Các màn hình ứng dụng bổ sung', False, 300),
    ]
    for label, is_bold, left in new_toc_entries:
        body.insertBefore(make_toc_row(doc, label, bold=is_bold, left=left), toc_insert_before)

    package['word/document.xml'] = doc.toxml(encoding='utf-8')
    package['word/_rels/document.xml.rels'] = rels_doc.toxml(encoding='utf-8')
    with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
        for name, data in package.items():
            z.writestr(name, data)

    (OUT / 'kiem-tra/appendix-assets.json').write_text(json.dumps(assets_log, ensure_ascii=False, indent=2))
    print(f'Added appendix with {len(assets_log)} source-exact images and {len(new_toc_entries)} TOC entries.')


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
    package['docProps/app.xml'] = app.toxml(encoding='UTF-8')
    with ZipFile(DOCX, 'w', ZIP_DEFLATED) as z:
        for name, data in package.items():
            z.writestr(name, data)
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
    # Check appendix asset byte integrity
    assets = json.loads((OUT / 'kiem-tra/appendix-assets.json').read_text())
    for a in assets:
        actual = hashlib.sha256(media_map['word/media/' + a['media']]).hexdigest()
        assert actual == a['sha256'], a['media']
    bookmarks = {n.getAttribute('w:name') for n in d.getElementsByTagName('w:bookmarkStart')}
    rel_ids = {r.getAttribute('Id'): r for r in rels.getElementsByTagName('Relationship')}
    for h in d.getElementsByTagName('w:hyperlink'):
        if h.hasAttribute('w:anchor'):
            assert h.getAttribute('w:anchor') in bookmarks, h.getAttribute('w:anchor')
        if h.hasAttribute('r:id'):
            assert h.getAttribute('r:id') in rel_ids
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
    pl_caps = [l.strip() for l in layout.splitlines() if re.match(r'^Hình PL\.\d+ –', l.strip())]
    ch_caps = [l.strip() for l in layout.splitlines() if re.match(r'^Hình \d+\.\d+ –', l.strip())]
    pdf_uris = set(re.findall(rb'/URI\s*\(([^)]+)\)', PDF.read_bytes()))
    print(f'VERIFIED: {len(pages)} pages, {len(rows)} TOC links match, {pics} inline images, {len(ch_caps)} chapter captions, {len(pl_caps)} appendix captions, {len(pdf_uris)} unique PDF URIs, {len(assets)} byte-exact appendix images.')

    # Render appendix contact sheets + updated TOC page 4
    rdir = Path('/tmp/evesense-mobile-report/appendix-render')
    rdir.mkdir(parents=True, exist_ok=True)
    to_render = [4] + list(range(46, len(pages) + 1))
    for i in to_render:
        subprocess.run(['pdftoppm', '-f', str(i), '-l', str(i), '-r', '85', '-png', '-singlefile', str(PDF), str(rdir / f'p{i}')], check=True)
    # Sheet of TOC + first 5 appendix pages, and remaining appendix pages
    for s_idx, chunk in enumerate([to_render[:6], to_render[6:]], start=1):
        if not chunk:
            continue
        canvas = Image.new('RGB', (1440, 1380), '#bbb')
        dr = ImageDraw.Draw(canvas)
        for i, num in enumerate(chunk):
            im = Image.open(rdir / f'p{num}.png').convert('RGB')
            im.thumbnail((464, 650))
            x = (i % 3) * 480
            y = (i // 3) * 690
            canvas.paste(im, (x + 8, y + 25))
            dr.text((x + 10, y + 6), f'Physical Page {num} (printed {num - 1})', fill='black')
        canvas.save(rdir / f'sheet-{s_idx}.jpg')
    print(f'Rendered sheets for pages: {to_render}')


if __name__ == '__main__':
    add_appendix()
    export_pdf()
    refresh_toc_idempotent()
    export_pdf()
    verify_and_render()
