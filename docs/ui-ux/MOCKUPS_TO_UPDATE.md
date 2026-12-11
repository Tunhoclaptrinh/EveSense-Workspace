# Khung cũ có thể cần cập nhật cho khớp app (đề xuất, chưa sửa)

Bản thiết kế: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz. So bằng ảnh chụp `docs/ui-ux/figma/*.svg` (12/12/2026) với mã nguồn các khung đã đọc. Chưa sửa khung nào.

| Khung (trang) | Lệch ở đâu | Ưu tiên |
|---|---|---|
| `Main`, `Capture`, `Activity`, `Library`, `Settings` (Bản trước) | Bảng màu xanh ngọc, không có cảnh nền hồng, thỏ, thanh dưới kiểu kính. App hiện là tông hồng/đỏ. Nên gắn nhãn "cũ" hoặc xóa khỏi lối đọc (không xóa nếu chưa hỏi). | Thấp |
| `Capture` (Bản trước) | App sau khi chụp là khung chat: thẻ ảnh + thẻ "Mình hiểu đây là" + "Đúng, gửi" + ô "Bổ sung thêm…"; khung cũ là màn xem lại riêng với Lưu trên máy. | Cao |
| `HoaActivity` | Thiếu 3 tab có số (Lần gửi 19, Hồ sơ 1, Trên máy 6), tiêu đề "Hoạt động gần đây", hàng lọc, biểu tượng xóa/làm mới trong thanh. Banner "7 lượt" (app: 8). | Vừa |
| `HoaLibrary` | App có hàng nhãn lọc cuộn ngang (Công việc…), "Mẫu quy trình / Nhập mẫu", lưới 31 mẫu có ô icon màu; khung chỉ 4 ô. | Vừa |
| `HoaSettings` | Thiếu "Widget màn hình chính", danh sách kết nối thật (Make.com, n8n, Gateway, trạng thái gửi thử), khối Ngôn ngữ, công tắc rung. Có "Dữ liệu" mà app không hiển thị ở đầu trang. | Vừa |
| `HoaHome` | Chưa có banner "1 bản chưa gửi được", "Hóa đơn / chi tiêu" dài, tay nắm mép phải; hàng chip bị cắt chữ như app. | Thấp |
| `SubTemplate` | Thiếu khối timeline các bước (1–6), "Quy trình có sẵn" (Sao chép JSON / Lưu file / Điền khóa), nút "Chính thức" ở thanh; chân trang nói Make, n8n, Zapier. | Vừa |
| `SubEditor` | Chưa đối chiếu ảnh (chỉ so với ảnh "Thêm tác vụ"): app có Xem trước ở đầu, ô webhook "mỗi mẫu một webhook", mục "Khi chạy", "Cấu hình". Nên xem kỹ trước khi sửa. | Vừa |
| `SubAdvanced` | Chưa đọc khung; ảnh app có chọn chế độ 3 ngăn, thẻ kết nối có "Gửi thử", nhãn E2EE, "Công cụ & mô-đun". | Vừa |
| `SubGesture`, `SubSecurity` | Chưa so (ảnh "Cử chỉ và phím tắt", "Bảo mật và dữ liệu" có sẵn, review không đề xuất lớn). | Thấp |
| `DongWidget` | Review ghi widget app đang tiếng Anh; chưa kiểm khung. | Thấp |
