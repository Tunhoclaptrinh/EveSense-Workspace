> Tài liệu lịch sử trước khi tạo repo workspace ngày 04/11/2026. Hướng dẫn hiện hành: [TEAM_SETUP.md](TEAM_SETUP.md), [LOCAL_DEVELOPMENT.md](LOCAL_DEVELOPMENT.md). Các đường dẫn tương đối trong bản lịch sử xuất phát từ workspace root.

# EveSense — Multi-Repo Decoupled Workspace

Chào mừng đến với hệ sinh thái **EveSense**. Workspace này được phân chia thành **2 kho lưu trữ Git độc lập (Multi-Repo Structure)**, tách biệt hoàn toàn ứng dụng di động và hạ tầng máy chủ:

```text
App-CrossPlatform/
├── app/                  # 📱 [REPO 1: MOBILE APP] Git: Tunhoclaptrinh/App-CrossPlatform.git (nhánh feat/evesense)
│   ├── android/          #     Mã nguồn Native Android (HTTPS Strict Network Security)
│   ├── ios/              #     Mã nguồn Native iOS (ITSAppUsesNonExemptEncryption = false)
│   ├── src/              #     Toàn bộ logic React Native (Viewport, Store, Multimodal Dispatcher)
│   ├── __tests__/        #     13 test suites (98/98 tests PASS 100%)
│   ├── package.json      #     Dependencies và scripts độc lập của Mobile App
│   ├── tsconfig.json     #     TypeScript strict config
│   ├── jest.config.js    #     Jest testing config
│   └── README.md         #     Tài liệu riêng của Mobile App
│
├── server/               # 🛡️ [REPO 2: CÁI MỚI - GATEWAY & DEPLOY] Git độc lập (nhánh main)
│   ├── src/              #     Mã nguồn NestJS Gateway (Crypto E2EE, Anti-Replay, Forwarders)
│   ├── test/             #     Unit tests Gateway (6/6 tests PASS 100%)
│   ├── deploy/           #     Cấu hình Docker Compose (Gateway + n8n cluster, starter workflows)
│   ├── Dockerfile        #     Container build non-root chuẩn an toàn
│   ├── package.json      #     Dependencies của NestJS Gateway
│   └── docs/             #     Hướng dẫn Docker Gateway (DOCKER_GATEWAY_GUIDE.md)
│
├── docs/                 # 📚 Toàn bộ tài liệu kiến trúc hệ thống và sổ tay vận hành A-Z
├── package.json          # ⚙️ Script tiện ích điều phối chạy test/dev từ thư mục gốc
└── AGENTS.md             # 🤖 Quy chuẩn AI Agent & Quality Verification Gates
```

---

## 🔒 Quy Chuẩn Quản Lý Git & AI Agent (Workspace Rules)

1. **Quy Tắc Bất Khả Xâm Phạm Cho AI Agent (Cấm Tự Ý Sửa Core / Base):**
   - Mọi AI Agent **TUYỆT ĐỐI KHÔNG ĐƯỢC TỰ Ý SỬA ĐỔI, XÓA BỎ HOẶC REFACTOR** mã nguồn Base hoặc các Component Core (`src/components/common/*`) khi chưa được người dùng cho phép rõ ràng.
   - Nếu phát hiện vấn đề cần cải tiến ở tầng Core/Base, Agent **BẮT BUỘC PHẢI HỎI Ý KIẾN VÀ ĐƯỢC NGƯỜI DÙNG PHÊ DUYỆT RÕ RÀNG TRƯỚC**.
2. **Mobile App (`app/`):**
   - Giữ nguyên 100% kho Git gốc `Tunhoclaptrinh/App-CrossPlatform.git` trên nhánh `feat/evesense`.
   - Toàn bộ mã nguồn Mobile App nguyên vẹn, không dính bất kỳ file server hay Docker nào.
   - Khi bạn `cd app && git push origin feat/evesense`, chỉ có ứng dụng di động được đẩy lên GitHub.
3. **Gateway & Docker Deploy (`server/`):**
   - Quản lý toàn bộ phần mới (NestJS Gateway + Docker Deploy + n8n) trong 1 kho Git riêng (`server/.git`).
   - Sẵn sàng push lên repo backend riêng trên GitHub/GitLab khi cần.

---

## ⚡ Lệnh Điều Phối Nhanh (Quick Start)

### 1. Dành cho Mobile App
```bash
# Di chuyển vào thư mục Mobile App
cd app

# Khởi động Metro Bundler
pnpm start

# Cài đặt và chạy trên Android
pnpm android

# Chạy kiểm định chất lượng Mobile App (98 tests PASS)
pnpm test
pnpm run lint
npx tsc --noEmit
```

### 2. Dành cho Gateway Server & Docker (Self-Host)
```bash
# Khởi chạy cụm Gateway + n8n tự host qua Docker
cd server/deploy && docker compose up -d

# Xem tài liệu API Swagger: http://localhost:3000/api/docs
# Xem Web Admin Dashboard: http://localhost:3000/dashboard
# Chạy kiểm thử Gateway: cd server && npm test
```

### 3. Điều phối từ Thư mục Gốc Workspace
```bash
# Chạy kiểm thử cả Mobile App và Gateway
npm test

# Chạy kiểm tra linting
npm run lint
```

