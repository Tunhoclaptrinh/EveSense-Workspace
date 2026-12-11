# Prompt: giữ số tiền đọc từ ảnh khi sang bản nháp

---

## Bối cảnh
Repo EveSense, app trong `app/`. Đọc `AGENTS.md` trước. Tạo nhánh ngắn từ `main` trong `app/`. Không commit, không push.

## Lỗi (đã tái hiện trên máy ảo)
1. Chọn tác vụ "Hóa đơn / chi tiêu", gửi ảnh hóa đơn có "TỔNG CỘNG: 45.000 đ".
2. Thẻ "Mình hiểu đây là" hiện đúng "Số tiền 45.000 đ".
3. Bấm "Thêm chi tiết": bản nháp không có số tiền, chỉ còn nút "+ Số tiền".

Bấm "Đúng, lưu trên máy" cũng không đưa số này vào bản ghi, vì kết quả OCR (`reading`) chỉ dùng để hiển thị, không bao giờ vào `fields`.

## File
- `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/MultimodalDialogueSheet.tsx`: `reading`, `setFields`, `updateStandardField`, `mergeCaptureFields`.
- `app/src/services/evesense/workflowFields.ts`: chỉ đọc để hiểu `standardFieldKey` (`total` và `amount` là một).

## Yêu cầu
- Khi OCR ra số tiền mà người dùng chưa nhập gì, điền vào `fields.amount` (và trường `amount`/`total` của mẫu nếu có), để bản nháp, bản lưu trên máy và nội dung gửi đi đều có.
- Không ghi đè số người dùng đã gõ hoặc đã xóa trống.
- Số điền tự động chưa coi là người dùng sửa (`edited` không bật), để kết quả workflow trả về ở trạng thái `completed` vẫn thay được.
- Bỏ ảnh hoặc đổi ảnh khác thì xóa số điền tự động của ảnh cũ, không xóa số người dùng gõ.
- Đổi tác vụ trên thẻ xác nhận không được làm mất số (hiện `fields` bị đặt lại khi `selectedTask` đổi).
- OCR đọc xong sau khi đã đổi ảnh hoặc đã gửi thì bỏ qua.

## Test cần thêm (`app/__tests__/`)
Giả lập `recognizeText`, rồi kiểm:
1. Gửi ảnh, bấm "Thêm chi tiết": có `draft-field-amount` với 45.000 đ.
2. Xác nhận luôn: nội dung gửi có `amount` 45000.
3. Gõ số khác trước khi OCR xong: giữ số đã gõ.
4. Bỏ ảnh: số tự điền biến mất.
5. Đổi tác vụ: số vẫn còn.

## Ràng buộc
Không sửa `src/components/common/`, không style inline, không bỏ tính năng. Ghi một mục ngắn vào `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md`.

## Nghiệm thu
Trong `app/`:

```bash
npx tsc --noEmit
```
```bash
npm run lint
```
```bash
npm test -- --maxWorkers=2
```

Chạy lại ba bước tái hiện trên máy ảo và chụp màn hình. Không bấm gửi tới webhook thật.
