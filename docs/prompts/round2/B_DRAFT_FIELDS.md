# Prompt: Bản nháp hiện trường thừa và nhãn viết thường

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút hay tính năng.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng (Make, n8n, Gateway).
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm.

## File
- `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/` (mọi file trong thư mục)
- test mới trong `app/__tests__/`. Không sửa file i18n.

## Lỗi
1. Bản nháp "Ghi nợ, cho vay" có dòng/chip "Nơi bán", "Danh mục" dù mẫu không có hai trường này. Nguyên nhân: `isExpense` bật chỉ vì có số tiền.
2. Cùng nguyên nhân (đọc từ code, hãy xác nhận): sau khi hoàn tất, mẫu không phải chi tiêu có thể hỏi "đặt lịch nhắc chia tiền".
3. Nhãn trường từ `chat/templateFields.json` viết thường ("tiêu đề", "tóm tắt", "ngày", "danh sách món", "người nợ hoặc cho nợ"), lệch với "Nơi bán", "Danh mục".

## Yêu cầu
- Khi mẫu có form riêng thì chỉ hiện Nơi bán/Danh mục nếu form có trường tương ứng, hoặc người dùng đã nhập giá trị. Hóa đơn/chi tiêu giữ nguyên. Số tiền vẫn hiện như cũ.
- Lời hỏi chia tiền chỉ cho chi tiêu / chia hóa đơn.
- Viết hoa chữ đầu mọi nhãn `vi` và `en` trong JSON. Không đổi `key`, `type`, `options`.

## Test
Ghi nợ có số tiền: không có Nơi bán/Danh mục, không hỏi chia tiền. Chi tiêu: vẫn đủ. Nhãn đầu chữ hoa. Giá trị người dùng đã nhập không bị ẩn.
