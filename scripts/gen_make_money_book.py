#!/usr/bin/env python3
"""Build the Make "AI money book": blueprint, guide and catalog entry.

Make carries the capture and calls the AI (with two fallbacks); the Apps Script in
server/deploy/make/sheets/so_tai_chinh.gs builds the prompt from the tabs that
exist, checks the answer and writes the user's own spreadsheet. Run again after
editing this file.
"""
import hashlib
import json
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAKE = ROOT / 'server/deploy/make'
BLUEPRINT = MAKE / 'workflows/07_so_tai_chinh_ai.json'
GUIDE = MAKE / '08_SO_TAI_CHINH_GUIDE.md'
MANIFEST = ROOT / 'server/src/modules/workflows/catalog/ai-money-book.json'

PRIMARY = 'gemini-3.8-flash'
SECOND = 'gemini-3.5-flash-lite'
THIRD = 'openrouter/free'
SCRIPT_URL = 'https://script.google.com/macros/s/DAN_ID_UNG_DUNG_WEB/exec'
SCRIPT_TOKEN = 'DAN_MA_BI_MAT_VAO_DAY'
GEMINI_KEY = 'DAN_KHOA_GEMINI_VAO_DAY'
OTHER_KEY = 'DAN_KHOA_OPENROUTER_VAO_DAY'


class Flow:
    """Numbers modules and lays them out left to right."""

    def __init__(self):
        self.last = 0

    def module(self, name, mapper, parameters=None, version=1, label=None, x=0, y=0, **extra):
        self.last += 1
        designer = {'x': x, 'y': y, **({'name': label} if label else {})}
        return {'id': self.last, 'module': name, 'version': version, 'parameters': parameters or {},
                **extra, 'mapper': mapper, 'metadata': {'designer': designer}}

    def router(self, routes, x, y):
        self.last += 1
        return {'id': self.last, 'module': 'builtin:BasicRouter', 'version': 1, 'mapper': None,
                'metadata': {'designer': {'x': x, 'y': y}}, 'routes': [{'flow': flow} for flow in routes]}

    def respond(self, body, label, x, y, **extra):
        return self.module('gateway:WebhookRespond',
                           {'status': '200', 'body': body,
                            'headers': [{'key': 'Content-Type', 'value': 'application/json'}]},
                           label=label, x=x, y=y, **extra)

    def http(self, url, data, label, x, y, method='post', headers=(), timeout='15', follow=True, **extra):
        """Every answer, good or bad, comes back with its status code."""
        body = {} if data is None else {'bodyType': 'raw', 'contentType': 'application/json', 'data': data}
        return self.module(
            'http:ActionSendData',
            {'url': url, 'method': method, 'headers': [{'name': k, 'value': v} for k, v in headers], 'qs': [], **body,
             'parseResponse': False, 'serializeUrl': False, 'shareCookies': False, 'rejectUnauthorized': True,
             'followRedirect': follow, 'followAllRedirects': False, 'useQuerystring': False, 'gzip': True,
             'useMtls': False, 'authUser': '', 'authPass': '', 'timeout': timeout, 'ca': ''},
            {'handleErrors': False, 'useNewZLibDeCompress': True}, version=3, label=label, x=x, y=y, **extra)


def when(name, *conditions):
    return {'filter': {'name': name, 'conditions': [
        [{'a': a, 'o': o, **({'b': b} if b is not None else {})} for a, o, b in conditions]]}}


def script_body(*fields):
    # One field per line: adjacent braces would read as a Make expression.
    lines = [f'"token": "{SCRIPT_TOKEN}"', '"eventId": "{{1.eventId}}"', *fields]
    return '{\n' + ',\n'.join(lines) + '\n}'


def failed(message):
    return '{"eventId": "{{1.eventId}}", "status": "ERROR", "aiReply": "%s"}' % message


def ok(module):
    return ('{{%d.statusCode}}' % module['id'], 'number:equal', '200')


