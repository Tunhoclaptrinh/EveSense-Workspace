# Prompt cho Codex / Antigravity: chuyển bảng "Thêm nội dung" sang modal

Dán toàn bộ phần dưới cho agent. Bản vẽ: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Modal thêm nội dung".
Agent không mở được link thì làm theo phần mô tả bên dưới.

---

## Bối cảnh
Repo EveSense, app React Native trong `app/`. Đọc `AGENTS.md` trước. Trong cây làm việc đang có thay đổi **chưa commit**: giữ nguyên, không reset, không checkout đè, không commit hay push nếu chưa được bảo.

## Việc cần làm
Bảng trượt "Thêm nội dung" (nút ＋ trong chat) đang dồn khoảng 20 nút. Đổi thành modal nổi giữa màn hình, chia lớp.

File liên quan, trong `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/`:
- `chat/AttachPanel.tsx`: nội dung bảng.
- `chat/parts.tsx`: `Panel`, khung dùng chung của Send, Options, Field, History, Photo editor.
- `chat/styles.ts`: style.
- `MultimodalDialogueSheet.tsx`: truyền `actions`, `onAction`, `onTemplate`, và `children` gồm các chip loại ghi chép, nhắc, chia khoản, lưu hồ sơ, thêm trường.

## Thiết kế
Khung: nền mờ `rgba(43,27,42,0.4)`, chạm nền để đóng. Thẻ cách mép 20, bo 28, canh giữa theo chiều dọc, cao tối đa 85% màn hình, nội dung dài thì cuộn. Đầu thẻ có tiêu đề, nút đóng, và nút quay lại ở lớp con (44×44).

Lớp chính, "Thêm vào lần ghi này":
1. Ba ô lớn một hàng: Chụp ảnh, Ảnh, Tệp (cao 88, bo 20, nền hồng nhạt theo theme).
2. Các dòng (cao tối thiểu 52, có đường kẻ): Giọng nói ›, Quét chữ từ ảnh, Vị trí hiện tại, Dùng mẫu ›, Khác ›.

Lớp "Giọng nói": Ghi âm, Nói thành chữ, Rảnh tay.
Lớp "Dùng mẫu": toàn bộ `SLASH_COMMANDS`, mỗi mẫu một dòng.
Lớp "Khác": khi chưa có nội dung thì hiện chip loại ghi chép; khi đã có nội dung thì hiện Đặt nhắc, Chia khoản, Lưu hồ sơ, Thêm trường; cuối cùng là Data URI.

Khi đã có nội dung, đổi nhãn dòng "Khác" thành "Tùy chọn cho bản này".

`Panel` thêm kiểu modal giữa màn hình và dùng cho Attach, Send, Options, Field. History và Photo editor giữ toàn màn hình.

## Ràng buộc
- Không bỏ tính năng hay nút nào. Mọi hành động hiện có vẫn phải tới được.
- Giữ nguyên mọi `testID` (`pick-camera`, `pick-photos`, `pick-document`, `attach-record`, `dictate-speech`, `attach-hands-free`, `attach-scan`, `attach-location`, `advanced-attachment`, `attach-template-*`, `chat-intent-*`, `pill-*`, `attach-panel`). Test nào cần mở lớp con thì thêm bước bấm, không xóa assertion.
- Giữ logic `disabled` và các điều kiện `hasCaptureTools()`, `onHandsFree`.
- Không sửa `app/src/components/common/` và các component core. Làm cục bộ trong thư mục màn hình.
- Không style inline; dùng token trong `@/constants` và theme (phải đúng ở chế độ tối và các bảng màu khác, không gõ cứng màu hồng).
- Chữ mới đưa vào `src/i18n/locales/vi.json` và `en.json`.
- Nút Back của Android: đang ở lớp con thì về lớp chính, ở lớp chính thì đóng modal.
- Ghi thêm một mục ngắn vào `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md`.

## Nghiệm thu
Chạy trong `app/`, tất cả phải sạch:

```bash
npx tsc --noEmit
```
```bash
npm run lint
```
```bash
npm test -- --maxWorkers=2
```

Sau đó mở trên máy ảo, chụp bốn lớp modal ở chế độ sáng và lớp chính ở chế độ tối. Báo cáo rõ phần nào chưa kiểm.
