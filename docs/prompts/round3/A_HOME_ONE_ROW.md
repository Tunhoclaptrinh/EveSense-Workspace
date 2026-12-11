# Prompt: Trang chủ: giữ một hàng tác vụ

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **1 · Trang chủ: một hàng tác vụ**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/01-ghi-nhan.svg (Trang chủ)`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx
- app/src/screens/EveSenseHome/components/TaskChip/** và TaskWidget/** nếu cần
- file test mới trong `app/__tests__/`

## Vấn đề (từ rà soát 12/12)
Hai hàng tác vụ lặp nhau: hàng vòng tròn (Thêm mẫu, Tự động, Hóa đơn…) và hàng chip (Hóa đơn / chi tiêu ✎, Ghi nhớ đồ ✎…); hàng chip bị cắt chữ ("Ghi nợ, cho v…").

## Yêu cầu
- Giữ hàng vòng tròn làm hàng chính. Hàng chip chỉ hiện tác vụ **đã ghim**, dưới nhãn nhỏ "ĐÃ GHIM", không còn lặp lại tác vụ đã có ở hàng trên; không có tác vụ ghim thì ẩn hàng.
- Không để chữ chip bị cắt giữa chừng (rút ngắn tên hiển thị hoặc `numberOfLines={1}` + dấu …, giữ nút ✎ sửa).
- Nút "Gần đây ›" giữ nguyên vị trí cùng hàng, nút Thêm tác vụ (+) vẫn truy cập được.
- Không chạm banner, ba nút Ghi âm / Chụp / Lời nhắn.

## Test
Có tác vụ ghim: hàng chip chỉ chứa tác vụ ghim. Không có: hàng ẩn, bố cục không nhảy. Tên dài không bị cắt chữ.