def not_ok(module):
    return ('{{%d.statusCode}}' % module['id'], 'number:notequal', '200')


def raw(module):
    return '{{toString(%d.data)}}' % module['id']


def code(module):
    return '{{%d.statusCode}}' % module['id']


def blueprint():
    flow = Flow()
    hook = flow.module('gateway:CustomWebHook', {}, {'maxResults': 1}, label='Nhận từ EveSense')
    ping = flow.respond('{"status": "SUCCESS", "flow": "so-tai-chinh-3"}', 'Trả lời gửi thử', 600, -300,
                        **when('Gửi thử kết nối', ('{{1.event}}', 'text:equal', 'evesense.ping')))
    parts = flow.module('json:TransformToJSON', {'object': '{{1.geminiParts}}'}, label='Gói ảnh và lời nhắn',
                        x=600, y=100, **when('Bản ghi thật', ('{{1.event}}', 'text:notequal', 'evesense.ping')))
    parts_json = '"parts": {{%d.json}}' % parts['id']

    def resume(x, y):
        # A timeout becomes status 0, so the next AI takes over instead of the run stopping.
        return [flow.module('builtin:Resume', {'statusCode': '0', 'data': ''}, x=x, y=y)]

    def script(fields, label, x, y, **extra):
        """Apps Script answers a POST with a 302, so the result is fetched from the address it names."""
        post = flow.http(SCRIPT_URL, script_body(*fields), label, x, y, follow=False, timeout='20', **extra)
        post['onerror'] = [flow.respond(failed('Không gọi được bảng tính. Hãy gửi lại sau.'), 'Bảng lỗi', x, y + 150)]
        get = flow.http('{{get(map(%d.headers; "value"; "name"; "location"); 1)}}' % post['id'], None,
                        label + ' (lấy kết quả)', x + 250, y, method='get')
        get['onerror'] = [flow.respond(failed('Bảng tính không trả địa chỉ kết quả (mã %s).' % code(post)),
                                       'Bảng không trả lời', x + 250, y + 150)]
        return post, get

    def finish(answer, x, y, route):
        post, get = script(['"action": "write"', '"response": ' + raw(answer)], 'Ghi vào bảng', x, y, **route)
        done = flow.respond(raw(get), 'Trả lời điện thoại', x + 750, y,
                            **when('Bảng đã trả lời', (raw(get), 'text:contain', 'aiReply')))
        odd = flow.respond(failed('Bảng tính trả lời lạ khi ghi (mã %s). Hãy xem sổ trước khi gửi lại.' % code(get)),
                           'Ghi lỗi', x + 750, y + 150,
                           **when('Không rõ kết quả', (raw(get), 'text:notcontain', 'aiReply')))
        return [post, get, flow.router([[done], [odd]], x + 500, y)]

    def gemini(model, request, label, x, y, **extra):
        module = flow.http(f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent',
                           raw(request), label, x, y,
                           headers=[('x-goog-api-key', GEMINI_KEY)], timeout='12', **extra)
        module['onerror'] = resume(x, y + 150)
        return module

    asked, request = script(['"action": "prepare"', parts_json], 'Soạn câu hỏi theo bảng đang có', 900, 100)
    ready = (raw(request), 'text:contain', 'systemInstruction')
    not_ready = (raw(request), 'text:notcontain', 'systemInstruction')

    first = gemini(PRIMARY, request, 'AI chính', 1700, 100, **when('Có câu hỏi', ready))
    second = gemini(SECOND, request, 'AI dự phòng 1', 2900, 500, **when('AI chính lỗi', not_ok(first)))

    other_asked, other = script(['"action": "prepare_other"', f'"model": "{THIRD}"', parts_json],
                                'Soạn cho nhà cung cấp khác', 4100, 900,
                                **when('Cả hai Gemini lỗi', not_ok(second)))
    third = flow.http('https://openrouter.ai/api/v1/chat/completions', raw(other),
                      'AI dự phòng 2', 4600, 900, headers=[('Authorization', f'Bearer {OTHER_KEY}')], timeout='20')
    third['onerror'] = resume(4600, 1050)
    exhausted = failed('Các AI đều lỗi (mã %s, %s, %s). Hãy gửi lại sau.' % (code(first), code(second), code(third)))
    last = flow.router([
        finish(third, 5200, 800, when('AI dự phòng 2 trả lời', ok(third))),
        [flow.respond(exhausted, 'Hết dự phòng', 5200, 1100, **when('Vẫn lỗi', not_ok(third)))],
    ], 4900, 900)

    after_second = flow.router([
        finish(second, 3400, 400, when('AI dự phòng 1 trả lời', ok(second))),
        [other_asked, other, third, last],
    ], 3200, 500)
    after_first = flow.router([
        finish(first, 2200, 0, when('AI chính trả lời', ok(first))),
        [second, after_second],
    ], 2000, 100)

    refused = flow.respond(raw(request), 'Báo lỗi từ bảng', 1700, -150,
                           **when('Bảng từ chối', not_ready, (raw(request), 'text:contain', 'aiReply')))
    strange = flow.respond(failed('Bảng tính trả lời lạ (mã %s rồi %s).' % (code(asked), code(request))),
                           'Bảng trả lời lạ', 1700, -300,
                           **when('Không hiểu', not_ready, (raw(request), 'text:notcontain', 'aiReply')))
    choose = flow.router([[first, after_first], [refused], [strange]], 1500, 100)
    top = flow.router([[ping], [parts, asked, request, choose]], 300, 0)

    return {
        'name': 'EveSense - Sổ tài chính AI (có AI dự phòng)',
        'flow': [hook, top],
        'metadata': {
            'instant': True, 'version': 1,
            'scenario': {'roundtrips': 1, 'maxErrors': 3, 'autoCommit': True, 'autoCommitTriggerLast': True,
                         'sequential': False, 'confidential': False, 'dataloss': False, 'dlq': False,
                         'freshVariables': False},
            'designer': {'orphans': []},
        },
    }


