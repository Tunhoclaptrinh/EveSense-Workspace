# TÀI LIỆU CẬP NHẬT PHIÊN BẢN (RELEASE SPECIFICATIONS & CHANGELOG)
## EveSense v1.0.0 — Smart Task & Multimodal Sensing Mesh

- **Dự án:** EveSense (Hệ thống Quản lý Tác vụ Thông minh & Mắt xích Cảm biến Đa phương thức)
- **Nhánh phát triển:** `feat/evesense`
- **Phiên bản đồng bộ Base:** `origin/main` (commit `0f40692` & `4687f80`)
- **Nền tảng:** React Native 0.87 (New Architecture), TypeScript, Zustand Persist v1, React Navigation v7
- **Môi trường thử nghiệm thực tế:** Android Emulator `emulator-5554` (Độ phân giải 540x1200, tỷ lệ 20:9)
- **Trạng thái Quality Gates:** 100% ĐẠT (0 Lỗi TypeScript, 0 Cảnh báo ESLint, 81/81 Jest Unit Tests)

---

## 1. Tổng Quan Mục Tiêu Nâng Cấp Phiên Bản

Phiên bản này tập trung giải quyết triệt để các yêu cầu hoàn thiện sản phẩm và trải nghiệm người dùng:
1. **Tinh tế, thanh thoát và cân đối:** Loại bỏ hoàn toàn các khối dập nổi 3D nặng nề, đưa toàn bộ hệ thống icon về dạng phẳng pastel mờ dịu, nhẹ nhàng và thanh thoát theo đúng chuẩn Base UI Demo.
2. **Khai thác triệt để Base UI:** Đồng bộ bản base mới nhất từ `main`, áp dụng đồng bộ kiến trúc Apple Dynamic Island và Liquid Glass từ đỉnh xuống đáy màn hình.
3. **Đồng bộ hóa hình dạng viên thuốc (Pill):** Khắc phục triệt để tình trạng Header chưa bo chuẩn capsule, quy định rành mạch các thành phần bo góc (`BorderRadius.lg` 16px) và các thành phần viên thuốc (`BorderRadius.pill` 9999px).
4. **Tối ưu tương phản Giao diện Sáng (Light Mode):** Tách biệt rõ nét giữa các thẻ thông tin và nền canvas, chuẩn hóa viền hairline, đổ bóng vật lý trên Android và độ tương phản chữ đạt chuẩn WCAG AAA (> 7.2:1).

---

## 2. Chi Tiết Các Cập Nhật Kiến Trúc & Base UI

### 2.1. Đồng bộ bản Base mới nhất từ `origin/main`
- **Hợp nhất mã nguồn:** Thực hiện `git merge origin/main` (commit `0f40692` / `4687f80`), tích hợp trọn vẹn:
  - `AppSwipeableRow`: Cơ chế vuốt tương tác hàng danh sách với điều khiển cử chỉ mượt mà, phản hồi rung haptics và hỗ trợ accessibility.
  - `colorContrast.ts`: Thư viện tính toán WCAG 2.2 color contrast (`relativeLuminance`, `contrastRatio`, `readableOnColor`, `readableAccentColor`).
  - Nâng cấp cấu hình Android build dependencies (`@babel/plugin-transform-export-namespace-from`, `hermes-compiler`, Kotlin 2.2.10).
- **Giải quyết xung đột tài liệu:** Xử lý và hợp nhất an toàn 4 tệp tài liệu (`SKILL.md`, `README.md`, `CONVENTIONS.md`, `DESIGN_SYSTEM_STANDARDS.md`), đảm bảo không thất thoát bất kỳ quy ước kỹ thuật nào của Base hay EveSense.

