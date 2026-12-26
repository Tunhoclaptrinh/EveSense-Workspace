"""Generate two clean, editable native .drawio diagrams grounded strictly in EveSense source code."""
from pathlib import Path
import xml.etree.ElementTree as ET
import html

OUT = Path(__file__).resolve().parent.parent / 'architecture-diagrams'
OUT.mkdir(parents=True, exist_ok=True)
FONT = 'fontFamily=Arial;html=1;whiteSpace=wrap;'

def new_diagram(mxfile, page_id, name, width, height):
    diag = ET.SubElement(mxfile, 'diagram', id=page_id, name=name)
    model = ET.SubElement(diag, 'mxGraphModel', dx='1200', dy='800', grid='1', gridSize='10',
                          guides='1', tooltips='1', connect='1', arrows='1', fold='1',
                          page='1', pageScale='1', pageWidth=str(width), pageHeight=str(height), background='#ffffff')
    root = ET.SubElement(model, 'root')
    ET.SubElement(root, 'mxCell', id='0')
    ET.SubElement(root, 'mxCell', id='1', parent='0')
    return root

class Builder:
    def __init__(self, root):
        self.root = root
        self.n = 0
    def box(self, text, x, y, w, h, fill='#ffffff', stroke='#334155', font_color='#0f172a', font_size=12, bold=False, rounded=1, dashed=0, stroke_w=1.4, align='center', valign='middle', parent='1', arc=10):
        self.n += 1
        cid = f'n{self.n}'
        style = (f'{FONT}rounded={rounded};arcSize={arc};fillColor={fill};strokeColor={stroke};'
                 f'strokeWidth={stroke_w};dashed={dashed};fontColor={font_color};fontSize={font_size};'
                 f'fontStyle={1 if bold else 0};align={align};verticalAlign={valign};spacing=6;')
        c = ET.SubElement(self.root, 'mxCell', id=cid, value=text, style=style, vertex='1', parent=parent)
        ET.SubElement(c, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as': 'geometry'})
        return cid
    def label(self, text, x, y, w, h, font_size=12, bold=False, color='#0f172a', align='left', valign='middle'):
        self.n += 1
        cid = f't{self.n}'
        style = f'{FONT}text;strokeColor=none;fillColor=none;fontSize={font_size};fontStyle={1 if bold else 0};fontColor={color};align={align};verticalAlign={valign};'
        c = ET.SubElement(self.root, 'mxCell', id=cid, value=text, style=style, vertex='1', parent='1')
        ET.SubElement(c, 'mxGeometry', x=str(x), y=str(y), width=str(w), height=str(h), **{'as': 'geometry'})
        return cid
    def edge(self, src, dst, text='', stroke='#475569', dashed=0, exit_xy=None, entry_xy=None, points=(), end_arrow='block', stroke_w=1.3):
        self.n += 1
        cid = f'e{self.n}'
        ex = f'exitX={exit_xy[0]};exitY={exit_xy[1]};exitDx=0;exitDy=0;' if exit_xy else ''
        en = f'entryX={entry_xy[0]};entryY={entry_xy[1]};entryDx=0;entryDy=0;' if entry_xy else ''
        style = (f'{FONT}edgeStyle=orthogonalEdgeStyle;rounded=1;strokeColor={stroke};strokeWidth={stroke_w};'
                 f'dashed={dashed};endArrow={end_arrow};endFill=1;endSize=6;fontSize=10;fontColor=#334155;'
                 f'labelBackgroundColor=#ffffff;{ex}{en}')
        c = ET.SubElement(self.root, 'mxCell', id=cid, value=text, style=style, edge='1', parent='1', source=src, target=dst)
        g = ET.SubElement(c, 'mxGeometry', relative='1', **{'as': 'geometry'})
        if points:
            arr = ET.SubElement(g, 'Array', **{'as': 'points'})
            for px, py in points:
                ET.SubElement(arr, 'mxPoint', x=str(px), y=str(py))
        return cid

def build_navigation_map(mxfile):
    root = new_diagram(mxfile, 'nav-map', '01 So do dieu huong EveSense', 1120, 620)
    b = Builder(root)
    b.label('Sơ đồ điều hướng ứng dụng EveSense (từ AppNavigator & MainTabs)', 30, 18, 900, 32, font_size=20, bold=True, color='#0f172a')

    # Root Navigator bar
    nav_root = b.box('<b>MainTabs (Thanh tab nổi – AppBottomNav)</b><br/>Mở mặc định tại tab Ghi nhận', 320, 68, 480, 56, fill='#1e3a8a', stroke='#1e3a8a', font_color='#ffffff', font_size=13, arc=14)

    # 4 Main Tabs
    tab_defs = [
        (40, '<b>1. Ghi nhận</b><br/><i>EveSenseHome</i>', '#dbeafe', '#1d4ed8'),
        (305, '<b>2. Hoạt động</b><br/><i>Activity</i>', '#dcfce7', '#15803d'),
        (570, '<b>3. Thư viện mẫu</b><br/><i>TemplateLibrary</i>', '#fef3c7', '#b45309'),
        (835, '<b>4. Cài đặt</b><br/><i>EveSenseSettings</i>', '#f3e8ff', '#7e22ce'),
    ]
    tabs = []
    for x, txt, fill, stroke in tab_defs:
        tid = b.box(txt, x, 162, 245, 58, fill=fill, stroke=stroke, font_color='#0f172a', font_size=13, stroke_w=1.8, arc=12)
        b.edge(nav_root, tid, stroke=stroke, exit_xy=((x + 122.5 - 320) / 480 if 320 < x + 122.5 < 800 else (0.12 if x < 320 else 0.88), 1), entry_xy=(0.5, 0), stroke_w=1.5)
        tabs.append(tid)

    # Children under Tab 1: Ghi nhận
    t1_c1 = b.box('<b>Bảng trượt trò chuyện</b><br/><i>MultimodalDialogueSheet</i><br/>Chữ, ảnh, ghi âm, sửa ảnh', 40, 265, 245, 76, fill='#eff6ff', stroke='#60a5fa', font_size=11)
    t1_c2 = b.box('<b>Bộ chọn luồng & Xem lại</b><br/>Gợi ý tác vụ, hỏi lại, chọn cách gửi', 40, 363, 245, 64, fill='#eff6ff', stroke='#60a5fa', font_size=11)
    t1_c3 = b.box('<b>Cửa vào nhanh</b><br/>Widget · Chia sẻ · Giọng nói / Lắc máy', 40, 449, 245, 60, fill='#f8fafc', stroke='#94a3b8', font_size=11, dashed=1)
    b.edge(tabs[0], t1_c1, stroke='#2563eb', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t1_c1, t1_c2, stroke='#2563eb', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t1_c3, tabs[0], stroke='#64748b', dashed=1, exit_xy=(0, 0.5), entry_xy=(0, 0.5), points=[(20, 479), (20, 191)])

    # Children under Tab 2: Hoạt động
    t2_c1 = b.box('<b>Lần gửi & Hàng đợi</b><br/>Chờ gửi lại, Chờ xác nhận, Lịch sử', 305, 265, 245, 68, fill='#f0fdf4', stroke='#4ade80', font_size=11)
    t2_c2 = b.box('<b>Hồ sơ & Trên máy</b><br/>Bản nháp, tệp đã lưu, tìm kiếm', 305, 355, 245, 64, fill='#f0fdf4', stroke='#4ade80', font_size=11)
    t2_c3 = b.box('<b>Trả lời hỏi lại (HITL)</b><br/>Bảng chọn phương án & gửi bổ sung', 305, 441, 245, 68, fill='#f0fdf4', stroke='#4ade80', font_size=11)
    b.edge(tabs[1], t2_c1, stroke='#16a34a', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t2_c1, t2_c2, stroke='#16a34a', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t2_c2, t2_c3, stroke='#16a34a', exit_xy=(0.5, 1), entry_xy=(0.5, 0))

    # Children under Tab 3: Thư viện mẫu
    t3_c1 = b.box('<b>Chi tiết mẫu</b><br/><i>TemplateDetails</i><br/>Mô tả, trường dữ liệu, đích gửi', 570, 265, 245, 76, fill='#fffbeb', stroke='#fbbf24', font_size=11)
    t3_c2 = b.box('<b>Tạo / Sửa tác vụ nhanh</b><br/><i>QuickTaskEditor</i><br/>Biểu tượng, tên, đích, nhập mẫu', 570, 363, 245, 76, fill='#fffbeb', stroke='#fbbf24', font_size=11)
    b.edge(tabs[2], t3_c1, stroke='#d97706', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t3_c1, t3_c2, stroke='#d97706', exit_xy=(0.5, 1), entry_xy=(0.5, 0))

    # Children under Tab 4: Cài đặt
    t4_c1 = b.box('<b>Giao diện của tôi</b><br/><i>AppearanceSettings</i><br/>Màu, chủ đề, sáng/tối, bề mặt', 835, 255, 245, 62, fill='#faf5ff', stroke='#c084fc', font_size=11)
    t4_c2 = b.box('<b>Cử chỉ & Giọng nói</b><br/><i>GestureVoiceSettings</i>', 835, 329, 245, 48, fill='#faf5ff', stroke='#c084fc', font_size=11)
    t4_c3 = b.box('<b>Cài đặt nâng cao</b><br/><i>AdvancedSettings</i><br/>Kết nối, AI, sao lưu/khôi phục', 835, 389, 245, 62, fill='#faf5ff', stroke='#c084fc', font_size=11)
    t4_c4 = b.box('<b>Tài khoản & Gateway</b><br/><i>GoogleAccount · GatewayAuth</i><br/><i>GatewayDeviceAdmin</i>', 835, 463, 245, 62, fill='#faf5ff', stroke='#a855f7', font_size=11)
    b.edge(tabs[3], t4_c1, stroke='#9333ea', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t4_c1, t4_c2, stroke='#9333ea', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t4_c2, t4_c3, stroke='#9333ea', exit_xy=(0.5, 1), entry_xy=(0.5, 0))
    b.edge(t4_c3, t4_c4, stroke='#9333ea', exit_xy=(0.5, 1), entry_xy=(0.5, 0))

    # Dev / Support bar
    b.box('<b>Công cụ phát triển (chỉ bật ở chế độ __DEV__):</b>  Splash  ·  Home  ·  Details (StorybookShowcase &amp; Theme Studio)  ·  LayoutLab  ·  Auth  ·  SecuritySettings', 40, 548, 1040, 42, fill='#f1f5f9', stroke='#94a3b8', font_color='#334155', font_size=11, dashed=1, arc=8)
    b.label('Nét liền: luồng điều hướng chính giữa tab và màn hình ngăn xếp/bảng trượt  ·  Nét đứt: lối vào ngoài ứng dụng và màn công cụ phát triển.', 40, 594, 1040, 20, font_size=10, color='#64748b')

def build_layered_arch(mxfile):
    root = new_diagram(mxfile, 'layered-arch', '02 Kien truc phan lop EveSense', 1120, 620)
    b = Builder(root)
    b.label('Kiến trúc phân lớp bên trong ứng dụng EveSense (mã nguồn app/src/)', 30, 18, 900, 32, font_size=20, bold=True, color='#0f172a')

    layers = [
        ('Tầng 1<br/>Giao diện &amp;<br/>Điều hướng', 68, '#eff6ff', '#2563eb', [
            ('<b>Màn hình chính</b><br/>EveSenseHome · Activity<br/>TemplateLibrary · Settings'),
            ('<b>Màn hình phụ</b><br/>Appearance · GestureVoice<br/>Advanced · TemplateDetails'),
            ('<b>Tài khoản &amp; Gateway</b><br/>GoogleAccount · GatewayAuth<br/>GatewayDeviceAdmin'),
            ('<b>Bảng trượt &amp; Điều hướng</b><br/>MultimodalDialogueSheet<br/>AppNavigator · MainTabs'),
        ]),
        ('Tầng 2<br/>Hệ thống<br/>Thiết kế', 176, '#f0fdf4', '#16a34a', [
            ('<b>48 thành phần chung</b><br/>Atoms · Molecules<br/>Organisms · Templates'),
            ('<b>Design Tokens</b><br/>Colors · Typography<br/>Spacing · Radius · Shadows'),
            ('<b>StorybookShowcase</b><br/>33 mục xem trước<br/>Parity · Motion · Layout Lab'),
            ('<b>Đa ngôn ngữ (i18n)</b><br/>Tiếng Việt &amp; Tiếng Anh<br/>Sáng / Tối / Glass / Flat'),
        ]),
        ('Tầng 3<br/>Trạng thái<br/>&amp; Hooks', 284, '#fefce8', '#ca8a04', [
            ('<b>useAppStore</b><br/>Zustand + AsyncStorage<br/>Store toàn cục thống nhất'),
            ('<b>Hooks dùng chung</b><br/>useThemeMode · useKeyboard<br/>Hooks quyền &amp; cảm biến'),
            ('<b>Quản lý bản nháp</b><br/>captureDrafts · chatTurns<br/>Khôi phục khi mở lại app'),
            ('<b>Chống trùng &amp; kiểm lỗi</b><br/>duplicateGuard · eventId<br/>connectionHealth'),
        ]),
        ('Tầng 4<br/>Dịch vụ<br/>Nghiệp vụ', 392, '#faf5ff', '#9333ea', [
            ('<b>Gửi &amp; Hàng đợi</b><br/>dispatcher · offlineQueue<br/>Tự gửi lại 5 lượt · HITL'),
            ('<b>AI &amp; Chọn luồng</b><br/>cloudRouter · localParser<br/>captureDetection'),
            ('<b>Gateway &amp; Kết nối</b><br/>gatewayAdmin · accountConns<br/>deviceRevocation · ký/mã hóa'),
            ('<b>Lưu trữ &amp; Sao lưu</b><br/>evidenceArchive · backup<br/>Kho bảo mật tham chiếu khóa'),
        ]),
        ('Tầng 5<br/>Cầu nối &amp;<br/>Mã gốc', 500, '#f1f5f9', '#475569', [
            ('<b>React Native 0.87.1</b><br/>React 19.2.3 · TypeScript<br/>New Architecture'),
            ('<b>Android (Kotlin)</b><br/>Capture · Crypto · Device<br/>Reminder · Share · Widget'),
            ('<b>iOS (Xcode cơ bản)</b><br/>Info.plist quyền Camera,<br/>Photo, Speech, Micro'),
            ('<b>Thư viện thiết bị</b><br/>Camera · Audio · SVG<br/>QR · Lưu trữ bảo mật'),
        ]),
    ]

    band_ids = []
    for title, y, fill, stroke, boxes in layers:
        band = b.box('', 30, y, 1060, 86, fill=fill, stroke=stroke, stroke_w=1.4, arc=8)
        b.box(f'<b>{title}</b>', 38, y + 8, 130, 70, fill=stroke, stroke=stroke, font_color='#ffffff', font_size=11, arc=8)
        bw = 216
        gap = 14
        sx = 184
        for idx, btxt in enumerate(boxes):
            b.box(btxt, sx + idx * (bw + gap), y + 10, bw, 66, fill='#ffffff', stroke=stroke, font_color='#0f172a', font_size=10.5, stroke_w=1.1, arc=8)
        band_ids.append(band)

    # Vertical flow arrows connecting layers
    for i in range(len(band_ids) - 1):
        y_top = layers[i][1] + 86
        y_bot = layers[i + 1][1]
        for x_off in (292, 522, 752, 982):
            b.n += 1
            c = ET.SubElement(root, 'mxCell', id=f've{b.n}', value='', style=f'{FONT}edgeStyle=none;strokeColor=#64748b;strokeWidth=1.2;endArrow=block;endFill=1;endSize=5;startArrow=block;startFill=1;startSize=5;', edge='1', parent='1')
            g = ET.SubElement(c, 'mxGeometry', relative='1', **{'as': 'geometry'})
            ET.SubElement(g, 'mxPoint', x=str(x_off), y=str(y_top), **{'as': 'sourcePoint'})
            ET.SubElement(g, 'mxPoint', x=str(x_off), y=str(y_bot), **{'as': 'targetPoint'})

    b.label('Tầng 1–4 dùng chung mã nguồn TypeScript cho đa nền tảng; Tầng 5 cô lập các phần phụ thuộc hệ điều hành. Tệp iOS hiện dừng ở cấu hình khung cơ bản (chưa có module widget/share tương đương Android).', 30, 594, 1060, 22, font_size=10, color='#64748b')

mxfile = ET.Element('mxfile', host='app.diagrams.net', version='32.5.5')
build_navigation_map(mxfile)
build_layered_arch(mxfile)
out_path = OUT / 'evesense-navigation-and-architecture.drawio'
ET.ElementTree(mxfile).write(out_path, encoding='utf-8', xml_declaration=True)
print('Wrote:', out_path)
