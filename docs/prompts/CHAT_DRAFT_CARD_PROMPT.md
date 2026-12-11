# Prompt cho agent thứ hai: làm gọn thẻ "Bản nháp"

Bản vẽ: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Modal thêm nội dung", khung "Thẻ bản nháp gọn".
Agent không mở được link thì làm theo mô tả dưới đây.

---

## Bối cảnh
Repo EveSense, app React Native trong `app/`. Đọc `AGENTS.md` trước. Cây làm việc có thay đổi chưa commit, và **một agent khác đang làm `docs/prompts/CHAT_MODAL_PROMPT.md` cùng lúc**. Không reset, không checkout đè, không format lại cả file, không commit hay push.

## Phạm vi được sửa
Thư mục `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/`:
- `chat/DraftCard.tsx`
- file mới `chat/draftCardStyles.ts` (đặt style ở đây, **không sửa `chat/styles.ts`**)
- `MultimodalDialogueSheet.tsx`: chỉ khối JSX `showDraft && !confirming && <DraftCard …>`

File dùng chung (`vi.json`, `en.json`, `MultimodalDialogueSheet.tsx`): đọc lại ngay trước khi sửa, sửa đúng đoạn cần.
Không đụng `AttachPanel.tsx`, `parts.tsx`, `src/components/common/`.

## Thiết kế
Thẻ: nền theo theme, viền mảnh trung tính (bỏ viền hồng đậm), bo 24, đổ bóng nhẹ.

1. Đầu thẻ: tiêu đề "Bản nháp" (giữ các tiêu đề trạng thái "đã gửi", "đang chờ trả lời"). Bên phải là chip "Loại" hiện giá trị, ví dụ "Tự động ▾", bấm vào làm đúng việc của dòng "Loại" hiện nay. Bỏ chữ "BẢN NHÁP · CHƯA GỬI" in hoa và dòng "chạm để sửa".
2. Các dòng còn lại (số tiền, nơi bán…): chỉ hiện dòng đã có giá trị, cao tối thiểu 44.
3. Nơi nhận: một dòng chữ nhỏ có biểu tượng khóa, "Gửi đến Make.com Webhook ▾", bấm để đổi. Chế độ trên máy: "Chỉ lưu trên máy, không gửi đi". Dòng này thay cho cả ô chọn nơi nhận lẫn đoạn chữ riêng tư bên dưới.
4. Hàng nút: "Gửi" rộng hết phần còn lại (cao 48), cạnh nó là nút tròn 48 có biểu tượng "⋯" cho "Cách gửi khác".

Các dòng phụ (đích lưu hồ sơ, thiếu thông tin, gợi ý che dữ liệu nhạy cảm, nút "Chỉ lưu") giữ nguyên điều kiện, đặt giữa phần 2 và phần 3.

## Ràng buộc
- Không bỏ tính năng nào. Trường chưa có giá trị mà trước đây bấm vào dòng để thêm thì vẫn phải thêm được (qua nút ＋ hoặc một nút "Thêm số tiền" gọn). Nêu rõ trong báo cáo bạn chọn cách nào.
- Giữ `testID`: `draft-card`, `draft-field-*`, `draft-destination`, `confirm-capture`, `send-menu`, `send-masked-hint`, `save-capture-archive`, `capture-archive-target`.
- Giữ nguyên `disabled`, `loading` và nhãn nút theo trạng thái.
- Không style inline, dùng token `@/constants` và theme, đúng ở chế độ tối.
- Chữ mới có cả `vi.json` và `en.json`.
- Test cần đổi cách tìm thì sửa, không xóa assertion.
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

Nếu lỗi nằm ở file của agent kia thì báo lại, không tự sửa. Chụp thẻ trên máy ảo ở chế độ sáng và tối.