### 2.2. Chuẩn hóa Bo Cong Viên Thuốc (`BorderRadius.pill`)
- **`AppHeader` (Đỉnh màn hình):**
  - Trong `AppHeader.tsx`: Cập nhật `islandRadius = borderRadius ?? BorderRadius.pill;` để mặc định luôn đạt độ bo cong viên thuốc tối đa (9999px).
  - Trong `src/components/common/AppHeader/styles.ts`: Cập nhật `dynamicIslandPill` với `borderRadius: BorderRadius.pill`. Bổ sung hiệu ứng nổi vật lý trên Android (`elevation: 2` cho Light Mode, `elevation: 3` cho Dark Mode), tạo chiều sâu tách biệt rõ rệt phong cách Apple Dynamic Island.
  - Trong `HeaderSearchRow.tsx`: Đặt mặc định `islandRadius = BorderRadius.pill`.
- **`AppBottomNav` (Đáy màn hình):**
  - Cân đối đối xứng 3 cột tỷ lệ vàng (`33.333%` cho mỗi tab), loại bỏ nút FAB lệch tâm. Tab trung tâm "Thư viện" nằm chính xác ở vị trí 50% màn hình.
  - Bán kính viên thuốc nổi `borderRadius: 34` (`BorderRadius.pill`), con trượt active pill ôm khít tab đang chọn.
- **`AppSegmentedControl` (Bộ điều khiển phân đoạn):**
  - Chuyển đổi cả 2 bộ điều khiển Giao diện (Theme) và Ngôn ngữ (Language) sang `variant="pill"`. Kích hoạt cơ chế `isPill = true` giúp cả rãnh trượt (`trackPill`) và con trượt (`thumbActivePill`) đạt hình dạng viên thuốc 9999px hoàn mỹ.
- **`AppButton` (Hệ thống nút bấm):**
  - 100% nút bấm thao tác chính đều sử dụng `borderRadius={BorderRadius.pill}`:
    - Màn hình chính: `[Chụp ảnh quét]`, `[+ Thư viện mẫu]`, nút micro dạng orb.
    - Danh sách tác vụ: Nút `[Sắp xếp]`, `[Xong]`, nút `[Chạy]` (Tonal Zap pill).
    - Chân trang: Nút `[Tùy chỉnh mẫu này]`, `[Lưu tác vụ]`, `[Bộ UI của base]`.
- **`AppChip` & `AppBadge`:** Toàn bộ chip lọc chế độ cảm biến và huy hiệu trạng thái đều cấu hình `shape="pill"`.

### 2.3. Tối ưu hóa Độ Tương Phản Cho Giao Diện Sáng (Light Mode High Contrast)
- **Nền Canvas (`AppleMeshBackground` Minimal):** Tinh chỉnh từ `#FAFBFD` về tông xám đá phiến thanh thoát `#F4F6F9`, gradient nhẹ nhàng `['#EEF2F6', '#F3F6FA', '#F8FAFC']` với hào quang xanh ngọc/tím pastel cực mờ (8% - 16%), tạo chiều sâu quang học chuẩn Apple.
- **Viền Thẻ Kính Rõ Rệt (`AppCard variant="glass"`):**
  - Viền thẻ trong Light Mode sử dụng `borderColor: 'rgba(0, 0, 0, 0.08)'` kết hợp nền thẻ trắng trong suốt `rgba(255, 255, 255, 0.88)` và độ nổi `elevation: 1.5` trên Android.
  - Các khối thông tin nổi bật sắc sảo, tách rời khỏi nền màn hình mà không cần đổ bóng thô cứng.
- **Khung Ống Kính Thị Giác (`Viewfinder`):** Nền khung ngắm chuyển sang `rgba(241, 245, 249, 0.70)`, viền `rgba(0, 0, 0, 0.08)`, vầng tròn trung tâm màu xanh pastel `rgba(37, 99, 235, 0.08)` với khung ngắm laser 4 góc màu royal blue `#2563EB`.
- **Độ Đọc Văn Bản Chuẩn WCAG AAA:** Màu chữ phụ `textSecondary` đạt tỉ lệ tương phản vượt 7.2:1 (`#475569`), bảo đảm hiển thị sắc nét trong mọi điều kiện ánh sáng.

