# Prompt: Trang chủ báo sai "Chưa có nơi nhận"

---

## Quy tắc chung (đọc trước)
- Đọc `app/AGENTS.md` / `AGENTS.md`. Không sửa `src/components/common/` hay component core. Không inline style, dùng token. Không bỏ nút hay tính năng.
- Các agent khác chạy song song trong cùng thư mục: KHÔNG tạo/đổi nhánh, không commit, không push, không stash/reset. Chỉ sửa đúng file được liệt kê; cần file khác thì dừng và báo.
- Không sửa `SKILL.md`, `CONVENTIONS.md`, `README.md`. Cuối báo cáo viết 1-3 dòng ghi chú tài liệu để người review thêm vào.
- Không gửi gì ra mạng (Make, n8n, Gateway).
- Xong khi `npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=2` qua. Lỗi nằm ở file agent khác đang sửa dở thì báo, đừng sửa.
- Báo cáo: file đã sửa, test đã thêm, phần chưa kiểm.

## File
- `app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx`
- một file test mới trong `app/__tests__/`

## Lỗi
Mở một tác vụ đã lưu không có `connectionId` (ví dụ "Nhật ký hội thoại", lưu trên máy), đóng chat: trang chủ đổi thành "Chưa kết nối đám mây" / "Chưa có nơi nhận" dù kết nối Make vẫn còn.

## Nguyên nhân (đọc từ code, hãy xác nhận bằng test trước khi sửa)
`boundConnection`: khi `selectedTask` là tác vụ đã lưu thì trả `connections.find(id === selectedTask.connectionId)`. `selectedTask` còn giữ sau khi đóng chat, nên `needsConnection` thành true.

## Yêu cầu
- Banner và nhãn nơi nhận ở trang chủ phản ánh cấu hình chung khi chat đã đóng.
- Trong chat, tác vụ lưu trên máy vẫn lưu trên máy: tuyệt đối không để nó rơi sang kết nối mặc định.
- Hàng đợi, gửi lại, payload không đổi.

## Test
Mở rồi đóng tác vụ lưu máy khi có kết nối Make: banner không báo thiếu nơi nhận. Trong chat tác vụ đó: nơi nhận vẫn là thiết bị, không có request mạng. Không có kết nối nào: vẫn báo như cũ.