---

## 📚 Tài Liệu Hướng Dẫn & Đặc Tả Chuẩn Chỉ (Comprehensive Docs)

Toàn bộ hệ thống tài liệu chuyên sâu được lưu trữ tại thư mục `docs/`:
1. 📘 **[Sổ Tay Vận Hành & Hướng Dẫn Triển Khai A-Z](docs/HUONG_DAN_CHAY_VA_TRIEN_KHAI_EVESENSE.md)**: Hướng dẫn cài đặt môi trường, chạy app máy ảo/thiết bị thật, cấu hình 6 kênh kết nối, chạy Docker Gateway, ghép nối mã mời `INV-XXXX`, đóng gói phát hành Google Play (AAB/APK) và App Store (Archive).
2. 🏛️ **[Hồ Sơ Kiến Trúc Hệ Thống & Đặc Tả Tính Năng](docs/MO_TA_KIEN_TRUC_VA_TINH_NANG_EVESENSE.md)**: Bản vẽ kiến trúc 3 tầng, luồng dữ liệu E2EE Envelope v1, phòng chống Anti-Replay, tuân thủ xuất khẩu mật mã Apple và Network Security Android.
3. 🐳 **[Hướng Dẫn Docker Gateway Cho Power User](docs/DOCKER_GATEWAY_GUIDE.md)**: Chi tiết thiết lập cụm NestJS + n8n tự host.
4. 📋 **[Quy Chuẩn Lập Trình & Bảo Trì](docs/CONVENTIONS.md)**: Bộ quy tắc code conventions, Zustand store, cấm inline styles.
5. 📜 **[Báo Cáo Phiên Bản EveSense](docs/CAP_NHAT_PHIEN_BAN_EVESENSE.md)**: Lịch sử nâng cấp qua các mốc v1.0.0, v1.1.0 và v1.2.0.
6. 🎯 **[Kiến Trúc Điều Hướng Đa Phương Thức Master (Tri-Modal Router)](docs/eveSense/KIEN_TRUC_ROUTER_DA_PHUONG_THUC_MASTER.md)**: Đặc tả chi tiết 3 chế độ điều hướng tự động (Cloud AI, Edge Local, Hybrid Adaptive) loại bỏ hoàn toàn ma sát chọn thủ công.

---

## EveSense — React Native

`main` giữ React Native base dùng chung; phần sản phẩm EveSense phát triển trên `feat/evesense`. Giữ commit tính năng trên nhánh sản phẩm trước khi chuyển về base. Các cải tiến base có thể tái sử dụng cần được tách và kiểm tra riêng trước khi đưa về `main`.

EveSense mở thẳng vào bốn tab **Tác vụ · Cử chỉ & Macro · Thư viện · Cài đặt**, dùng `AppScreenLayout`/`AppNavigationTabBar` được đồng bộ từ `main`. Thẻ, hàng danh sách, nhóm thông tin, phân cách và trạng thái rỗng tái sử dụng `AppCard`, `AppListItem`, `AppListGroup`, `AppDivider`, `EmptyState` của base. Thư viện có ba mẫu (hóa đơn, ghi nhớ đồ, lịch hẹn) và kho kịch bản Make.com thông minh, thông tin input/đích/chi phí và màn hình cài/chỉnh tác vụ. Có thể tạo nhiều tác vụ từ cùng mẫu, đổi tên, ghim, sắp xếp trong từng nhóm, khôi phục mặc định và xóa cấu hình có xác nhận.

Cấu hình được lưu cục bộ qua `useAppStore` và AsyncStorage; chỉ rời màn hình lưu sau khi ghi thành công. Hỗ trợ migration từ store base v0, báo lỗi đọc/ghi, bảo vệ thay đổi chưa lưu và giao diện Việt/Anh, sáng/tối. Dữ liệu cấu hình không chứa ảnh, transcript hoặc credential.

**Hạ tầng Tự động hóa Toàn diện & Trạm Gateway Tự Lưu Trữ (Self-Hosted Gateway):**
EveSense v1.2.0 chính thức tích hợp trọn vẹn hạ tầng kết nối đa kênh: Make.com, n8n, Zapier, Webhook tùy biến và **EveSense Gateway Container** (Docker Compose, Node 22 + TypeScript). Hỗ trợ mã hóa đầu cuối (E2EE) qua thuật toán AES-256 + HMAC-SHA256 (`cryptoHelper`), phòng chống tấn công phát lại (Anti-Replay) và tự động chuyển tiếp an toàn sang n8n nội bộ. Chi tiết xem tại [DOCKER_GATEWAY_GUIDE.md](docs/DOCKER_GATEWAY_GUIDE.md).