---

## 3. Quy Chuẩn Hình Học: "Chỗ Nào Bo Góc, Chỗ Nào Viên Thuốc"

Hệ thống phân định tuyệt đối giữa 2 nhóm hình học để đảm bảo tính nhất quán thị giác:

| Nhóm Phần Tử | Hình Học Áp Dụng | Bán Kính (Radius) | Mục Đích Thiết Kế |
| :--- | :--- | :--- | :--- |
| **Thẻ Chứa Nội Dung (`AppCard`)** | Bo góc chuẩn mực (Rounded Box) | `BorderRadius.lg` (16px) | Gom cụm thông tin, tạo cảm giác bề mặt thẻ kính ổn định, chắc chắn |
| **Khung Ngắm Ống Kính (`Viewfinder`)** | Bo góc đồng tâm (Concentric) | `BorderRadius.lg` (16px) | Mô phỏng khung ngắm máy ảnh hiện đại |
| **Ô Nhập Liệu Văn Bản (`AppInput`)** | Bo góc công thái học | `BorderRadius.md` (12px) | Giúp vùng gõ phím không bị hẹp ở 2 đầu |
| **Nhóm Danh Sách Cài Đặt (`AppListGroup`)** | Bo góc chuẩn mực (Grouped) | `BorderRadius.lg` (16px) | Chuẩn Apple iOS Grouped Inset List |
| **Khối Icon Nhỏ Bên Trong Thẻ** | Bo góc tỷ lệ vàng | `BorderRadius.md` (12px) | Đồng tâm hoàn hảo với thẻ mẹ 16px |
| **Header Đỉnh (`AppHeader`)** | Viên thuốc nổi (Floating Pill) | `BorderRadius.pill` (9999px) | Tách nổi lơ lửng phong cách Dynamic Island |
| **Thanh Điều Hướng Đáy (`AppBottomNav`)** | Viên thuốc nổi (Floating Pill) | `BorderRadius.pill` (9999px) | Floating Dock đối xứng hoàn hảo với Header |
| **Tất Cả Nút Bấm (`AppButton`)** | Viên thuốc toàn phần (Capsule) | `BorderRadius.pill` (9999px) | Tạo điểm chạm công thái học mềm mại, xúc giác cao |
| **Bộ Điều Khiển Phân Đoạn (`SegmentedControl`)** | Rãnh & Con trượt viên thuốc | `BorderRadius.pill` (9999px) | Chuyển trạng thái êm ái, sắc sảo |
| **Chip Lọc Chế Độ (`AppChip`)** | Viên thuốc tự nhiên | `shape="pill"` (9999px) | Chạm lướt carousel tức thì |
| **Huy Hiệu Trạng Thái (`AppBadge`)** | Viên thuốc (Capsule Tag) | `shape="pill"` (9999px) | Nhãn trạng thái thanh thoát, không cứng nhắc |
| **Công Tắc Apple (`AppSwitch`)** | Viên thuốc cơ học (Switch) | `borderRadius: 9999px` | Chuẩn mực thao tác gạt của Apple |

---

## 4. Chi Tiết Hoàn Thiện Trên 5 Màn Hình Cốt Lõi

### 4.1. `EveSenseHomeScreen` (Trung Tâm Điều Phối Cảm Biến)
- **Brand Header:** Huy hiệu nhận diện EveSense lấp lánh kết hợp đèn LED xanh (`#10B981`) báo trạng thái "Node Sẵn Sàng" (Node Ready) bên trong Floating Pill Header.
- **Ống ngắm thông minh (Multimodal Viewfinder):** Mặt kính trong suốt viền laser siêu mảnh 1.5px ở 4 góc. Chạm để chụp ảnh quét hoặc giữ micro để ghi âm thu nhận ngữ cảnh.
- **Profile Carousel:** 4 viên thuốc chuyển chế độ nhanh mượt mà.
- **Thanh thao tác trực quan:** Nút [Chụp ảnh quét] xanh dương nổi bật, nút micro dạng orb tinh tế, nút [+ Thư viện mẫu] tonal hài hòa.
- **Danh sách "Tác vụ thường dùng":** Hiển thị các tác vụ đã ghim/lưu với đầy đủ tính năng sắp xếp vị trí (Move Up/Down), ghim (Pin/Unpin) và nút [Chạy] nhanh gọn.
- **Dynamic Confirmation Sheet:** Tự động bung khung xác nhận kiểm tra ngược (deterministic check) trước khi dữ liệu đẩy qua webhook n8n hoặc hệ thống đích.

