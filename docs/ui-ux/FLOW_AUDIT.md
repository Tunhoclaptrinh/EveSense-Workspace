# FLOW_AUDIT - Rà luồng mẫu, Gateway, phân luồng AI (2026-12-12)

Chỉ đọc code, không chạy máy ảo, không gửi dữ liệu thật. Đường dẫn tính từ gốc workspace. `app/` viết tắt `A/`, `server/` viết tắt `S/`.

## 1) Luồng template đã chặt chưa?

Luồng: `EVE_SENSE_TEMPLATES` (`A/src/constants/evesenseTemplates.ts`, 33 mục trong catalog `A/src/services/evesense/workflows/catalog.snapshot.json`) -> QuickTaskEditor -> `MultimodalDialogueSheet` -> `dispatchTask` (`A/src/services/evesense/dispatcher.ts`) -> `queueSync.ts` -> kết quả.

### Đã chắc
- Catalog kiểm bằng zod `.strict()`, chặn id trùng, chặn mẫu Cloud tự nhận "available", chặn đường dẫn lạ: `A/src/services/evesense/workflows/catalog.ts:6-130`; test `A/__tests__/workflow-catalog.test.ts:44`. Server kiểm lại + checksum sha256: `S/test/workflow-catalog.test.js:14-80`.
- Thiếu đầu vào bắt buộc được chặn trước khi gửi: `A/src/screens/EveSenseHome/captureRequirements.ts:7-34` (ảnh/chữ/tệp/field); test `A/__tests__/capture-requirements.test.ts`.
- Trường biểu mẫu có kiểu, bắt buộc, lựa chọn, ngày, số, json; khóa nguy hiểm (token, webhook, `__proto__`) bị loại: `A/src/services/evesense/workflowFields.ts:14-50`; server làm tương tự `S/src/modules/dispatch/workflow-fields.ts` (test `S/test/server.test.js:368-380`).
- Webhook trống, URL sai, HTTP công khai, thiếu khóa mã hóa Gateway đều báo lỗi hoặc giữ trong hàng đợi, không gửi: `dispatcher.ts:331-380`. Test `A/__tests__/tri-modal-router.test.ts:137-230`.
- Lỗi mạng/429/5xx tự thử lại có backoff, 4xx không tự thử: `dispatcher.ts:104-106`, `queueSync.ts:112-131`. Hàng đợi ghi trước khi gửi (`dispatcher.ts:530-537`); `queue-sync.test.ts`.
- Nhập mẫu Make/n8n tự gỡ khóa, webhook, id tài nguyên, email; giới hạn 200.000 ký tự, tối đa 20 mẫu: `A/src/services/evesense/workflows/sanitizeBlueprint.ts`, `customTemplates.ts:7,46`; test `A/__tests__/custom-templates.test.ts`.

### Còn hở
1. **Mẫu AI lưu được mà không có đích.** Editor chỉ hiện cảnh báo `ai-needs-connection` (`A/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx:293`), nút Lưu không bị chặn (`:127-148`). Khi gửi ở chế độ Hybrid mà tác vụ không có `connectionId`, `boundConnection` rỗng nên **lưu trên máy** (`EveSenseHomeScreen.tsx:229-236`, `dispatcher.ts:285-290`) và báo "đã lưu trên máy": người dùng tưởng đã chạy AI nhưng không có gì lên n8n.
2. **Dán webhook luôn tạo kết nối loại `make`** dù mẫu là mẫu n8n (`QuickTaskEditorScreen.tsx:139`). Dễ sai nhãn nguồn, sai chính sách theo provider.
3. **Chưa có chọn kết nối theo loại khi gửi**: tác vụ không gắn đích sẽ rơi vào "kết nối make đầu tiên, rồi bất kỳ kết nối nào" (`EveSenseHomeScreen.tsx:233-236`); mẫu n8n có thể bị gửi nhầm sang webhook Make.
4. **Nhập mẫu JSON chỉ kiểm có mảng `flow` hoặc `nodes`** (`sanitizeBlueprint.ts:78-83`), không kiểm schema Make/n8n, không kiểm có node webhook/trigger. File sai cấu trúc vẫn lưu được. Mẫu nhập chỉ để giữ/chia sẻ, không dùng để gửi nên rủi ro thấp.
5. **Không có xuất/nhập cấu hình mẫu tác vụ có kiểm schema ở tầng mẫu**; sao lưu cấu hình ở `configurationBackup.ts` (chưa đọc kỹ schema, xem "Chưa kiểm").
6. Phản hồi workflow không phải 2xx 4xx: hiển thị `serverHttp` chung, không phân biệt "workflow chưa nhập vào n8n" với "AI lỗi" (`dispatcher.ts:628-650`).

