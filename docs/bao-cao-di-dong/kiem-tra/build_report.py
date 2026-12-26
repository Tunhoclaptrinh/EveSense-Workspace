"""Build a derivative academic report while retaining the original DOCX package."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.dom import minidom as M
from copy import deepcopy
import hashlib
import json
import re
from PIL import Image
from io import BytesIO

ROOT = Path('/home/tuans-ubuntu/Projects/Study/ReactNative')
OUT = ROOT / '.local/owner-reports/bao-cao-di-dong-da-nen-tang-2026-12-25'
SOURCE = ROOT / 'app/doc_BA/docx/EveSense_Bao_cao_BTL_PTNV.docx'
TARGET = OUT / 'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
NS = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
      'r': 'http://schemas.openxmlformats.org/officeDocument/2006/relationships',
      'wp': 'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
      'a': 'http://schemas.openxmlformats.org/drawingml/2006/main',
      'pic': 'http://schemas.openxmlformats.org/drawingml/2006/picture'}

with ZipFile(SOURCE) as z:
    package = {n: z.read(n) for n in z.namelist()}
doc = M.parseString(package['word/document.xml'])
body = doc.getElementsByTagName('w:body')[0]
original_ps = [n for n in body.childNodes if n.nodeName == 'w:p']
rels = M.parseString(package['word/_rels/document.xml.rels'])
for prefix, uri in NS.items():
    if not doc.documentElement.hasAttribute('xmlns:' + prefix):
        doc.documentElement.setAttribute('xmlns:' + prefix, uri)

def el(tag, attrs=None, parent=None):
    node = doc.createElement(tag)
    for key, value in (attrs or {}).items():
        node.setAttribute(key, str(value))
    if parent is not None:
        parent.appendChild(node)
    return node

def texts(node):
    return ''.join(x.firstChild.data if x.firstChild else '' for x in node.getElementsByTagName('w:t'))

def set_text(node, text):
    ts = node.getElementsByTagName('w:t')
    if not ts:
        r = el('w:r', parent=node)
        t = el('w:t', {'xml:space': 'preserve'}, r)
        t.appendChild(doc.createTextNode(text))
        return
    for i, t in enumerate(ts):
        for c in list(t.childNodes):
            t.removeChild(c)
        if i == 0:
            t.appendChild(doc.createTextNode(text))

def clean_ids(node):
    for n in [node] + list(node.getElementsByTagName('*')):
        for a in ['w14:paraId', 'w14:textId', 'w:rsidR', 'w:rsidRDefault', 'w:rsidP', 'w:rsidRPr']:
            n.removeAttribute(a) if n.hasAttribute(a) else None
    return node

def clone_par(i, text=None):
    n = clean_ids(original_ps[i].cloneNode(True))
    if text is not None:
        set_text(n, text)
    return n

def strip_content(p):
    for c in list(p.childNodes):
        if c.nodeName != 'w:pPr':
            p.removeChild(c)

def run(p, text, bold=False, italic=False, size=None):
    r = el('w:r', parent=p)
    if bold or italic or size:
        rp = el('w:rPr', parent=r)
        if bold:
            el('w:b', parent=rp); el('w:bCs', parent=rp)
        if italic:
            el('w:i', parent=rp); el('w:iCs', parent=rp)
        if size:
            el('w:sz', {'w:val': size}, rp); el('w:szCs', {'w:val': size}, rp)
    for j, line in enumerate(text.split('\n')):
        if j:
            el('w:br', parent=r)
        t = el('w:t', {'xml:space': 'preserve'}, r)
        t.appendChild(doc.createTextNode(line))
    return r

def pp(p):
    nodes = [n for n in p.childNodes if n.nodeName == 'w:pPr']
    if nodes:
        return nodes[0]
    n = el('w:pPr')
    p.insertBefore(n, p.firstChild)
    return n

def p(text='', style=None, bold=False, italic=False, size=None, align=None, newpage=False, keep=False):
    n = el('w:p')
    prop = pp(n)
    if style:
        el('w:pStyle', {'w:val': style}, prop)
    if newpage:
        el('w:pageBreakBefore', parent=prop)
    if keep:
        el('w:keepNext', parent=prop)
    if not style:
        el('w:spacing', {'w:after': '100', 'w:line': '300', 'w:lineRule': 'auto'}, prop)
        if align is None:
            el('w:ind', {'w:firstLine': '720'}, prop)
    el('w:jc', {'w:val': align or 'both'}, prop)
    if text:
        run(n, text, bold, italic, size)
    return n

def add(n):
    body.appendChild(n)
    return n

def para(text):
    return add(p(text))

def heading(text, level=1, newpage=False):
    return add(p(text, 'Heading' + str(level), newpage=newpage))

def bullet(text):
    n = p(text, 'ListParagraph')
    prop = pp(n)
    num = el('w:numPr', parent=prop)
    el('w:ilvl', {'w:val': 0}, num); el('w:numId', {'w:val': 27}, num)
    return add(n)

def caption(text):
    return add(p(text, italic=True, size=24, align='center', keep=True))

def table(headers, rows, widths=None):
    widths = widths or [9638 // len(headers)] * len(headers)
    widths[-1] = 9638 - sum(widths[:-1])
    tb = el('w:tbl')
    prop = el('w:tblPr', parent=tb)
    el('w:tblW', {'w:w': 9638, 'w:type': 'dxa'}, prop)
    el('w:tblLayout', {'w:type': 'fixed'}, prop)
    grid = el('w:tblGrid', parent=tb)
    for width in widths:
        el('w:gridCol', {'w:w': width}, grid)
    for idx, row in enumerate([headers] + list(rows)):
        tr = el('w:tr', parent=tb)
        trp = el('w:trPr', parent=tr)
        el('w:cantSplit', parent=trp)
        if idx == 0:
            el('w:tblHeader', parent=trp)
        for text, width in zip(row, widths):
            cell = el('w:tc', parent=tr)
            cp = el('w:tcPr', parent=cell)
            el('w:tcW', {'w:w': width, 'w:type': 'dxa'}, cp)
            borders = el('w:tcBorders', parent=cp)
            for side in ['top', 'left', 'bottom', 'right']:
                el('w:' + side, {'w:val': 'single', 'w:sz': 4, 'w:color': '000000'}, borders)
            margins = el('w:tcMar', parent=cp)
            for side in ['top', 'bottom']:
                el('w:' + side, {'w:w': 70, 'w:type': 'dxa'}, margins)
            for side in ['left', 'right']:
                el('w:' + side, {'w:w': 100, 'w:type': 'dxa'}, margins)
            el('w:vAlign', {'w:val': 'center'}, cp)
            q = p(str(text), bold=(idx == 0), size=24, align='center' if idx == 0 else 'left')
            cell.appendChild(q)
    add(tb)
    add(p('', align='left'))
    return tb

toc_map = []
def toc_row(label, target, major=False):
    n = clone_par(17 if major else (220 if re.match(r'^\d+\.\d', label) else 829))
    ts = n.getElementsByTagName('w:t')
    set_text(n, label)
    ts[-1].appendChild(doc.createTextNode('0'))
    toc_map.append({'label': label, 'target': target, 'major': major})
    return n

def close_section(template):
    n = el('w:p'); prop = pp(n)
    el('w:spacing', {'w:before': 0, 'w:after': 0, 'w:line': 20, 'w:lineRule': 'exact'}, prop)
    sec = template.cloneNode(True)
    for x in list(sec.childNodes):
        if x.nodeName in ['w:type', 'w:pgNumType']:
            sec.removeChild(x)
    prop.appendChild(sec)
    add(n)

final_sec = [n for n in body.childNodes if n.nodeName == 'w:sectPr'][0]
body.removeChild(final_sec)

# Edit only explicitly identified paragraphs; all other original XML nodes remain intact.
cover_course = original_ps[7]
strip_content(cover_course)
run(cover_course, 'MÔN LẬP TRÌNH ỨNG DỤNG DI ĐỘNG\nĐA NỀN TẢNG', bold=True, size=32)
teacher = original_ps[8].getElementsByTagName('w:t')[-1]
for child in list(teacher.childNodes):
    teacher.removeChild(child)
teacher.appendChild(doc.createTextNode('……………………………'))

edits = {
    23: 'Báo cáo trình bày dự án EveSense trong học phần Lập trình ứng dụng di động đa nền tảng. Sáu phần đầu kế thừa bộ phân tích nghiệp vụ; ba phần cuối trình bày thiết kế giao diện, xây dựng, kiểm thử và kết quả. Mục lục và số trang được cập nhật cho toàn bộ báo cáo.',
    374: 'Ứng dụng di động EveSense phát triển bằng React Native và TypeScript, dùng chung phần giao diện và logic nghiệp vụ; các khả năng camera, micro, cảm biến và lưu trữ bảo mật tích hợp qua nền tảng. Android là nền tảng đã có bản dựng và ảnh minh họa; iOS thuộc phạm vi tiếp tục hoàn thiện, chưa có bằng chứng nghiệm thu trong bộ tài liệu này. Các chức năng chính gồm kích hoạt tác vụ, thu nhận ảnh, giọng nói, chữ, gửi tới quy trình đích, theo dõi trạng thái, hiển thị phản hồi và hỏi lại.',
    377: 'Ngoài ứng dụng và Gateway, nhóm cung cấp quy trình mẫu cho Make và n8n, trong đó có bộ định tuyến AI (FR-52). Quy trình mẫu chạy trên nền tảng tự động hóa. Bản cập nhật còn có bộ chọn luồng AI trong ứng dụng; hai thành phần này có vị trí xử lý khác nhau, được làm rõ tại Phần 8. Dịch vụ triển khai và duy trì (BRD BR-34) là dịch vụ con người, không phải yêu cầu phần mềm.',
    393: 'EveSense nằm giữa người dùng và quy trình mà họ hoặc doanh nghiệp đã có. Ứng dụng đảm nhiệm thu nhận, tiền xử lý, lựa chọn nơi gửi, lưu hàng đợi và hiển thị phản hồi; việc ghi dữ liệu nghiệp vụ chính được thực hiện tại quy trình và hệ thống đích. Hai đường gửi gồm gửi trực tiếp tới webhook và gửi qua Gateway; xem Phần 8, mục 3.',
    410: 'AI trên thiết bị là tùy chọn. Bản cập nhật có bộ chọn luồng trong ứng dụng gọi dịch vụ OpenAI bằng khóa do người dùng cấu hình; các bước AI của quy trình Make/n8n sử dụng cấu hình riêng ở nền tảng tự động hóa. Vì vậy, chi phí và yêu cầu kết nối phụ thuộc cách xử lý được chọn, không áp dụng giả định mọi AI đều chạy trong quy trình mẫu.',
    462: 'Ma trận dưới đây giữ mốc bản dựng ngày 11/12/2026 của bộ PTNV: Có – đã có theo bằng chứng tại thời điểm đó; Một phần – có một phần như ghi chú; Chưa – chưa làm. Đây không phải kết luận nghiệm thu toàn bộ chức năng trên máy thật hoặc iOS. Các cập nhật và bằng chứng kiểm tra ngày 25/12/2026 được trình bày riêng tại Phần 8.',
}
for index, text in edits.items():
    set_text(original_ps[index], text)
# Retain the original inline emphasis on the product name only.
strip_content(original_ps[374])
run(original_ps[374], 'Ứng dụng di động EveSense', bold=True)
run(original_ps[374], edits[374][len('Ứng dụng di động EveSense'):])
# Keep the existing Definition of Done heading and its numbered list on one page.
el('w:pageBreakBefore', parent=pp(original_ps[942]))

# Add an explicit update adjacent to the retained FRS AI-routing specification.
note = p('Cập nhật phạm vi ngày 25/12/2026: đặc tả dưới đây mô tả bộ định tuyến trong quy trình mẫu. Ứng dụng hiện còn có bộ chọn luồng AI và cơ chế hỏi lại trong màn chat; xem Phần 8, mục 3. Không đồng nhất chức năng có mã nguồn với quy trình đã được kiểm thử trên tài khoản dịch vụ thật.', italic=True, size=24)
body.insertBefore(note, original_ps[815])

# Add entries while preserving the original TOC paragraph format.
for number, name in [(7, 'Thiết kế giao diện ứng dụng'), (8, 'Xây dựng và kiểm thử ứng dụng'), (9, 'Kết quả và hướng phát triển')]:
    entry = toc_row(f'Phần {number}. {name}', f'PHẦN {number}', major=True)
    body.insertBefore(entry, original_ps[23])

def part(number, title, subtitle, items):
    close_section(final_sec)
    for i in range(818, 825):
        n = clone_par(i)
        if i == 821:
            set_text(n, f'PHẦN {number}')
        elif i == 822:
            set_text(n, title.upper())
        elif i == 823:
            set_text(n, subtitle)
        add(n)
        if i == 823:
            source_table = original_ps[823].nextSibling
            while source_table is not None and source_table.nodeName != 'w:tbl':
                source_table = source_table.nextSibling
            metadata = clean_ids(source_table.cloneNode(True))
            metadata_values = [
                f'ES-MOBILE-{ {7: "UI", 8: "DEV", 9: "RESULT"}[number] }-01',
                '1.0', '25/12/2026', 'Báo cáo học phần', 'Nhóm dự án EveSense',
                'Nhóm thực hiện',
                {7: 'SRS, FRS, FDD; tài liệu giao diện và Figma',
                 8: 'SRS, FRS; mã nguồn và hồ sơ kiểm tra 25/12/2026',
                 9: 'Các phần 1 – 8; tài liệu dự án và yêu cầu học phần'}[number],
            ]
            for row_index, row in enumerate(metadata.getElementsByTagName('w:tr')):
                cells = row.getElementsByTagName('w:tc')
                if row_index == 5:
                    set_text(cells[0], 'Người rà soát')
                set_text(cells[1], metadata_values[row_index])
            add(metadata)
    add(clone_par(825)); add(clone_par(826))
    table(['Phiên bản', 'Ngày', 'Nội dung'], [
        ['1.0', '25/12/2026', subtitle + '. Kế thừa tài liệu dự án và bổ sung cho học phần di động đa nền tảng.'],
    ], [1400, 1700, 6538])
    para('Nhóm thực hiện: Nguyễn Tiến Tuấn, Bùi Duy Tuấn Anh, Lê Hải An. Phạm vi bằng chứng và mốc tài liệu được ghi rõ trong từng mục.')
    title_p = clone_par(828, f'MỤC LỤC PHẦN {number}')
    add(title_p)
    for item in items:
        add(toc_row(item, item))

ui_zip = ZipFile(ROOT / 'docs/ui-ux/EveSense_TaiLieu_GiaoDien.docx')
image_counter = 9000
def screenshots(numbers, labels, caption_text):
    global image_counter
    q = p('', align='center')
    prop = pp(q)
    el('w:keepNext', parent=prop)
    for j, (num, label) in enumerate(zip(numbers, labels)):
        data = ui_zip.read(f'word/media/image{num}.jpg')
        name = f'mobile_ui_{num}.jpg'
        package['word/media/' + name] = data
        rid = f'rIdMobileUI{num}'
        if not any(n.getAttribute('Id') == rid for n in rels.getElementsByTagName('Relationship')):
            rel = rels.createElement('Relationship')
            rel.setAttribute('Id', rid)
            rel.setAttribute('Type', NS['r'] + '/image')
            rel.setAttribute('Target', 'media/' + name)
            rels.documentElement.appendChild(rel)
        im = Image.open(BytesIO(data)); iw, ih = im.size
        cx = int(1.68 * 914400); cy = int(cx * ih / iw)
        image_counter += 1
        xml = f'''<w:r xmlns:w="{NS['w']}" xmlns:wp="{NS['wp']}" xmlns:a="{NS['a']}" xmlns:pic="{NS['pic']}" xmlns:r="{NS['r']}"><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{image_counter}" name="{name}" descr="{label}"/><wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr><a:graphic><a:graphicData uri="{NS['pic']}"><pic:pic><pic:nvPicPr><pic:cNvPr id="{image_counter}" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'''
        q.appendChild(doc.importNode(M.parseString(xml).documentElement, True))
        if j < len(numbers) - 1:
            run(q, '    ')
    add(q)
    cap = p(caption_text, italic=True, size=24, align='center')
    add(cap)

part(7, 'Thiết kế giao diện ứng dụng', 'Thiết kế giao diện và liên hệ với đặc tả chức năng', [
    '1. Mục đích và tài liệu thiết kế', '2. Quy trình và nguyên tắc thiết kế',
    '3. Ghi nhận và trò chuyện', '4. Mẫu, hoạt động và cài đặt', '5. Đối chiếu thiết kế và chức năng',
])
heading('1. Mục đích và tài liệu thiết kế', newpage=True)
para('Giao diện EveSense hướng tới việc ghi nhận thông tin bằng một chạm, xem lại trước khi gửi và theo dõi kết quả ngay trên điện thoại. Thiết kế kế thừa bộ Figma của dự án, bao gồm wireframe, Storybook/Design System và màn hình hoàn thiện. Các yêu cầu chức năng được tham chiếu tới SRS, FRS và Use Case ở các phần trước.')
para('Tài liệu giao diện ngày 12/12/2026 tập hợp 54 ảnh chụp trên máy ảo Android; phần cuối có các phương án đề xuất cải tiến. Ảnh minh họa trong phần này được lấy nguyên từ tài liệu đó. Các phương án đề xuất được phân biệt với giao diện đã chụp, không dùng làm bằng chứng chức năng đã triển khai.')
heading('2. Quy trình và nguyên tắc thiết kế')
bullet('Phác thảo và wireframe: xác định bố cục, các tab chính và luồng bắt đầu một lần ghi nhận; ưu tiên thao tác bằng một tay.')
bullet('Design System: thống nhất màu, kiểu chữ, khoảng cách và thành phần; hỗ trợ sáng/tối và tiếng Việt/tiếng Anh theo yêu cầu đã đặc tả.')
bullet('Màn hình hoàn thiện: liên kết Trang chủ, trò chuyện ghi nhận, Mẫu, Hoạt động và Cài đặt thành luồng sử dụng nhất quán.')
bullet('Trạng thái và phản hồi: phân biệt bản nháp, chờ gửi, đã tiếp nhận, hoàn tất, hỏi lại và lỗi; yêu cầu xác nhận trước thao tác xóa hoặc bỏ nội dung.')
caption('Bảng 7.1 – Bộ tài nguyên thiết kế được kế thừa')
table(['Tài nguyên', 'Vai trò'], [
    ['Wireframe và bản vẽ tay', 'Chốt bố cục và luồng thao tác trước khi lập trình.'],
    ['Storybook/Design System', 'Quy định màu, chữ và thành phần dùng chung.'],
    ['Màn hình Figma hoàn thiện', 'Căn cứ triển khai giao diện; hình tổng thể đã có ở Phần 4, mục 4.3.'],
    ['Tài liệu giao diện và FDD', 'Ảnh minh họa, mô tả thành phần và hành vi theo từng màn hình.'],
], [3100, 6538])

heading('3. Ghi nhận và trò chuyện', newpage=True)
para('Trang chủ là điểm bắt đầu một tác vụ. Người dùng chọn mẫu hoặc nhập nội dung trong màn trò chuyện, thêm ảnh, giọng nói hay trường dữ liệu, sau đó xem lại và quyết định gửi. Cách bố trí này kế thừa FR-02, FR-07 – FR-11 và nhóm FR-36 – FR-43.')
screenshots([1, 3, 11], ['Trang chủ Ghi nhận', 'Gợi ý trong màn trò chuyện', 'Xem lại trước khi gửi'], 'Hình 7.1 – Ghi nhận, trò chuyện và xem lại trước khi gửi (từ trái sang phải)')
bullet('Ghi nhận: hàng mẫu tác vụ, vùng chụp và các lối vào nhanh; trường hợp chưa có kết nối được thông báo rõ.')
bullet('Trò chuyện: thanh nhập, nút thêm nội dung và micro; bản nháp giữ nội dung để người dùng kiểm tra.')
bullet('Xem lại: sửa thông tin, chọn nơi nhận hoặc cách gửi; không coi thao tác nhập nội dung là đã hoàn tất nghiệp vụ.')
para('Nguồn ảnh: tài liệu giao diện ngày 12/12/2026. Các thay đổi về chat và bộ chọn luồng sau mốc này được mô tả riêng tại Phần 8, không gán ngược cho ảnh cũ.')

heading('4. Mẫu, hoạt động và cài đặt', newpage=True)
para('Ba nhóm màn hình còn lại giúp người dùng chuẩn bị tác vụ, tra cứu kết quả và quản lý ứng dụng. Chức năng tương ứng đã được đặc tả trong FRS; phần này tập trung vào cách tổ chức giao diện và đường đi của người dùng.')
screenshots([25, 35, 41], ['Thư viện mẫu', 'Hoạt động: Lần gửi', 'Cài đặt ứng dụng'], 'Hình 7.2 – Thư viện mẫu, Hoạt động và Cài đặt (từ trái sang phải)')
bullet('Mẫu: xem danh sách, mở chi tiết, tùy chỉnh và cài mẫu; liên hệ FR-01, FR-02, FR-49, FR-50.')
bullet('Hoạt động: tách lần gửi, hồ sơ và nội dung trên máy; mở chi tiết để xem trạng thái, phản hồi hoặc xử lý mục chờ.')
bullet('Cài đặt: tập trung giao diện, kết nối, bảo mật, sao lưu và các tùy chọn nâng cao; thao tác thu hồi hoặc xóa phải được xác nhận.')
para('Ảnh giao diện là minh họa bố cục tại mốc chụp; việc chức năng hoạt động tới hệ thống đích được đánh giá bằng ca kiểm thử và bằng chứng chạy, không suy ra chỉ từ ảnh.')

heading('5. Đối chiếu thiết kế và chức năng', newpage=True)
caption('Bảng 7.2 – Liên hệ màn hình với đặc tả và kết quả mong đợi')
table(['Nhóm màn hình', 'Tham chiếu', 'Kết quả cần thể hiện'], [
    ['Ghi nhận và xem lại', 'FR-07 – FR-11; UC-04', 'Nội dung chỉnh sửa được; có bước xem lại; bỏ nháp cần xác nhận.'],
    ['Mẫu và tác vụ nhanh', 'FR-01, FR-02; UC-01', 'Chọn mẫu, tùy chỉnh và sử dụng lại tác vụ.'],
    ['Kết nối và QR', 'FR-03 – FR-05; UC-02, UC-03', 'Hiển thị nơi nhận, kết quả gửi thử và lỗi cấu hình.'],
    ['Hàng đợi và hoạt động', 'FR-14 – FR-18; UC-06, UC-07', 'Phân biệt chờ gửi, gửi lại, lỗi và kết quả trả về.'],
    ['Phản hồi và hỏi lại', 'FR-20, FR-21, FR-46, FR-47; UC-08', 'Câu hỏi rõ ràng; trả lời về đúng quy trình; không báo hoàn tất sớm.'],
    ['Dữ liệu và sao lưu', 'FR-25, FR-27, FR-42', 'Thể hiện nội dung trên máy, hồ sơ và xác nhận thao tác dữ liệu.'],
], [2500, 2550, 4588])
para('Đối chiếu triển khai cần kiểm tra đồng thời bố cục, hành vi và các trạng thái rỗng, lỗi, mất mạng. Tài liệu thiết kế đầy đủ tiếp tục được giữ riêng để tra cứu các màn con, phương án màu và đề xuất cải tiến; báo cáo chỉ chọn các màn tiêu biểu để tránh lặp lại toàn bộ tài nguyên.')

part(8, 'Xây dựng và kiểm thử ứng dụng', 'Nền tảng kỹ thuật, luồng xử lý và bằng chứng kiểm tra', [
    '1. Công nghệ và phạm vi đa nền tảng', '2. Tổ chức ứng dụng và quản lý dữ liệu',
    '3. Luồng gửi và xử lý thông minh', '3.1 Bộ chọn luồng trong ứng dụng',
    '3.2 Phản hồi và hỏi lại', '3.3 Hàng đợi và lưu trên máy', '4. Chức năng triển khai và truy vết',
    '5. Kiểm thử và kết quả ghi nhận', '6. Giới hạn của kết quả kiểm thử',
])
heading('1. Công nghệ và phạm vi đa nền tảng', newpage=True)
para('EveSense sử dụng React Native 0.87.1, TypeScript và New Architecture. Giao diện, điều hướng và phần lớn logic xử lý được tổ chức trong mã nguồn dùng chung; khả năng phụ thuộc thiết bị được cung cấp qua thư viện hoặc cầu nối native. Cách tiếp cận này phù hợp mục tiêu phát triển ứng dụng di động đa nền tảng của học phần.')
caption('Bảng 8.1 – Công nghệ sử dụng trong dự án')
table(['Thành phần', 'Công nghệ và nhiệm vụ'], [
    ['Ứng dụng di động', 'React Native, React và TypeScript: giao diện, điều hướng, xử lý tác vụ.'],
    ['Điều hướng', 'React Navigation: chuyển màn hình và tổ chức các tab chức năng.'],
    ['Trạng thái và lưu cấu hình', 'Zustand và AsyncStorage: store thống nhất, cấu hình và dữ liệu cần lưu bền; thông tin bí mật tham chiếu kho bảo mật.'],
    ['Tích hợp thiết bị', 'Camera, ảnh, micro, cảm biến, QR và lưu trữ bảo mật qua thư viện/cầu nối native.'],
    ['Gateway', 'NestJS Gateway và Auth Gateway nhẹ: hai cách triển khai cho đường gửi qua Gateway.'],
    ['Quy trình và hệ thống đích', 'Make/n8n và dịch vụ được cấu hình: xử lý nghiệp vụ, lưu dữ liệu, trả kết quả.'],
    ['Chất lượng mã', 'ESLint, TypeScript và Jest; ca kiểm tra HTTP cô lập cho Gateway.'],
], [2850, 6788])
para('Phạm vi đã có bằng chứng trong hồ sơ là bản dựng và ảnh giao diện Android cùng kiểm thử tự động. Kho mã có phần iOS và lệnh chạy iOS, nhưng bộ tài liệu hiện tại chưa có bằng chứng build, chạy và nghiệm thu iOS. Vì vậy, kết quả báo cáo không được hiểu là đã hoàn tất kiểm thử tương đương trên hai hệ điều hành.')

heading('2. Tổ chức ứng dụng và quản lý dữ liệu', newpage=True)
para('Ứng dụng được tổ chức theo nhóm màn hình, thành phần giao diện, hooks, dịch vụ và kiểu dữ liệu. Các màn hình Ghi nhận, Hoạt động, Mẫu và Cài đặt sử dụng chung quy ước điều hướng, màu sắc và trạng thái để giữ trải nghiệm nhất quán.')
bullet('Màn hình: tiếp nhận thao tác và hiển thị trạng thái; sử dụng ScreenWrapper để xử lý vùng an toàn, bàn phím và giao diện sáng/tối.')
bullet('Thành phần và styles: tái sử dụng thành phần dùng chung; styles đặt trong file riêng, sử dụng bộ token màu, khoảng cách và kiểu chữ của dự án.')
bullet('Store thống nhất: useAppStore quản lý trạng thái toàn cục bằng Zustand và persistence; tránh phân tán trạng thái ngôn ngữ, giao diện, tài khoản và kết nối.')
bullet('Dịch vụ: tách thu nhận dữ liệu, hàng đợi, gửi tác vụ, phân loại phản hồi và xử lý AI khỏi phần trình bày.')
bullet('Native: các chức năng thiết bị phụ thuộc quyền truy cập và khả năng của từng nền tảng; lỗi quyền hoặc khả năng không có phải trả về thông báo phù hợp.')
caption('Bảng 8.2 – Phân định dữ liệu theo nơi quản lý')
table(['Nhóm dữ liệu', 'Nơi quản lý và ý nghĩa'], [
    ['Cấu hình, tác vụ và trạng thái giao diện', 'Store ứng dụng và cơ chế lưu bền; phục vụ mở lại ứng dụng.'],
    ['Khóa và thông tin xác thực', 'Kho bảo mật; không đưa giá trị bí mật vào báo cáo hoặc ảnh minh họa.'],
    ['Bản nháp, hàng đợi và lịch sử', 'Lưu trên máy để xem lại, tiếp tục nhập hoặc thử gửi lại.'],
    ['Dữ liệu nghiệp vụ chính', 'Hệ thống đích của quy trình, ví dụ Google Sheets hoặc Drive theo cấu hình.'],
    ['Thiết bị và quyền workflow', 'Gateway quản lý theo cấu hình và tài khoản; không đồng nhất với quyền truy cập trực tiếp tài liệu Google.'],
], [3400, 6238])
para('Cấu trúc này kế thừa mô hình dữ liệu khái niệm và các sơ đồ tại SRS. Sơ đồ thiết kế mô tả trách nhiệm thành phần; bằng chứng hoạt động được đánh giá riêng trong mục kiểm thử.')

heading('3. Luồng gửi và xử lý thông minh', newpage=True)
para('Có hai đường gửi mạng trong mã nguồn. Gửi trực tiếp và gửi qua Gateway là hai đường kết nối; Hybrid, Cloud và Trên thiết bị là cách định tuyến/xử lý. Xử lý trên thiết bị có thể lưu cục bộ và không cần webhook.')
caption('Bảng 8.3 – Hai đường gửi của EveSense')
table(['Đường gửi', 'Trình tự và trách nhiệm'], [
    ['Gửi trực tiếp', 'Ứng dụng → webhook Make/quy trình đã cấu hình → dịch vụ đích → phản hồi về ứng dụng.'],
    ['Gửi qua Gateway', 'Ứng dụng → Gateway → webhook/quy trình → dịch vụ đích → Gateway → ứng dụng. NestJS và Auth Gateway nhẹ là hai cách triển khai của đường này.'],
], [2700, 6938])
heading('3.1 Bộ chọn luồng trong ứng dụng', level=2)
para('Theo cập nhật mã nguồn và README ngày 25/12/2026, bộ chọn luồng AI có thể đọc ngữ cảnh hội thoại, viết lại câu để xác định ý định và chọn workflow phù hợp. Khi thông tin chưa rõ, ứng dụng hỏi lại; khi đã xác định nơi gửi, giao diện cung cấp cơ hội hoàn tác theo luồng được cấu hình. Phần này khác với model AI bên trong scenario Make/n8n.')
heading('3.2 Phản hồi và hỏi lại', level=2)
para('Quy trình có thể trả SUCCESS, REVIEW_REQUIRED hoặc ERROR. Ứng dụng cần đối chiếu mã sự kiện và nội dung phản hồi để cập nhật trạng thái đúng. Trả lời hỏi lại phải gửi về đúng workflow; kết quả thiếu thông tin xác nhận chưa đủ để đánh dấu hoàn tất nghiệp vụ.')
heading('3.3 Hàng đợi và lưu trên máy', level=2)
para('Khi chưa gửi được, dữ liệu được giữ trên máy để thử lại. Hẹn giờ và chờ Wi-Fi có giới hạn theo trạng thái hoạt động của ứng dụng như đặc tả cũ. Gửi lại cần giữ mã sự kiện để hệ thống đích có thể tránh tạo bản ghi trùng; kết quả kiểm tra chống trùng được nêu đúng phạm vi Gateway ở mục 5.')

heading('4. Chức năng triển khai và truy vết', newpage=True)
para('Báo cáo giữ nguyên hệ mã BR, FR, UC và US của bộ PTNV để truy vết từ nhu cầu tới chức năng và ca kiểm tra. Ma trận chi tiết tại SRS, mục 4.2 giữ mốc 11/12/2026; bảng dưới đây tóm tắt phạm vi và nguồn bằng chứng bổ sung, không thay thế ma trận đó.')
caption('Bảng 8.4 – Nhóm chức năng và bằng chứng hiện có')
table(['Nhóm chức năng', 'Tham chiếu', 'Bằng chứng và giới hạn'], [
    ['Mẫu, ghi nhận và xem lại', 'FR-01, FR-02, FR-07 – FR-11; UC-01, UC-04', 'Đặc tả, ảnh giao diện Android và kiểm thử tự động trong dự án.'],
    ['Kết nối, QR và thiết bị', 'FR-03 – FR-05, FR-28 – FR-33; UC-02, UC-03, UC-11, UC-12', 'Mã nguồn app/Gateway; kiểm tra ghép thiết bị và phân quyền ở mức HTTP cô lập.'],
    ['Hàng đợi và lịch sử', 'FR-14 – FR-18; UC-06, UC-07', 'Đặc tả và bộ kiểm thử tự động; cần tiếp tục UAT mất mạng trên máy thật.'],
    ['Phản hồi và hỏi lại', 'FR-20, FR-21, FR-46, FR-47; UC-08', 'Kiểm tra phản hồi, HTTP Gateway với đích giả lập; chưa xác nhận mọi scenario thật.'],
    ['AI và bộ chọn luồng', 'FR-49 – FR-52; cập nhật ứng dụng 25/12', 'Có mã nguồn và mô tả cập nhật; không coi là đã nghiệm thu với doanh nghiệp thật.'],
    ['Gói và mã kích hoạt', 'FR-34, FR-35; UC-13', 'Ma trận PTNV ghi Chưa; chưa có bằng chứng mới để đổi kết luận.'],
], [2350, 2800, 4488])
para('Đăng nhập, lời mời workflow, duyệt thiết bị và bộ chọn luồng mới được mô tả trong README hiện tại. Phạm vi học phần tập trung cách hiện thực hóa và kiểm tra chức năng ứng dụng; các gói kinh doanh và chỉ số tài chính ở phần trước tiếp tục là nội dung phân tích, không được xem là doanh thu hay kết quả vận hành thực tế.')

heading('5. Kiểm thử và kết quả ghi nhận', newpage=True)
para('Kiểm thử gồm kiểm tra tĩnh, kiểm thử tự động của ứng dụng và kiểm tra giao tiếp Gateway. Kết quả dưới đây kế thừa hồ sơ kiểm kê và báo cáo runtime ngày 25/12/2026; mỗi mức được ghi rõ môi trường và phạm vi. Kế hoạch UAT gốc vẫn là tài liệu kế hoạch, chưa phải biên bản nghiệm thu.')
caption('Bảng 8.5 – Kết quả kiểm tra trong hồ sơ ngày 25/12/2026')
table(['Hạng mục', 'Kết quả', 'Phạm vi'], [
    ['App: ESLint', 'Đạt, không lỗi/cảnh báo', 'Kiểm tra quy tắc và chất lượng mã.'],
    ['App: TypeScript', 'Đạt, không lỗi', 'Kiểm tra kiểu với tsc --noEmit.'],
    ['App: Jest', '191 bộ; 3.871 ca đạt', 'Kiểm thử tự động; không thay thế chạy trên thiết bị thật.'],
    ['Gateway: build và Jest', 'Build đạt; 306 ca đạt, 1 TODO', 'TODO còn tồn tại, không tính là đã hoàn thành.'],
    ['Auth Gateway', '5/5 ca đạt', 'OAuth/Firebase và đích webhook trong test là giả lập.'],
    ['Gateway qua HTTP', '14 kiểm tra đạt', 'Chạy Gateway và kết nối HTTP thật trên máy, workflow đích giả lập local.'],
    ['Make thật: bản tin ping', 'HTTP 200; khoảng 1,64 giây', 'Kiểm tra kết nối; phản hồi thiếu eventId và aiReply.'],
], [2850, 2600, 4188])
para('Các kiểm tra HTTP Gateway bao gồm health, từ chối thiết bị chưa xác thực, tạo và nhận lời mời, gửi có chữ ký/mã hóa, chuyển tiếp, đối chiếu phản hồi, chống trùng một sự kiện thành công, xử lý lỗi chuyển tiếp và thử lại. Các kết quả này chứng minh hành vi trong môi trường đã nêu, không chứng minh quy trình dịch vụ bên ngoài đang vận hành đầy đủ.')
para('Bộ Jest của app có ghi nhận cảnh báo còn tác vụ bất đồng bộ sau khi hoàn tất trong hồ sơ kiểm kê. Kết quả ca kiểm thử vẫn đạt; cảnh báo này cần được theo dõi riêng, không ghi thành kết luận hệ thống hoàn toàn không còn vấn đề.')

heading('6. Giới hạn của kết quả kiểm thử', newpage=True)
para('Bản tin ping tới Make nhận phản hồi HTTP 200 và status SUCCESS, nhưng thiếu eventId và aiReply. Bộ phân loại phản hồi của ứng dụng nhận kết quả này ở mức accepted, chưa phải completed. Nội dung message báo đã ghi Google Sheets không đủ để chứng minh có dòng dữ liệu khi chưa đối chiếu nhật ký scenario và bảng đích.')
bullet('Chưa xác nhận toàn bộ app → Gateway → Make → Google Sheets trên thiết bị với cấu hình triển khai thật.')
bullet('Chưa có biên bản UAT chính thức trên máy Android thật hoặc iOS trong bộ hồ sơ được dùng cho báo cáo.')
bullet('Chưa xác nhận các chỉ số hiệu năng, độ sẵn sàng và lợi ích tài chính bằng đo đạc thực địa; các ngưỡng ở SRS là yêu cầu mục tiêu.')
bullet('Các workflow mẫu có trong kho mã không đồng nghĩa đã import, bật và chạy thành công trên tài khoản Make/n8n thật.')
caption('Bảng 8.6 – Kịch bản cần tiếp tục xác nhận')
table(['Kịch bản', 'Điều kiện để kết luận đạt'], [
    ['Gửi trực tiếp', 'Gửi bản ghi thử từ thiết bị, đối chiếu eventId với log scenario và dữ liệu đích.'],
    ['Gửi qua Gateway', 'Cấu hình Gateway thật, ghép máy và kiểm tra cùng chuỗi bằng chứng tới hệ thống đích.'],
    ['Mất mạng và gửi lại', 'Thực hiện trên máy thật, mở lại ứng dụng và kiểm tra không mất hoặc trùng bản ghi.'],
    ['Hỏi lại nhiều lượt', 'Kiểm tra câu hỏi, câu trả lời và kết quả cuối trên workflow thật.'],
    ['Tương thích iOS', 'Build, cài đặt, cấp quyền và chạy các chức năng native tương ứng.'],
], [2850, 6788])
para('Các kịch bản này là công việc tiếp theo, không được đánh dấu đạt trong báo cáo hiện tại. Kết quả hiện có tạo cơ sở tiếp tục kiểm thử tích hợp và nghiệm thu theo tiêu chí đã đặc tả.')

part(9, 'Kết quả và hướng phát triển', 'Tổng hợp kết quả, giới hạn và tài liệu tham khảo', [
    '1. Kết quả đạt được', '2. Hạn chế hiện tại', '3. Hướng phát triển', '4. Tài liệu tham khảo và nguồn minh chứng',
])
heading('1. Kết quả đạt được', newpage=True)
para('Dự án EveSense đã hình thành một ứng dụng di động hỗ trợ ghi nhận thông tin bằng chữ, ảnh và giọng nói, tổ chức theo mẫu tác vụ và kết nối tới quy trình tự động hóa. Hồ sơ gồm bộ phân tích nghiệp vụ, đặc tả chức năng, thiết kế giao diện, mã nguồn ứng dụng/Gateway và bằng chứng kiểm tra ở các mức đã trình bày.')
bullet('Về phân tích: xác định bài toán, phạm vi, tác nhân, yêu cầu, quy tắc nghiệp vụ và truy vết BR → FR → UC/US.')
bullet('Về thiết kế: có wireframe, design system, Figma và tài liệu màn hình; thiết kế liên hệ với các luồng chính và trạng thái ngoại lệ.')
bullet('Về hiện thực: có bản dựng và ảnh Android, mã nguồn dùng chung React Native/TypeScript, cơ chế lưu trên máy và hai đường gửi mạng.')
bullet('Về kiểm tra: có kiểm thử tự động app, Gateway và kiểm tra HTTP cô lập; kết nối Make nhận phản hồi trong phép thử đã ghi nhận.')
caption('Bảng 9.1 – Liên hệ báo cáo với yêu cầu học phần')
table(['Hạng mục theo yêu cầu', 'Nội dung và tài nguyên tương ứng'], [
    ['Thiết kế giao diện – 15%', 'Phần 7; Figma, wireframe, design system và tài liệu giao diện có sẵn.'],
    ['Phân tích, thiết kế chức năng – 15%', 'Phần 1 – 6, trọng tâm SRS, FRS và Use Case/User Story. Cần đối chiếu thêm mẫu riêng của giảng viên khi có.'],
    ['Xây dựng giao diện – 30%', 'Ảnh bản dựng Android, đối chiếu màn hình ở Phần 7 và mô tả triển khai tại Phần 8.'],
    ['Xây dựng chức năng – 30%', 'Phần 8: chức năng, luồng gửi, kiểm thử và giới hạn; truy vết tới đặc tả gốc.'],
    ['Trình bày kết quả – 10%', 'Báo cáo và slide EveSense_Pitch.pdf đã có; nội dung slide cần đồng bộ trước buổi trình bày.'],
], [3400, 6238])
para('Bảng trên là đối chiếu nội dung theo thông báo bài tập cuối kỳ, không phải tự đánh giá điểm số. Báo cáo giữ các giả định và đề xuất của phần phân tích tách khỏi kết quả đã có bằng chứng.')

heading('2. Hạn chế hiện tại', newpage=True)
para('Phạm vi bằng chứng chủ yếu ở Android và môi trường phát triển. Một số chức năng native, hoạt động nền, các workflow dịch vụ thật và iOS cần kiểm thử bổ sung. Kết quả HTTP thành công hoặc kiểm thử dùng đích giả lập không thay thế xác nhận dữ liệu tại hệ thống nghiệp vụ đích.')
para('Một số yêu cầu như gói và mã kích hoạt còn được ghi Chưa trong ma trận cũ. Bộ tài liệu chưa có đủ bằng chứng để kết luận đạt toàn bộ Definition of Done, đặc biệt yêu cầu kiểm tra trên máy thật. Các số liệu chi phí, lợi ích và tăng trưởng trong Business Case tiếp tục là giả định phân tích.')
heading('3. Hướng phát triển')
bullet('Hoàn thiện hợp đồng phản hồi của workflow: trả đúng mã sự kiện, nội dung phản hồi và trạng thái; chỉ báo hoàn tất sau bước nghiệp vụ thành công.')
bullet('Thực hiện kiểm thử tích hợp trên thiết bị với cả gửi trực tiếp và gửi qua Gateway, đối chiếu từng bản ghi thử với log và dữ liệu đích.')
bullet('Chạy bộ UAT cho ghi nhận, hàng đợi, mất mạng, hỏi lại, sao lưu và quản lý thiết bị; ghi rõ thiết bị, phiên bản và kết quả.')
bullet('Hoàn thiện và kiểm thử iOS; rà sự tương thích camera, micro, QR, cảm biến, widget, kho bảo mật và quyền nền tảng.')
bullet('Đồng bộ giao diện, đặc tả và slide theo mốc chốt báo cáo; cập nhật ma trận hiện trạng khi có bằng chứng mới.')
para('Qua dự án, nhóm vận dụng việc phân tích yêu cầu, thiết kế giao diện, xây dựng ứng dụng dùng chung mã nguồn và kiểm tra các tương tác giữa điện thoại với dịch vụ. Hướng hoàn thiện tiếp theo tập trung độ tin cậy của luồng thực tế và mức tương thích nền tảng trước khi nghiệm thu đầy đủ.')

heading('4. Tài liệu tham khảo và nguồn minh chứng', newpage=True)
para('Các nguồn dưới đây là tài nguyên của dự án được sử dụng để biên soạn báo cáo. Tên tệp và mốc thời gian giúp phân biệt đặc tả, thiết kế, kế hoạch và kết quả kiểm tra. Các chuẩn, quy định được bộ PTNV trích dẫn tiếp tục giữ vai trò tài liệu tham chiếu, không được xem là chứng nhận tuân thủ của sản phẩm.')
for text in [
    '[1] Nhóm dự án EveSense. EveSense_Bao_cao_BTL_PTNV.docx: sáu phần mô tả bài toán, Business Case, BRD, SRS, FRS, Use Case và User Story. Nguồn: app/doc_BA/docx/.',
    '[2] Nhóm dự án EveSense. Bộ tài liệu BA riêng: 00_BaiThucHanh_EveSense_v1.3; 01_Business_Case, 02_BRD, 03_SRS, 04_FRS, 05_UseCase_UserStory_EveSense_v3.1. Nguồn: app/doc_BA/docx/.',
    '[3] Nhóm dự án EveSense. Thiết kế chức năng theo màn hình; API và dữ liệu; Kế hoạch kiểm thử và ma trận truy vết. Nguồn: app/doc_BA/06_FDD_EveSense.md, 07_API_Data_EveSense.md, 08_TestPlan_RTM_EveSense.md.',
    '[4] Nhóm dự án EveSense. EveSense_TaiLieu_GiaoDien.docx, ngày 12/12/2026. Nguồn: docs/ui-ux/.',
    '[5] Thiết kế Figma EveSense và các bản xuất Wireframe, Storybook/DesignSystem, Màn hình ứng dụng, Đề xuất cải tiến. Nguồn: app/doc_BA/figma/ và docs/ui-ux/figma-export/. Liên kết Figma được giữ tại Phần 4.',
    '[6] Mã nguồn và hướng dẫn ứng dụng EveSense, cập nhật đến 25/12/2026. Nguồn: app/package.json, app/README.md, app/src/ và các tài liệu quy ước của dự án.',
    '[7] Hồ sơ kiểm kê và kết quả kiểm tra runtime EveSense ngày 25/12/2026. Nguồn: báo cáo kiểm kê và runtime-test-2026-12-25/REPORT.md trong hồ sơ chủ dự án. Thông tin bí mật và webhook cá nhân không được đưa vào báo cáo.',
    '[8] Nhóm dự án EveSense. EveSense_Pitch.pdf. Nguồn: docs/slide/. Đây là slide sẵn có, cần đồng bộ với bản báo cáo trước khi trình bày.',
]:
    add(p(text, align='left'))

add(final_sec.cloneNode(True))
ui_zip.close()

# Preserve package styles, numbering, fonts, original media, headers and footers byte for byte.
package['word/document.xml'] = doc.toxml(encoding='UTF-8')
package['word/_rels/document.xml.rels'] = rels.toxml(encoding='UTF-8')
if 'docProps/core.xml' in package:
    core = M.parseString(package['docProps/core.xml'])
    for tag, text in [('dc:title', 'EveSense – Báo cáo Lập trình ứng dụng di động đa nền tảng'), ('dc:subject', 'Báo cáo bài tập lớn; kế thừa bộ PTNV và bổ sung thiết kế, triển khai, kiểm thử ứng dụng')]:
        nodes = core.getElementsByTagName(tag)
        if nodes:
            for c in list(nodes[0].childNodes): nodes[0].removeChild(c)
            nodes[0].appendChild(core.createTextNode(text))
    package['docProps/core.xml'] = core.toxml(encoding='UTF-8')
OUT.mkdir(parents=True, exist_ok=True)
with ZipFile(TARGET, 'w', ZIP_DEFLATED) as z:
    for name, data in package.items(): z.writestr(name, data)

manifest = {
    'source': str(SOURCE.relative_to(ROOT)), 'source_sha256': hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
    'output': str(TARGET.relative_to(ROOT)), 'original_paragraphs': len(original_ps),
    'changed_original_paragraphs': [7, 8] + sorted(edits),
    'format_only_original_paragraphs': [942], 'added_frs_update_note': True,
    'new_parts': [7, 8, 9], 'new_toc_entries': toc_map,
    'teacher': 'Chưa xác nhận; đã để trống, không dùng tên giảng viên môn PTNV cho môn mới.',
}
(OUT / 'kiem-tra/manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2))
print(TARGET)
print('Original paragraphs retained:', len(original_ps), '; locally edited:', len(edits) + 2)
