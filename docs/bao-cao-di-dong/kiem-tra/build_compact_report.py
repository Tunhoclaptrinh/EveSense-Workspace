"""Create one course report from the retained project material, with one cover/TOC."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
from xml.dom import minidom as M
import re
import json
import hashlib

HERE = Path(__file__).resolve().parent
g = {'__name__': '__main__', '__file__': str(HERE / 'build_report.py')}
exec(compile((HERE / 'build_report.py').read_text(), str(HERE / 'build_report.py'), 'exec'), g)
doc, body, package = g['doc'], g['body'], g['package']
source_ps, target = g['original_ps'], g['TARGET']
full_nodes = [n for n in body.childNodes if n.nodeType == n.ELEMENT_NODE]
text = g['texts']
el, pp, p, run, add = [g[x] for x in ['el', 'pp', 'p', 'run', 'add']]
para, bullet, table, caption = [g[x] for x in ['para', 'bullet', 'table', 'caption']]
entries = []

def clean(n):
    n = n.cloneNode(True)
    for tag in ['w:sectPr', 'w:bookmarkStart', 'w:bookmarkEnd']:
        for x in list(n.getElementsByTagName(tag)):
            x.parentNode.removeChild(x)
    for prop in n.getElementsByTagName('w:pPr'):
        for x in list(prop.childNodes):
            if x.nodeName == 'w:pageBreakBefore': prop.removeChild(x)
    # Commercial package allocation belongs to the BA dossier rather than this course report.
    for tb in n.getElementsByTagName('w:tbl') if n.nodeName != 'w:tbl' else [n]:
        for row in list(tb.getElementsByTagName('w:tr')):
            cells = row.getElementsByTagName('w:tc')
            if cells and text(cells[0]).strip().casefold() in ['gói', 'gói áp dụng']:
                row.parentNode.removeChild(row)
    return n

def remove_style(pnode):
    for n in list(pp(pnode).childNodes):
        if n.nodeName == 'w:pStyle': pp(pnode).removeChild(n)

def style(pnode, name):
    remove_style(pnode)
    pp(pnode).insertBefore(el('w:pStyle', {'w:val': name}), pp(pnode).firstChild)

def src(a, b, first_title=None, first_level=3, newpage=False):
    start, end = full_nodes.index(source_ps[a]), full_nodes.index(source_ps[b])
    nodes = [clean(n) for n in full_nodes[start:end]]
    first = True
    for n in nodes:
        if n.nodeName == 'w:p':
            st = n.getElementsByTagName('w:pStyle')
            if st and st[0].getAttribute('w:val').startswith('Heading'):
                if first and first_title:
                    g['set_text'](n, first_title); style(n, 'Heading'+str(first_level))
                    if newpage: el('w:pageBreakBefore', parent=pp(n))
                    entries.append((first_title, first_level))
                else:
                    style(n, 'Heading4')
                first = False
        add(n)
    return nodes

def full_chunk(start_text, end_text):
    start = next(i for i,n in enumerate(full_nodes) if n.nodeName=='w:p' and text(n)==start_text and n.getElementsByTagName('w:pStyle'))
    end = next(i for i,n in enumerate(full_nodes[start+1:], start+1) if n.nodeName=='w:p' and text(n)==end_text and n.getElementsByTagName('w:pStyle'))
    return [clean(n) for n in full_nodes[start:end]]

def copy_chunk(start_text, end_text, title, newpage=False):
    nodes = full_chunk(start_text, end_text)
    for i,n in enumerate(nodes):
        if n.nodeName=='w:p':
            st=n.getElementsByTagName('w:pStyle')
            if st and st[0].getAttribute('w:val').startswith('Heading'):
                if i==0:
                    g['set_text'](n,title); style(n,'Heading2'); entries.append((title,2))
                    if newpage: el('w:pageBreakBefore',parent=pp(n))
                else:
                    s=text(n)
                    if re.match(r'^3\.[123] ',s):
                        s='4.'+s
                        g['set_text'](n,s)
                        entries.append((s,3))
                    style(n,'Heading3')
        add(n)
    return nodes

def h(title, level=2, newpage=False):
    n=p(title,'Heading'+str(level),newpage=newpage)
    if level==1:
        el('w:spacing',{'w:before':0,'w:after':240},pp(n))
    add(n);entries.append((title,level))
    return n

def chapter(num,title): return h(f'CHƯƠNG {num}. {title.upper()}',1,True)

# The outer cover and its original decorated frame are retained, including its section break.
for n in list(body.childNodes): body.removeChild(n)
for n in full_nodes[:full_nodes.index(source_ps[14])]:
    cn = n.cloneNode(True)
    if cn.nodeName == 'w:p' and 'Giảng viên hướng dẫn:' in text(cn):
        for t in cn.getElementsByTagName('w:t'):
            if t.firstChild and '………' in t.firstChild.data:
                t.firstChild.data = 'ThS. Trần Quang Đại'
    add(cn)
add(clean(source_ps[14]))
assignment_start=full_nodes.index(source_ps[14])+1
assignment_end=full_nodes.index(source_ps[15])
updated_assignment_rows=[
 ('Nguyễn Tiến Tuấn (Nhóm trưởng)','Khởi tạo dự án và kiến trúc base app React Native; xây dựng StorybookShowcase, hệ thống thiết kế và thành phần dùng chung; tạo và áp dụng theme mới cho ứng dụng; phát triển các tính năng cơ bản và bản prototype chính (mẫu tác vụ, ghi nhận, trò chuyện, lịch sử, sao lưu, kết nối và giọng nói); phối hợp xây dựng nền tảng Gateway; kế thừa tài liệu phân tích, Figma, BPMN và tổng hợp báo cáo.','9,5'),
 ('Bùi Duy Tuấn Anh (Thành viên)','Phụ trách mảng xử lý thông minh và trải nghiệm trò chuyện: xây dựng bộ định tuyến chọn luồng AI, cơ chế phân tích, hỏi đáp/hỏi lại thông tin còn thiếu và xử lý phản hồi workflow; chuẩn hóa, tái cấu trúc các thành phần giao diện và hoàn thiện luồng ghi nhận/trò chuyện; xây dựng kịch bản tự động hóa tương tác mẫu và kiểm tra chất lượng hiển thị; kế thừa tài liệu phân tích, thiết kế Figma và sơ đồ BPMN.','9,0'),
 ('Lê Hải An (Thành viên)','Phụ trách mảng xác thực, thiết bị và quản lý truy cập trên Gateway: xây dựng đăng nhập (Google OAuth, Firebase email), cơ chế mời, duyệt và quản lý thiết bị, phân quyền và quản lý workflow/webhook qua giao diện quản trị; tích hợp các màn đăng nhập, quản lý thiết bị và workflow vào ứng dụng; kế thừa tài liệu đặc tả (BRD, SRS, FRS), wireframe và sơ đồ BPMN.','9,0'),
]
for n in full_nodes[assignment_start:assignment_end]:
    cn=clean(n)
    if cn.nodeName=='w:tbl':
        col_widths=['2350','5235','1600']
        for i,gc in enumerate(cn.getElementsByTagName('w:gridCol')): gc.setAttribute('w:w',col_widths[i])
        trs=[ch for ch in cn.childNodes if ch.nodeName=='w:tr']
        for r_idx,tr in enumerate(trs):
            tcs=[ch for ch in tr.childNodes if ch.nodeName=='w:tc']
            for c_idx,tc in enumerate(tcs):
                tc.getElementsByTagName('w:tcW')[0].setAttribute('w:w',col_widths[c_idx])
                for mt in ('w:top','w:bottom'):
                    for m in tc.getElementsByTagName(mt): m.setAttribute('w:w','55')
                for sp in tc.getElementsByTagName('w:spacing'): sp.setAttribute('w:line','250')
                for tag in ('w:sz','w:szCs'):
                    for s in tc.getElementsByTagName(tag): s.setAttribute('w:val','26')
                if r_idx>0:
                    val=updated_assignment_rows[r_idx-1][c_idx]
                    ts=tcs[c_idx].getElementsByTagName('w:t')
                    for extra in ts[1:]:
                        while extra.firstChild: extra.removeChild(extra.firstChild)
                    if c_idx==0 and ' (' in val:
                        name,role=val.split(' (',1);r=ts[0].parentNode;r.removeChild(ts[0])
                        t1=cn.ownerDocument.createElement('w:t');t1.appendChild(cn.ownerDocument.createTextNode(name))
                        br=cn.ownerDocument.createElement('w:br')
                        t2=cn.ownerDocument.createElement('w:t');t2.appendChild(cn.ownerDocument.createTextNode('('+role))
                        r.appendChild(t1);r.appendChild(br);r.appendChild(t2)
                    else:
                        ts[0].setAttribute('xml:space','preserve')
                        while ts[0].firstChild: ts[0].removeChild(ts[0].firstChild)
                        ts[0].appendChild(cn.ownerDocument.createTextNode(val))
                if c_idx==2 and r_idx>0:
                    pPr=tc.getElementsByTagName('w:pPr')[0]
                    jcs=pPr.getElementsByTagName('w:jc')
                    if jcs: jcs[0].setAttribute('w:val','center')
                    else: el('w:jc',{'w:val':'center'},pPr)
    add(cn)
toc_title=clean(source_ps[15]);g['set_text'](toc_title,'MỤC LỤC');el('w:pageBreakBefore',parent=pp(toc_title));add(toc_title)
toc_anchor=p('',align='left');add(toc_anchor)

chapter(1,'Tổng quan đề tài')
h('1.1 Bối cảnh và lý do chọn đề tài')
intro=clean(source_ps[39]);g['set_text'](intro,'EveSense xuất phát là một nút hành động trên điện thoại: chạm, chụp ảnh, nói hoặc gõ một câu, ứng dụng gửi thông tin vào đúng nơi người dùng đang lưu như Google Sheets, Notion, Make hoặc n8n, giữ lại khi mất mạng hoặc sóng yếu và báo kết quả. Đề tài vận dụng React Native để xây dựng ứng dụng di động với giao diện và phần lớn logic dùng chung.');add(intro)
context=clean(source_ps[40]);g['set_text'](context,'Nhiều người dùng và đơn vị có nhân viên làm việc ngoài văn phòng phải ghi nhận sự cố, tiến độ, thông tin khách hàng hoặc chứng từ qua tin nhắn và ảnh. Thông tin phân tán làm tăng công nhập lại, khó tra cứu và khó biết đã được xử lý hay chưa. EveSense hướng tới việc ghi nhận nhanh trên điện thoại và theo dõi kết quả tại một nơi.');add(context)
h('1.2 Mục tiêu của ứng dụng')
goal=clean(source_ps[46]);g['set_text'](goal,'Cho phép ghi nhận ảnh, giọng nói hoặc chữ bằng thao tác nhanh, xem lại rồi gửi vào quy trình đã kết nối.');add(goal)
for i in [47,48]:add(clean(source_ps[i]))
bullet('Xây dựng giao diện nhất quán bằng hệ thống thiết kế, Storybook và các thành phần dùng chung; tổ chức mã nguồn để tiếp tục phát triển trên Android và iOS.')
h('1.3 Phạm vi thực hiện')
para('Các nhóm chức năng chính gồm mẫu tác vụ, ghi nhận ảnh/giọng nói/chữ, xem lại, kết nối và gửi dữ liệu, hàng đợi, lịch sử hoạt động, phản hồi/hỏi lại và cài đặt. Android là nền tảng có bản dựng và ảnh minh họa trong tài liệu; iOS chưa có đủ bằng chứng nghiệm thu.')
scope=clean(source_ps[52]);g['set_text'](scope,'Ứng dụng không thay thế hệ thống nghiệp vụ chuyên dụng; dữ liệu nghiệp vụ chính nằm tại hệ thống đích.');add(scope)

chapter(2,'Phân tích và thiết kế chức năng')
h('2.1 Người sử dụng và nhóm chức năng')
caption('Bảng 2.1 – Người sử dụng và vai trò')
table(['Đối tượng','Vai trò trong hệ thống'],[
 ['Người dùng','Chọn mẫu, ghi nhận thông tin, kiểm tra nội dung, gửi và theo dõi phản hồi.'],
 ['Người quản lý hoặc quản trị','Thiết lập nơi nhận, mời/ghép thiết bị và quản lý quyền sử dụng workflow khi dùng Gateway.'],
 ['Quy trình và hệ thống đích','Tiếp nhận thông tin, xử lý nghiệp vụ và trả kết quả về ứng dụng.'],
],[3000,6638])
para('Nhóm chức năng được kế thừa từ SRS và FRS: (1) mẫu và kết nối; (2) ghi nhận, xem lại; (3) gửi, hàng đợi và lịch sử; (4) phản hồi, hỏi lại; (5) dữ liệu trên máy và tùy chọn. Mã FR/UC và tham chiếu SRS/FRS được giữ theo tài liệu gốc để tra cứu.')
h('2.2 Quy trình ghi nhận và gửi',newpage=True)
para('Người dùng chọn tác vụ hoặc bắt đầu ghi nhận, thêm nội dung, xem lại và xác nhận gửi. Ứng dụng lưu trạng thái trên máy, chuyển dữ liệu tới quy trình đã kết nối và hiển thị kết quả hoặc câu hỏi bổ sung. Sơ đồ dưới đây được sử dụng lại từ tài liệu nghiệp vụ của dự án.')
for i in [291,292]:add(clean(source_ps[i]))
para('Ứng dụng chịu trách nhiệm thu nhận và theo dõi lần gửi; quy trình và hệ thống đích xử lý, lưu dữ liệu nghiệp vụ chính. Hai đường gửi trực tiếp và qua Gateway được trình bày ở mục 4.3.')
h('2.3 Use case của ứng dụng',newpage=True)
para('Use case mô tả tương tác giữa người dùng, ứng dụng và các hệ thống liên quan. Sơ đồ tổng quát được kế thừa từ bộ PTNV; các nhóm màu thể hiện phạm vi chức năng của thiết kế gốc. UC-13 về gói và mã kích hoạt chưa có trong bản dựng và không được xem là kết quả hoàn thành của học phần.')
add(clean(source_ps[859]));cap=clean(source_ps[860]);g['set_text'](cap,'Hình 2.2 – Sơ đồ use case tổng quát của EveSense');add(cap)
src(876,886,'2.3.1 UC-04: Ghi nhận và gửi',3,True)
src(886,896,'2.3.2 UC-06: Tự gửi lại',3,True)
src(896,906,'2.3.3 UC-08: Trả lời yêu cầu hỏi lại',3,True)
h('2.4 Đặc tả các chức năng chính',newpage=True)
para('Đặc tả dưới đây sử dụng lại nội dung FRS của dự án: thông tin chức năng, luồng chính, ngoại lệ, trường dữ liệu và tiêu chí chấp nhận. Các mục tập trung vào chức năng người dùng thao tác trong ứng dụng. Chi tiết giao thức bảo mật và quản trị hệ thống được tra cứu ở tài liệu gốc.')
src(532,556,'2.4.1 Mẫu tác vụ và tác vụ nhanh',3)
src(556,587,'2.4.2 Kết nối và kiểm tra kết nối',3,True)
src(612,637,'2.4.3 Ghi nhận và xem lại',3,True)
h('2.4.4 Hàng đợi và tự gửi lại',3,True)
para('Khi xác nhận gửi, hệ thống gán mã sự kiện và lưu mục vào hàng đợi trước khi gửi. Khi đích phản hồi đầy đủ, ứng dụng cập nhật lịch sử; nếu chưa đủ thông tin xác nhận thì chỉ ghi nhận trạng thái tiếp nhận. Cùng mã sự kiện được giữ khi thử lại để hệ thống đích có thể tránh tạo bản ghi trùng.')
for i in list(range(649,660))+[663,664,665]:
 n=clean(source_ps[i]);
 if n.getElementsByTagName('w:pStyle') and n.getElementsByTagName('w:pStyle')[0].getAttribute('w:val').startswith('Heading'):style(n,'Heading4')
 add(n)
src(667,686,'2.4.5 Hoạt động và lịch sử',3,True)
src(686,713,'2.4.6 Phản hồi và hỏi lại',3,True)
src(770,784,'2.4.7 Trò chuyện ghi nhận, bản nháp và đính kèm',3,True)
h('2.5 Các chức năng hỗ trợ',newpage=True)
caption('Bảng 2.20 – Chức năng hỗ trợ theo đặc tả sẵn có')
table(['Nhóm chức năng','Phạm vi trong ứng dụng'],[
 ['QR và thiết bị','Quét liên kết ghép nối, xác nhận kết nối; quản lý quyền thiết bị khi sử dụng Gateway.'],
 ['Cử chỉ và widget','Các lối vào nhanh tới ghi nhận; khả năng cụ thể phụ thuộc nền tảng và bản dựng.'],
 ['Nhận chia sẻ và hồ sơ','Đưa nội dung từ ứng dụng khác vào bản nháp; lưu, xem lại và chia sẻ hồ sơ theo lựa chọn.'],
 ['AI và chọn luồng','Gợi ý nơi gửi, hỏi lại khi thiếu thông tin và tiếp nhận phản hồi theo workflow.'],
 ['Giao diện, ngôn ngữ và dữ liệu','Sáng/tối, tiếng Việt/tiếng Anh, tùy chỉnh giao diện, sao lưu và khôi phục.'],
],[3200,6438])
h('2.6 Yêu cầu chất lượng')
bullet('Giao diện nhất quán, chữ dễ đọc, trạng thái rõ ràng; có xác nhận khi bỏ bản nháp hoặc xóa dữ liệu.')
bullet('Giữ dữ liệu khi mất mạng và khôi phục luồng gửi khi điều kiện phù hợp; không báo hoàn tất chỉ từ một phản hồi chưa đủ thông tin.')
bullet('Quản lý quyền camera, micro và khả năng thiết bị; thông báo khi quyền bị từ chối hoặc chức năng không hỗ trợ.')
bullet('Bảo vệ thông tin xác thực bằng kho bảo mật; không đưa khóa và webhook cá nhân vào báo cáo hoặc ảnh minh họa.')

chapter(3,'Thiết kế giao diện, Storybook và thành phần dùng chung')
h('3.1 Quy trình thiết kế giao diện')
design_intro=clean(source_ps[465]);g['set_text'](design_intro,text(design_intro).split(' Bảng 4.3')[0]);add(design_intro)
para('Các token và thành phần trong bộ thiết kế được đối chiếu với StorybookShowcase trước khi áp dụng vào các màn chức năng. Hình minh họa được sử dụng lại từ tài nguyên Figma và tài liệu giao diện của dự án.')
h('3.2 Storybook và hệ thống thiết kế',newpage=True)
para('Storybook/Design System là bộ tài nguyên dùng để mô tả và đối chiếu các thành phần giao diện của dự án. Bản thiết kế có bảng token, thành phần cơ bản và các biến thể; mã nguồn còn có khu vực StorybookShowcase để tìm kiếm, lọc và xem trước thành phần trong ứng dụng.')
para('Trong khu vực xem trước, người phát triển chọn thành phần, thay đổi một số thuộc tính như kích thước, biến thể, bo góc hoặc trạng thái và quan sát kết quả. Các ví dụ bố cục và đoạn mã minh họa hỗ trợ việc sử dụng thành phần thống nhất giữa các màn. Đây là công cụ hỗ trợ phát triển giao diện, không phải một chức năng nghiệp vụ của EveSense.')
bullet('Token thiết kế: màu theo vai trò, chữ, khoảng cách, bo góc và bóng; là căn cứ dùng chung khi triển khai.')
bullet('Danh mục thành phần: nút, ô nhập, thẻ, nhóm lựa chọn, tiêu đề, điều hướng và các thành phần phản hồi.')
bullet('Biến thể và trạng thái: kiểm tra cách hiển thị trong các trường hợp thông thường, đang tải, vô hiệu hóa, lỗi và sáng/tối theo thành phần.')

def design_image(path, label, width_inches=6.2):
 from PIL import Image
 data=path.read_bytes();im=Image.open(path);cx=int(width_inches*914400);cy=int(cx*im.height/im.width)
 name='mobile_design_'+path.name;rid='rIdCompactDesign'+str(len(g['rels'].getElementsByTagName('Relationship')))
 package['word/media/'+name]=data
 r=g['rels'].createElement('Relationship');r.setAttribute('Id',rid);r.setAttribute('Type',g['NS']['r']+'/image');r.setAttribute('Target','media/'+name);g['rels'].documentElement.appendChild(r)
 wrapper=M.parseString(f'''<w:p xmlns:w="{g['NS']['w']}" xmlns:wp="{g['NS']['wp']}" xmlns:a="{g['NS']['a']}" xmlns:pic="{g['NS']['pic']}" xmlns:r="{g['NS']['r']}"><w:pPr><w:keepNext/><w:jc w:val="center"/></w:pPr><w:r><w:drawing><wp:inline><wp:extent cx="{cx}" cy="{cy}"/><wp:docPr id="{12000+len(entries)}" name="{name}" descr="{label}"/><wp:cNvGraphicFramePr/><a:graphic><a:graphicData uri="{g['NS']['pic']}"><pic:pic><pic:nvPicPr><pic:cNvPr id="0" name="{name}"/><pic:cNvPicPr/></pic:nvPicPr><pic:blipFill><a:blip r:embed="{rid}"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill><pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx}" cy="{cy}"/></a:xfrm><a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic></a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>''').documentElement
 add(doc.importNode(wrapper,True));add(p(label,italic=True,size=24,align='center'))

design_image(g['ROOT']/'docs/ui-ux/figma-export/02-storybook-design-system/08-evesense-01-token.png','Hình 3.1 – Token giao diện EveSense trong bộ thiết kế Figma')
h('3.3 Thành phần dùng chung',newpage=True)
para('Các màn hình sử dụng lại thành phần có sẵn thay vì xây dựng riêng từng nút, ô nhập hoặc thanh điều hướng. Cách tổ chức này giúp thống nhất giao diện, giảm lặp mã và thuận tiện kiểm tra các trạng thái. Thành phần được xem trước trong Storybook và áp dụng theo cùng bộ token thiết kế.')
caption('Bảng 3.1 – Các thành phần dùng chung tiêu biểu')
table(['Thành phần','Vai trò và cách áp dụng'],[
 ['AppText, AppButton','Chuẩn hóa chữ và nút thao tác; dùng cho nội dung, hành động chính, tải và vô hiệu hóa.'],
 ['AppInput','Ô nhập có nhãn, biểu tượng, lỗi và trạng thái khóa; dùng trong biểu mẫu, cài đặt và kết nối.'],
 ['AppCard','Nhóm nội dung thành thẻ; giữ cách bố trí và bề mặt nhất quán.'],
 ['AppHeader, AppBottomNav','Tiêu đề, quay lại, thao tác và điều hướng giữa các tab.'],
 ['ScreenWrapper','Khung màn hình xử lý vùng an toàn, bàn phím và phối hợp với bố cục ứng dụng.'],
 ['Hộp thoại, bảng trượt và thông báo','Xác nhận xóa/bỏ nháp, bổ sung nội dung và phản hồi trạng thái cho người dùng.'],
],[3200,6438])
design_image(g['ROOT']/'docs/ui-ux/figma-export/02-storybook-design-system/06-base-03-co-quan.png','Hình 3.2 – Ví dụ nhóm thành phần dùng chung trong bộ thiết kế Figma',5.7)
copy_chunk('3. Ghi nhận và trò chuyện','4. Mẫu, hoạt động và cài đặt','3.4 Ghi nhận và trò chuyện',True)
copy_chunk('4. Mẫu, hoạt động và cài đặt','5. Đối chiếu thiết kế và chức năng','3.5 Mẫu, hoạt động và cài đặt',True)

chapter(4,'Xây dựng ứng dụng')
copy_chunk('1. Công nghệ và phạm vi đa nền tảng','2. Tổ chức ứng dụng và quản lý dữ liệu','4.1 Công nghệ và phạm vi đa nền tảng')
copy_chunk('2. Tổ chức ứng dụng và quản lý dữ liệu','3. Luồng gửi và xử lý thông minh','4.2 Tổ chức ứng dụng và quản lý dữ liệu',True)
copy_chunk('3. Luồng gửi và xử lý thông minh','4. Chức năng triển khai và truy vết','4.3 Luồng gửi và xử lý thông minh',True)
h('4.4 Hiện trạng triển khai',newpage=True)
para('Bản dựng Android và tài liệu giao diện thể hiện các nhóm màn hình chính của ứng dụng. Mã nguồn dùng chung React Native/TypeScript, khu vực Storybook và các thành phần giao diện tạo nền cho phát triển đa nền tảng. Các chức năng phụ thuộc hệ điều hành cần được kiểm tra riêng thay vì suy ra tương đương trên mọi thiết bị.')
para('Các cập nhật ngày 25/12/2026 gồm bộ chọn luồng AI trong chat, xử lý hỏi lại, sửa nội dung đã gửi và quản lý workflow/thiết bị qua Gateway. Phần phân tích giữ mã FR/UC để tra cứu; có mã nguồn hoặc ảnh giao diện chưa đồng nghĩa đã nghiệm thu toàn bộ luồng với dịch vụ thật.')
caption('Bảng 4.4 – Tóm tắt hiện trạng và bằng chứng')
table(['Phạm vi','Bằng chứng hiện có'],[
 ['Giao diện Android','Ảnh chụp và tài liệu màn hình ngày 12/12; các mô tả cập nhật ở README.'],
 ['Chức năng ứng dụng','Mã nguồn và kiểm thử tự động cho các nhóm chức năng; cần tiếp tục UAT trên máy thật.'],
 ['Gateway và workflow','Có kiểm tra HTTP Gateway với đích giả lập; Make có phản hồi trong phép thử kết nối.'],
 ['iOS và nghiệm thu thực tế','Chưa đủ bằng chứng build/chạy iOS và toàn bộ luồng trên thiết bị với hệ thống đích thật.'],
],[3000,6638])

chapter(5,'Kiểm thử và kết quả')
nodes=copy_chunk('5. Kiểm thử và kết quả ghi nhận','6. Giới hạn của kết quả kiểm thử','5.1 Kiểm thử và kết quả ghi nhận')
for n in nodes:
 if n.nodeName=='w:tbl':
  for row in list(n.getElementsByTagName('w:tr')):
   if any(k in text(row) for k in ['Gateway: build và Jest','Auth Gateway']):row.parentNode.removeChild(row)
 elif n.nodeName=='w:p' and text(n).startswith('Các kiểm tra HTTP Gateway bao gồm'):
  g['set_text'](n,'Kiểm tra HTTP Gateway xác nhận ghép thiết bị, chuyển tiếp, xử lý phản hồi và lỗi trong môi trường cô lập. Workflow đích là giả lập, vì vậy không xem kết quả này là bằng chứng quy trình dịch vụ bên ngoài đã chạy đầy đủ.')
 elif n.nodeName=='w:p' and text(n).startswith('Bộ Jest của app có ghi nhận cảnh báo'):
  body.removeChild(n)
h('5.2 Giới hạn và kiểm tra tiếp theo',newpage=True)
para('Phản hồi Make trong phép thử ngày 25/12 có HTTP 200 và status SUCCESS, nhưng thiếu eventId và aiReply. Ứng dụng phân loại ở mức đã tiếp nhận, chưa phải hoàn tất. Chưa đối chiếu log scenario và Google Sheets nên chưa đủ căn cứ kết luận đã ghi dữ liệu nghiệp vụ thành công.')
bullet('Chạy bộ UAT trên máy Android thật: nhập dữ liệu, quyền thiết bị, mất mạng, gửi lại, bản nháp và phản hồi/hỏi lại.')
bullet('Kiểm tra cả đường gửi trực tiếp và qua Gateway; đối chiếu mã sự kiện với log xử lý và dữ liệu ở hệ thống đích.')
bullet('Build và kiểm tra iOS, đặc biệt camera, micro, QR, cảm biến, widget và kho bảo mật.')

chapter(6,'Kết luận và hướng phát triển')
h('6.1 Kết quả đạt được')
para('Dự án EveSense đã hình thành ứng dụng hỗ trợ ghi nhận thông tin bằng chữ, ảnh và giọng nói, tổ chức theo mẫu tác vụ và kết nối tới quy trình tự động hóa. Nhóm sử dụng bộ phân tích chức năng sẵn có làm căn cứ thiết kế, xây dựng giao diện và kiểm tra ứng dụng.')
bullet('Có đặc tả chức năng, use case và các luồng chính/ngoại lệ làm căn cứ phát triển.')
bullet('Có wireframe, Figma, hệ thống thiết kế, Storybook và thành phần dùng chung để thống nhất giao diện.')
bullet('Có bản dựng và ảnh Android, mã nguồn React Native/TypeScript cùng cơ chế lưu trên máy và hai đường gửi mạng.')
bullet('Có bằng chứng kiểm thử tự động và kiểm tra giao tiếp trong phạm vi đã ghi rõ tại Chương 5.')
h('6.2 Hướng phát triển')
bullet('Hoàn thiện phản hồi workflow và kiểm thử tích hợp từ thiết bị tới hệ thống đích; chỉ báo hoàn tất khi có xác nhận phù hợp.')
bullet('Tiếp tục kiểm thử máy thật, iOS và các khả năng phụ thuộc nền tảng; hoàn thiện trải nghiệm trong trạng thái lỗi hoặc mất mạng.')
bullet('Đồng bộ giao diện, tài liệu và slide theo phiên bản chốt; cập nhật hiện trạng khi có bằng chứng mới.')
para('Qua đề tài, nhóm vận dụng việc phân tích yêu cầu, thiết kế giao diện, tái sử dụng thành phần và tổ chức ứng dụng đa nền tảng. Các giới hạn còn lại được giữ rõ để làm căn cứ hoàn thiện và nghiệm thu tiếp theo.')
h('TÀI LIỆU THAM KHẢO',1,True)
for s in [
 '[1] Nhóm dự án EveSense. Báo cáo bài tập lớn PTNV và bộ Business Case, BRD, SRS, FRS, Use Case/User Story. Nguồn: app/doc_BA/docx/.',
 '[2] Nhóm dự án EveSense. Thiết kế chức năng theo màn hình; API và dữ liệu; Kế hoạch kiểm thử và ma trận truy vết. Nguồn: app/doc_BA/06_FDD_EveSense.md, 07_API_Data_EveSense.md, 08_TestPlan_RTM_EveSense.md.',
 '[3] Nhóm dự án EveSense. EveSense_TaiLieu_GiaoDien.docx, ngày 12/12/2026. Nguồn: docs/ui-ux/.',
 '[4] Bộ thiết kế Figma EveSense: Wireframe, Storybook/Design System và Màn hình ứng dụng. Nguồn: app/doc_BA/figma/ và docs/ui-ux/figma-export/.',
 '[5] Mã nguồn React Native và tài liệu ứng dụng, cập nhật ngày 25/12/2026. Nguồn: app/README.md, app/package.json, app/src/. StorybookShowcase nằm trong screens/Details/components/.',
 '[6] Hồ sơ kiểm kê và báo cáo runtime EveSense ngày 25/12/2026 của chủ dự án. Nội dung báo cáo chỉ sử dụng kết quả đã ghi nhận, không công bố khóa và webhook cá nhân.',
 '[7] Nhóm dự án EveSense. EveSense_Pitch.pdf. Nguồn: docs/slide/.',
]:add(p(s,align='left'))
figma_ref=p('',align='left');run(figma_ref,'Liên kết thiết kế: ')
figma_rel=g['rels'].createElement('Relationship');figma_rel.setAttribute('Id','rIdMobileFigma')
figma_rel.setAttribute('Type',g['NS']['r']+'/hyperlink');figma_rel.setAttribute('Target','https://www.figma.com/design/AAEet1jOHk0SVZAaZUEaPs/EveSense?node-id=0-1');figma_rel.setAttribute('TargetMode','External');g['rels'].documentElement.appendChild(figma_rel)
figma_link=el('w:hyperlink',{'r:id':'rIdMobileFigma'},figma_ref)
run(figma_link,'Figma EveSense – Wireframe, Design System và màn hình ứng dụng')
add(figma_ref)

# One numbering section follows the preserved outer cover.
sec=g['final_sec'].cloneNode(True)
for x in list(sec.childNodes):
 if x.nodeName in ['w:pgNumType','w:type','w:pgBorders']:sec.removeChild(x)
sec.insertBefore(el('w:pgNumType',{'w:start':1}),next((n for n in sec.childNodes if n.nodeName=='w:cols'),None));add(sec)

# Keep inherited typography while removing obsolete report-part references and numbering captions per chapter.
chapter_num=0;table_num=0;figure_num=0
for node in list(body.childNodes):
 if node.nodeName!='w:p':continue
 styles=node.getElementsByTagName('w:pStyle')
 if styles:
  name=styles[0].getAttribute('w:val')
  # Keep chapter breaks, with the remaining sections flowing continuously.
  if name!='Heading1':
   for br in list(pp(node).getElementsByTagName('w:pageBreakBefore')):br.parentNode.removeChild(br)
  if name=='Heading4':
   styles[0].setAttribute('w:val','Heading3')
   el('w:outlineLvl',{'w:val':3},pp(node))
 s=text(node)
 m=re.match(r'CHƯƠNG ([1-6])\.',s)
 if m:chapter_num=int(m.group(1));table_num=figure_num=0
 if chapter_num:
  if not s.strip() and node is not toc_anchor and not node.getElementsByTagName('w:drawing') and not node.getElementsByTagName('w:sectPr'):
   body.removeChild(node);continue
  replacement=s
  if re.match(r'^Bảng \d',s):
   table_num+=1;replacement=re.sub(r'^Bảng [\d.]+\s*[–—-]?\s*',f'Bảng {chapter_num}.{table_num} – ',replacement)
  elif re.match(r'^Hình \d',s):
   figure_num+=1;replacement=re.sub(r'^Hình [\d.]+\s*[–—-]?\s*',f'Hình {chapter_num}.{figure_num} – ',replacement)
  replacement=replacement.replace('Phần 8, mục 3','mục 4.3').replace('Phần 8','Chương 4').replace('Phần 7','Chương 3')
  replacement=replacement.replace('Các cập nhật và bằng chứng kiểm tra ngày 25/12/2026 được trình bày riêng tại Phần 8.','Kết quả kiểm tra được trình bày tại Chương 5.')
  replacement=replacement.replace('ma trận chi tiết tại SRS, mục 4.2','ma trận trong tài liệu SRS gốc, mục 4.2')
  replacement=replacement.replace('mục 3.5','mục 2.4.4').replace('mục 3.11','mục 2.4.7')
  replacement=replacement.replace('ở mục 5.','ở Chương 5.')
  if replacement!=s:g['set_text'](node,replacement)
 # Keep the short acceptance list for draft/attachment handling together.
 if s in [text(source_ps[781]),text(source_ps[782])]:el('w:keepNext',parent=pp(node))

for tb in body.getElementsByTagName('w:tbl'):
 for row in tb.getElementsByTagName('w:tr'):
  if row.getElementsByTagName('w:tblHeader'):
   for cell_p in row.getElementsByTagName('w:p'):
    if not pp(cell_p).getElementsByTagName('w:keepNext'):el('w:keepNext',parent=pp(cell_p))
# Update the inherited internal function references inside table cells as well.
for node in body.getElementsByTagName('w:p'):
 value=text(node)
 revised=value.replace('mục 3.5','mục 2.4.4').replace('mục 3.11','mục 2.4.7')
 if revised!=value:g['set_text'](node,revised)

# A single TOC includes chapters and the meaningful section levels, excluding repeated flow labels.
toc_entries=[('Bảng phân công công việc',0)]+entries
for label,level in toc_entries:
 row=g['clone_par'](17 if level==1 else 829)
 g['set_text'](row,label)
 row.getElementsByTagName('w:t')[-1].appendChild(doc.createTextNode('0'))
 prop=pp(row)
 for n in list(prop.childNodes):
  if n.nodeName=='w:ind':prop.removeChild(n)
 el('w:ind',{'w:left':0 if level<2 else (320 if level==2 else 640)},prop)
 body.insertBefore(row,toc_anchor)

package['word/document.xml']=doc.toxml(encoding='UTF-8')
package['word/_rels/document.xml.rels']=g['rels'].toxml(encoding='UTF-8')
with ZipFile(target,'w',ZIP_DEFLATED) as z:
 for name,data in package.items():z.writestr(name,data)
manifest={
 'source':str(g['SOURCE'].relative_to(g['ROOT'])),
 'source_sha256':hashlib.sha256(g['SOURCE'].read_bytes()).hexdigest(),
 'scope':'Báo cáo thống nhất theo yêu cầu rút gọn: một bìa, một mục lục, sáu chương.',
 'chapters':6,'covers':1,'toc_entries':len(toc_entries),
 'retained_detail':'Use case UC-04/06/08 và các nhóm FRS liên quan trực tiếp tới ứng dụng; ảnh, sơ đồ và định dạng được kế thừa.',
 'omitted':'Bìa/mục lục từng phần, lịch sử phiên bản, Business Case tài chính, thủ tục BA, Product Backlog/Sprint chi tiết, quản trị Gateway và giao thức bảo mật chuyên sâu.',
 'storybook':'Mục 3.2 và 3.3; đối chiếu Figma và StorybookShowcase trong mã nguồn.',
 'teacher':'Chưa xác nhận; để trống trên bìa.',
 'entries':toc_entries,
}
(HERE/'manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2))
print('Compact report:',target)
print('Chapters: 6; TOC entries:',len(toc_entries))