STEPS = [
    ('Tạo một file Google Trang tính riêng tên "Sổ tài chính" (không chia sẻ) → Tiện ích mở rộng → Apps Script, dán toàn bộ so_tai_chinh.gs, lưu, chạy hàm setup, chép mã bí mật; rồi dán link từng quỹ chung vào tab "Sổ liên kết".',
     'Create a private Google Sheet → Extensions → Apps Script, paste so_tai_chinh.gs, run setup, copy the secret; then list each shared fund in the "Sổ liên kết" tab.'),
    ('Trong Apps Script: Triển khai → Tùy chọn triển khai mới → Ứng dụng web; chạy bằng tên bạn, quyền truy cập "Bất kỳ ai"; chép địa chỉ /exec.',
     'Deploy → New deployment → Web app; execute as you, access "Anyone"; copy the /exec address.'),
    ('Trong Make: tạo scenario mới → Import Blueprint → bấm "Nhận từ EveSense" → Add để tạo webhook, dán địa chỉ webhook vào kết nối Make của app.',
     'In Make: new scenario → Import Blueprint → create the webhook and paste its address into the app connection.'),
    ('Điền địa chỉ /exec và mã bí mật vào các module bảng tính; khóa Gemini (aistudio.google.com) vào AI chính và AI dự phòng 1.',
     'Put the /exec address and secret into the sheet modules; your Gemini key (aistudio.google.com) into the first two AI steps.'),
    ('Tùy chọn: điền khóa openrouter.ai vào "AI dự phòng 2". Bật scenario rồi gửi thử một khoản.',
     'Optional: put an openrouter.ai key into the second fallback. Switch the scenario on and send a test entry.'),
]


