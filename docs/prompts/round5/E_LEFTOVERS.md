# E: dọn các chỗ còn sót (Vừa/Thấp)

Đọc `AGENTS.md`, `docs/prompts/round3/RUNBOOK_2_AGENTS.md`. Không sửa `src/components/common/` hay component core; không inline style; không bỏ nút/tính năng. Làm lần lượt, mỗi mục nhỏ; cái nào cần sửa file ngoài phạm vi màn thì dừng và báo.

1. **Khóa thừa:** `evesense.details.statVersion` không còn dùng sau khi bỏ ô "Phiên bản v1": xóa ở vi+en (Edit nhỏ) sau khi `grep` chắc không còn nơi dùng.
2. **Chi tiết hồ sơ:** màn chi tiết bản ghi (Hoạt động → Hồ sơ → mở bản ghi) đang hiện mã sự kiện dài. Rút gọn (8 ký tự đầu, giữ nút sao chép nếu đã có) hoặc ẩn dưới "Chi tiết kỹ thuật". Tìm bằng `grep -rn "eventId" src/screens/Activity src/screens/EveSenseHome/components/EvidenceArchivePanel`.
3. **Thư viện mẫu:** nhãn "Tự động hóa" lặp ở gần mọi thẻ: thay bằng nhãn nhóm hữu ích (Chi tiêu, Kiểm kê, Lịch hẹn…) nếu dữ liệu nhóm đã có trong catalog; mẫu không có nhóm thì không hiện nhãn. Không sửa catalog. File: `src/screens/TemplateLibrary/**`.
4. **Chat trống:** "Làm lại như lần trước" hiện câu thô đã gõ; kèm tên tác vụ ở trước (ví dụ "Chi tiêu · ăn trưa 90k"). File: nơi render chip này trong `MultimodalDialogueSheet/` (đọc lại file ngay trước khi sửa).
5. **Trạng thái sau gửi:** kiểm app có cập nhật dòng "Đã gửi" thành "Đã hoàn tất" khi Hoạt động chuyển hoàn tất không; nếu chưa và sửa trong phạm vi màn được thì sửa, không thì ghi vào báo cáo.

Mỗi mục có test (hoặc ghi rõ vì sao chưa). Xong khi tsc, lint (0 warning), toàn bộ test qua. Cập nhật SKILL.md/CONVENTIONS.md/README.md. Báo cáo: file, test, mục nào dừng và vì sao.
