# Màn chat đa năng: tính năng và luồng cần học từ thiết kế

Ngày 12/12. Chỉ xét tính năng và luồng, không xét kiểu dáng. Đối chiếu với code trong `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/` và `app/src/services/evesense/`. Hạn đóng băng code: 17/12.

**Cách hiểu số thứ tự:** theo thứ tự các khung trên trang "Màn chat đa năng" (1=ChatEmpty, 2=ChatDraft, 3=ChatPlus, 4=ChatRecord, 5=ChatSent, 6=ChatDark, 7=ChatSlash, 8=ChatField, 9=ChatPhoto, 10=ChatMenu, 11=ChatSendMenu). Khớp với đúng tên người dùng đưa.

**Kết luận chung:** gần như toàn bộ 7 khung này đã có trong app. Điều đáng học chỉ còn hai chỗ lệch về hành vi, nêu ở cuối. Mức ưu tiên dưới đây chỉ ghi cho phần còn thiếu.

| # | Khung | Nhằm tính năng / luồng gì | App đã có chưa (file) | Thiếu và ưu tiên |
|---|---|---|---|---|
| 2 | ChatDraft | Gom nhiều nội dung (chữ, ảnh, ghi âm) thành một bản nháp. Thẻ nháp hiện các trường đọc được (loại, số tiền, nơi bán), chạm để sửa. Dải nút: Gửi, Đặt nhắc, Chia khoản, Lưu hồ sơ, thêm trường. | Có. `chat/DraftCard.tsx`; nút "Đặt nhắc", "Chia khoản", "Lưu hồ sơ" (đặt tên `keepArchive`), "Thêm trường" ở `MultimodalDialogueSheet.tsx` quanh dòng 1513. | Không thiếu. "Đặt nhắc" lệch hành vi, xem mục A. |
| 4 | ChatRecord | Giữ mic để ghi. Thả để thêm vào bản nháp, kéo trái để bỏ, vuốt lên để rảnh tay. | Có đủ ba cử chỉ. `chat/MicButton.tsx`: giữ để ghi, vuốt lên khoá (`onLock`), kéo trái quá 70px thì huỷ (`onHoldCancel`). Chạm một lần thì đọc chính tả. | Không thiếu. |
| 5 | ChatSent | Sau khi gửi: tóm tắt "Đã ghi 45.000 đ vào chi tiêu", Nghe đọc, Sao chép, hỏi "nhắc chia tiền với nhóm không?" kèm "Nhắc tối nay / Không cần", Xem trong Hoạt động, Ghi chép mới. | Có. Câu hỏi nhắc chia tiền là `splitReminder` (khối `completed && isExpense`, dòng ~1291). Có Nghe đọc, Sao chép, Xem trong Hoạt động, Ghi chép mới (`evesense.chat.listen/copy/openActivity/newCapture`). | Dòng "Đã hoàn tất · Make.com · 06:11" trong thiết kế là trạng thái sau khi máy chủ xác nhận. App hiện thông báo "Đã gửi lên {đích}". Chưa kiểm xem app có cập nhật lại khi Hoạt động chuyển sang hoàn tất. Ưu tiên Thấp. |
| 7 | ChatSlash | Gõ `/` để chọn mẫu: `/chi /cat /lich /nhatky /hoso /suco`. | Có đúng 6 lệnh. `services/evesense/captureText.ts` (`SLASH_COMMANDS`), `chat/SlashMenu.tsx`. | Không thiếu. |
| 8 | ChatField | Sửa một trường ngay trong chat. Với số tiền: bàn phím số có phím 000, gợi ý "Đọc từ ảnh" và "Hay dùng", chọn nhóm (Ăn uống, Đi lại…). | Có. `chat/FieldPanel.tsx`: bàn phím có `000`, chip "Đọc được: {giá trị}", `frequent`, chọn nhóm (`onCategory`), chia khoản (`onSplit`, làm tròn lên 1.000 đ). | Không thiếu. |
| 9 | ChatPhoto | Sửa ảnh trước khi dùng: Cắt, Xoay, Che, Đọc chữ, Vẽ. Hiện dòng "Đọc được: 45.000 đ · Cà phê Nhà Gió". | Có công cụ Cắt, Che, Vẽ, Xoay, và nút đọc chữ (`chat/PhotoEditor.tsx`, biểu tượng `ScanText`). Dòng tóm tắt "Đọc được" kèm tên nơi bán chưa kiểm chứng. | Có thể chỉ hiện số tiền, không hiện nơi bán. Chưa kiểm. Ưu tiên Thấp. |
| 11 | ChatSendMenu | Chọn cách gửi: Gửi ngay, Hẹn giờ, Gửi khi có Wi-Fi, Gửi nhiều nơi, Chỉ lưu trên máy, Gửi bản đã che thông tin. | Có đủ 6 lựa chọn. `chat/SendPanel.tsx`. Gửi theo Wi-Fi được kiểm tra thật ở `services/evesense/queueSync.ts` (`isUnmeteredNetwork`). Che thông tin có ở `onMasked`. | Hai lệch về hành vi, xem mục B và C. |

