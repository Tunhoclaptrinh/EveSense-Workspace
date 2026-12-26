#!/usr/bin/env python3
"""Generate three Make adapters and reviewed catalog metadata; never deploy them."""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAKE = ROOT / 'server/deploy/make'
SCRIPT_URL = 'https://script.google.com/macros/s/DAN_ID_UNG_DUNG_WEB/exec'
SECRET = 'DAN_MA_BI_MAT_VAO_DAY'
FLOWS = [
    ('inventory', '11_shake_inventory.json', 'shake-memory', 'Lắc máy — Ghi nhớ đồ',
     'Shake — remember belongings', 'inventory', 'inventory',
     'Lắc mở Ghi nhớ đồ, nhập tên đồ và nơi cất; hỗ trợ hỏi thiếu thông tin, tìm lại và chống ghi trùng.',
     'Shake to open inventory capture, record an item and its location, or find a previously stored item.'),
    ('conversation', '12_voice_conversation.json', 'voice-conversation', 'Đàm thoại — Trợ lý hỏi đáp',
     'Conversation — question and answer', 'assistant', 'conversation_journal',
     'Hỏi đáp tiếng Việt với Gemini từ chữ hoặc lời nói đã nhận dạng; dùng tối đa sáu lượt ngữ cảnh.',
     'Ask Gemini using text or an on-device transcript, with up to six prior context messages.'),
    ('expense', '13_smart_speaker_expense.json', 'speaker-expense', 'Loa thông minh — Ghi chi tiêu',
     'Smart speaker — expense book', 'expense', 'expense',
     'Nói khoản chi, nghe đọc lại và xác nhận trong app; ghi Sheets một lần, thiếu tổng tiền thì hỏi lại.',
     'Speak an expense, review it in the app, and save it once; ask back when total or purpose is missing.'),
]


def module(number, kind, label, mapper, parameters=None, version=1):
    return {'id': number, 'module': kind, 'version': version, 'parameters': parameters or {},
            'mapper': mapper, 'metadata': {'designer': {'x': (number - 1) * 300, 'y': 0, 'name': label}}}


def response(number, label, body):
    return module(number, 'gateway:WebhookRespond', label,
                  {'status': 200, 'body': body, 'headers': [{'key': 'Content-Type', 'value': 'application/json'}]})


def failure(number):
    # IDs are created by the app. Restrict reflected IDs even on infrastructure failure.
    event = '{{substring(replace(ifempty(1.eventId; 1.event_id); "/[^A-Za-z0-9_-]/g"; emptystring); 0; 128)}}'
    return response(number, 'Báo lỗi, không báo đã lưu', json.dumps({
        'eventId': event, 'status': 'ERROR', 'code': 'WORKFLOW_TRANSPORT_ERROR',
        'aiReply': 'Không nhận được kết quả. Hãy gửi lại cùng mã sự kiện để tránh ghi trùng.'}, ensure_ascii=False))


def http(number, label, url, method='post', data=None, follow=False):
    mapper = {'url': url, 'method': method, 'headers': [], 'qs': [], 'parseResponse': False,
              'serializeUrl': False, 'shareCookies': False, 'rejectUnauthorized': True,
              'followRedirect': follow, 'followAllRedirects': False, 'useQuerystring': False,
              'gzip': True, 'useMtls': False, 'authUser': '', 'authPass': '', 'timeout': '12', 'ca': ''}
    if data is not None:
        mapper.update({'bodyType': 'raw', 'contentType': 'application/json', 'data': data})
    result = module(number, 'http:ActionSendData', label, mapper,
                    {'handleErrors': True, 'useNewZLibDeCompress': True}, version=3)
    result['onerror'] = [failure(number + 10)]
    return result