Chạy app như hướng dẫn bên dưới; app vào ngay **Tác vụ** với giao diện **Smart Multimodal Viewport** (khung ngắm camera cảm biến, thanh chọn profile nhanh, nút trigger đa phương thức 1-chạm và **Multimodal Dialogue Sheet** tương tác 2 chiều). Thiết kế áp dụng triệt để bộ Base UI v2.0: nền kính cực quang `AppleMeshBackground`, thẻ `AppleGlassCard` kính mờ Liquid Glass, và thanh dock nổi `AppBottomNav` đối xứng chuẩn Apple Liquid Glass. Nút **Bộ UI của base** trong Cài đặt chỉ hiện ở development. Tài liệu: [hướng dẫn Docker Gateway](docs/DOCKER_GATEWAY_GUIDE.md), [báo cáo cập nhật v1.1.0](docs/CAP_NHAT_PHIEN_BAN_EVESENSE.md), [changelog](CHANGELOG.md), [kế hoạch triển khai](docs/eveSense/evesense_implementation_plan_v0_1.md), [phân tích self-host/doanh nghiệp](docs/eveSense/evesense_self_hosted_enterprise_analysis_v0_1.md).

**🎙️ Hệ Thống Tương Tác Cử Chỉ & Giọng Nói AI (Voice & Spatial Gestures):**
EveSense trang bị màn hình chuyên biệt **Cài đặt Cử chỉ & Giọng nói** (`GestureVoiceSettingsScreen`):
- **Sóng âm thời gian thực (Audio Waveform):** Chạy 60 FPS Native Driver (`scaleY`), phản hồi sinh động khi người dùng nói hoặc bấm thử micro.
- **3 Giọng đọc Neural AI:** *Eve Nữ (Apple Neural)*, *Eve Nam (Pro Studio)*, *Synth 2026 (Cyber Edge)*.
- **Tùy chọn kích hoạt giọng nói:** Từ khóa "Hey Eve", Tự động đọc TTS (Auto-TTS), và Hỏi đáp liên tục (Continuous Q&A).
- **Bộ Ma Trận Gán Cử Chỉ Thành Action Node (Sensor-to-Action Binding Matrix):** Người dùng có toàn quyền gán cử chỉ vật lý (Lắc máy, Chạm đúp khung ngắm, Nhấn giữ Micro Push-to-Talk) tới từng Action Node tự động hóa độc lập (Báo sự cố hiện trường Jira/Slack, Quét hóa đơn Google Sheets, Ghi nhớ đồ Notion, hoặc Trợ lý AI).
- **Bộ Điều Phối Ngữ Cảnh Cảm Biến (Multimodal Sensor Dispatcher):** Tự động thu thập dữ liệu chuyển động gia tốc, mức pin, vị trí GPS và nguồn kích hoạt (`triggerSource`) gửi kèm theo gói tin mã hóa E2EE tới Webhook/Gateway.
- **Hộp Thoại Xác Nhận Action Node Chuẩn Base UI (Action Node Dispatch Modal):** Trình bày dưới dạng Modal toàn diện với backdrop mờ tối phủ kín màn hình, header đóng `X`, sóng âm Siri-style, bảng trích xuất dữ liệu AI, thanh nhập liệu đa phương thức, và cụm nút hành động ghim đáy **căn đều sang 2 bên đối xứng** (50/50 split).
- **Màn Hình Cài Đặt Đồng Bộ Toàn Diện Base UI (Base UI Synchronized Settings):** Tích hợp bộ chọn nhanh 6 màu điểm nhấn chủ đạo (`AccentPalettes`), chuyển đổi phong cách bề mặt (`🍏 Liquid Glass` vs `📱 Flat Chuẩn`), nút mở `ThemeStudioModal` trực tiếp trên header và thẻ banner, cùng hệ thống danh sách `AppListGroup` kết hợp `CupertinoIconTile` chuẩn squircle Apple hiển thị trạng thái New Architecture (Fabric & TurboModules).

Phần dưới mô tả các khả năng có sẵn của React Native base mà EveSense kế thừa.

> Bộ khung ứng dụng di động đa nền tảng (React Native 0.87+ New Architecture & TypeScript) chuẩn công nghiệp, sẵn sàng cho mọi thể loại đồ án và dự án thực tế: **App Local Offline**, **App Kết nối Server REST API**, hoặc **App Trợ lý AI**.

---

## 🚀 Điểm Nổi Bật (Key Features)

* **Architecture:** Cấu trúc phân lớp chuẩn công nghiệp (`src/`), hỗ trợ Path Aliases (`@/*`).
* **Modular Component Architecture:** Mọi component đều được chuẩn hóa theo cấu trúc tách biệt rõ ràng:
  * `[Component].tsx`: Logic render giao diện thuần túy.
  * `styles.ts`: Định nghĩa kiểu dáng qua `StyleSheet.create()`, tuyệt đối không dùng inline styles.
  * `types.ts`: Toàn bộ TypeScript interfaces & props tách biệt.
  * `constants.ts`: Các hằng số, giá trị mặc định của component (nếu có).
  * `index.ts`: Re-export sạch sẽ, hỗ trợ import tiện lợi.
