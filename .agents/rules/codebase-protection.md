# Quy Tắc Bảo Vệ Mã Nguồn & Chống Sửa Đổi Tùy Tiện (Codebase Protection & Anti-Drift Policy)

Áp dụng tuyệt đối cho toàn bộ AI Agent (Antigravity, Cursor, Claude, GPT, Copilot, v.v.) khi làm việc trên thư mục `app/` (React Native Mobile Application).

---

## 1. Nguyên Tắc Cốt Lõi: Cục Bộ Hóa Tối Đa (Local-First Scoping)

- **Chỉ sửa đúng nơi được yêu cầu:** Khi người dùng yêu cầu chỉnh sửa UI, sửa lỗi hoặc thêm tính năng ở màn hình X, Agent CHỈ ĐƯỢC PHÉP thao tác trong phạm vi thư mục của màn hình X (`src/screens/X/*`) và file styles tương ứng.
- **Tuyệt đối không "tiện tay" sửa lan sang các file khác:** Không tự ý refactor, định dạng lại code (format-all), đổi tên hàm, xóa comment, hoặc chỉnh sửa các màn hình hay module không liên quan.
- **Giữ Diffs Tối Giản & Trực Diện:** Mỗi thay đổi phải có mục đích rõ ràng, bám sát 100% câu lệnh của người dùng, không thêm bớt những thứ người dùng không yêu cầu.

---

## 2. Vùng Bất Khả Xâm Phạm (Sacred Core / Base Zones)

Các thư mục và file sau đây được xem là **Core Nền Tảng Dùng Chung Toàn Hệ Thống**:
- `src/components/common/*` (`AppHeader`, `AppButton`, `AppScreenLayout`, `ScreenWrapper`, `AppCard`, `AppText`, `AppInput`, `AppBottomNav`, `AppSearchBar`, `AppSegmentedControl`, v.v.)
- `src/navigation/*` (Cấu trúc điều hướng tổng thể, MainTabs, RootNavigator)
- `src/hooks/useAppStore.ts` (Store Zustand toàn cục)
- `src/constants/*` (Design tokens, Colors, Typography, Spacing, Radius)
- `android/` và `ios/` (Cấu hình native, Gradle, Pods, Manifest, Info.plist)
- `package.json` (Danh sách thư viện và dependencies)

⚠️ **LUẬT THÉP DÀNH CHO VÙNG CORE:**
1. **NGHIÊM CẤM TỰ Ý SỬA ĐỔI:** Agent TUYỆT ĐỐI KHÔNG ĐƯỢC TỰ Ý THAY ĐỔI, XÓA, HOẶC THÊM MÃ NGUỒN vào các vùng Core kể trên khi chưa có yêu cầu hoặc sự cho phép rõ ràng từ người dùng.
2. **Xử Lý Cục Bộ Là Ưu Tiên Số 1:** Mọi vấn đề về giao diện hoặc logic hiển thị phải được giải quyết bằng styling, composition, hoặc custom props ngay tại màn hình đó, không được chỉnh sửa Core để thỏa mãn một trường hợp cá biệt.
3. **Phải Giải Trình & Xin Phép Trước:** Nếu phát hiện một vấn đề kiến trúc ở Core hoặc một cải tiến thực sự cần thiết ở tầng Base, Agent **BẮT BUỘC PHẢI DỪNG LẠI, HỎI Ý KIẾN VÀ ĐƯỢC NGƯỜI DÙNG PHÊ DUYỆT RÕ RÀNG TRƯỚC** rồi mới được phép tiến hành.

---

## 3. Nghiêm Cấm Xóa Bỏ Tính Năng & Đơn Phương "Tối Giản Hóa"

- **Không tự ý bỏ nút, bỏ icon, bỏ prop:** Nghiêm cấm việc xóa bỏ các nút bấm (như nút quay lại, nút tìm kiếm), các icon, các trường dữ liệu hay hành vi đang chạy chỉ vì Agent tự suy diễn "trông gọn hơn" hay "không cần thiết".
- **Bảo toàn tính toàn vẹn của mã:** Giữ nguyên các chú thích kỹ thuật, logic xử lý lỗi (error handling), fallbacks và các hàm tiện ích đang có.

---

## 4. Nghiêm Cấm Sửa Code Bừa Bãi Để "Ép" Test Vượt Qua

- Khi chạy test bị lỗi, Agent phải tìm đúng nguyên nhân gốc rễ (root cause) trong logic hoặc cập nhật kỳ vọng của test tương ứng với tính năng mới.
- **TUYỆT ĐỐI KHÔNG:**
  - Xóa bỏ assertion hoặc xóa file test để né lỗi.
  - Tắt lint rules (như `@typescript-eslint/no-explicit-any`, `eslint-disable`) vô tội vạ.
  - Dùng `as any`, `// @ts-ignore` để che giấu lỗi TypeScript.

---

## 5. Quy Trình 4 Bước Bắt Buộc Trước Khi Chạm Vào Code (Pre-Action Protocol)

1. **Xác Định Phạm Vi (Scope Check):** Yêu cầu của người dùng thuộc màn hình nào? Có cần chạm vào Core không? Nếu cần chạm vào Core -> DỪNG LẠI VÀ XIN PHÉP NGƯỜI DÙNG.
2. **Thực Hiện Cục Bộ (Local Execution):** Viết mã trong màn hình hoặc tạo component cục bộ riêng của màn hình đó trong `src/screens/<ScreenName>/components/`.
3. **Kiểm Tra Không Gây Thoái Hóa (Zero Regression Verification):**
   - `npm run lint` -> Bắt buộc 0 lỗi, 0 cảnh báo.
   - `npx tsc --noEmit` -> Bắt buộc 0 lỗi (clean type check).
   - `npm test` -> Toàn bộ test suites phải PASS 100%.
4. **Đồng Bộ Tài Liệu (Sync Docs):** Cập nhật `CONVENTIONS.md`, `README.md`, và `.agents/skills/react-native-base/SKILL.md`.