### 4.2. `TemplateLibraryScreen` (Thư Viện Mẫu Tác Vụ)
- Trình bày danh mục mẫu có sẵn dưới dạng thẻ kính `variant="glass"`, viền hairline tinh xảo.
- Mỗi mẫu hiển thị tiêu đề, tóm tắt công việc và thẻ phân loại rõ ràng ("Cần Gateway tự host" hoặc "Trên thiết bị").
- Tích hợp thanh tìm kiếm tương tác trực tiếp (`AppHeader searchable: true`) co giãn mượt mà thành thanh `AppSearchBar` thời gian thực.

### 4.3. `TemplateDetailsScreen` (Chi Tiết Cấu Hình Mẫu)
- Phân rã cấu hình chi tiết theo cấu trúc thẻ kính module:
  - *Thông tin cần thu nhận:* Ảnh chụp chủ động, ghi chú ngữ cảnh bổ sung.
  - *Kết quả mong muốn & Nơi xử lý/lưu:* Đường dẫn luồng dữ liệu minh bạch (Điện thoại → Gateway → n8n → Notion/Sheets).
  - *Chuẩn bị trước khi dùng & Chi phí:* Công khai minh bạch chi phí máy chủ riêng.
- Nút CTA viên thuốc gắn chân trang: `[Tùy chỉnh mẫu này]`.

### 4.4. `QuickTaskEditorScreen` (Trình Tạo & Hiệu Chỉnh Tác Vụ)
- Ô nhập tên tác vụ kiểm tra độ dài thời gian thực (`maxLength={40}`), báo lỗi đỏ thân thiện.
- Nhóm công tắc gạt phong cách Apple Switch: Ghim tác vụ, Xem lại trước khi thực hiện, Thêm ghi chú văn bản, Phản hồi rung.
- Khung xem trước trực quan (Live Configuration Preview) phản chiếu ngay tức thì cấu hình đang sửa.
- Chế độ bảo vệ thay đổi chưa lưu (`usePreventRemove`) với hộp thoại `ConfirmDialog` xác thực an toàn.

### 4.5. `EveSenseSettingsScreen` (Cài Đặt Hệ Thống)
- **Hiển thị:** Chuyển đổi giao diện [Hệ thống | Sáng | Tối] với hoạt ảnh 60fps; chuyển đổi ngôn ngữ [Tiếng Việt | English].
- **Trải nghiệm:** Bật/tắt phản hồi rung haptics và chế độ giảm chuyển động (Reduce Motion) cho người dùng nhạy cảm.
- **Về EveSense:** Thông tin phiên bản, tính năng lưu trữ hoàn toàn trên thiết bị (Local-First).
- **Phím tắt Base UI Showcase:** Nút "Bộ UI của base" dành cho nhà phát triển, cho phép duyệt ngược về thư viện linh kiện nền tảng chỉ bằng 1 chạm.

---

## 5. Kiến Trúc Kết Nối Đa Nền Tảng (Universal Automation Connections)

Thực hiện đúng tư tưởng cốt lõi của EveSense — "Mắt xích cảm biến thông minh không phụ thuộc nền tảng", phiên bản này chính thức đưa vào hoạt động hệ thống kết nối tự động hóa toàn năng, hỗ trợ từ các nền tảng iPaaS hàng đầu thế giới đến máy chủ tự host và thiết bị cục bộ:

