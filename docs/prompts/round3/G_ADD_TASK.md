# Prompt: Thêm tác vụ: ô cần nhập lên trước

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **7 · Thêm tác vụ: nhập trước**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/03-mau.svg (Thêm tác vụ)`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- app/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx
- app/src/screens/QuickTaskEditor/styles.ts
- file test mới

## Vấn đề (từ rà soát 12/12)
Ô "Xem trước" chiếm đầu trang; các ô cần nhập (Tên tác vụ, Đích tự động hóa, Webhook) bị đẩy xuống.

## Yêu cầu
- Đổi thứ tự: Tên tác vụ, Đích tự động hóa, Webhook trước; "Xem trước" thành dải gọn (nút mẫu + một dòng chú thích) đặt ngay dưới ô nhập, rồi "Khi chạy", "Cấu hình".
- Không đổi logic lưu, kiểm tra webhook, nút Ghim ở thanh tiêu đề, nút "Lưu tác vụ" dính đáy.
- Dải xem trước không viền đậm, nền hồng nhạt.

## Test
Mở màn từ một mẫu: thấy ngay ô tên và webhook không cần cuộn; lưu vẫn tạo đúng tác vụ.
