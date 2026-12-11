# Prompt: làm gọn tab "Trên máy" và "Hồ sơ" ở màn Hoạt động

Bản vẽ: https://claude.ai/artifact/2d4TJsqjMiiDuPQX15QCaz, trang "Modal thêm nội dung", khung "Hoạt động: Trên máy và Hồ sơ". Dữ liệu trong khung "Hồ sơ, có mục" chỉ là ví dụ.

---

## Bối cảnh
Repo EveSense, app trong `app/`. Đọc `AGENTS.md` trước. Cây làm việc có thay đổi chưa commit: không reset, không checkout đè, không commit hay push.

## File
- `app/src/screens/Activity/components/LocalQueuePanel/` (`LocalQueuePanel.tsx`, `styles.ts`)
- `app/src/screens/EveSenseHome/components/EvidenceArchivePanel/` (`EvidenceArchivePanel.tsx`, `styles.ts`)

Chỉ sửa trong hai thư mục này, cộng i18n và tài liệu.

## Quy tắc chung: ít khung, ít viên thuốc
- Hành động phụ là chữ liên kết (`TextLinkButton` trong `EveSenseShared`), không bọc khung, không nền; vùng chạm vẫn cao 44.
- Nút đặc chỉ dành cho hành động chính của một màn hay một modal. Hai tab này không có nút đặc nào.
- Bộ lọc là chữ, mục đang chọn đậm hơn. Thanh chuyển tab là chữ có gạch chân (chỉ đổi qua prop/style ở màn này; nếu `AppSegmentedControl` không hỗ trợ thì giữ nguyên và báo lại, không sửa core).
- Thẻ bo 16, biểu tượng bo 10.

## Tab "Trên máy"
1. Bỏ thẻ lớn chứa "5 mục chưa gửi". Thay bằng một hàng: chữ nhỏ bên trái, liên kết "Gửi tất cả" bên phải. Khi chưa có kết nối cloud thì liên kết là "Thêm kết nối", gợi ý và thông báo nằm ngay dưới hàng.
2. Bộ lọc là một hàng chữ (cao 32, thêm `hitSlop`), cuộn ngang nếu dài.
3. Mỗi dòng: biểu tượng 36, tiêu đề một dòng có dấu …, dòng phụ "Loại · giờ ngày". Bỏ huy hiệu loại bên phải (chuyển vào dòng phụ). Dòng gửi lỗi: biểu tượng và phần chữ lỗi dùng màu lỗi của theme, nói rõ số lần thử. "Đã lưu tại máy · chưa gửi Cloud" không lặp lại ở từng dòng. Các trạng thái khác (đang gửi, đã hẹn giờ, chờ Wi‑Fi, tự thử lại) và nhắc việc vẫn hiện.

## Tab "Hồ sơ"
1. Bỏ biểu tượng lớn, tiêu đề "Kho hội thoại & minh chứng" và câu giới thiệu (tab đã nói "Hồ sơ"). Nút tìm kiếm nội bộ, khi cần, đặt cùng hàng với số lượng.
2. Trống: biểu tượng 64, "Chưa có hồ sơ", một câu "Hội thoại, ảnh và tệp bạn xác nhận lưu sẽ nằm ở đây.", liên kết "Chọn mẫu lưu hồ sơ →", liên kết nhỏ "Về kho lưu trữ".
3. Có mục: mỗi hồ sơ một dòng cao tối thiểu 68 gồm tiêu đề, "ngày giờ · dung lượng · số tệp", trạng thái chữ nhỏ, mũi tên. Chạm dòng để mở; nút Đóng và Xóa (có hỏi lại) nằm trong phần mở rộng.

## Ràng buộc
- Không bỏ tính năng nào: gửi lại, lọc, tìm kiếm, mở, chia sẻ, mở Drive, xóa, xem thêm, thu gọn.
- Giữ mọi `testID` (`local-queue-bar`, `resend-all-local`, `queue-add-connection`, `queue-filter-*`, `local-event-*`, `device-empty`, `evidence-archive-panel`, `archive-*`, `open-archive-*`, `remove-archive-*`, `confirm-remove-archive-*`, `cancel-remove-archive-*`). Nếu `remove-archive-*` chuyển vào phần mở rộng thì test thêm bước mở, không xóa assertion.
- Không sửa `src/components/common/`. Không style inline, dùng token và theme, đúng ở chế độ tối và các bảng màu khác.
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

Chụp trên máy ảo: tab Trên máy có mục lỗi, tab Hồ sơ trống và có mục, sáng và tối. Báo rõ phần nào chưa kiểm.