def guide():
    steps = '\n'.join(f'{i}. {vi}' for i, (vi, _) in enumerate(STEPS, 1))
    return f"""# Sổ tài chính AI trên Make

Sinh bởi `scripts/gen_make_money_book.py`. Chụp hóa đơn, biên lai, sổ tiết kiệm hoặc nhắn một câu; AI chọn bảng, ghi vào bảng tính của bạn và trả lời trong khung chat. Chưa chắc thì AI hỏi lại và chưa ghi gì.

- Luồng Make: `workflows/07_so_tai_chinh_ai.json`
- Mã cho bảng tính: `sheets/so_tai_chinh.gs`

Luồng: app → Make → Apps Script soạn câu hỏi theo các tab đang có → AI → Apps Script ghi → trả lời.

AI theo thứ tự: `{PRIMARY}` → `{SECOND}` → `{THIRD}`. Cái trước lỗi hoặc quá giờ thì cái sau làm thay.

## Cài đặt
{steps}

Muốn được nhắc trước hạn tiết kiệm 7 ngày qua email: trong Apps Script chạy thêm hàm `installReminders`.

## Nếu báo thiếu quyền
Lỗi "không có quyền thực hiện lệnh gọi SpreadsheetApp.openById": trong Apps Script mở Cài đặt dự án → bật "Hiển thị tệp kê khai appsscript.json", thay nội dung tệp đó bằng `sheets/appsscript.json`, lưu, chạy `setup` và chọn cấp **tất cả** quyền.

## Sổ riêng và quỹ chung
Mã nằm trong sổ riêng và không chạy `setup` ở file đang chia sẻ (thông báo lỗi ghi tên file và ai đang có quyền; nếu bạn chủ ý chia sẻ sổ riêng thì chạy `setupDuDangChiaSe`). Mỗi quỹ là một file khác, khai trong tab "Sổ liên kết":

| Tên sổ | Đường dẫn | Mô tả | Tôi là |
| :-- | :-- | :-- | :-- |
| Quỹ tiết kiệm chung | ID của file (đoạn giữa `/d/` và `/edit`) | tiết kiệm hai người | Tuấn |

Dán ID chứ đừng dán cả link: Google hay đổi link thành thẻ hiện tên file, mã không đọc được.

- Bạn cần quyền sửa file quỹ. Thêm quỹ mới chỉ cần thêm một dòng.
- "Tôi là" là tên bạn trong cột Người gửi/Người góp. Khoản do bạn góp được ghi thêm ở tab "Chuyển quỹ" của sổ riêng, không tính là chi tiêu.
- Người cùng quỹ muốn dùng thì tạo sổ riêng của họ rồi nối cùng file quỹ. Hai người ghi đúng cùng lúc vẫn có thể trùng dòng, dù mã đã đánh dấu và kiểm lại.

## Bảng tính được làm gì
Mã không cố định mẫu bảng. Mỗi lần ghi nó đọc tiêu đề cột, danh sách chọn và công thức đang có trong từng tab.

- **Thêm, dời, đổi tên cột:** AI hiểu theo tên cột mới.
- **Thêm cột:** nhắn "thêm cột Dự án vào bảng Chi tiêu". Cột mới luôn nằm bên phải.
- **Bảng riêng:** nhắn "tạo bảng Đầu tư gồm Ngày, Mã cổ phiếu, Số lượng, Giá mua".
- **Thêm hàng:** điền dòng trống; hết chỗ thì chèn trong vùng "TỔNG CỘNG" hoặc nối xuống cuối, chép theo định dạng và công thức.
- **Hỏi lại, không tự ghi:** thiếu cột bắt buộc (cột có danh sách chọn, số tiền, lãi suất, kỳ hạn, hoặc tên cột kết thúc bằng `*`), giá trị sai kiểu, lựa chọn chưa có, cột chưa tồn tại.
- **Cột tự điền:** STT, Mã, cột ảnh/minh chứng. Cột công thức không bị đè.
- **Tạo sẵn trong sổ riêng:** "Chi tiêu", "Chi tiết món", "Sổ liên kết", "Chuyển quỹ", "Tổng hợp" (gồm mọi bảng của sổ riêng có cột Ngày, Số tiền, Danh mục).
- Ảnh lưu vào thư mục Drive "EveSense minh chứng"; ảnh của quỹ chung nằm ở "EveSense minh chứng - <tên sổ>", chia sẻ thư mục đó cho người cùng quỹ nếu muốn họ xem được.

Quy ước để mã nhận đúng bảng: một tab một bảng; hàng tiêu đề nằm trong 15 hàng đầu và là hàng nhiều chữ nhất; dòng tổng ghi chữ "TỔNG CỘNG".

Nhắc đáo hạn cần các cột "Ngày đáo hạn" và "Trạng thái".

## Thử
- "ăn trưa 45k tiền mặt"
- "Tuấn gửi 3 triệu Vietcombank 12 tháng lãi 7.4%"
- "200k"
- Chụp một hóa đơn nhiều món.

## Giới hạn
- Chưa import thử vào tài khoản Make và chưa chạy trên Google thật. Module nào báo lỗi thì chụp màn hình.
- `{THIRD}` chọn ngẫu nhiên một model miễn phí; chưa xác nhận model đó luôn đọc được ảnh.
- Bộ AI có sẵn của Make chỉ xử lý chữ nên không dùng để đọc hóa đơn.
- App chỉ đợi 30 giây. Khi phải qua nhiều AI dự phòng, app có thể báo chưa rõ dù bảng đã ghi.
- Gói miễn phí của Gemini cho phép Google dùng nội dung gửi lên để cải thiện sản phẩm. Muốn tránh thì bật thanh toán cho khóa.
- Ứng dụng web mở cho "Bất kỳ ai" và được bảo vệ bằng mã bí mật. Đừng chia sẻ blueprint sau khi đã điền mã và khóa.
"""


