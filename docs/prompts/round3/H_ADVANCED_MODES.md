# Prompt: Nâng cao: mô tả chế độ bằng lời thường

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút, icon hay tính năng đang chạy; chỉ đổi cách trình bày, thứ tự, chữ.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Chuỗi chữ nằm ở `app/src/i18n/locales/vi.json` và `en.json`: chỉ sửa/thêm đúng khóa của màn mình bằng chỉnh sửa nhỏ, không sắp xếp lại file (các agent khác cũng sửa hai file này). Cập nhật cả vi và en.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng. Kiểu nút: mỗi màn một nút đặc; hành động phụ là chữ liên kết (TextLinkButton), tránh viên thuốc và khung.
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm bằng mắt.
- Thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Cải tiến 12/12", khung **8 · Nâng cao: mô tả chế độ**. Ảnh chụp app hiện tại: `docs/ui-ux/figma/04-cai-dat.svg (Nâng cao)`. Khung là hướng bố cục; giữ giao diện hiện tại ở phần không nhắc tới.

## File
- app/src/screens/EveSenseSettings/components/RoutingModePicker/**
- app/src/screens/AdvancedSettings/AdvancedSettingsScreen.tsx (chỉ nếu cần)
- khóa `evesense.router.modes.*` trong vi.json/en.json
- file test mới

## Vấn đề (từ rà soát 12/12)
"Hybrid", "Cloud AI" là thuật ngữ, người dùng thường không hiểu.

## Yêu cầu
- Dưới bộ chọn 3 chế độ, hiện mô tả bằng lời thường cho **cả ba** chế độ (chế độ đang chọn đậm, còn lại nhạt), thay vì một đoạn chỉ cho chế độ chọn. Ví dụ: Hybrid — "Đọc chữ ghi chú ngay trên máy; ảnh và nội dung khó mới gửi lên đám mây. Chưa có kết nối thì lưu trên máy."; Cloud AI — "Gửi mọi thứ lên đám mây để đọc, chính xác hơn nhưng cần mạng."; Trên thiết bị — "Mọi thứ ở lại trên máy bạn; kết quả có thể kém chính xác hơn." Kiểm tra lại cho đúng hành vi thực của từng chế độ trong `intentRouter`, đừng chép nếu sai.
- Giữ tên chế độ hiện tại làm nhãn nút; không đổi logic định tuyến.
- Danh sách kết nối ở Nâng cao giữ nguyên (nơi quản lý chính).

## Test
Cả ba mô tả hiện, đúng ngôn ngữ vi/en; đổi chế độ vẫn lưu như cũ.