### Chưa kiểm
- Hành vi nháp/trường khi đổi tác vụ giữa chừng (effect reset ở `MultimodalDialogueSheet.tsx:~360`): chỉ thấy reset `fields` theo `selectedTask?.templateId`, chưa chạy thử.
- Màn `TemplateLibrary`/`TemplateDetails` (hiển thị, bộ lọc) chỉ có test chung `library-filters.test.tsx`, `template-details-notice.test.tsx`; chưa đọc từng dòng.
- `configurationBackup.ts` kiểm schema khi nhập hay không.

## 2) Mẫu nào đã chạy qua cổng (Gateway)?

Quan trọng: cổng `S/src/modules/forwarders/forwarders.service.ts:14-25` chỉ chuyển tiếp **một URL cố định từ cấu hình** (`DEFAULT_FORWARD_WEBHOOK` hoặc `N8N_WEBHOOK_URL`, mặc định `http://n8n:5678/webhook/evesense-task`). Cổng **không định tuyến theo `templateId`** và không giữ workflow. Catalog hiện **không có mẫu nào khai `provider: gateway`** (các mẫu là make, n8n, device). Gateway là đường vận chuyển, workflow nằm ở n8n/Make trong `S/deploy`.

Test tự động phủ cổng: `S/test/server.test.js:237-340` (đích do server chọn, dedupe, trả lại phản hồi workflow, gửi lại bản ghi chưa xong) và `A/__tests__/evesense-gateway.test.ts` (mã hóa, ký). **Không test nào chạy một mẫu cụ thể xuyên suốt app -> cổng -> workflow.** `readiness` của 32/33 mẫu là `setup_required`, chỉ `local-journal` là `available`.

| Mẫu (id catalog -> templateId) | Loại | Đường gửi | File workflow phía server | Test phủ |
|---|---|---|---|---|
| local-journal -> conversation_journal | Trên máy | Không gửi, lưu máy | không cần | `tri-modal-router`, `evesense-store`, `archive-dispatch` |
| ai-invoice-drive -> ai_invoice (mẫu nổi bật) | Make | webhook Make hoặc qua Gateway | `deploy/make/workflows/09_hoa_don_ai_drive_sheets.json` + guide | chỉ `draft-template-fields`; Python `validate_universal_router.py` không phủ |
| ai-money-book -> expense | Make | như trên | `07_so_tai_chinh_ai.json`, `sheets/so_tai_chinh.gs` | `workflow-blueprints` (có file) |
| expense-copilot -> expense | Make | như trên | `01_gemini_smart_expense_copilot.json` | chỉ kiểm file tồn tại |
| receipt-drive-sheets -> expense | Make | như trên | `08_hoa_don_drive_sheets.json` | chỉ kiểm file tồn tại |
| universal-router -> expense | Make | như trên | `05_gemini_universal_multimodal_router.json` | `S/test/workflow-catalog.test.js:54` (rehearsal metadata), `validate_universal_router.py` |
| expense-evidence -> expense_evidence | Make | như trên | `06_expense_evidence_drive_sheets.json` | `archive-dispatch`, `chat-sheet`, Python `test_evidence_router.py`, `validate_evidence_router.py` |
| shared-savings -> shared_savings | Make | như trên | `10_quy_tiet_kiem_ai.json` | `capture-detection`, `photo-amount` |
| vision-drive -> inventory | Make | như trên | `02_gemini_vision_drive_catalog.json` | chỉ nhiều test chung `inventory` ở app |
| field-incident -> field_report | Make | như trên | `03_field_incident_gemini_copilot.json` | chỉ `evesense-store` |
| conversational-assistant -> conversation_journal | Make | như trên | `04_conversational_ai_chat.json` | không riêng |
| split_bill, debt_note, utility_bill, stock_count, asset_handover | n8n | n8n (qua Gateway nếu đặt `N8N_WEBHOOK_URL`) | `deploy/n8n/workflows/evesense_ai_<tên>.json`; router chung `evesense_ai_router.json` có đủ 22 id | có test phía app nhưng chỉ phần form/field: split_bill (`capture-requirements`, `workflow-blueprints`), debt_note, utility_bill (`ai-destination`), stock_count, asset_handover (`workflow-fields`) |
| 17 mẫu n8n còn lại: price_check, medicine_cabinet, meeting_minutes, todo_list, daily_report, follow_up, maintenance_request, delivery_proof, site_checkin, customer_visit, business_card, photo_translate, document_summary, study_note, idea_note, customer_feedback, warranty_card | n8n | như trên | có file riêng + trong router | **không test nào nhắc tên** (`grep` trong `A/__tests__` rỗng); chỉ phủ chung `workflow-blueprints.test.ts:16` (mỗi mẫu có file) và `workflow-catalog.test.ts` |
| calendar, inventory (mẫu lõi, không có trong catalog) | calendarEditor / gateway | lịch cục bộ; inventory gửi đích đã gắn | không có workflow n8n riêng ngoài Make `02` | nhiều test |
| document_archive | gateway | gắn đích | **không có mục catalog, không file workflow** | `evesense-store`, `workflow-fields` |