```
┌─────────────────────────────────────────────────────────────────────────┐
│                    EVESENSE MULTIMODAL SENSING NODE                     │
│  [Camera OCR / Ngữ cảnh]    [Voice Input]    [Quick Task Shortcuts]     │
└────────────────────────────────────┬────────────────────────────────────┘
                                     │
                        ┌────────────▼────────────┐
                        │   Dynamic Confirmation   │
                        │      Sheet (IO Check)   │
                        └────────────┬────────────┘
                                     │ dispatchTaskEvent()
               ┌─────────────────────┼─────────────────────┐
               │                     │                     │
      ┌────────▼────────┐   ┌────────▼────────┐   ┌────────▼────────┐
      │    Make.com     │   │       n8n       │   │     Zapier      │
      │ Webhook Scenario│   │ Workflow Webhook│   │ Catch Webhook   │
      └─────────────────┘   └─────────────────┘   └─────────────────┘
               │                     │
      ┌────────▼────────┐   ┌────────▼────────┐
      │ Custom Webhook  │   │  Local Device   │
      │ (Self-hosted)   │   │  (On-Device IO) │
      └─────────────────┘   └─────────────────┘
```

### 5.1. Mô Hình Dữ Liệu & Schema Xác Thực (`src/types/evesense.ts`, `src/utils/evesense.ts`)
- **`AUTOMATION_PROVIDERS`:** Mở rộng bao gồm `['make', 'n8n', 'zapier', 'custom', 'device']`.
- **`AutomationConnection`:** Định danh `id`, tên gợi nhớ `name`, nền tảng `provider`, đường dẫn `webhookUrl`, khóa xác thực `authHeaderKey`, giá trị token `authHeaderValue`, nhật ký kiểm tra gần nhất (`lastTestedAt`, `lastTestStatus`, `lastTestMessage`).
- **`quickTaskSettingsSchema`:** Bổ sung `connectionId?: string` cho phép từng tác vụ độc lập liên kết đến một kịch bản Make.com hoặc luồng n8n riêng biệt.
- **`parseStoredConnections()`:** Khả năng phục hồi lỗi (fault-tolerant parser) bằng Zod safeParse, bảo đảm không bị mất dữ liệu ngay cả khi có bản ghi bất thường.

### 5.2. Động Cơ Gửi Tín Hiệu & Kiểm Tra Kết Nối (`src/services/evesense/dispatcher.ts`)
- **`testConnectionPing()`:**
  - Gửi yêu cầu HTTP POST kiểm tra nhẹ đến webhook đích kèm cờ timeout 8 giây qua `AbortController`.
  - Hỗ trợ truyền tùy biến Header xác thực (`Authorization: Bearer ...`, `x-make-token`, `x-api-key`).
  - Phân tích mã phản hồi HTTP chính xác (`HTTP 200 OK`, `HTTP 404`, `HTTP 500`, hoặc Timeout).
- **`dispatchTaskEvent()`:**
  - Tự động đóng gói sự kiện thu nhận (`taskId`, `taskName`, `templateId`, `provider`, `timestamp`, `note`, `capturedAt`, `hasImage`, `data`).
  - Gửi dữ liệu an toàn đến Webhook đích với timeout 30 giây chờ phản hồi hoặc điều phối cục bộ (Local Device Mode).

### 5.3. Trình Quản Lý Kết Nối (`ConnectionManager.tsx`)
- Tích hợp trực tiếp tại màn hình `EveSenseSettingsScreen`:
  - Thẻ thông tin trực quan cho từng kết nối với màu thương hiệu đặc trưng: Make.com (Tím 🟣 `#7C3AED`), n8n (Đỏ 🔴 `#EF4444`), Zapier (Cam 🟠 `#F97316`), Custom (Lam 🔵 `#2563EB`).
  - Nút bấm viên thuốc "Gửi thử" ngay trên thẻ để kiểm tra đường truyền tức thì.
  - Hộp thoại tạo mới 1-chạm qua các nút mẫu: `+ Make.com`, `+ n8n`, `+ Zapier`.
  - Hỗ trợ chỉnh sửa và xóa an toàn qua `ConfirmDialog`.