def manifest(digest):
    return {
        'schemaVersion': 1, 'id': 'ai-money-book', 'version': '1.2.0',
        'name': {'vi': 'Sổ tài chính AI', 'en': 'AI money book'},
        'summary': {'vi': 'Chụp hóa đơn hoặc nhắn một câu, AI ghi vào bảng chi tiêu hoặc sổ tiết kiệm của bạn, có AI dự phòng.',
                    'en': 'Snap a receipt or write a line; AI files it in your expense or savings sheet, with fallbacks.'},
        'category': 'expense', 'provider': 'make', 'readiness': 'setup_required', 'templateId': 'expense',
        'inputs': ['text', 'image'], 'outputs': ['sheets_row', 'ai_reply'],
        'requirements': ['gemini', 'google_sheets'], 'reviewRequired': True, 'offlineSupported': False,
        'model': {'execution': 'external_workflow', 'capabilities': ['text', 'image'], 'configurable': True},
        'artifact': {'path': f'deploy/make/workflows/{BLUEPRINT.name}', 'sha256': digest},
        'guidePath': f'deploy/make/{GUIDE.name}',
        'setup': [{'vi': vi, 'en': en} for vi, en in STEPS],
        'requiredInputs': ['text', 'image'], 'inputPolicy': 'any_supported',
    }


def dump(value):
    return json.dumps(value, ensure_ascii=False, indent=2) + '\n'


if __name__ == '__main__':
    body = dump(blueprint())
    BLUEPRINT.write_text(body, encoding='utf-8')
    GUIDE.write_text(guide(), encoding='utf-8')
    MANIFEST.write_text(dump(manifest(hashlib.sha256(body.encode('utf-8')).hexdigest())), encoding='utf-8')
    subprocess.run(['node', 'scripts/workflow-catalog.cjs', 'sync'], cwd=ROOT, check=True)
