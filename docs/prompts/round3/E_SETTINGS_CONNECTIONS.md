# Prompt: Cài đặt: gộp danh sách kết nối

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **5 · Cài đặt: gộp kết nối**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/04-cai-dat.svg (Cài đặt)`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx
- app/src/screens/EveSenseSettings/components/ConnectionOverview/** (chỉ nếu đây là nơi duy nhất render danh sách này ở Cài đặt)
- file test mới

## Vấn đề (từ rà soát 12/12)
Danh sách kết nối (Make.com, n8n, Gateway, …) hiện đủ ở Cài đặt rồi lặp y hệt ở màn Nâng cao.

## Yêu cầu
- Ở Cài đặt, thay danh sách đầy đủ bằng một dòng tóm tắt: "N kết nối" + dòng phụ ("Make.com, n8n, Gateway · 1 cần kiểm tra"), bấm mở màn Nâng cao (nơi thêm, sửa, gửi thử). Không còn "+ Thêm kết nối" nhân đôi ở Cài đặt; giữ ở Nâng cao.
- Không tính lại trạng thái kết nối; dùng dữ liệu sẵn có từ store.
- Không có kết nối nào: dòng tóm tắt hiện lời mời "Thêm kết nối" mở Nâng cao.
- **Không đụng dòng "Bộ UI Base & Storybook"** trong prompt này (việc ẩn lối vào đó đang chờ người dùng duyệt riêng).

## Test
Cài đặt không còn danh sách dài; bấm dòng tóm tắt đi tới Nâng cao; số và tên đúng với danh sách thật.
