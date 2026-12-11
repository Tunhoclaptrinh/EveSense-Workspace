# Prompt: Thư viện mẫu: bỏ nhãn lặp, bộ lọc kiểu gạch chân

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **4 · Thư viện mẫu**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/03-mau.svg (Thư viện mẫu)`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- app/src/screens/TemplateLibrary/TemplateLibraryScreen.tsx
- app/src/screens/TemplateLibrary/components/TemplateTile/**
- app/src/screens/TemplateLibrary/styles.ts
- file test mới

## Vấn đề (từ rà soát 12/12)
Nhãn "Tự động hóa" lặp ở gần như mọi thẻ nên không giúp chọn; bộ lọc (Tất cả, Chi tiêu, Kiểm kê, Lịch hẹn, Công việc…) còn là viên thuốc, lệch với màn Hoạt động.

## Yêu cầu
- Chỉ hiện nhãn nhỏ trên thẻ khi nhãn khác với nhãn phổ biến nhất của danh sách (vd "Trên thiết bị"); nhãn "Tự động hóa" mặc định thì ẩn. Không đổi dữ liệu mẫu.
- Bộ lọc: chữ + gạch chân mục chọn (cùng kiểu hàng lọc ở Hoạt động), cuộn ngang, giữ đúng danh sách lọc hiện tại.
- Giữ banner gợi ý có thỏ, "Nhập mẫu", lưới 2 cột, ô icon màu.

## Test
Thẻ không còn nhãn lặp; lọc theo nhóm vẫn đúng; thẻ "Trên thiết bị" vẫn có nhãn.
