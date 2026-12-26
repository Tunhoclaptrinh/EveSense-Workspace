# Giao người 1 — Hoàn thiện UI và tương tác EveSense

Đọc [README.md](README.md) và [TEST_MATRIX.md](TEST_MATRIX.md) trước. Mục tiêu là
chỉnh chu các chi tiết và làm thao tác liền mạch, giữ nguyên tính năng đang có.

## Phạm vi được sửa

Chỉ sửa cục bộ trong các thư mục màn hình sau:

```text
app/src/screens/EveSenseHome/
app/src/screens/Activity/
app/src/screens/TemplateLibrary/
app/src/screens/TemplateDetails/
app/src/screens/QuickTaskEditor/
app/src/screens/EveSenseSettings/
app/src/screens/AppearanceSettings/
app/src/screens/GestureVoiceSettings/
app/src/screens/AdvancedSettings/
app/src/screens/SecuritySettings/
```

Được sửa các khóa liên quan tại `app/src/i18n/locales/vi.json`, `en.json` bằng
diff nhỏ và đồng bộ tài liệu bắt buộc. Người 2 sở hữu test; gửi họ hành vi cần
kiểm và bước tái hiện. Nếu cần file ngoài phạm vi, ghi đề xuất theo README.
Không sửa `EveSenseShared`, component common hoặc Core/Base để chữa một màn hình.

## Thực hiện theo luồng

1. **Trang chủ → chat → bản nháp → xác nhận.** Rà nhịp spacing, phân cấp chữ/nút,
   nội dung dài, preview ảnh/tệp, trường bắt buộc và thông báo lỗi. Kiểm bàn phím
   không che nhập liệu/nút gửi; Back đóng lớp trên cùng trước; hủy không làm mất
   nháp; đang ghi âm luôn có đường dừng. Xem cả đổi tác vụ khi đã nhập dở.
2. **Hoạt động → chi tiết → hồ sơ/trên máy.** Rà các trạng thái rỗng/đang tải/lỗi,
   bộ lọc/tìm kiếm, danh sách dài, mở/đóng chi tiết, file đính kèm, xác nhận xóa.
   Nhãn đã gửi/chờ/đã lưu trên máy/đã hoàn tất phải đúng dữ liệu hiện có. Không
   đổi ý nghĩa trạng thái hoặc giả tạo receipt thành công để làm ảnh minh họa.
3. **Thư viện → chi tiết mẫu → thêm/sửa tác vụ → quay lại.** Rà bộ lọc, thẻ, nội
   dung chi tiết, vị trí CTA và thứ tự form. Trường lỗi phải dễ thấy; nút còn
   chạm được khi bàn phím mở. Giữ kiểm tra đích gửi và xác nhận khi bỏ thay đổi.
4. **Cài đặt và màn con.** Rà tìm kiếm, kết nối, giao diện, cử chỉ/giọng nói,
   nâng cao, bảo mật và sao lưu/khôi phục. Nhãn/mô tả dễ hiểu; kiểm đủ trạng thái
   bật/tắt/đang xử lý/lỗi. Giữ các công cụ UI Base/Storybook theo chính sách
   `__DEV__` hiện có; không tự ẩn/xóa các nút.
5. **Tương tác và độ mượt.** Rà chạm liên tục, cuộn khi có ảnh/danh sách dài,
   mở/đóng chat và HandsFree, chuyển tab khi tác vụ đang xử lý. Chỉ tối ưu tại
   màn hình sau khi có bước tái hiện; bảo toàn khóa tránh gửi/ghi âm trùng, cleanup
   và tùy chọn giảm chuyển động hiện có. Không thêm animation/dependency theo cảm tính.

Mỗi luồng: ghi hiện trạng → chọn vấn đề có thể tái hiện → sửa diff nhỏ → gửi
người 2 kiểm lại → chốt ảnh/video trước/sau rồi mới đóng hạng mục.

## Tiêu chí UI

- Dùng token hiện có, `StyleSheet.create()` trong file styles đi kèm; không inline
  styles. Giữ `ScreenWrapper` và state dùng chung trong `useAppStore` hiện có.
- Không có chữ/nút bị cắt hoặc đè lên nhau trên cấu hình QA kiểm: màn hẹp, chữ
  lớn, vi/en, sáng/tối; CTA cuối trang không bị dock/keyboard che.
- Các điều khiển sửa mới có nhãn trợ năng, vùng chạm tối thiểu 44dp và trạng thái
  disabled/loading rõ ràng. Dùng API của component sẵn có hoặc wrapper cục bộ.
- Phân biệt nội dung đang tải, chưa có dữ liệu, không có kết quả và lỗi. Không
  thay dữ liệu người dùng bằng placeholder khi tải lại bị lỗi.
- Mỗi thao tác chỉ tạo một hành động; đóng/mở lại không nhận kết quả bất đồng bộ
  từ phiên cũ. Không tuyên bố đạt FPS cụ thể nếu chưa đo trên thiết bị.

## Bàn giao

Tạo `UI_REPORT.md` cạnh prompt này, gồm: hạng mục đã sửa, file, hành vi trước/sau,
thiết bị/cấu hình, ảnh/video, mã lỗi QA, kiểm định đã chạy và phần chưa kiểm.
Ảnh chỉ dùng dữ liệu thử, không chứa webhook/token hoặc nội dung cá nhân.

Tổng hợp ghi chú kiểm thử của người 2 để đồng bộ README/CONVENTIONS/SKILL trong app
và bản workspace tương ứng trước kiểm định cuối. Không ghi số test hoặc trạng thái
nghiệm thu dự đoán. Không đánh dấu UI hoàn thành chỉ dựa vào lint/tsc/Jest.