def blueprint(flow, name):
    encode = module(2, 'json:TransformToJSON', 'Mã hóa JSON toàn bộ gói webhook', {'object': '{{1}}'})
    data = '{\n  "key": "' + SECRET + '",\n  "flowId": "' + flow + '",\n  "payload": {{2.json}}\n}'
    post = http(3, 'Xử lý — ping, kiểm tra, hỏi lại, lưu hoặc trả lời', SCRIPT_URL, data=data)
    location = '{{get(map(3.headers; "value"; "name"; "location"); 1)}}'
    get = http(4, 'Đọc JSON tại địa chỉ chuyển hướng của Google', location, method='get', follow=True)
    return {'name': 'EveSense — ' + name, 'flow': [
        module(1, 'gateway:CustomWebHook', 'Nhận từ EveSense', {}, {'maxResults': 1}),
        encode, post, get, response(5, 'Trả nguyên JSON đã escape về app', '{{toString(4.data)}}')],
        'metadata': {'instant': True, 'version': 1,
                     'scenario': {'roundtrips': 1, 'maxErrors': 3, 'autoCommit': True,
                                  'autoCommitTriggerLast': True, 'sequential': False,
                                  'confidential': True, 'dataloss': False, 'dlq': False},
                     'designer': {'orphans': []}}}


def outputs():
    result = {}
    mappings = []
    for flow, filename, identity, vi, en, category, template, summary_vi, summary_en in FLOWS:
        content = json.dumps(blueprint(flow, vi), ensure_ascii=False, indent=2) + '\n'
        result[MAKE / 'workflows' / filename] = content
        manifest = {
            'schemaVersion': 1, 'id': identity, 'version': '1.0.0', 'name': {'vi': vi, 'en': en},
            'summary': {'vi': summary_vi, 'en': summary_en}, 'category': category,
            'provider': 'make', 'readiness': 'setup_required', 'templateId': template,
            'inputs': ['text'], 'requiredInputs': ['text'], 'inputPolicy': 'all_required',
            'outputs': ['ai_reply'] if flow == 'conversation' else ['sheets_row', 'ai_reply'],
            'requirements': ['apps_script', 'gemini'] if flow == 'conversation' else ['apps_script', 'google_sheets'],
            'reviewRequired': True, 'offlineSupported': False,
            'model': {'execution': 'external_workflow', 'capabilities': ['text'], 'configurable': flow == 'conversation'},
            'artifact': {'path': 'deploy/make/workflows/' + filename,
                         'sha256': hashlib.sha256(content.encode()).hexdigest()},
            'guidePath': 'deploy/make/interactions/README.md',
            'setup': [
                {'vi': 'Cài Code.gs một lần, chạy setupInteractions rồi triển khai Web App; giữ secret trong Script properties.',
                 'en': 'Install Code.gs, run setupInteractions, and deploy a Web App; keep the secret in Script properties.'},
                {'vi': 'Import blueprint vào scenario mới, tạo webhook, điền URL Web App và secret vào module Xử lý.',
                 'en': 'Import into a new scenario, create its webhook, and set the Web App URL and secret in the processing module.'},
                {'vi': 'Đọc hướng dẫn gắn tác vụ/cử chỉ, bật scenario và kiểm tra ping cùng một bản ghi thử.',
                 'en': 'Follow the task/gesture mapping guide, activate the scenario, and verify ping and one test capture.'},
            ]}
        result[ROOT / 'server/src/modules/workflows/catalog' / (identity + '.json')] = json.dumps(manifest, ensure_ascii=False, indent=2) + '\n'
        mappings.append({'flowId': flow, 'name': vi, 'blueprint': 'workflows/' + filename,
                         'catalogId': identity, 'templateId': template,
                         'trigger': 'task_inventory' if flow == 'inventory' else 'voice_wake' if flow == 'expense' else 'push_to_talk',
                         'connectionName': vi, 'webhookUrl': 'DAN_WEBHOOK_MAKE_CUA_LUONG',
                         'requiresUserSend': True, 'autoReadResponses': True})
    result[MAKE / 'interactions/app-mapping.json'] = json.dumps({
        'format': 'evesense.interaction-setup', 'version': 1, 'importableAppBackup': False,
        'flows': mappings}, ensure_ascii=False, indent=2) + '\n'
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    for path, content in outputs().items():
        if args.check:
            if not path.exists() or path.read_text() != content:
                raise SystemExit('Generated file drift: ' + str(path.relative_to(ROOT)))
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(content)
    print('PASS: three interaction blueprints, manifests and app mapping ' + ('match' if args.check else 'generated'))


if __name__ == '__main__':
    main()
