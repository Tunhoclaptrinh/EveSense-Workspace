# Prompt: làm lại hộp "Bỏ bản nháp chưa gửi?"

Bản vẽ: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Modal thêm nội dung", khung "Hỏi khi đóng bản nháp".

---

## Bối cảnh
Repo EveSense, app trong `app/`. Đọc `AGENTS.md` trước. Cây làm việc có thay đổi chưa commit: không reset, không checkout đè, không commit hay push. Làm sau khi xong việc đang dở.

## Việc cần làm
Khối `closeConfirmation` (`testID="discard-draft-notice"`) trong `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/MultimodalDialogueSheet.tsx` đang là một thẻ viền hồng nằm trên ô nhập, ba nút chen một hàng. Đổi thành hộp thoại giữa màn hình, cùng kiểu với các modal trong `CHAT_MODAL_PROMPT.md`. Tách ra file mới `chat/DiscardDialog.tsx` và `chat/discardDialogStyles.ts`.

## Thiết kế
Nền mờ phủ cả màn chat. Thẻ rộng tối đa 326, bo 28, nội dung canh giữa: biểu tượng tài liệu trong vòng tròn 56, tiêu đề, một câu mô tả, rồi các nút xếp dọc, mỗi nút rộng hết thẻ và cao 48.

Trường hợp thường:
- Tiêu đề "Lưu bản nháp?"
- Mô tả "Bạn chưa gửi nội dung này. Lưu lại để viết tiếp sau."
- "Lưu nháp" (nút chính), "Tiếp tục sửa" (viền), "Bỏ bản nháp" (chữ màu cảnh báo).

Đang ghi âm (`media.audioBusy`):
- Tiêu đề "Đang ghi âm"
- Mô tả "Đóng bây giờ sẽ mất đoạn đang ghi."
- "Tiếp tục ghi" (nút chính), "Dừng và bỏ" (chữ màu cảnh báo).

Khi không có chữ lẫn ảnh thì không lưu nháp được: ẩn "Lưu nháp", "Tiếp tục sửa" thành nút chính, và mô tả không được hứa là lưu được.

## Ràng buộc
- Giữ `testID`: `discard-draft-notice`, `keep-capture-draft`, `save-capture-draft`, `discard-capture-draft`.
- Giữ nguyên hành vi, kể cả `disabled` khi `isTransmitting` và thông báo lỗi khi lưu nháp thất bại.
- Chạm nền mờ hoặc nút Back của Android = tiếp tục sửa, không bao giờ bỏ nháp.
- Giữ thuộc tính trợ năng (`accessibilityRole="alert"`, `accessibilityLiveRegion`).
- Không sửa `src/components/common/`. Không style inline, dùng token và theme, đúng ở chế độ tối.
- Chữ mới có cả `vi.json` và `en.json`.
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

Chụp hai trường hợp trên máy ảo, sáng và tối. Báo rõ phần nào chưa kiểm.