Kết luận: toàn bộ 32 mẫu ngoài máy đều có file workflow trong `server/deploy` (n8n 22 + router + starter; Make 11) và mọi mẫu chuyển được qua cổng về mặt kỹ thuật, nhưng **chưa có bằng chứng tự động rằng mẫu nào đã chạy thật** (n8n/Make không chạy trong test; chưa thấy test nạp JSON n8n để kiểm node/đường dẫn webhook). Mẫu thiếu hẳn phía server: `document_archive` (không có catalog/workflow tương ứng). `expense` có 4 biến thể Make cùng một templateId nên đích do người dùng gắn quyết định.

Webhook n8n: từng mẫu có path riêng `evesense-<tên>`, router chung dùng `evesense-task` (trùng mặc định cổng). Nếu người dùng dùng cổng với một URL mặc định thì chỉ router `evesense_ai_router.json` được gọi; file mẫu lẻ chỉ dùng khi dán URL riêng.

## 3) Local AI tự phân luồng tối ưu chưa?

### Cách quyết định hiện nay
- Ba chế độ `hybrid_auto | cloud_ai | edge_local` (`A/src/types/evesense.ts:30`) do người dùng chọn, không tự đổi. `resolveIntent` (`A/src/services/evesense/intentRouter.ts:8-21`): đã chọn tay thì khóa; Cloud không chạy bộ phân loại; còn lại gọi `detectLocalIntent`.
- `detectLocalIntent` (`A/src/services/ai/localParser.ts:10-35`) chỉ dùng **regex từ khóa** trên chữ gõ/nói, 4 ý định (expense, inventory, calendar, incident). Độ tin cậy cố định 0.94 khi khớp đúng một nhóm, 0 nếu khớp nhiều hoặc có từ phủ định ("không", "chưa"...). Không dùng loại nội dung (ảnh/tệp), kích thước, mạng.
- Chọn đích thật dựa vào chế độ và kết nối: `dispatcher.ts:285-290` (edge, không kết nối hoặc kết nối `device` => lưu máy); `EveSenseHomeScreen.tsx:226-227` (đích 'device' => edge). Ảnh: OCR trên máy + `readPhotoText` nhận giao dịch/hóa đơn rồi `taskFor` chọn tác vụ có sẵn (`A/src/services/evesense/captureDetection.ts`, dùng ở `MultimodalDialogueSheet.tsx:382-397`), chỉ chọn trong `shared_savings`, `ai_invoice`, `expense`, `expense_evidence`.
- Mô hình trên máy (llama) chỉ dùng để **trả lời một câu** sau khi đã lưu trên máy (`EveSenseHomeScreen.tsx:482-486`, `A/src/services/ai/onDevice/localModel.ts:129-170`). Không dùng để phân loại ý định hay chọn mẫu.

