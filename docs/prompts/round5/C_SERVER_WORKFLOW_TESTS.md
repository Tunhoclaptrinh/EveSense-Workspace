# C: test workflow phía server (Cao, vừa)

Đọc `AGENTS.md`, `docs/prompts/round3/RUNBOOK_2_AGENTS.md`. Chỉ trong `server/`; **không sửa code server hay file workflow**, chỉ thêm/mở rộng test. Nguồn: `docs/ui-ux/FLOW_AUDIT.md` mục 8 (việc 3, 5). Không gửi dữ liệu thật đi đâu. Lệnh nặng chạy qua `flock /tmp/evesense-heavy.lock -c '...'`.

## Làm
1. Mở rộng `server/test/workflow-catalog.test.js`: với mọi file trong `server/deploy/n8n/workflows/*.json` kiểm có node webhook/trigger, path khớp tên mẫu, có node trả lời (Respond), và router chung chứa đủ mọi `templateId` có trong catalog n8n. Tương tự cho `server/deploy/make/*` (có module webhook, có phản hồi).
2. Vòng lặp theo danh sách id mẫu thực tế (`PRACTICAL_TEMPLATE_IDS` hoặc catalog tương đương): mỗi mẫu n8n phải có test nhắc tên qua vòng lặp (17 mẫu hiện chưa có), kiểm thiếu trường bắt buộc thì workflow trả lỗi/hỏi lại đúng như `fieldSchema`.
3. Ghi lại mọi mẫu thiếu workflow (đã biết `document_archive`): test đánh dấu rõ thay vì bỏ qua im lặng, và báo trong báo cáo, không tự thêm workflow.

Xong khi `cd server && npm run build && npm test` qua. Báo cáo: test thêm, mẫu thiếu, phần chưa kiểm.
