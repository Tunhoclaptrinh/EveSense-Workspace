#!/usr/bin/env python3
"""Put your own address and keys into a copy of the "AI money book" blueprint.

The values are typed here and written only to a file in your Downloads folder,
outside the repository. Delete that file once Make has imported it.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'server/deploy/make/workflows/07_so_tai_chinh_ai.json'
OUTPUT = Path.home() / 'Downloads/EveSense_so_tai_chinh_da_dien.json'


def fill(value, replacements):
    if isinstance(value, dict):
        return {key: fill(item, replacements) for key, item in value.items()}
    if isinstance(value, list):
        return [fill(item, replacements) for item in value]
    if isinstance(value, str):
        for placeholder, real in replacements.items():
            value = value.replace(placeholder, real)
    return value


def main():
    url = input('1. Địa chỉ ứng dụng web (kết thúc bằng /exec): ').strip()
    if not (url.startswith('https://script.google.com/') and url.endswith('/exec')):
        sys.exit('Địa chỉ chưa đúng: phải bắt đầu bằng https://script.google.com/ và kết thúc bằng /exec.')
    print('Dán bằng Ctrl+Shift+V hoặc chuột phải → Paste, rồi bấm Enter. Xong việc gõ clear để xóa màn hình.')
    token = input('2. Mã bí mật trong nhật ký setup: ').strip()
    gemini = input('3. Khóa Gemini: ').strip()
    other = input('4. Khóa OpenRouter (không có thì bấm Enter): ').strip()
    if not token or not gemini:
        sys.exit('Thiếu mã bí mật hoặc khóa Gemini.')

    replacements = {
        'https://script.google.com/macros/s/DAN_ID_UNG_DUNG_WEB/exec': url,
        'DAN_MA_BI_MAT_VAO_DAY': token,
        'DAN_KHOA_GEMINI_VAO_DAY': gemini,
    }
    if other:
        replacements['DAN_KHOA_OPENROUTER_VAO_DAY'] = other
    # The token sits inside a JSON body, so quotes or backslashes would break it.
    if any(mark in token for mark in '"\\{}'):
        sys.exit('Mã bí mật có ký tự lạ, hãy chép lại.')

    blueprint = fill(json.loads(SOURCE.read_text(encoding='utf-8')), replacements)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with os.fdopen(os.open(OUTPUT, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600), 'w', encoding='utf-8') as file:
        json.dump(blueprint, file, ensure_ascii=False, indent=2)
    print(f'\nXong. Import file này vào Make rồi xóa nó đi:\n{OUTPUT}')


if __name__ == '__main__':
    main()