### Fallback
- Có: mô hình chưa cài / sai ngôn ngữ / quá 45 giây / lỗi / câu trả lời không bám ghi chú => trả `undefined`, không ném lỗi (`localModel.ts:129-170`, `replyGuard.ts`). Mạng lỗi => hàng đợi + thử lại (`queueSync.ts`). Kiểm tra thiết bị/runtime: `compatibility.ts`, `runtimeProbe.ts`.
- Không có: Hybrid không tự chuyển sang máy khi mạng yếu hay ảnh quá lớn; chỉ hàng đợi khi lỗi. Không tự bỏ Cloud khi thấy dữ liệu nhạy cảm.

### Có tự chọn mẫu từ nội dung không
- Chỉ một phần: ảnh hóa đơn/chuyển khoản (OCR) và 4 ý định chữ. **22 mẫu thực tế (AI/n8n) không được chọn tự động**; ý định `incident` ánh xạ tay sang `field_report` (`EveSenseHomeScreen.tsx:207`). Nội dung họp, việc cần làm, bảo hành... không tự chọn.

### Test phủ
- `A/__tests__/tri-modal-router.test.ts` (resolveIntent, ba chế độ, Edge không gọi mạng, đổi chế độ lưu bền), `local-parser-extensions.test.ts`, `capture-detection.test.ts`, `local-model.test.ts`, `local-runtime-probe.test.ts`, `model-installer.test.ts`, `on-device-ai*.test.ts`.
- Không có test: quyết định tự động theo kích thước/mạng (vì không có logic này), chọn mẫu từ nội dung cho 22 mẫu AI.

### Chưa tối ưu (ưu tiên theo hạn đóng băng 17/12)
1. Hybrid thực chất là "có kết nối thì gửi, không thì lưu máy", chưa tự cân nhắc nội dung/tin cậy/mạng.
2. Phân loại ý định bằng regex 4 nhóm, độ tin cậy giả cố định.
3. Mô hình trên máy chưa tham gia phân luồng.
4. Hybrid + mẫu AI không có đích => lưu máy im lặng (mục 1.1).

## 8 việc nên làm

| # | Việc | Ưu tiên | Cỡ |
|---|---|---|---|
| 1 | Mẫu AI không có đích: chặn Lưu hoặc báo rõ "chưa gửi AI, chỉ lưu máy" khi gửi (QuickTaskEditor + Home), thêm test | Cao | nhỏ |
| 2 | Dán webhook cho mẫu n8n phải tạo kết nối `n8n`, không phải `make` (`QuickTaskEditorScreen.tsx:139`); chọn đích mặc định theo loại mẫu thay vì "make đầu tiên" | Cao | nhỏ |
| 3 | Test tự động nạp `server/deploy/n8n/workflows/*.json` và Make: kiểm có webhook trigger, path khớp, có Respond, router chứa đủ templateId trong catalog (mở rộng `S/test/workflow-catalog.test.js`) | Cao | vừa |
| 4 | Một test tích hợp app -> Gateway (giả) -> workflow (giả) cho 2-3 mẫu đại diện (n8n ảnh, n8n chữ, Make) kiểm cả `fieldSchema` trả về | Cao | vừa |
| 5 | Thêm test form/thiếu trường cho 17 mẫu n8n chưa có test nhắc tên (vòng lặp theo `PRACTICAL_TEMPLATE_IDS`) | Vừa | nhỏ |
| 6 | Phân biệt lỗi 404/workflow chưa nhập với lỗi AI trong thông báo (`dispatcher.ts:628-650`) | Vừa | nhỏ |
| 7 | Nhập mẫu JSON: kiểm tối thiểu cấu trúc Make (`flow[].module`) và n8n (có `connections`, node trigger/webhook), báo lỗi rõ | Vừa | nhỏ |
| 8 | Phân luồng Hybrid có tín hiệu thật (có mạng, kích thước tệp, độ tin cậy) và chọn mẫu theo nội dung cho vài mẫu phổ biến; sau 17/12 | Thấp | lớn |

Ghi chú theo AGENTS.md: các việc 1-2 sửa ở `src/screens/QuickTaskEditor` và Home (phạm vi màn hình, không đụng Core/Base); việc 3 chỉ sửa test server. Việc phân luồng (8) chạm service nên cần phê duyệt riêng.