* **Crash Resilience & Error Boundary:** Tích hợp sẵn `ErrorBoundary` chống văng app khi gặp lỗi JavaScript runtime. Hook `useDoubleBackExit` có sẵn cho luồng cần bảo vệ thoát; showcase hiện dùng Back thông thường để trở về hub EveSense.
* **Design System Toàn Cầu:** Bảng màu Semantic Palette (50–950), Thang Bo góc (`none` đến `pill`), Khoảng cách (`Spacing`), Kiểu chữ (`Typography`) và Đổ bóng Cross-platform (`Shadows`).
* **Bộ UI Components Chuẩn Hóa:**
  * `AppButton`: Nút bấm đa năng chuẩn Agency/Apple-tier: 7 biến thể (`primary`, `secondary`, `outline`, `tonal`, `danger`, `ghost`, `glass`), 3 kích thước (`sm`, `md`, `lg`), tích hợp icon SVG Lucide (tránh lỗi ô vuông `[ ]`), và tự động phản hồi rung xúc giác (Haptics).
  * `ConfirmDialog`: Hộp thoại xác nhận hành động theo Theme (Xác nhận xóa, Đăng xuất, Hủy thao tác).
  * `AppCheckbox`: Hộp tích chọn tùy chỉnh có hiệu ứng và nhãn.
  * `AppSwitch`: Nút gạt bật/tắt thiết lập (Ghi nhớ đăng nhập, Nhận thông báo).
  * `OfflineBanner`: Thanh thông báo ngoại tuyến tự động xuất hiện khi mất mạng kèm nút chạm để thử lại.
  * `AppSearchBar`: Thanh tìm kiếm thời gian thực, tích hợp sẵn debounce, nút xóa nhanh và nút bộ lọc.
  * `OptimizedList`: Danh sách hiệu năng cao tối ưu số node render, tích hợp sẵn EmptyState, Loading và Pull-to-refresh.
  * `ScreenWrapper`: SafeArea, Dark Mode, bàn phím và slot `header`/`footer` cố định ngoài nội dung cuộn; tránh bàn phím bằng padding trên iOS và height trên Android.
  * `AppHeader`: Thanh tiêu đề tùy biến (Title, Subtitle, Back, Action buttons).
  * `AppLogo`: Logo vector đa sắc thái Gradient.
  * `AppInput`: Ô nhập chuẩn kèm Icon, ẩn/hiện mật khẩu, báo lỗi đỏ.
  * `AppCard`: Thẻ đa biến thể (`elevated`, `outlined`, `flat`, `glass` Apple Liquid Glass chuẩn khúc xạ quang học, loại bỏ viền đen đục, elevation = 0 triệt tiêu quầng shadow dơ trên Android, layout phẳng trực tiếp đồng nhất màu 100% loại bỏ anti-pattern hộp lồng hộp, tích hợp viền trắng phản quang $0.80$, specular highlight và bán kính đồng tâm).
  * `AppBadge`: Huy hiệu trạng thái (`success`, `warning`, `error`, `info`, `neutral`).
  * `Skeleton` & `SkeletonCard`: Khung xương tải dữ liệu nhấp nháy 60 FPS Native Driver.
  * `EmptyState`: Màn hình thông báo danh sách trống thân thiện kèm nút hành động.
  * `LoadingOverlay`: Lớp phủ mờ xoay vòng khi đang xử lý giao dịch.
* **Chuẩn Hóa Icon Vector SVG 100% (`lucide-react-native`):**
  * Loại bỏ hoàn toàn icon font vector cũ (nguyên nhân gây ô vuông rỗng `[ ]` trên React Native New Architecture), thay thế bằng SVG render native mượt mà và sắc nét tuyệt đối.
* **Đồng Bộ Hóa Chế Độ Giao Diện Toàn Cầu (Synchronized Dark/Light Mode):**
  * 100% component đồng bộ qua `useThemeMode()`, đảm bảo khi chuyển đổi theme không bao giờ xảy ra tình trạng lệch màu hay chớp đen màn hình.
* **Hệ Thống API & Type Response Đầy Đủ:**
  * `apiClient`: Universal HTTP client hỗ trợ REST API và AI endpoints (`get`, `post`, `put`, `patch`, `delete`, `upload` multipart/form-data) cùng tệp mẫu cấu hình môi trường `.env.example`.
  * `ApiResponse<T>`, `ApiError`, `PaginatedResponse<T>`, `PaginationParams`, `RequestOptions`, `AiChatRequest`, `AiChatResponse`.
* **Thư Viện Validate & Schemas Chặt Chẽ:**
  * `zod`: Tích hợp schema xác thực form (`loginSchema`, `registerSchema`, `searchSchema`) đa ngôn ngữ kèm hàm `validateWithZod(schema, data, t?)` dịch thông báo lỗi trực tiếp theo ngôn ngữ đang chọn.
  * `validators`: Kiểm tra nhanh Email, Số điện thoại Việt Nam (03, 05, 07, 08, 09, +84), Độ mạnh mật khẩu, URL.
* **Cảm Biến Phản Hồi Rung (Haptics Vibration Feedback):**
  * `haptics`: Mô phỏng xúc giác chuẩn mực (`light`, `medium`, `heavy`, `success`, `error`, `cancel`) cho các tương tác bấm nút, gạt switch, chọn checkbox, mở dialog hoặc báo lỗi thao tác.
* **Xác Thực Sinh Trắc Học (Biometrics):**
  * `biometricService`: Nhận diện vân tay / Face ID an toàn, tương thích New Architecture kèm fallback xác thực trực quan.
* **Bảo Mật & Định Danh (Security & Crypto):**
  * `id`: Sinh UUID v4 (RFC4122), NanoID ngắn gọn, mã ShortCode OTP và Timestamp ID.
  * `cryptoHelper`: Băm SHA-256 và mã hóa/giải mã đối xứng an toàn cho thông tin nhạy cảm.
  * `secureStorage`: Lớp lưu trữ mã hóa tự động trên nền AsyncStorage.
