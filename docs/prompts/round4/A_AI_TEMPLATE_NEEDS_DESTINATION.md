# Việc 1 (Cao, nhỏ): mẫu AI không có đích thì không được coi như đã gửi

Đọc `AGENTS.md`, `docs/prompts/round3/RUNBOOK_2_AGENTS.md` (xếp hàng lệnh nặng bằng flock, không bật emulator/Metro, không commit/push/đổi nhánh). Không sửa `src/components/common/` hay component core; không inline style; không bỏ nút/tính năng đang chạy. Chỉ sửa các file được liệt kê. Nguồn: `docs/ui-ux/FLOW_AUDIT.md`. Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=1` qua; thêm test mới; cập nhật `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md`; i18n vi+en chỉ Edit nhỏ. Báo cáo: file đã sửa, test, phần chưa kiểm bằng mắt.

## Vấn đề
Mẫu AI (cần Make/n8n/Gateway để đọc ảnh/chữ) lưu được khi chưa có đích, chỉ cảnh báo (`app/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx` ~dòng 293). Ở chế độ Hybrid, khi gửi thì lưu trên máy và báo "đã lưu trên máy" như thể thành công (`services/evesense/dispatcher.ts` ~285).

## Làm
1. Trong `QuickTaskEditorScreen.tsx`: với mẫu cần AI/đích mà chưa chọn đích hoặc webhook trống, hiện lỗi rõ ở ô Đích/Webhook (chữ nhỏ màu lỗi), và nút "Lưu tác vụ" vẫn bấm được nhưng hỏi một câu xác nhận ngắn: "Tác vụ này chưa có nơi gửi. Dữ liệu chỉ lưu trên máy. Vẫn lưu?" (hai lựa chọn: Vẫn lưu / Thêm nơi gửi). Không chặn cứng vì người dùng có thể muốn lưu trước.
2. Trong chat (`MultimodalDialogueSheet`): khi tác vụ không có đích, thông báo sau gửi phải nói thật ("Đã lưu trên máy, chưa gửi đi vì tác vụ chưa có nơi gửi"), không dùng chữ "đã gửi". **Không sửa `dispatcher.ts`** (service, cần người dùng duyệt): chỉ đổi chữ hiển thị ở màn hình dựa trên kết quả dispatcher đã trả. Nếu không phân biệt được từ kết quả trả về thì dừng và báo.
3. Test: mẫu AI không đích hiện cảnh báo và hỏi xác nhận; có đích thì lưu thẳng; thông báo sau gửi đúng chữ.

## File
- `app/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx`, `styles.ts`
- chỗ hiển thị thông báo sau gửi trong `app/src/screens/EveSenseHome/components/MultimodalDialogueSheet/` (đọc lại file ngay trước khi sửa)
- file test mới
