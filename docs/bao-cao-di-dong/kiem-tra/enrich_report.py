"""Add existing project diagrams and UI illustrations to the unified report."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.dom import minidom as M
from xml.sax.saxutils import quoteattr
from io import BytesIO
from PIL import Image
import shutil, json, re, hashlib

HERE=Path(__file__).resolve().parent
OUT=HERE.parent
ROOT=OUT.parents[2]
TARGET=OUT/'EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx'
BACKUP=HERE/'backup-before-visuals'
BACKUP.mkdir(exist_ok=True)
for path in [TARGET,TARGET.with_suffix('.pdf'),HERE/'manifest.json',HERE/'toc-pages.json',HERE/'verification.json']:
    dest=BACKUP/path.name
    if not dest.exists():shutil.copy2(path,dest)
with ZipFile(BACKUP/TARGET.name) as z:package={n:z.read(n) for n in z.namelist()}
d=M.parseString(package['word/document.xml'])
body=d.getElementsByTagName('w:body')[0]
rels=M.parseString(package['word/_rels/document.xml.rels'])
N={'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
   'wp':'http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing',
   'a':'http://schemas.openxmlformats.org/drawingml/2006/main',
   'pic':'http://schemas.openxmlformats.org/drawingml/2006/picture',
   'r':'http://schemas.openxmlformats.org/officeDocument/2006/relationships'}
def text(n):return ''.join(t.firstChild.data if t.firstChild else '' for t in n.getElementsByTagName('w:t'))
def el(tag,attrs=None,parent=None):
    n=d.createElement(tag)
    for k,v in (attrs or {}).items():n.setAttribute(k,str(v))
    if parent is not None:parent.appendChild(n)
    return n
def paragraph(value='',center=False,caption=False,keep=False):
    p=el('w:p');pr=el('w:pPr',parent=p)
    if keep:el('w:keepNext',parent=pr)
    el('w:keepLines',parent=pr)
    el('w:spacing',{'w:after':100,'w:line':300,'w:lineRule':'auto'},pr)
    if not center:el('w:ind',{'w:firstLine':720},pr)
    el('w:jc',{'w:val':'center' if center else 'both'},pr)
    if value:
        r=el('w:r',parent=p)
        if caption:
            rp=el('w:rPr',parent=r);el('w:i',parent=rp);el('w:iCs',parent=rp)
            el('w:sz',{'w:val':24},rp);el('w:szCs',{'w:val':24},rp)
        t=el('w:t',{'xml:space':'preserve'},r);t.appendChild(d.createTextNode(value))
    return p
def anchor(label):
    matches=[p for p in body.childNodes if p.nodeName=='w:p' and text(p)==label]
    assert len(matches)==1,(label,len(matches))
    return matches[0]

# Remove the previous cached TOC links before refreshing them after pagination.
bookmark_ids=set()
for n in list(d.getElementsByTagName('w:bookmarkStart')):
    if n.getAttribute('w:name').startswith('MobileReportRef'):
        bookmark_ids.add(n.getAttribute('w:id'));n.parentNode.removeChild(n)
for n in list(d.getElementsByTagName('w:bookmarkEnd')):
    if n.getAttribute('w:id') in bookmark_ids:n.parentNode.removeChild(n)
for link in list(d.getElementsByTagName('w:hyperlink')):
    if link.getAttribute('w:anchor').startswith('MobileReportRef'):
        parent=link.parentNode
        for child in list(link.childNodes):parent.insertBefore(child,link)
        parent.removeChild(link)

next_id=max(int(n.getAttribute('id')) for n in d.getElementsByTagName('wp:docPr'))+1
assets=[]
groups=[]
def picture(data,suffix,label,width=6.3,max_height=6.2,source=''):
    global next_id
    im=Image.open(BytesIO(data));ratio=im.height/im.width
    height=width*ratio
    if height>max_height:width*=max_height/height;height=max_height
    cx,cy=int(width*914400),int(height*914400)
    idx=len(assets)+1;rid=f'rIdReportVisual{idx:03d}'
    filename=f'report_visual_{idx:03d}{suffix}'
    package['word/media/'+filename]=data
    rel=rels.createElement('Relationship');rel.setAttribute('Id',rid)
    rel.setAttribute('Type',N['r']+'/image');rel.setAttribute('Target','media/'+filename)
    rels.documentElement.appendChild(rel)
    drawing=f'''<w:r xmlns:w="{N['w']}" xmlns:wp="{N['wp']}" xmlns:a="{N['a']}" xmlns:pic="{N['pic']}" xmlns:r="{N['r']}"><w:drawing><wp:inline distT="0" distB="0" distL="0" distR="0"><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{next_id}" name="{filename}" descr={quoteattr(label)}/><wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr><a:graphic><a:graphicData uri="{N['pic']}"><pic:pic><pic:nvPicPr><pic:cNvPr id="{next_id}" name="{filename}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r>'''
    next_id+=1
    assets.append({'source':source,'media':filename,'sha256':hashlib.sha256(data).hexdigest(),'label':label})
    return d.importNode(M.parseString(drawing).documentElement,True)
def file_asset(path,label):return (path.read_bytes(),path.suffix,label,str(path.relative_to(ROOT)))
ui=ZipFile(ROOT/'docs/ui-ux/EveSense_TaiLieu_GiaoDien.docx')
def ui_asset(number,label):
    return (ui.read(f'word/media/image{number}.jpg'),'.jpg',label,f'docs/ui-ux/EveSense_TaiLieu_GiaoDien.docx#image{number}')
def insert_figure(before,items,label,intro='',width=None,max_height=6.2):
    ref=anchor(before)
    if intro:body.insertBefore(paragraph(intro,keep=True),ref)
    p=paragraph(center=True,keep=True)
    for i,(data,suffix,alt,source) in enumerate(items):
        p.appendChild(picture(data,suffix,alt,width=width or (6.3 if len(items)==1 else 1.75),max_height=max_height,source=source))
        if i+1<len(items):
            r=el('w:r',parent=p);t=el('w:t',{'xml:space':'preserve'},r);t.appendChild(d.createTextNode('   '))
    body.insertBefore(p,ref)
    cap=paragraph('Hình 0.0 – '+label,center=True,caption=True)
    body.insertBefore(cap,ref)
    groups.append({'before':before,'caption':label,'image_count':len(items)})

images=ROOT/'app/doc_BA/images'
insert_figure('2.4.3 Ghi nhận và xem lại',[
    file_asset(images/'FRS_BPMN_Ghep_noi_QR_Co_mau.png','Luồng ghép nối QR trong thiết kế FRS')],
    'Luồng ghép nối bằng QR theo đặc tả FRS',
    'Sơ đồ ghép QR minh họa cách tiếp nhận cấu hình, kiểm tra thông tin và lưu kết nối. Hình được kế thừa từ FRS để bổ trợ cho thao tác kết nối, không thay thế bằng chứng ghép thiết bị thực tế.')
insert_figure('2.4.5 Hoạt động và lịch sử',[
    file_asset(images/'FRS_BPMN_Gui_ban_ghi_Co_mau.png','Luồng ghi nhận và gửi bản ghi')],
    'Luồng ghi nhận, lưu hàng đợi và gửi bản ghi',
    'Luồng gửi được minh họa từ lúc người dùng xác nhận nội dung tới khi ứng dụng đưa vào hàng đợi và chuyển tới nơi nhận. Sơ đồ là mô hình thiết kế sẵn có của dự án.')
insert_figure('2.4.5 Hoạt động và lịch sử',[
    file_asset(images/'SRS_03_Vong_doi_lan_gui.png','Các trạng thái của một lần gửi')],
    'Vòng đời một lần gửi: bản nháp, gửi, hỏi lại và xử lý lỗi',
    'Biểu đồ trạng thái giúp phân biệt đã tiếp nhận với hoàn tất, đồng thời thể hiện nhánh hỏi lại, chờ gửi lại và lỗi cần xử lý. Các tên trạng thái là căn cứ thiết kế lịch sử hoạt động.')
insert_figure('4.2 Tổ chức ứng dụng và quản lý dữ liệu',[
    file_asset(images/'SRS_01_Ngu_canh.png','Ngữ cảnh hệ thống EveSense')],
    'Ngữ cảnh hệ thống EveSense theo SRS gốc',
    'Sơ đồ ngữ cảnh đặt ứng dụng trong quan hệ với người dùng, Gateway và các hệ thống đích. Nhóm màu và nhãn trong hình được giữ từ tài liệu thiết kế gốc.')
insert_figure('4.3 Luồng gửi và xử lý thông minh',[
    file_asset(images/'SRS_02_Khoi_chuc_nang.png','Các khối chức năng và đường đi dữ liệu')],
    'Các khối chức năng và đường đi dữ liệu theo thiết kế SRS',
    'Sơ đồ khối làm rõ phần thu nhận và trạng thái trên điện thoại, phần Gateway và phần xử lý ở hệ thống ngoài. Đây là mô hình thiết kế; hiện trạng triển khai được ghi riêng tại mục 4.4.')
insert_figure('4.3 Luồng gửi và xử lý thông minh',[
    file_asset(images/'SRS_04_ERD.png','Mô hình dữ liệu khái niệm EveSense')],
    'Các nhóm dữ liệu và quan hệ ở mức khái niệm',
    'Mô hình dữ liệu khái niệm liên hệ mẫu tác vụ, tác vụ nhanh, kết nối và lần ghi nhận. Hình không khẳng định ứng dụng sử dụng cơ sở dữ liệu quan hệ và không bao gồm dữ liệu nghiệp vụ chính tại hệ thống đích.')

figma=ROOT/'docs/ui-ux/figma-export'
wire=figma/'01-wireframe/a-wf-muc-do-thap'
insert_figure('3.2 Storybook và hệ thống thiết kế',[
    file_asset(wire/'01-wf-01-ghi-nhan.png','Wireframe Ghi nhận'),
    file_asset(wire/'02-wf-02-hoat-dong-lan-gui.png','Wireframe Hoạt động'),
    file_asset(wire/'05-wf-05-thu-vien-mau.png','Wireframe Thư viện mẫu')],
    'Wireframe Ghi nhận, Hoạt động và Thư viện mẫu (từ trái sang phải)',
    'Wireframe mức độ thấp thể hiện bố cục và thứ tự thao tác trước khi áp dụng màu sắc và thành phần hoàn thiện. Các hình dưới đây lấy từ bộ thiết kế Figma của dự án.')
ds=figma/'02-storybook-design-system'
insert_figure('3.3 Thành phần dùng chung',[
    file_asset(ds/'04-base-01-nguyen-tu.png','Bảng thành phần nguyên tử')],
    'Bảng thành phần nguyên tử trong bộ Storybook/Design System',
    'Bộ thiết kế còn mô tả thành phần nhỏ như avatar, badge, thanh tiến độ, trạng thái rỗng, cảnh báo mất mạng và khung chờ. Các thành phần này tạo phản hồi nhất quán trên nhiều màn hình.')
insert_figure('3.3 Thành phần dùng chung',[
    file_asset(ds/'05-base-02-phan-tu.png','Bảng nút, ô nhập và lựa chọn')],
    'Các biến thể nút, ô nhập và thành phần lựa chọn trong bộ thiết kế',
    'Các biến thể AppButton, AppInput và nhóm lựa chọn minh họa trạng thái thông thường, lỗi và vô hiệu hóa. Bảng thiết kế được dùng cùng khu vực StorybookShowcase để đối chiếu cách trình bày.')
insert_figure('3.4 Ghi nhận và trò chuyện',[
    ui_asset(16,'Giao diện của tôi: màu và chủ đề'),
    ui_asset(17,'Giao diện của tôi: bố cục và thành phần')],
    'Tùy chỉnh màu, bề mặt và bố cục giao diện',
    'Màn Giao diện của tôi minh họa việc áp dụng hệ thống thiết kế vào cấu hình sử dụng. Ảnh chụp được giữ theo tài liệu giao diện ngày 12/12/2026.',width=2.05,max_height=4.5)
insert_figure('3.5 Mẫu, hoạt động và cài đặt',[
    ui_asset(7,'Ghi âm trong màn trò chuyện'),
    ui_asset(8,'Bản ghi âm đính kèm'),
    ui_asset(13,'Chỉnh sửa và che ảnh')],
    'Ghi âm, đính kèm bản ghi và chỉnh sửa ảnh (từ trái sang phải)',
    'Các trạng thái bổ sung của màn ghi nhận minh họa cách thu âm, kiểm tra tệp đã gắn và chỉnh sửa ảnh trước khi gửi. Đây là ảnh màn hình từ tài liệu giao diện hiện có.')
chapter4='CHƯƠNG 4. XÂY DỰNG ỨNG DỤNG'
insert_figure(chapter4,[
    ui_asset(29,'Chi tiết mẫu tác vụ'),
    ui_asset(32,'Tùy chỉnh mẫu tác vụ'),
    ui_asset(34,'Nhập mẫu tác vụ')],
    'Chi tiết mẫu, tùy chỉnh tác vụ và nhập mẫu (từ trái sang phải)',
    'Nhóm màn hình Mẫu đi từ xem hướng dẫn và đích xử lý tới cấu hình tác vụ và nhập mẫu. Các ảnh bổ trợ cho FR-01, FR-02, FR-49 và FR-50.')
insert_figure(chapter4,[
    ui_asset(38,'Hoạt động: Hồ sơ'),
    ui_asset(39,'Hoạt động: Trên máy'),
    ui_asset(40,'Hoạt động: Tìm kiếm')],
    'Hồ sơ, dữ liệu trên máy và tìm kiếm trong Hoạt động',
    'Nhóm Hoạt động được minh họa thêm ở trạng thái chưa có dữ liệu và khi mở tìm kiếm. Trạng thái rỗng giúp người dùng phân biệt chưa có nội dung với lỗi tải dữ liệu.')
insert_figure(chapter4,[
    ui_asset(43,'Thêm widget màn hình chính'),
    ui_asset(44,'Cử chỉ và phím tắt'),
    ui_asset(51,'Sao lưu và khôi phục')],
    'Widget, cử chỉ/phím tắt và sao lưu/khôi phục (từ trái sang phải)',
    'Các màn hỗ trợ cho thấy lối vào nhanh và quản lý dữ liệu trên thiết bị. Ảnh giao diện là minh họa cách tổ chức chức năng; khả năng vận hành trên từng nền tảng vẫn theo phạm vi kiểm thử của báo cáo.')
ui.close()

# Renumber all figure captions in reading order while retaining their original run formatting.
chapter=0;number=0;captions=[]
for node in body.childNodes:
    if node.nodeName!='w:p':continue
    value=text(node)
    m=re.match(r'^CHƯƠNG ([1-6])\.',value)
    if m:chapter=int(m.group(1));number=0
    if chapter and re.match(r'^Hình \d',value):
        number+=1
        revised=re.sub(r'^Hình [\d.]+\s*[–—-]?\s*',f'Hình {chapter}.{number} – ',value)
        ts=node.getElementsByTagName('w:t')
        for i,t in enumerate(ts):
            for child in list(t.childNodes):t.removeChild(child)
            if i==0:t.appendChild(d.createTextNode(revised))
        captions.append(revised)
package['word/document.xml']=d.toxml(encoding='UTF-8')
package['word/_rels/document.xml.rels']=rels.toxml(encoding='UTF-8')
with ZipFile(TARGET,'w',ZIP_DEFLATED) as z:
    for name,data in package.items():z.writestr(name,data)
manifest=json.loads((BACKUP/'manifest.json').read_text())
manifest['visual_enrichment']={'added_images':len(assets),'added_figure_groups':len(groups),
    'added_diagrams':6,'total_figure_captions':len(captions),'groups':groups,'assets':assets,
    'base_docx_sha256':hashlib.sha256((BACKUP/TARGET.name).read_bytes()).hexdigest(),
    'layout':'Một bìa, một mục lục chung và sáu chương được giữ nguyên.'}
(HERE/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
(HERE/'visual-assets.json').write_text(json.dumps({'groups':groups,'assets':assets,'captions':captions},ensure_ascii=False,indent=2))
print('Added images:',len(assets),'; added diagram images: 6; added figure groups:',len(groups))
print('Total figure captions:',len(captions))