* **Cử Chỉ Màn Hình & Chuyển Động Thông Minh (Smart Touch & Motion Gestures):**
  * `useSwipeGesture`: Nhận diện vuốt 4 hướng (Trái, Phải, Lên, Xuống) qua PanResponder.
  * `useDoubleTap`: Nhận diện chạm đúp dưới 300ms.
  * `useShakeDetection`: Nhận diện chuyển động lắc điện thoại qua cảm biến gia tốc, phản hồi rung mạnh (`haptics.heavy()`), cơ chế cooldown chống lặp và hàm `simulateShake()` cho máy ảo / test.
  * `haptics`: Phản hồi xúc giác rung chống crash an toàn tuyệt đối trên Android (bọc kiểm tra `android.permission.VIBRATE` qua `PermissionsAndroid.check`).
  * `GestureCard`: Thẻ tương tác phản hồi cử chỉ trực quan.
* **Cầu Nối Widget & In-App Webview:**
  * `widgetBridgeService`: Xuất snapshot dữ liệu app đồng bộ ra Android AppWidget / iOS WidgetKit.
  * `WidgetCard`: Component widget bảng điều khiển trong app.
  * `AppWebView`: Khung sườn trình duyệt web an toàn tích hợp.
* **Quản Lý & Xuất Nhập File Cục Bộ (Local File I/O & Native Sharing):**
  * `fileService`: Quản lý lưu trữ tệp văn bản và JSON chuẩn hóa bằng SQLite JSI, hỗ trợ đọc, ghi, liệt kê, xóa và chia sẻ/xuất file ra ngoài ứng dụng qua **Native OS Share Sheet** (`shareHelper`).
* **Quyền Thiết Bị (Device Permissions):**
  * `permissions`: Trợ thủ xin quyền thiết bị an toàn trên Android & iOS (Camera, Thư viện ảnh, Thông báo, Microphone, Vị trí).
* **Deep Linking Tích Hợp:**
  * `linking`: Cấu hình mở app từ liên kết URL (`reactnative://` hoặc `https://reactnativebase.app`).
* **Lộ Trình Mở Rộng Native (Expansion Roadmap):**
  * Hướng dẫn chi tiết cách gắn camera picker native, webview native, Android/iOS home screen widget tại `docs/EXPANSION_ROADMAP.md`.
