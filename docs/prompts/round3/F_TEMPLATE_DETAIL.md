# Prompt: Chi tiết mẫu: chân trang khớp thực tế

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **6 · Chi tiết mẫu (cuộn xuống)**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/03-mau.svg (Chi tiết mẫu (cuộn))`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- app/src/screens/TemplateDetails/TemplateDetailsScreen.tsx
- app/src/screens/TemplateDetails/styles.ts
- khóa `evesense.templateOfficialNotice` trong vi.json/en.json
- file test mới

## Vấn đề (từ rà soát 12/12)
Chân trang nói "Sẵn sàng liên kết với Make.com, n8n, Zapier hoặc thực thi trên thiết bị" chung chung cho mọi mẫu; nên khớp với thứ app thật sự có sẵn cho mẫu đó.

## Yêu cầu
- Viết lại câu chân trang theo mẫu đang xem: nêu loại kết nối mà mẫu này dùng được (lấy từ dữ liệu mẫu/blueprint), hoặc "những kết nối bạn đã thêm trong Cài đặt". Mẫu chỉ cho Make thì không nhắc n8n, Zapier. Nếu không có dữ liệu đáng tin để suy ra, dùng câu trung tính: "Mẫu chuẩn hóa EveSense. Gửi tới các kết nối bạn đã thêm trong Cài đặt."
- Không đổi thứ tự khối, nút "Tùy chỉnh mẫu này", các nút Sao chép JSON / Lưu file / Điền khóa.
- (Mức Thấp, làm nếu rẻ) bỏ ô "Phiên bản v1" nếu nó chỉ là số cố định.

## Test
Mẫu Make-only và mẫu thiết bị hiện chân trang khác nhau; en.json cũng cập nhật.
