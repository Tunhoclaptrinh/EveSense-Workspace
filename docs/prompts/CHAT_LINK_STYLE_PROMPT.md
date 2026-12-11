# Prompt: giảm viên thuốc và khung trong chat

Bản vẽ: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Modal thêm nội dung". Bản vẽ đã được cập nhật theo quy tắc dưới đây và thay cho kích thước, bo góc ghi trong các prompt chat trước.

Chạy **sau khi** các việc trong `CHAT_MODAL_PROMPT.md`, `CHAT_DRAFT_CARD_PROMPT.md`, `CHAT_DISCARD_DIALOG_PROMPT.md` đã xong. Việc nào chưa làm thì làm luôn theo quy tắc này.

---

## Bối cảnh
Repo EveSense, app trong `app/`. Đọc `AGENTS.md` trước. Cây làm việc có thay đổi chưa commit: không reset, không checkout đè, không commit hay push.

## Quy tắc
- Mỗi màn hoặc modal có tối đa **một** nút đặc, cho hành động chính; bo 12.
- Hành động phụ là chữ liên kết (`TextLinkButton` trong `EveSenseShared`): không nền, không viền; vùng chạm vẫn cao 44.
- Lựa chọn một trong nhiều là chữ, mục đang chọn đậm và màu chủ đạo, không phải chip nền.
- Thẻ và modal bo 16.

## Áp vào
- Modal "Thêm vào lần ghi này": ba ô Chụp ảnh, Ảnh, Tệp chỉ còn biểu tượng và chữ (cao 72), không nền. Loại ghi chép trong lớp "Khác" là hàng chữ.
- Thẻ "Bản nháp": "Loại" là liên kết "Tự động ▾"; nút "⋯" không viền; chỉ "Gửi" là nút đặc.
- Hộp "Lưu bản nháp?": chỉ "Lưu nháp" là nút đặc; "Tiếp tục sửa" và "Bỏ bản nháp" là chữ.
- Thẻ xác nhận ảnh (`chat/ConfirmCard.tsx`): chỉ "Đúng, gửi" là nút đặc; chọn người gửi và đổi tác vụ là hàng chữ.

## Ràng buộc
- Chỉ đổi hình thức: không bỏ tính năng, giữ mọi `testID`, `disabled`, `selected` và thuộc tính trợ năng.
- Chỉ sửa trong `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/`. Không sửa `src/components/common/`. Không style inline, dùng token và theme.
- Ghi một mục ngắn vào `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md`.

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

Chụp từng phần trên máy ảo, sáng và tối. Báo rõ phần nào chưa kiểm.