## Chỗ lệch về hành vi

| Mục | Mô tả | Ưu tiên |
|---|---|---|
| A. Nhắc | Thiết kế vẽ "Nhắc tối nay" như một chạm là đặt xong. App hiện (`remind()`, dòng ~659) chỉ mở ứng dụng lịch của máy với một sự kiện soạn sẵn, người dùng tự bấm lưu. Nếu máy không có ứng dụng lịch thì báo "Máy chưa có ứng dụng lịch" và không đặt được. Chưa thấy lập thông báo nhắc trong chính app ở luồng chat. Phần Hoạt động có `ReminderSection` và `UpcomingReminders` cho mục trên máy, nên có thể tận dụng. Chưa kiểm xem phần đó đã gắn với nút trong chat chưa. | Vừa. Đề xuất: nút "Nhắc tối nay" tạo thẳng một nhắc 20:00 trong `ReminderSection`, lịch hệ thống chỉ là phương án phụ. Có thể xong trước 17/12 nếu `ReminderSection` đã có hàm tạo nhắc. Nếu phải làm thông báo nền mới thì để sau đợt đóng băng. |
| B. Hẹn giờ gửi | Thiết kế ghi "Tối nay 20:00 · đổi", gợi ý người dùng đổi giờ tự do. App chỉ có 3 mốc cố định (`inOneHour`, `tonight`, `morning`) và câu "ứng dụng phải đang mở" (`appMustRun`). Không có chọn giờ tuỳ ý và không gửi khi app đã đóng. | Thấp. Gửi nền cần việc nền của hệ điều hành, không kịp trước 17/12. Nên sửa thiết kế hoặc chú thích để khớp app. |
| C. Gửi khi có Wi-Fi | Đã làm thật, nhưng cũng chỉ chạy khi app mở. | Thấp, cùng lý do với B. |

## Thiết kế có khớp hành vi thật của app không (2, 4, 5)

| Khung | Khớp? |
|---|---|
| 2 ChatDraft | Khớp về chức năng. Lệch ở nút "Đặt nhắc" như mục A (thiết kế ngầm hiểu đặt xong, app mở lịch). |
| 4 ChatRecord | Khớp. Ba cử chỉ trùng với code, kể cả ngưỡng kéo trái. |
| 5 ChatSent | Khớp phần lớn. Chỉ khác là dòng "Đã hoàn tất · 06:11" của thiết kế, app chưa chắc cập nhật theo kết quả từ máy chủ (chưa kiểm). |

## Chưa kiểm
- Chưa chạy app thật, chỉ đọc code và chuỗi i18n.
- Chưa kiểm dòng "Đọc được" kèm nơi bán ở ảnh (khung 9), và việc cập nhật trạng thái "Đã hoàn tất" ở khung 5.
- Chưa kiểm nút "Nhắc tối nay" có gắn được vào `ReminderSection` hay không.