### 5.4. Trải Nghiệm Gán & Thực Thi Tác Vụ (`QuickTaskEditorScreen`, `EveSenseHomeScreen`)
- **Trong trình chỉnh sửa tác vụ (`QuickTaskEditorScreen`):**
  - Dropdown `AppSelect` "Đích tự động hóa" hiển thị toàn bộ kết nối đã lưu kèm tiền tố thương hiệu (`[MAKE]`, `[N8N]`, `[ZAP]`, `[HOOK]`) và chế độ Mặc định (Trên thiết bị).
  - Khung xem trước cấu hình thời gian thực phản chiếu ngay đích tự động hóa đã chọn.
- **Tại màn hình chính (`EveSenseHomeScreen`):**
  - Nút "Chạy" trên mỗi thẻ tác vụ khởi động luồng thực thi liên kết với kết nối đã chỉ định.
  - Khung xác nhận kiểm tra ngược (Dynamic Confirmation Sheet) hiển thị rõ kênh xử lý đích (`destinationLabel`).
  - Khi bấm "Xác nhận gửi", hệ thống điều phối sự kiện và phản hồi trạng thái thời gian thực dạng Badge trực tiếp trên màn hình.

---

## 6. Kết Quả Kiểm Thử Toàn Diện (Quality Gates)

Toàn bộ quy trình kiểm thử tự động đều đạt kết quả 100% thành công:

```bash
# 1. TypeScript Strict Type Check
$ npx tsc --noEmit
# Kết quả: 0 LỖI (Exit Code 0)

# 2. ESLint Static Code Analysis
$ pnpm run lint
# Kết quả: 0 LỖI, 0 CẢNH BÁO (Exit Code 0)

# 3. Jest Unit Test Suites (11 suites, 88 tests)
$ pnpm test
PASS __tests__/utils.test.ts
PASS __tests__/base-app-shell.test.tsx
PASS __tests__/components.test.tsx
PASS __tests__/evesense-connections.test.ts
PASS __tests__/base-input-navigation.test.tsx
PASS __tests__/swipeableRow.test.tsx
PASS __tests__/evesense-store.test.ts
PASS __tests__/android-runner.test.js
PASS __tests__/color-contrast.test.ts
PASS __tests__/App.test.tsx
PASS __tests__/evesense-navigation.test.tsx

Test Suites: 11 passed, 11 total
Tests:       88 passed, 88 total
Snapshots:   0 total
Time:        9.251 s
# Kết quả: 100% PASS (Exit Code 0)
```

---

## 7. Thư Viện Ảnh Chụp Màn Hình Minh Họa (Visual Verification)

Các ảnh chụp màn hình thực tế từ thiết bị giả lập Android (`emulator-5554`):
1. **Màn hình chính chỉn chu với nhãn kết nối [MAKE]:** `evesense_polished_home.png`
2. **Thư viện mẫu chuẩn Base với nhãn pill Tự động hóa:** `evesense_polished_library.png`
3. **Chi tiết mẫu chuẩn hóa không còn thông báo chờ:** `evesense_polished_details.png`
4. **Trình soạn thảo tác vụ đồng bộ ô nhập liệu & đích gửi:** `evesense_polished_editor.png`
5. **Cài đặt & Quản lý kết nối hoàn thiện:** `evesense_polished_settings.png`
6. **Giao diện sáng (Light Mode) độ tương phản cao sắc nét:** `evesense_polished_light_home.png` & `evesense_polished_light_settings.png`
7. **Modal thêm kết nối Make.com:** `evesense_add_connection_sheet.png`
8. **Kiểm tra ping Make.com thời gian thực:** `evesense_test_ping_result.png`
9. **Khung xác nhận dữ liệu gửi sang Make.com:** `evesense_confirmation_sheet_make.png`
10. **Phản hồi điều phối sự kiện thời gian thực:** `evesense_transmission_feedback.png`