* **⚡ Kiến Trúc Tối Ưu Hiệu Năng Cực Hạn (Extreme Performance Architecture):**
  * Hướng dẫn chi tiết tại [`docs/PERFORMANCE_OPTIMIZATION_GUIDE.md`](file:///g:/study_material/HK7/AppCrossplatform/ReactNative/docs/PERFORMANCE_OPTIMIZATION_GUIDE.md).
  * **Gradle & Android Native**: Cấp phát JVM 4GB Heap, đa tiến trình song song, Build Cache, R8 Bytecode Optimizer, thu nhỏ APK ~60%, strip sạch logs `android.util.Log` trong Release.
  * **Hermes & Metro**: Hermes AOT Bytecode Compilation + Metro Inline Requires (giảm 50% thời gian khởi động lạnh).
  * **React Runtime & GC Prevention**: 100% Component bọc `React.memo`, tách `createStyles` ra khỏi render scope, virtualized `OptimizedList`.
  * **GPU Motion 120 FPS**: 100% Animation chạy trên `useNativeDriver: true`, tích hợp chế độ `Reduce Motion` và `ComponentMotionInspector`.
* **Tối Ưu Hiệu Năng & Chống Spam Sự Kiện:**
  * `useNetworkStatus`: Giám sát trạng thái kết nối Internet và tự động kiểm tra lại khi mở app.
  * `useDebounce`: Hoãn cập nhật state cho đến khi dừng gõ.
  * `useThrottle`: Giới hạn tần suất xử lý giá trị (scroll offset).
  * `useThrottleCallback`: Chống người dùng spam click nhiều lần vào nút Thanh toán / Gửi đơn / Gọi API.
  * `removeVietnameseTones`: Chuẩn hóa tiếng Việt có dấu thành không dấu để tìm kiếm gõ không dấu vẫn ra chính xác.
  * `timeAgo`: Định dạng thời gian tương đối bằng tiếng Việt ("Vừa xong", "5 phút trước", "Hôm qua").
  * `formatFileSize`: Định dạng dung lượng tệp (B, KB, MB, GB).
* **Thông Báo Toàn Cục (In-App Toast):** `useToast()` trượt từ đỉnh màn hình bằng Spring Animation mượt mà.
* **Cơ Sở Dữ Liệu SQLite Siêu Tốc:** `@op-engineering/op-sqlite` chạy JSI C++ trực tiếp trên New Architecture.
* **Lưu Trữ Bền Vững:** `appStorage` trên nền `@react-native-async-storage/async-storage`.
* **Chuẩn Hóa Đa Ngôn Ngữ Song Ngữ (i18n):** `i18next` + `react-i18next` hỗ trợ chuyển đổi Tiếng Việt & Tiếng Anh tức thì, phân chia theo các namespaces rõ ràng (`common`, `validation`, `network`, `home`, `details`, `dialogs`, `splash`, `crypto`, `gestures`, `biometrics`, `widget`).
* **Phong Cách Thiết Kế Apple iOS 18 Cupertino & Liquid Glass:**
  * Thẻ kính mờ Liquid Glass (`GlassCard`) viền phản xạ ánh sáng (Specular Highlight) và hào quang tinh tế.
  * Bộ màu Apple System Colors (`AppleColors`) & Tokens Liquid Glass (`AppleGlassTokens`).
  * Cơ chế chuyển đổi giao diện mô-đun an toàn (`themeStyle: 'default' | 'apple-glass'`), không phá vỡ UI mặc định.
* **Kiến Trúc Kết Nối Thời Gian Thực Đa Nền Tảng (Universal Real-Time WebSocket):**
  * `socketService`: Tự động kết nối lại lũy thừa (Exponential Backoff), hàng đợi tin nhắn ngoại tuyến (Offline Queue), nhịp tim định kỳ (Heartbeat Ping/Pong 30s) và bộ lắng nghe sự kiện có định kiểu (Typed Pub/Sub).
  * Tài liệu so sánh chuyên sâu WebSocket vs. SSE vs. WebRTC tại `docs/REALTIME_GUIDE.md`.
* **Chuẩn Mã Hóa Tương Thích Server Backend (Server-Compatible AES-256):**
  * Định dạng payload tiêu chuẩn `AESP256:iv:salt:ciphertext:tag` hỗ trợ đầy đủ IV, Salt, Ciphertext và Auth Tag băm kiểm tra tính toàn vẹn.
  * Tương thích 100% với Node.js, Python, Java Spring Boot và Go. Hướng dẫn kèm mã nguồn backend hoàn chỉnh tại `docs/SERVER_ENCRYPTION_GUIDE.md`.
* **Quản Trị Phiên Bản & Cập Nhật:** `appUpdateService` so sánh phiên bản và nhắc nhở người dùng cập nhật qua Store.
* **🤖 Trợ Lý Ảo Gemini AI Copilot & Kho Blueprint Tự Động Hóa (Make.com):**
  * `MultimodalDialogueSheet`: Khung đàm thoại trợ lý ảo dạng Modal đặt chính giữa màn hình (`centered modal dialog`, bo 4 góc 24px), thanh header tinh gọn hợp nhất sóng âm thanh động (~46px), khu vực chat cuộn độc lập ưu tiên không gian chính ở giữa (triệt tiêu đè lấn thẻ gợi ý), thanh nhập liệu docked chìm nút gửi mini, nút hành động chính chữ trắng tinh khiết `#FFFFFF` nổi bật trên nền `theme.primary`, chân trang đối xứng 50/50 [Hủy / Xác nhận gửi đi].
  * Bộ lọc Ping tự động (Clean Ping Rule): Triệt tiêu hoàn toàn rác kiểm tra đường truyền, giữ bảng tính Google Sheets luôn sạch đẹp 100%.
  * Kho 4 Blueprint mẫu Make.com sẵn sàng import tại `deploy/make/workflows/`:
    1. `01_gemini_smart_expense_copilot.json` (Bóc tách hóa đơn + Gemini 1.5 Flash + Google Sheets)
    2. `02_gemini_vision_drive_catalog.json` (Đính kèm ảnh + Google Drive + Gemini Vision)
    3. `03_field_incident_gemini_copilot.json` (Lắc máy báo sự cố + Phân tích rủi ro + Gmail khẩn cấp)
    4. `04_conversational_ai_chat.json` (Hỏi đáp đàm thoại 2 chiều thông minh)

---

## 🛠 Hướng Dẫn Cài Đặt & Chạy Dự Án

### 1. Cài đặt thư viện:
```bash
pnpm install
```

### 2. Chạy máy ảo Android:

### 2. Chạy máy ảo Android:

Bật máy ảo trong Android Studio, sau đó chạy lệnh tại thư mục dự án:

```bash
pnpm android
# Hoặc: npm run android
```

Lệnh tự bật Metro trong cùng terminal, chờ server sẵn sàng rồi build/cài/mở app. Giữ terminal này mở khi dùng bản debug; nhấn `Ctrl+C` để dừng. `android:fast` (x86_64) và `android:device` (arm64-v8a) cũng dùng luồng này. Metro đang chạy cho đúng dự án sẽ được dùng lại và tiếp tục do terminal ban đầu quản lý; log Metro vẫn ở terminal đó.

Truyền tùy chọn CLI như `npm run android -- --port 8082` để đổi cổng, hoặc `npm run android -- --no-packager` để tự quản lý Metro riêng (`pnpm start`).

Nếu app debug mở ra trắng và log báo `Cannot connect to Metro`, chạy lại `npm run android` hoặc tự bật `npm start`, kết nối lại cổng và mở lại app:

```bash
adb reverse tcp:8081 tcp:8081
adb shell am force-stop com.reactnative
adb shell am start -n com.reactnative/.MainActivity
```

Khi sửa giao diện/logic JS hoặc TS, lưu file để app cập nhật qua Fast Refresh. Đổi cấu hình native hoặc thêm thư viện native cần build lại. Trong Dev Menu của emulator (`Ctrl+M`), mục **Disable Fast Refresh** nghĩa là Fast Refresh đang bật. Nếu gặp **Unable to load script**, kiểm tra Metro ở cổng 8081 và kết nối emulator trước.

### 3. Kiểm định chất lượng code (Pre-flight Quality Check):
```bash
pnpm lint          # Kiểm tra ESLint (0 errors, 0 warnings)
npx tsc --noEmit   # Kiểm tra kiểu dữ liệu TypeScript (0 errors)
pnpm test          # Chạy toàn bộ Unit Tests Jest (100% pass)
```

---

## 📁 Cấu Trúc Thư Mục Chuẩn

```text
src/
├── assets/             # Hình ảnh, icons, fonts
├── components/         # Reusable atomic UI & Toast
│   ├── common/         # Mỗi component là 1 thư mục gồm: .tsx, styles.ts, types.ts, index.ts
│   │   ├── AppBadge/
│   │   ├── AppButton/
│   │   ├── AppCard/
│   │   ├── AppCheckbox/
│   │   ├── AppHeader/
│   │   ├── AppInput/
│   │   ├── AppLogo/
│   │   ├── AppSearchBar/
│   │   ├── AppSwitch/
│   │   ├── AppText/
│   │   ├── ConfirmDialog/
│   │   ├── EmptyState/
│   │   ├── ErrorBoundary/
│   │   ├── LoadingOverlay/
│   │   ├── OfflineBanner/
│   │   ├── OptimizedList/
│   │   ├── ScreenWrapper/
│   │   ├── Skeleton/
│   │   ├── WidgetCard/
│   │   ├── GestureCard/
│   │   ├── AppWebView/
│   │   └── GlassCard/          # Apple Liquid Glass Cupertino card
│   └── toast/          # In-App spring toast provider & hook
├── constants/          # Colors, appleTheme (AppleColors & GlassTokens), Spacing, Typography, Shadows
├── hooks/              # useAppStore (ThemeStyle), useGestures (Swipe & Shake), useDebounce...
├── i18n/               # vi.json, en.json, cấu hình i18next
├── navigation/         # React Navigation v7 Native Stack & deep linking
├── screens/            # EveSenseHome, TemplateLibrary, TemplateDetails, QuickTaskEditor, EveSenseSettings; showcase base chỉ development
├── services/           # ApiClient, realtime (WebSocket), SQLite, fileService, biometricService, storage
├── types/              # Định nghĩa types toàn cục (api.ts, models.ts, index.ts)
└── utils/              # id, crypto (AESP256), image, file, clipboard, browser, haptics, permissions, schemas
```

## Kiểm thử trên npm và pnpm

Cấu hình Jest hỗ trợ cả đường dẫn npm thông thường và `node_modules/.pnpm/`. Bộ kiểm thử Atomic Design dùng các glass organism hiện có: `GlassTile` và `AppleGlassCard` (thay cho `GlassCard` cũ). Chạy `npm test -- --runInBand` khi cần giới hạn worker.

## LayoutAnimation trên React Native 0.87

LayoutLab dùng LayoutAnimation trực tiếp trên New Architecture, không gọi API bật thử nghiệm cũ khi import. Điều này tránh cảnh báo development che vùng thao tác của ứng dụng.

## Bổ sung UI dùng chung

Base có `AppDateTimeInput` (native Android/iOS, đồng bộ theme), AppInput hỗ trợ nhập nhiều dòng và AppBottomNav hỗ trợ long press/giảm chuyển động/haptics. Sau khi cài dependency datetimepicker, build lại Android/iOS (iOS cần cập nhật Pods).

NavigationContainer cũng đồng bộ với màu/theme của ứng dụng, giữ nền trong suốt ở chế độ kính và không tạo theme mới khi dữ liệu nghiệp vụ thay đổi.

### Ô nhập dài, header căn trái và segmented control

AppInput nhiều dòng mặc định dùng bo góc card, kể cả preset pill; vẫn tôn trọng borderRadius truyền rõ ràng. AppHeader căn trái bỏ khoảng trống đầu nếu không có back/action. AppSegmentedControl cung cấp trạng thái chọn/vô hiệu hóa cho trợ năng và tôn trọng tùy chọn haptics toàn cục.


## Shared screen composition and product branches

Prefer the base UI before building product UI: AppScreenLayout/ScreenWrapper, AppHeader, AppNavigationTabBar/AppBottomNav, AppCard, AppListItem/AppListGroup, AppDivider, EmptyState and the existing form controls. Product screens own business data, translated labels and navigation destinations.

- AppScreenLayout composes ScreenWrapper + AppHeader, standard content spacing and a fixed footer. Conditional null/boolean footers reserve no space; Storybook demonstrates both variants. It owns the top safe area through AppHeader; set bottomInset=false when a tab bar handles the bottom inset. ScreenWrapper header/footer stay outside the scrolling body; keyboard avoidance uses padding on iOS and height on Android.
- AppNavigationTabBar connects AppBottomNav to React Navigation bottom-tabs v7. Item keys are route names; selection comes from navigator state, tabPress can be prevented, long press is emitted and the bar hides for the keyboard. Render it as a React element in a stable tabBar callback. Applications supply labels/icons and their own typed route lists.
- Use surface="solid" on AppScreenLayout, AppCard and AppListGroup for opaque semantic surfaces without resetting the saved glass theme or accent. The default surface="theme" preserves existing behavior. AppCard accepts token-based gap and forwards accessibility/test/disabled props. AppListItem preserves disabled button semantics and respects the global haptics preference.
- Storybook's shared layout preview uses a real independent tab navigator. Base component tests cover safe area composition, accessible disabled actions and navigation events.
- Develop generic improvements on main (or a dedicated base branch), update README/CONVENTIONS/SKILL/Storybook/tests, run lint + tsc + tests, then commit the base change. Merge main into product branches before using the new API. Keep branding, domain types/store data and product routes out of base commits. Synchronize shared changes through Git; do not maintain copied components in each app.


### Reusable swipe actions
`AppSwipeableRow` adds controlled swipe-left action trays with icon/label slots, spring motion, disabled states and hidden accessibility actions while closed. Storybook includes a translated archive/delete preview. It uses React Native PanResponder/Animated; no extra dependency. Destructive confirmation and persistence stay with the product. See `docs/CONVENTIONS.md`.

### EveSense Action Node Master Documentation
Comprehensive architecture analysis, sensor triggers, Make.com / n8n / Docker E2EE integration manual, and forward-looking product roadmap: [HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md](file:///home/tuant-ubuntu-hp/Projects/Study/App-CrossPlatform/docs/eveSense/HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md).

### UI Precision & Apple-Grade Geometric Standards (2026-11-03)
- **Concentric Segment Controls:** Standardized on `variant="standard"` ($R_{\text{track}} = 12\text{px}$, $R_{\text{thumb}} = 10\text{px}$) inside 16px cards, eliminating awkward 9999px pill shapes.
- **Pure Vector Iconography:** Replaced all OS emojis with clean, flat Lucide SVG icons across segmented controls, presets, quick replies, and modal triggers.
- **Button Contrast & Layout Forwarding:** `AppButton` forwards layout/flex styles to its root animated container for seamless 50/50 flex splits; Cancel/Confirm dialog pairs follow strict primary/outline visual hierarchy.
- **Preset Brand Palettes:** Connection presets (Make, n8n, Gateway, Zapier) feature distinct brand pastel fills, hairline borders, and flat Lucide vector `<Plus />` icons.
- **Extension Hub & On-Device Processing (Store-Ready Architecture):** 6 built-in extensions with standalone (offline local parser <30ms) and self-hosted container support, offline resilient queue (`offlineQueue`), category filtering chips, and Make.com ping isolation router.


### Reviewed Android build dependencies (2026-11-02)

Declare the Babel export-namespace plugin and RN-matched hermes-compiler directly for pnpm release bundles; cap Android bundle workers at two. Align root Kotlin2.2.10 with the resolved Gradle Kotlin/KSP toolchain. Keep main's existing scripts/android.js launcher and navigation versions: these fixes do not require downgrading dependencies or replacing the runner. Native dependencies require rebuilding the app.


### Reviewed shared UI surfaces (2026-11-02)

Keep appearance in the existing store and Theme Studio. The floating-pill header uses a real pill radius by default; explicit radius/variant overrides and stored preferences still win. Floating/frosted docks and the pill header use card-colored F5 surfaces and stronger borders; labels remain fully opaque. Selected nav fill/border is clearer without replacing the mesh background.

Use `readableAccentColor` for small accent labels on tonal surfaces: retain primary when it meets4.5:1, otherwise try primaryDark and finally black/white. Filled buttons use `readableOnColor`, preserving explicit caller colors; minimum button target is44dp. Light info text uses cyan700. These checks cover known opaque palette pairs, not arbitrary translucent/custom surfaces or full-app accessibility conformance.

Glass card highlights must follow the same radius as the card, with pointerEvents="none" so the decorative layer never captures touches. OfflineBanner placement="inline" reserves layout space for navigation shells; existing floating placement remains the default. Preserve main's AppCard surface/gap/disabled/accessibility API, ScreenWrapper slots, AppScreenLayout, AppNavigationTabBar and AppSwipeableRow when backporting; do not replace these with older study-branch files.

Validation messages (AppInput/AppSelect/AppDateTimeInput) and destructive list labels use errorText rather than fill-red; selected AppSelect/outline segments use readableAccentColor. Keep caller overrides available.

## Khởi chạy local bằng một lệnh (03/11/2026)

Trong workspace chứa `app/` và `server/`, chạy `npm run dev` để mở Android + Metro + Gateway Node; `npm run dev:app` chạy riêng app, `npm run dev:server` chạy riêng Gateway, `npm run dev:docker` thêm stack Docker/n8n. Xem [hướng dẫn chạy đơn/chạy tất](docs/LOCAL_DEVELOPMENT.md) cho cấu hình `.env.local`, AVD, ports và dừng an toàn. Không cần thay đổi `app/package.json` hay cài dependency toàn cục.


EveSense native media04/11: launcher local khi boot AVD bật camera mô phỏng trước/sau và bỏ snapshot hardware cũ; không wipe dữ liệu. Xem `app/docs/LOCAL_DEVELOPMENT.md` và `app/docs/eveSense/NATIVE_MEDIA_VERIFICATION_2026-11-04.md`.
