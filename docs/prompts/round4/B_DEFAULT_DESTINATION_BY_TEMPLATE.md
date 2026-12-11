# Việc 2 (Cao, nhỏ): webhook n8n tạo kết nối n8n, đích mặc định theo loại mẫu

Đọc `AGENTS.md`, `docs/prompts/round3/RUNBOOK_2_AGENTS.md` (xếp hàng lệnh nặng bằng flock, không bật emulator/Metro, không commit/push/đổi nhánh). Không sửa `src/components/common/` hay component core; không inline style; không bỏ nút/tính năng đang chạy. Chỉ sửa các file được liệt kê. Nguồn: `docs/ui-ux/FLOW_AUDIT.md`. Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=1` qua; thêm test mới; cập nhật `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md`; i18n vi+en chỉ Edit nhỏ. Báo cáo: file đã sửa, test, phần chưa kiểm bằng mắt.
Làm **sau** việc 1 (cùng file `QuickTaskEditorScreen.tsx`), cùng một agent, không song song.

## Vấn đề
Dán webhook luôn tạo kết nối `make` kể cả mẫu n8n (`QuickTaskEditorScreen.tsx` ~139). Tác vụ chưa gắn đích rơi vào "kết nối Make đầu tiên" (`EveSenseHomeScreen.tsx` ~233) nên có thể gửi nhầm đích.

## Làm
1. Khi tạo kết nối từ webhook dán trong editor, chọn loại theo mẫu: dùng `templateProviders(templateId)` (catalog workflow, đã có ở `TemplateDetailsScreen`) — mẫu chỉ n8n → `n8n`; chỉ Make → `make`; mẫu hỗ trợ cả hai hoặc không rõ → đoán theo host của URL (`hook.*.make.com` là Make), còn lại hỏi một chọn nhỏ (hai chữ liên kết "Make" / "n8n") thay vì mặc định.
2. Trong `EveSenseHomeScreen.tsx` (chỉ hàm chọn đích mặc định): khi tác vụ không có đích riêng, ưu tiên kết nối có loại nằm trong `templateProviders` của mẫu; không có kết nối phù hợp thì **không** chọn bừa kết nối đầu tiên, để trống đích (và việc 1 sẽ báo thật). Không đổi hành vi với tác vụ đã gắn đích.
3. Test: mẫu n8n + webhook dán → kết nối n8n; mẫu Make-only → Make; host Make → Make; mẫu n8n không có kết nối n8n → đích trống, không rơi vào Make.

## File
- `app/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx`
- `app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx` (chỉ hàm chọn đích mặc định; agent khác không còn sửa file này)
- file test mới
