# Giao người 2 — Kiểm thử luồng, bổ sung hồi quy và nghiệm thu UI

Đọc [README.md](README.md) và [TEST_MATRIX.md](TEST_MATRIX.md) trước. Bạn sở hữu
`app/__tests__/`, kết quả ma trận và `QA_REPORT.md`. Không tự sửa production code,
file dịch, tài liệu chung hoặc test configuration; chuyển lỗi cho người 1 đúng
phạm vi. Lỗi Core/service/native cần phê duyệt riêng theo quy tắc repo.

## 1. Xác lập baseline và khoảng trống có bằng chứng

- Ghi phiên bản code, cấu hình máy và thiết bị đang có; chạy lint, tsc, toàn bộ
  Jest, workspace tests theo README. Lưu kết quả thật, phân biệt lỗi có sẵn.
- Đọc test hiện có rồi đối chiếu từng hành vi trong ma trận. Có file test mang
  tên màn hình chưa chứng minh đủ hành vi; tìm assertion tương ứng. Đánh dấu
  `covered`, `partial`, `missing` cho từng ca dự kiến, kèm file/test cụ thể.
- Tham khảo test đang có: `chat-sheet`, `chat-conversation`, `draft-template-fields`,
  `native-capture-lifecycle`, `speaker-home-integration`, `speaker-microphone-integration`,
  `activity-sent-layout`, `local-queue-detail`, `library-filters`, `settings-subscreens`,
  `configuration-backup`, `gateway-workflow-integration`, `queue-sync` và
  `ai-missing-destination-*`. Kiểm tên và nội dung thực tế trước khi mở rộng.
- Không mặc định nhận xét round trước vẫn còn lỗi; kiểm lại từ phiên bản hiện tại.
- Đọc baseline trong README: ưu tiên xác minh cảnh báo `act(...)` ở
  `settings-subscreens.test.tsx`; bốn lỗi fixture của workspace ghi riêng để chủ
  dự án phân công phạm vi tooling, không tự sửa scripts ngoài nhiệm vụ.

## 2. Bổ sung test có giá trị

Ưu tiên các nhánh còn thiếu sau khi kiểm tra độ phủ hiện có:

1. Nháp có chữ/ảnh/tệp/trường đã sửa: hủy, Back, lưu lỗi, đổi tác vụ và mở lại.
2. Camera/mic/file picker: từ chối quyền, hủy chọn, kết quả trả muộn sau khi đóng,
   ghi âm đang chạy; không mất dữ liệu và không tạo hai phiên mic/gửi lặp.
3. Gửi tác vụ: thiếu trường/thiếu đích, bấm nhanh nhiều lần, lỗi mạng, timeout,
   retry và receipt. Kiểm trạng thái hiển thị đúng; đọc lịch sử không gửi lại.
4. Thêm/sửa/xóa tác vụ: validation, lỗi persist, hủy thay đổi; mẫu Make/n8n có
   đích đúng loại; fixture mẫu đại diện ảnh/chữ/trường ngày/số/danh sách.
5. Hoạt động/hồ sơ: không kết quả, tải lỗi vẫn giữ dữ liệu đã đọc, thao tác một
   dòng không làm thay đổi dòng khác, đọc file lỗi và hủy xóa.
6. Cài đặt/sao lưu: giữ tùy chọn qua remount, đổi vi/en, trạng thái đang xử lý/lỗi;
   import lỗi giữ cấu hình cũ. Mọi test chỉ dùng fixture và môi trường cách ly.

Mỗi lỗi sửa có thể kiểm tự động cần test thất bại với hành vi cũ và pass với bản
sửa; ghi bằng chứng khi đã thực hiện được. Dùng public interaction và assertion
về kết quả, không chỉ đọc source/so sánh snapshot. Không thêm test trùng chỉ để
tăng số lượng; thay đổi thuần hình thức được xác minh bằng ảnh.

Test tích hợp dùng mock/fixture phải ghi rõ mức giả lập. Không xem đó là bằng chứng
app → Gateway → Make/n8n/Google chạy thật. Không gọi dịch vụ ngoài hoặc thử trên dữ
liệu thật để hoàn thành unit tests. Không cài thêm framework trong đợt này.

## 3. Kiểm thủ công và độ mượt

- Thực hiện [ma trận](TEST_MATRIX.md) trên thiết bị/emulator sẵn có. Ghi OS, model,
  kích thước, font scale, ngôn ngữ, theme và debug/release. Nếu chưa có thiết bị,
  ghi `BLOCKED`; không thay bằng kết luận từ Jest.
- Chạy luồng chính trên sáng/tối và vi/en; tập trung form/chat/CTA trên màn hẹp
  và cỡ chữ 1.3x/2x mà thiết bị hỗ trợ. Ghi cấu hình thực tế đã kiểm.
- Quay video cuộn, chuyển tab, mở/đóng modal và bàn phím; lặp thao tác mở/đóng và
  nhấn nhanh để tìm kẹt giao diện, gửi lặp, callback cũ hoặc mic còn chạy.
- Kiểm TalkBack nếu có, focus modal/Back và tùy chọn giảm chuyển động. Camera,
  mic, widget và chia sẻ native cần kiểm trên OS, không suy diễn từ mock.
- Nếu có công cụ đo sẵn, ghi trace/profiler và build cụ thể. Nếu chỉ quan sát,
  báo mức quan sát cùng video, không tự kết luận 60fps. iOS không có thiết bị thì
  `NOT RUN`; liệt kê các ca cần người có macOS/iPhone kiểm tiếp.
- Dùng dữ liệu thử; trước test sao lưu/khôi phục/xóa, chuẩn bị fixture riêng. Không
  làm mất dữ liệu cá nhân hay thay kết nối đang dùng. Ghi và hoàn trả tùy chọn
  đã đổi sau kiểm thử; không dùng receipt giả để chứng minh gửi thật thành công.

## 4. Quản lý lỗi và xác nhận bản sửa

Mỗi lỗi có ID, mức P0/P1/P2, màn hình, môi trường, bước tái hiện, mong đợi/thực tế,
ảnh/video hoặc log, chủ xử lý và kết quả kiểm lại. Gửi người 1 các lỗi màn hình;
ghi riêng vấn đề cần chủ dự án duyệt. Tạo `QA_REPORT.md` cạnh prompt này để lưu
bug log, liên kết test, log kiểm định và giới hạn còn lại.

Sau mỗi bản sửa, chạy ca lỗi và luồng liền kề. Cuối cùng đồng bộ với người 1,
chờ tài liệu cập nhật xong rồi chạy full gates trên cùng bản tích hợp. Gửi ghi chú
cho người 1 đồng bộ ba tài liệu bắt buộc; không tranh sửa chúng. Chỉ báo nghiệm
thu các luồng đã có đủ bằng chứng và không còn lỗi chặn.
