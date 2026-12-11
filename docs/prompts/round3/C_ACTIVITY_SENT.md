# Prompt: Hoạt động / Lần gửi: gọn đầu trang

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **3 · Hoạt động: Lần gửi**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/02-hoat-dong.svg (Lần gửi)`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- app/src/screens/Activity/ActivityScreen.tsx
- app/src/screens/Activity/styles.ts
- file test mới

## Vấn đề (từ rà soát 12/12)
Banner "8 lượt đã gửi trong 7 ngày qua" và tiêu đề "Hoạt động gần đây 19" đẩy danh sách xuống thấp; số 19 đã có trên tab Lần gửi.

## Yêu cầu
- Bỏ tiêu đề "Hoạt động gần đây" + chấm số 19 ở tab Lần gửi. Chuyển nút xóa lịch sử và làm mới lên thanh tiêu đề (cạnh tìm kiếm); giữ nguyên hành động của hai nút.
- Banner có thỏ: bỏ khỏi đầu tab Lần gửi; thông tin "8 lượt trong 7 ngày" thành một dòng chữ nhỏ dưới danh sách ("Tuần này đã gửi 8 lượt."). Hỏi lại nếu banner được màn khác dùng chung (không sửa component dùng chung, chỉ ngừng render ở màn này).
- Hàng lọc (Tất cả · 19, Cần xem lại, …) dạng chữ có gạch chân mục chọn, không viên thuốc; cuộn ngang được.
- Danh sách lên sát hàng lọc; giữ nhóm ngày, nút "Xem thêm N lượt", nút thông tin giải thích trạng thái.

## Test
Danh sách bắt đầu cao hơn rõ rệt; vẫn xóa và làm mới được; số trên tab đúng; tab Hồ sơ, Trên máy không đổi.
