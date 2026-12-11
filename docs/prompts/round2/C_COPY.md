# Prompt: Chữ kỹ thuật và chữ lệch nền tảng

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút hay tính năng.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng (Make, n8n, Gateway).
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm.

## File
- `app/src/i18n/locales/vi.json`, `en.json`
- test hiện có nếu đang so đúng chuỗi cũ (chỉ cập nhật chuỗi, không xóa assertion)

## Việc
1. Trang chi tiết mẫu: các bước và đích đang ghi "n8n" trong khi ô dán webhook của app gợi ý Make. App dùng được cả hai, nên đổi các câu người dùng đọc ở luồng xử lý thành "webhook của bạn (Make hoặc n8n)" / "workflow". Giữ "n8n" ở chỗ nói đúng về file blueprint n8n; liệt kê những chỗ giữ lại.
2. `evesense.archive.edgePending`, `captureTarget`, `errors.archiveCloudUnavailable`: viết lại bằng lời thường, bỏ "local", "Edge Local", "Cloud". Phải giữ đúng ý: chỉ lưu trên máy, Drive chưa được gửi, app không tự gửi.
3. Không đổi tên key, không đổi placeholder `{{...}}`.
