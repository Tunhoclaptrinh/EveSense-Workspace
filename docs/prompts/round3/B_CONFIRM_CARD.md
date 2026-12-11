# Prompt: Xác nhận sau khi chụp: thẻ ảnh viền nhạt

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **2 · Xác nhận sau khi chụp**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/01-ghi-nhan.svg (Xác nhận sau khi chụp)`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- file chứa thẻ "Đã thêm ảnh" trong khung chat (tìm `evesense.confirm.title`, `photoAdded`, bằng `grep -rn` trong `app/src/screens/EveSenseHome/components/`)
- file test mới

## Vấn đề (từ rà soát 12/12)
Thẻ ảnh vừa chụp có viền đỏ đậm 2px, nổi hơn nút chính "Đúng, gửi".

## Yêu cầu
- Đổi viền thẻ ảnh sang viền nhạt (1px, màu hồng nhạt như viền khung kính, tương đương `rgba` của màu nhấn ~25% độ đậm), nền trắng. Thêm bóng rất nhẹ nếu token có.
- Nút "Đúng, gửi" vẫn là nút đặc duy nhất của màn; "Đổi tác vụ", "Thêm chi tiết" giữ dạng chữ liên kết.
- Nút cắt và nút bỏ ảnh giữ nguyên chức năng, màu icon xám trung tính.

## Test
Ảnh chụp thử: thẻ ảnh không còn viền đỏ đậm; nút Đúng, gửi vẫn là điểm nhấn.
