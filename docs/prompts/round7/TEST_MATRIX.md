# Ma trận kiểm thử bàn giao — Round 7

Tất cả ca bên dưới bắt đầu ở `NOT RUN`: đây là checklist, không phải danh sách
lỗi đã xác nhận. QA bổ sung ca con cho từng nhánh, cập nhật kết quả khi có bằng
chứng. Mỗi ca ghi test tự động liên quan (covered/partial/missing), kết quả thủ
công, môi trường và liên kết ảnh/video/log hoặc ID lỗi. Nếu các biến thể có kết
quả khác nhau, tách thành các dòng; không gộp thành một dấu PASS.

| ID | Luồng / nhánh cần kiểm | Điều kiện đạt | Kết quả |
| --- | --- | --- | --- |
| H01 | Home mới cài, có tác vụ, nhiều tác vụ, nhãn dài | Đọc/chạm được tác vụ; không bị banner/dock che | NOT RUN |
| H02 | Mở chat, nhập, mở/đóng bàn phím, cuộn tới cuối | Composer và CTA truy cập được, không đè nội dung | NOT RUN |
| H03 | Nháp chữ/ảnh/tệp; Back/hủy/giữ/lưu lỗi/mở lại | Không mất nội dung khi chưa xác nhận bỏ; lỗi lưu rõ | NOT RUN |
| H04 | Đổi tác vụ khi đã nhập và sửa trường gợi ý | Không âm thầm ghi đè dữ liệu đã sửa; form khớp tác vụ | NOT RUN |
| H05 | Chụp/chọn ảnh, xoay ảnh, hủy chọn/chụp lại, mở viewer | Giữ dữ liệu cũ khi hủy; Back đóng đúng lớp | NOT RUN |
| H06 | Mic: cho phép/từ chối/đang xin quyền/dừng/đóng app sheet | Không tranh mic hoặc mất nút dừng; callback cũ không cập nhật phiên mới | NOT RUN |
| H07 | HandsFree/speaker, mở từ chat/widget/cử chỉ nếu hỗ trợ | Một phiên hoạt động; hủy/đóng không tự gửi | NOT RUN |
| H08 | Thiếu trường, thiếu đích, dữ liệu không hợp lệ | Chặn thao tác phù hợp; thông báo và đường sửa rõ ràng | NOT RUN |
| H09 | Gửi thành công/lỗi/timeout, nhấn gửi nhanh nhiều lần | Một hành động; trạng thái đúng receipt, không báo hoàn tất giả | NOT RUN |
| A01 | Hoạt động: tab, lọc, tìm, không kết quả, danh sách dài | Nhãn/số lượng hợp lý, cuộn và mở chi tiết được | NOT RUN |
| A02 | Hồ sơ: preview ảnh/chữ, đọc file lỗi, chia sẻ, hủy xóa | Lỗi rõ và giữ dữ liệu; thao tác đúng bản ghi | NOT RUN |
| A03 | Trên máy/hàng đợi: offline → online, retry, khởi động lại | Không mất bản ghi/gửi trùng; đọc lịch sử không replay | NOT RUN |
| T01 | Thư viện: tìm có/không dấu, lọc, rỗng, lỗi tải catalog | Tìm/lọc đúng; tải lỗi không xóa dữ liệu đang xem | NOT RUN |
| T02 | Chi tiết mẫu chữ/ảnh/AI/local, nội dung dài, CTA | Nhãn input/đích đúng; cuộn hết và cài tác vụ được | NOT RUN |
| T03 | Thêm/sửa tác vụ: validation, chọn đích Make/n8n, lưu lỗi | Đích phù hợp; nhập lỗi/lưu lỗi giữ dữ liệu đang sửa | NOT RUN |
| T04 | Editor: Back khi sửa dở, hủy xóa/xóa fixture, quay Home | Xác nhận đúng; không xóa dữ liệu ngoài tác vụ | NOT RUN |
| S01 | Cài đặt: tìm mục, màn con, Back, nội dung dài | Tới đúng mục; không kẹt điều hướng hoặc che nút | NOT RUN |
| S02 | Theme/ngôn ngữ/giao diện, đóng/mở lại app | Cấu hình giữ đúng, chữ không tràn, không tạo state riêng | NOT RUN |
| S03 | Kết nối: chưa có/có nhiều, kiểm tra lỗi, hủy chỉnh sửa | Thông báo đúng; không làm lộ secret hoặc đổi kết nối ngoài ý muốn | NOT RUN |
| S04 | Cử chỉ/voice/widget: bật/tắt, từ chối quyền, OS language | Điều khiển và nhãn đúng; phân biệt phần do OS quyết định | NOT RUN |
| S05 | Nâng cao/AI: không có runtime/model, tài nguyên thiếu/lỗi | Trạng thái khả dụng đúng thực tế, không báo đã sẵn sàng giả | NOT RUN |
| S06 | Backup fixture: xuất, nhập hợp lệ, sai schema, hủy, lỗi ghi | Nhập lỗi không mất cấu hình cũ; thông báo đúng | NOT RUN |
| X01 | Màn hẹp, font 1.3x/2x: chat, form, chi tiết, settings | Không chồng/cắt chữ quan trọng hoặc che CTA; nội dung cuộn được | NOT RUN |
| X02 | Light/dark × vi/en cho các luồng đã sửa | Text/icon/trạng thái dễ phân biệt, nhãn đủ nghĩa | NOT RUN |
| X03 | Cuộn danh sách dài; mở/đóng modal, chuyển tab lặp lại | Không kẹt, nháy bất thường hoặc thao tác lặp; kèm video | NOT RUN |
| X04 | TalkBack/focus modal/Back/reduce motion nếu hỗ trợ | Focus và đường thoát hợp lý; tôn trọng cấu hình đã có | NOT RUN |
| X05 | Background/foreground khi nhập/ghi âm/đang chờ kết quả | Không mất nháp hoặc áp kết quả từ phiên cũ; tài nguyên được giải phóng | NOT RUN |

Không cần chạy tích Descartes mọi biến thể của mọi ca. QA ghi bộ cấu hình đã
chọn: luồng chính sáng/tối và vi/en; form/chat/CTA thêm màn hẹp/chữ lớn; media,
permission, widget kiểm trên OS có hỗ trợ. Mọi tổ hợp chưa kiểm phải được nêu rõ.

Mẫu ghi kết quả chi tiết cho mỗi ca/ca con trong `QA_REPORT.md`:

```text
ID / biến thể:
Phiên bản code (SHA hoặc working tree):
Thiết bị / OS / debug-release / kích thước / font / theme / ngôn ngữ:
Tiền điều kiện và dữ liệu thử:
Bước thực hiện:
Kết quả mong đợi / thực tế:
PASS / FAIL / BLOCKED / NOT RUN:
Test tự động / mức giả lập / khoảng trống:
Ảnh-video-log / bug ID / kết quả kiểm lại:
```
