# D: test tích hợp app → cổng → workflow và kiểm tra mẫu nhập (Cao/Vừa)

Đọc `AGENTS.md`, `docs/prompts/round3/RUNBOOK_2_AGENTS.md`. Không sửa `src/components/common/`, không sửa `dispatcher.ts`/`queueSync.ts` (cần duyệt). Nguồn: `docs/ui-ux/FLOW_AUDIT.md` (việc 4, 7). Jest `--maxWorkers=1` qua `flock`. Không gửi mạng thật: dùng fetch giả.

## Làm
1. Test tích hợp trong `app/__tests__/`: dựng app-side (dispatcher + catalog) với Gateway giả và workflow giả cho 3 mẫu đại diện (một n8n ảnh, một n8n chữ, một Make). Kiểm: gửi đúng URL/đích theo loại mẫu, payload có đủ trường theo `fieldSchema`, `fieldSchema` trả về hiển thị đúng ở bản nháp, lỗi 4xx/5xx để lại hàng đợi.
2. `src/services/evesense/sanitizeBlueprint.ts` (~dòng 78): hiện chỉ kiểm có mảng `flow` hoặc `nodes`. Thêm kiểm tối thiểu: Make cần `flow[].module`; n8n cần `nodes` và `connections`, và có node trigger/webhook. Sai thì báo lỗi rõ (thêm khóa i18n vi+en bằng Edit nhỏ). Không đổi hành vi với file đúng. Test: file Make đúng, n8n đúng, thiếu `connections`, thiếu trigger, mảng rỗng.
3. Cập nhật `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md` nếu đổi hành vi.

File: `app/src/services/evesense/sanitizeBlueprint.ts`, màn dùng nó chỉ để hiện lỗi (`src/screens/EveSenseShared/BlueprintActions.tsx`), test mới. Xong khi tsc, lint (0 warning), toàn bộ test qua. Báo cáo: file, test, phần chưa kiểm.
