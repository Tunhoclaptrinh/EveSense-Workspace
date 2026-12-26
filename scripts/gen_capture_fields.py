#!/usr/bin/env python3
"""Generate screen-local draft form labels from the existing workflow schema table."""
import importlib.util
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('templates', ROOT / 'scripts/gen_templates.py')
templates = importlib.util.module_from_spec(spec)
spec.loader.exec_module(templates)
items = {r['id']: r['fields'] for r in templates.rows()}
items.update({key: value[1] for key, value in templates.EXISTING.items()})
items['ai_invoice'] = 'total, merchant, date, category, items[]'
items['shared_savings'] = 'amount, from, date, note'
# Routing metadata belongs to the template definition, alongside its generated fields.
# Preserve the product metadata introduced by the installed-task router.
TEMPLATE_METADATA = {
    "split_bill": {
        "family": "expense",
        "money": "total"
    },
    "debt_note": {
        "money": "amount"
    },
    "utility_bill": {
        "family": "expense",
        "money": "amount"
    },
    "warranty_card": {
        "family": "inventory"
    },
    "stock_count": {
        "family": "inventory"
    },
    "price_check": {
        "money": "price"
    },
    "medicine_cabinet": {
        "family": "inventory"
    },
    "meeting_minutes": {
        "family": "calendar"
    },
    "todo_list": {
        "family": "calendar"
    },
    "follow_up": {
        "family": "calendar"
    },
    "maintenance_request": {
        "family": "incident"
    },
    "expense": {
        "family": "expense",
        "money": "total"
    },
    "inventory": {
        "family": "inventory"
    },
    "expense_evidence": {
        "family": "expense",
        "money": "total"
    },
    "field_report": {
        "family": "incident"
    },
    "ai_invoice": {
        "family": "expense",
        "money": "total"
    },
    "shared_savings": {
        "family": "expense",
        "money": "amount"
    },
    "calendar": {
        "family": "calendar",
        "routerFields": [
            {
                "key": "title",
                "label": {
                    "vi": "Tiêu đề",
                    "en": "Title"
                },
                "type": "text",
                "required": True
            },
            {
                "key": "date",
                "label": {
                    "vi": "Ngày",
                    "en": "Date"
                },
                "type": "date",
                "required": True
            },
            {
                "key": "time",
                "label": {
                    "vi": "Giờ",
                    "en": "Time"
                },
                "type": "time"
            }
        ]
    },
    "incident": {
        "family": "incident"
    }
}
output = {}
for ident, fields in items.items():
    output[ident] = [{
        'key': key,
        'label': {language: templates.FIELDS[key][index][:1].upper() + templates.FIELDS[key][index][1:]
                  for index, language in enumerate(('vi', 'en'))},
        'type': 'json' if many else 'number' if templates.FIELDS[key][2] == 'n'
            else 'date' if templates.FIELDS[key][2] == 'd' else 'text',
        **({'options': templates.scalar(key)['enum']} if not many and 'enum' in templates.scalar(key) else {}),
    } for key, many, _ in templates.parse_fields(fields)]
output = {ident: {**TEMPLATE_METADATA.get(ident, {}), 'fields': fields} for ident, fields in output.items()}
# Router-only entries have no generated business form, but keep their declared metadata.
output.update({'calendar': {'family': 'calendar',
              'fields': [],
              'routerFields': [{'key': 'title',
                                'label': {'vi': 'Tiêu đề', 'en': 'Title'},
                                'type': 'text',
                                'required': True},
                               {'key': 'date',
                                'label': {'vi': 'Ngày', 'en': 'Date'},
                                'type': 'date',
                                'required': True},
                               {'key': 'time',
                                'label': {'vi': 'Giờ', 'en': 'Time'},
                                'type': 'time'}]},
 'incident': {'family': 'incident', 'fields': []}})
target = ROOT / 'app/src/services/evesense/templateFields.json'
text = json.dumps(output, ensure_ascii=False, indent=2) + '\n'
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
if args.check:
    if not target.exists() or target.read_text() != text:
        raise SystemExit('Draft forms are out of date: run python3 -B scripts/gen_capture_fields.py')
    print(f'{len(items)} template forms match the workflow schema table')
else:
    target.write_text(text)
    print(f'{len(items)} template forms generated')