---

## 8. Bản Nâng Cấp v1.2.0: Trạm Tự Lưu Trữ (EveSense Enterprise Gateway NestJS), E2EE & Store Readiness

- **Đóng gói Docker Compose (`deploy/` & `server/`):**
  - Trạm Gateway chạy độc lập bằng **NestJS v10 + TypeScript**, bảo vệ bằng non-root user theo chuẩn an toàn OWASP.
  - Hỗ trợ đa nền tảng điều phối: Không giới hạn n8n, hỗ trợ cả Make.com, Dify AI Agent, Zapier, Webhook riêng.
  - Cung cấp 2 lựa chọn triển khai: Full-stack Gateway + n8n (`docker-compose.yml`) hoặc Standalone Gateway (`docker-compose.gateway-only.yml`).
  - Tự động sinh Swagger OpenAPI 3.0 Documentation tại `/api/docs`.
  - Giao diện Web Admin Dashboard trực quan (xem sức khỏe hệ thống, quản lý thiết bị, tạo mã mời pairing).
  - Tích hợp sẵn workflow mẫu n8n: `deploy/n8n/workflows/evesense_starter_workflow.json`.
- **Mã Hóa Hai Đầu Chuẩn Doanh Nghiệp (E2EE Crypto Envelope):**
  - Gói tin mã hóa đối xứng AES-256 + HMAC-SHA256 chuẩn `evesense-e2ee-v1`.
  - Bộ lọc chống tấn công phát lại (Anti-Replay Attack) kiểm tra độ lệch Timestamp (< 5 phút) và Nonce LRU Cache.
  - Bộ đệm Idempotency chống trùng lặp sự kiện khi truyền tải qua mạng chập chờn.
- **Tiêu Chuẩn Đưa Lên Store (Store Compliance):**
  - Android: `network_security_config.xml` cho phép cleartext HTTP (hệ điều hành không khai báo được dải IP); app tự chặn HTTP tới địa chỉ công cộng (`classifyEndpoint`), HTTP chỉ dùng cho Gateway tự host trong mạng nội bộ.
  - iOS: Cấu hình `ITSAppUsesNonExemptEncryption = false` trong `Info.plist` (tuân thủ miễn trừ EAR của Bộ Thương mại Hoa Kỳ), bổ sung đầy đủ mô tả quyền Camera, Micro, Vị trí.
- **Quality Gates:** 12/12 Test Suites (92/92 Jest Unit Tests Pass 100%, 0 TypeScript Error, 0 ESLint Warning). Hướng dẫn chi tiết tại [DOCKER_GATEWAY_GUIDE.md](DOCKER_GATEWAY_GUIDE.md).

---

## 9. Bản Nâng Cấp v1.3.0: Chuẩn Hóa Hình Học Đồng Tâm, Tinh Chỉnh Giao Diện Toàn Diện & Action Node Make.com

Phiên bản v1.3.0 giải quyết dứt điểm các lỗi kinh điển về lệch lạc màu sắc, xung đột hình học bo góc, và nâng cấp tính năng biến chiếc điện thoại thành Action Node vật lý hoàn hảo:

### 9.1. Quy Chuẩn Hình Học Bo Góc Đồng Tâm (Concentric Segment Geometry)
- **Vấn đề cũ:** Cấu hình `variant="pill"` áp dụng bán kính 9999px cho `AppSegmentedControl` khiến con trượt và rãnh trượt trông như một thanh xúc xích khổng lồ lọt thỏm lạc điệu bên trong thẻ card góc bo $16\text{px}$.
- **Giải pháp:** Chuyển 100% các segmented control bên trong thẻ (chọn Theme Mode, chọn Theme Style, chọn Ngôn ngữ, chọn Nền tảng kết nối) sang `variant="standard"`.
- **Công thức đồng tâm:** Bán kính ray ngoài đạt $R_{\text{track}} = 12\text{px}$, bán kính con trượt trượt đạt $R_{\text{thumb}} = 10\text{px}$, hòa quyện tự nhiên với khung thẻ $R_{\text{card}} = 16\text{px}$ bao quanh.

