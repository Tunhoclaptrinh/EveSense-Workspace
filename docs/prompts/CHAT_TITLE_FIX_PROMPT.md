# Prompt: tiêu đề chat hiện "Ghi chép mới" thay vì tên tác vụ

---

Sửa một lỗi hiển thị trong `app/` (React Native). Tạo nhánh `fix/chat-title` từ `main` trong `app/`.

## Lỗi

Chọn tác vụ "Ghi nợ, cho vay" (mở từ trang chủ, hoặc bấm "Đổi tác vụ" trên thẻ xác nhận ảnh) thì tiêu đề màn chat là "Ghi chép mới", trong khi thẻ bên dưới vẫn ghi "Ghi nợ, cho vay".

## Nguyên nhân

Trong `src/screens/EveSenseHome/components/MultimodalDialogueSheet/MultimodalDialogueSheet.tsx`:

```ts
const title = archive?.enabled ? selectedTask!.name : inferredIntent === 'auto' ? t('evesense.chat.newTitle') : activeProfileLabel;
```

`EveSenseHomeScreen` (`openSavedTask`, `pickTask`) gán profile `auto` cho mọi template không thuộc nhóm chi tiêu, kho, lịch, sự cố. Vì vậy tác vụ đã cài vẫn bị coi là ghi chép chưa chọn loại.

## Yêu cầu

1. Nếu `selectedTask` là tác vụ đã cài (có trong `installed`, so theo `name` như biến `confirming` đang làm) thì tiêu đề là `selectedTask.name`.
2. Dòng "loại" trong bản nháp (field `id: 'type'`, đang dùng `activeProfileLabel`) hiện cùng tên với tiêu đề trong trường hợp đó.
3. Các trường hợp khác giữ nguyên: archive bật dùng tên tác vụ; mở "Tự động" chưa chọn tác vụ vẫn là "Ghi chép mới"; ghi nhanh không phải tác vụ đã cài vẫn dùng nhãn profile.
4. Không đổi cách chọn profile, nơi gửi hay payload.

## Ràng buộc

- Không sửa `src/components/common/` hay các component core khác.
- Không inline style. Không thêm dependency.
- Không bỏ nút hay tính năng nào.

## Test (thêm vào `__tests__/`)

- Mở tác vụ ghi nợ đã cài: tiêu đề là tên tác vụ.
- Đổi từ hóa đơn sang ghi nợ trên thẻ xác nhận ảnh: tiêu đề đổi theo, ảnh và số tiền vẫn giữ.
- Người dùng đặt tên riêng cho tác vụ: tiêu đề hiện đúng tên đó.
- Mở "Tự động": tiêu đề vẫn là "Ghi chép mới".

Nếu test cũ đang mong tiêu đề khác, nêu rõ test nào và lý do trước khi sửa.

## Xong khi

`npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` đều qua. Cập nhật `.agents/skills/react-native-base/SKILL.md`, `docs/CONVENTIONS.md`, `README.md`. Không commit, không push.
