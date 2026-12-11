# Prompt: Tab "Lần gửi" cho giống hai tab vừa làm (ưu tiên thấp)

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút hay tính năng.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng (Make, n8n, Gateway).
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm.

## File
- thư mục chứa `DispatchHistoryPanel` (panel và style của nó)
- test của panel nếu cần thêm bước. Không sửa i18n.

## Việc
Làm theo đúng kiểu đã áp ở `Activity/components/LocalQueuePanel`: bộ lọc là hàng chữ (cao 32, `hitSlop`, mục chọn đậm), hành động phụ là `TextLinkButton`, không nút đặc, ít khung. Giữ mọi `testID`, lọc, tìm kiếm, mở rộng, xóa, làm mới, xem thêm. Trạng thái lỗi vẫn phải nổi bật, đúng ở chế độ tối.