### 9.2. Triệt Tiêu 100% Emoji Hệ Điều Hành (Pure Vector Iconography Standard)
- Loại bỏ triệt để toàn bộ emoji mặc định của hệ điều hành (`🍏`, `📱`, `⚡`, `👆`, `🎙️`, `📸`...) tại mọi nút bấm, thẻ phân đoạn, nhãn cảm biến và quick replies.
- Thay thế hoàn toàn bằng bộ icon vector phẳng đồng bộ từ `lucide-react-native` (kích thước 14-16px, nét vẽ `strokeWidth={2 - 2.5}`):
  - Chế độ hiển thị: `<Smartphone />` (Hệ thống), `<Sun />` (Sáng), `<Moon />` (Tối).
  - Phong cách bề mặt: `<Sparkles />` (Liquid Glass), `<Layers />` (Flat Base).
  - Ngôn ngữ: `<Languages />` (Tiếng Việt), `<Globe />` (English).
  - Preset tự động hóa: `<Plus />` vector phẳng thay cho chuỗi ký tự text "+ ".

### 9.3. Cân Bằng Cụm Nút Thao Tác 50/50 & Layout Forwarding Trong `AppButton`
- **Cơ chế Layout Forwarding:** `AppButton` tự động trích xuất các thuộc tính dàn trang (`flex`, `flexGrow`, `flexShrink`, `flexBasis`, `width`, `minWidth`, `margin`, `alignSelf`) từ prop `style` và truyền trực tiếp vào `<Animated.View>` bọc ngoài. Nhờ đó, bất kỳ nút nào truyền `style={{ flex: 1 }}` đều tự động giãn rộng lấp đầy không gian flex mà không bị co cụm.
- **Phân cấp màu sắc nút (Button Hierarchy):**
  - Trong Action Node Dispatch Modal: Nút **Hủy** bên trái giữ vai trò Secondary trung tính (`variant="outline"` với viền mờ hairline, icon và text theo `theme.text`); Nút **Xác nhận gửi đi** bên phải giữ vai trò Primary CTA rực rỡ (`variant="primary"`, icon và text màu `#FFFFFF`).
  - Cụm nút bấm được căn đều đối xứng 50/50 qua hai bên, triệt tiêu hoàn toàn cảm giác dồn lệch.

### 9.4. Bảng Màu Thương Hiệu Cho Nút Preset Kết Nối
- Trong `ConnectionManager`, các nút bấm tạo nhanh kết nối được nâng cấp với màu sắc pastel định danh thương hiệu:
  - **Make.com:** Tím `#7C3AED` trên nền `rgba(124, 58, 237, 0.08)`.
  - **n8n:** Đỏ `#EF4444` trên nền `rgba(239, 68, 68, 0.08)`.
  - **Gateway (Docker):** Xanh ngọc `#0D9488` trên nền `rgba(13, 148, 136, 0.08)`.
  - **Zapier:** Cam `#F97316` trên nền `rgba(249, 115, 22, 0.08)`.

### 9.5. Tài Liệu Hướng Dẫn Vận Hành Master Guide
- Xuất bản tài liệu chuyên sâu [HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md](eveSense/HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md) với phân tích kiến trúc 3 tầng, hướng dẫn đấu nối Make.com từng bước thực tế, bảng Schema JSON payload chuẩn và 3 kịch bản thực chiến (Google Sheets, Notion, Jira).
- **Quality Gates:** 13/13 Test Suites (98/98 Tests Passed 100%, 0 TypeScript Error, 0 ESLint Warning).

