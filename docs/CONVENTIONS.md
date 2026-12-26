# Quy Chuẩn Lập Trình & Bảo Trì (Code Conventions & Maintenance Rules)

## Kiểm tra AI trên thiết bị — 05/11/2026

OnDeviceAiPanel ở Settings dùng snapshot read-only trong component, không tạo
persist/global store khác. DeviceProbe đọc Android /proc/meminfo + FileAccess.df,
không có RAM iOS thì unknown/fail-closed. Probe timeout3s, chặn dữ liệu sai/cũ,
recheck/foreground mới đọc lại. Không tải model, đổi routing hoặc gửi Cloud.
Candidate ngôn ngữ/RAM/disk là ngân sách an toàn ban đầu, chưa phải benchmark.
`hardwareEligible` không đủ để mở installer; runtime hiện not_integrated nên
canInstall=false. Không gọi keyword parser là LLM; text model không nhận ảnh/
audio. Thêm engine/dependency/native cần duyệt Rule0 riêng, không kế thừa quyền
bốn file Core của archive. [Báo cáo](../app/docs/eveSense/ho-so-du-an/bao-cao/on-device-ai-2026-11-05/README.md).


## Kho minh chứng Local + Drive — 05/11/2026

Mobile triển khai 4 preset opt-in, private files và metadata index Zustand v2 theo
đúng 4 file Core/protocol được duyệt. Không sửa common/navigation/native/dependencies.
Không thêm storage listeners hoặc đưa raw media/hội thoại vào store/config backup.
Lưu local trước Cloud; receipt phải khớp event/policy và đủ file IDs. Edge và thao tác
Chỉ lưu hồ sơ trên máy không gọi Cloud; không tự replay khi timeout/mất receipt.
Blueprint 06 canonical ở server/deploy/make hỗ trợ hóa đơn một ảnh, snapshot lời nhắn
opt-in và Sheets links. Ba policy khác có guide, chưa có scenario đã triển khai.
Không gọi static checks là Make/OCR/Google UAT. Video và preview PDF/audio tách sau.
Xem [kiểm chứng app](../app/docs/eveSense/ho-so-du-an/tai-lieu/kho-minh-chung-2026-11-05/IMPLEMENTATION_STATUS.md).

## Chống mất bản nháp — 05/11/2026

Guard đóng chat là state cục bộ EveSenseHome: giữ cả composer đang sửa/đang gõ,
ảnh/tệp và capture cho tới khi người dùng chọn bỏ. Dùng notice trong modal hiện
có để nút dừng ghi âm vẫn truy cập được; Back đóng viewer trước rồi hủy notice.
Không thêm persist/store protocol hoặc sửa Core/native/dependencies. Xem
[báo cáo](../app/docs/eveSense/ho-so-du-an/bao-cao/ui-bao-ve-ban-nhap-2026-11-05/README.md).

## Photo và draft chat — 04/11/2026

Phát triển cục bộ trong EveSenseHome: hook React quản lý draft, không thêm store
hoặc persist protocol. Sửa phải giữ composer chưa hoàn tất; xóa cần xác nhận,
không tác động dữ liệu tại đích. Viewer là overlay của modal hiện có, ẩn nội dung
phía sau khỏi touch/trợ năng. Không đổi Core/native/dependencies. Tài liệu và ảnh:
[đợt Telegram/Locket](../app/docs/eveSense/ho-so-du-an/bao-cao/ui-telegram-locket-2026-11-04/README.md).

## Checkpoint mobile — 04/11/2026

Nhật ký gửi được mở rộng cục bộ tại `app/src/screens/EveSenseHome`, chỉ đọc
metadata; bộ lọc/từ khóa/phân trang không thêm store, mạng hoặc replay. Quy ước
và ảnh kiểm chứng ở [báo cáo UI app](../app/docs/eveSense/ho-so-du-an/bao-cao/ui-than-thien-2026-11-04/README.md).
Các nút Home có nhãn; mic chỉ chạy ở completed press, hoạt động có nhãn ngắn
và chi tiết đầy đủ. Xử lý keyboard/status bar của Copilot chỉ áp dụng trong modal
tính năng, không đổi Base/native.
Commit repo app trước, sau đó cập nhật gitlink tại workspace; checkpoint này giữ
local theo chính sách nhánh hiện tại.

## 0. Quy Tắc Bất Khả Xâm Phạm: Không Tự Ý Sửa Đổi Code Base & Component Core (Phải Xin Phép Trước)

- **TUYỆT ĐỐI KHÔNG TỰ Ý SỬA ĐỔI, XÓA BỎ HOẶC THAY ĐỔI HÀNH VI** của các Component Core (`src/components/common/`: `AppHeader`, `AppButton`, `AppScreenLayout`, `ScreenWrapper`, `AppCard`, `AppText`, `AppInput`, `AppBottomNav`, `AppSearchBar`...), các hooks nền tảng hoặc cấu trúc Base khi chưa được người dùng cho phép rõ ràng.
- Khi người dùng phản hồi hoặc yêu cầu chỉnh sửa UI ở màn hình cụ thể, AI Agent **phải ưu tiên xử lý cục bộ** tại màn hình (`src/screens/<ScreenName>/...`) và file `styles.ts` tương ứng. Tuyệt đối không tự suy diễn rồi can thiệp làm thay đổi code Core dùng chung toàn app.
- Nếu thấy có vấn đề hoặc giải pháp tối ưu cần can thiệp tầng Core/Base, AI Agent **BẮT BUỘC PHẢI HỎI Ý KIẾN VÀ ĐƯỢC NGƯỜI DÙNG PHÊ DUYỆT RÕ RÀNG TRƯỚC** rồi mới được phép tiến hành.
- **Không tự ý bỏ tính năng/nút:** Tuyệt đối không xóa bỏ nút bấm, icon, prop đang chạy với lý do "tối giản hóa".
- Chi tiết xem tại: `.agents/rules/codebase-protection.md`.

## Kiến trúc Kho Lưu Trữ Nguyên Vẹn & Phân Tách Hạ Tầng (Intact Mobile Repo & Decoupled Architecture)

Dự án duy trì kho lưu trữ `App-CrossPlatform` là **mã nguồn nguyên vẹn của Ứng dụng Di động (Mobile App React Native 0.87, TypeScript)**:
- **Mobile App (`/`)**: Toàn bộ mã nguồn React Native (`src/`, `android/`, `ios/`, `__tests__/`, `package.json`) nằm trực tiếp tại thư mục gốc của repository `Tunhoclaptrinh/App-CrossPlatform.git` (nhánh `feat/evesense`), không lồng folder phụ, đảm bảo 100% chuẩn quy cách React Native CLI.
- **Hạ tầng Tự host Đồng hành (`server/` & `deploy/`)**: Trạm Enterprise Gateway (NestJS) và cấu hình Docker Compose được quản lý độc lập, được loại trừ qua `.gitignore` của app di động để khi phát hành mobile release không bị pha tạp mã nguồn backend.
- **Tài liệu (`docs/`)**: Lưu trữ toàn bộ sổ tay vận hành, kiến trúc bảo mật E2EE và quy chuẩn chất lượng.

## Phân nhánh base và sản phẩm

- `main` là React Native base dùng chung. Bắt đầu công việc phát triển sản phẩm trên nhánh riêng; EveSense dùng `feat/evesense`.
- Lưu các thay đổi sản phẩm thành commit trên nhánh tương ứng trước khi chuyển về base để working tree sạch. Không đưa toàn bộ tính năng/branding/domain EveSense vào `main`; các cải tiến base dùng lại được cần tách phạm vi, review và chạy đủ quality gates.
- Mọi nhánh sản phẩm vẫn tuân thủ các quy tắc base: `useAppStore`, `ScreenWrapper`, styles/token, i18n, đồng bộ README/CONVENTIONS/SKILL và kiểm tra lint/TypeScript/test.

## EveSense: cấu hình tác vụ và lưu bền

- Domain ở `src/types/evesense.ts`, catalog ở `src/constants/evesenseTemplates.ts`, schema/validation ở `src/utils/evesense.ts`. Template có phiên bản; mỗi lần cài tạo một `QuickTask` độc lập. ID cấu hình cục bộ không được tái sử dụng làm secret hay token giao thức.
- `useAppStore` là nơi duy nhất quản lý state và actions dùng chung. Store persist v1 giữ cấu hình không nhạy cảm; migrate từ v0 bảo toàn theme/ngôn ngữ/counter. Hydration lỗi hoặc schema tác vụ không tương thích phải báo lỗi và chặn chỉnh sửa; không âm thầm xóa dữ liệu hỏng.
- Actions `saveQuickTask`, `setQuickTaskPinned`, `moveQuickTask`, `removeQuickTask` trả Promise sau khi middleware persist ghi thành công. Mutation tác vụ được xếp tuần tự; ghi lỗi khôi phục mảng cấu hình trước đó và trả lỗi cho UI. Hydration status cập nhật bằng setter gốc, không ghi đè storage khi đọc thất bại.
- Thứ tự là vị trí trong `quickTasks`; thao tác lên/xuống chỉ đổi trong nhóm có cùng trạng thái ghim. Editor giữ draft cục bộ và chỉ commit qua action. `usePreventRemove` bảo vệ thay đổi chưa lưu; xóa cấu hình cần xác nhận và không được mô tả là xóa dữ liệu bên ngoài.
- Các màn hình EveSense dùng `ScreenWrapper`, styles ở file đi kèm, design tokens, `useThemeMode` và namespace `evesense` vi/en.
- Kiến trúc Tự động hóa & Trạm Gateway (`deploy/` & `server/`):
  - Hỗ trợ 6 kênh kết nối: `make`, `n8n`, `zapier`, `custom`, `device`, và `gateway` (Enterprise NestJS Gateway).
  - Không giới hạn nền tảng: Gateway có thể điều phối tới n8n, Make.com, Dify AI Agent, hoặc Webhook riêng.
  - Bảo mật hai đầu E2EE: Khi gửi tới Gateway với cờ `encryptionEnabled`, dữ liệu được đóng gói thành Crypto Envelope chuẩn `evesense-e2ee-v1` (AES-256 + HMAC-SHA256, Anti-Replay nonce và timestamp kiểm tra độ lệch 5 phút).
  - Tuân thủ phát hành Store: HTTP chỉ dùng trong mạng LAN private (app tự chặn HTTP công cộng bằng `classifyEndpoint`), Apple App Store miễn trừ EAR xuất khẩu mật mã (`ITSAppUsesNonExemptEncryption = false`). Cấm hardcode API secret trong client bundle.
  - Chuẩn Payload & Phân Luồng Tự Động Hóa (Make.com / n8n / Zapier):
    - Gói tin Kiểm tra Kết nối (`evesense.ping`, ~157 bytes): Chỉ chứa metadata kiểm tra đường truyền (`event`, `provider`, `timestamp`, `source`, `message`).
    - Gói tin Tác vụ Đa phương thức (`evesense.task.triggered`, ~420–450 bytes): Chứa đầy đủ ngữ cảnh (`taskName`, `templateId`, `triggerSource`, `sensorContext`, `note`, `data`, `hasImage`).
    - Quy chuẩn kịch bản Tự động hóa: Trong Make.com hoặc n8n, luôn đặt một bộ lọc (Filter) kiểm tra `event = evesense.task.triggered` trước nhánh ghi dữ liệu vào Google Sheets hoặc Notion để các lượt Ping kiểm tra không tạo dòng trống.
  - Quy chuẩn Màu Tương Phản WCAG AA cho Nút Bấm Primary:
    - Toàn bộ 6 bảng màu (`cyan`, `blue`, `emerald`, `violet`, `amber`, `rose`) ở cả chế độ Sáng và Tối được chuẩn hóa màu Primary đạt độ tương phản $\ge 4.7:1$ so với nền trắng (`#FFFFFF`). Đảm bảo text và icon trên các nút bấm Primary (`Chụp ảnh quét`, `Xác nhận gửi đi`, `Áp dụng Icon`) luôn hiển thị sắc nét màu trắng tinh tế, tuyệt đối không bị chuyển sang màu đen.
- Root stack mở `MainTabs` ngay gồm 4 tab điều hướng chuẩn: `EveSenseHome` (Tác vụ), `GestureVoiceSettings` (Cử chỉ & Macro cảm biến), `TemplateLibrary` (Thư viện mẫu & Kịch bản Make.com), `EveSenseSettings` (Cài đặt) dùng React Navigation bottom-tabs v7 và `AppBottomNav`. AppBottomNav nhận trạng thái thật từ navigator, phát tabPress/tabLongPress; Android Back về tab Tác vụ. TemplateDetails/QuickTaskEditor nằm trên root stack; lưu/xóa xong popTo MainTabs với screen EveSenseHome. Link thư viện/cài đặt/cử chỉ dùng nested linking; ID từ deep link vẫn kiểm tra lúc chạy.
  - Tối ưu Trải nghiệm Tìm kiếm & Thẻ Mẫu:
    - Trong Dynamic Island capsule (`AppHeader`), ẩn nút tròn quay lại `<` khi đang tìm kiếm để nhường không gian tối đa cho ô nhập liệu và nút "Hủy", tránh chật chội.
    - Thẻ Kịch Bản Make.com trong Thư viện: Tích hợp chạm để tự động sao chép đường dẫn kịch bản vào clipboard kèm haptic feedback và thông báo Toast.
    - Màn hình Chi tiết Mẫu: Phân cấp tiêu đề rõ ràng, trực quan hóa các trường thu nhận bằng biểu tượng (Camera, FileText) và huy hiệu trạng thái (Bắt buộc / Tùy chọn). Nút cài đặt mẫu ở chân trang đạt chuẩn tương phản cao WCAG AA.
- Dùng ScreenWrapper và AppScreenLayout với surface="theme" để thừa hưởng trọn vẹn bộ Base UI Apple Liquid Glass, phông nền cực quang AppleMeshBackground và thanh điều hướng nổi AppBottomNav kèm nút FAB trung tâm (Multimodal Sensing Trigger). Tab screens đặt bottomInset=false và dùng contentBottomInset để cuộn thoải mái không bị che bởi dock. `eveSenseStyles.ts` định nghĩa khoảng cách và bố cục nội dung dựa trên design tokens của base.
- AppCard, AppListItem/AppListGroup, AppDivider, CupertinoIconTile và EmptyState tái sử dụng UI base cho thẻ, danh sách, nhóm, phân cách, icon và trạng thái rỗng. Form dùng AppInput/AppSwitch/AppSegmentedControl/ConfirmDialog. Cải tiến base phải được commit trên main, chạy gates độc lập và merge main trước khi dùng API mới ở EveSense.
- Các nút đổi giao diện/ngôn ngữ nằm trong Cài đặt và gọi useAppStore; không tạo kho state riêng. Sắp xếp là trạng thái cục bộ của hub. Home/Splash và các route demo chỉ đăng ký trong development; link Bộ UI của base nằm trong Cài đặt. Test điều hướng dùng AppNavigator thật; test store giữ cơ chế lưu bền và phục hồi lỗi.
- Vòng lặp development Android: giữ `pnpm start` chạy ở một terminal, dùng `pnpm android` ở terminal khác. Fast Refresh xử lý thay đổi JS/TS; thay đổi native vẫn cần build lại. Khi app báo `Unable to load script`, kiểm tra Metro 8081, kết nối ADB reverse và trạng thái Fast Refresh trước khi kết luận lỗi build/cache. Đã kiểm chứng cập nhật component tự động trên emulator với Metro đang chạy.

Tài liệu này định nghĩa toàn bộ quy chuẩn lập trình, đặt tên file, cấu trúc mã nguồn, quản lý state tập trung, xử lý hiệu năng, validation và quy tắc bảo trì bắt buộc áp dụng cho dự án React Native này.

## Android development command

`npm run android` / `pnpm android` và các biến thể `android:fast`, `android:device` dùng `scripts/android.js`: tự bật Metro trong cùng terminal, đợi `/status` sẵn sàng rồi gọi CLI với `--no-packager`. Giữ Metro chạy sau khi cài app thành công; `Ctrl+C` dừng các tiến trình do lệnh tạo. Chỉ dùng lại Metro có header project root khớp dự án, không dừng Metro của terminal khác. Chuyển tiếp tùy chọn CLI, hỗ trợ `--port` / `RCT_METRO_PORT`, `--help` và `--no-packager` khi tự quản lý server.

Khi dùng lại Metro, giữ phiên Android sau khi CLI cài app kết thúc bằng cách kiểm tra `/status` mỗi 2 giây; thoát với lỗi nếu Metro dừng hoặc không còn phục vụ đúng dự án. Log Metro vẫn thuộc terminal gốc. Dọn timer khi thoát/lỗi; `Ctrl+C` kết thúc phiên theo dõi mà không dừng Metro bên ngoài. Kiểm thử hồi quy phải xác nhận phiên còn hoạt động sau build, dọn timer khi hủy/build lỗi và phát hiện server ngừng hoạt động.

---

## 1. 🚨 Quy Tắc Bảo Trì & Refactor Bắt Buộc

0. **Quy Tắc Bất Khả Xâm Phạm — Cấm Tự Ý Sửa Đổi Code Base / Component Core (Phải Xin Phép):**
   * **TUYỆT ĐỐI KHÔNG TỰ Ý SỬA ĐỔI, XÓA BỎ HOẶC BIẾN ĐỔI HÀNH VI** của bất kỳ Component Core (`src/components/common/*`: `AppHeader`, `AppButton`, `AppScreenLayout`, `ScreenWrapper`, `AppBottomNav`, `AppSearchBar`...), các hooks nền tảng hoặc kiến trúc Base khi chưa được người dùng cho phép rõ ràng.
   * Khi người dùng yêu cầu chỉnh sửa UI ở màn hình cụ thể, AI Agent **phải xử lý cục bộ** tại màn hình và file `styles.ts` đó.
   * Nếu thấy có vấn đề hoặc giải pháp tối ưu cần can thiệp tầng Core/Base, AI Agent **BẮT BUỘC PHẢI HỎI Ý KIẾN VÀ ĐƯỢC NGƯỜI DÙNG PHÊ DUYỆT RÕ RÀNG TRƯỚC** rồi mới được phép tiến hành.

1. **Bắt buộc cập nhật tài liệu:**
   * Cập nhật `README.md` (danh mục tính năng & hướng dẫn).
   * Cập nhật `docs/CONVENTIONS.md` (nếu có quy chuẩn mới).
   * Cập nhật `docs/DESIGN_SYSTEM_STANDARDS.md` (quy chuẩn kích thước & tokens base).
   * Cập nhật AI Agent Skill: `.agents/skills/react-native-base/SKILL.md`.
2. **Quy tắc bắt buộc khi chỉnh sửa Base Components:**
   * Mọi cập nhật prop, variant hoặc tạo mới Base Component **BẮT BUỘC** phải cập nhật đồng bộ vào `StorybookShowcase.tsx` (`src/screens/Details/components/StorybookShowcase.tsx`) và file unit test `__tests__/components.test.tsx`.
   * Tuân thủ triệt để bảng kích thước `ControlSize` (`sm`: 36px, `md`: 44px, `lg`: 52px). Cấm hardcode magic numbers.
3. **Bắt buộc qua 3 cổng kiểm định (Pre-flight Checklist):**
   * `npm run lint` -> **Phải đạt 0 errors, 0 warnings**.
   * `npx tsc --noEmit` -> **Phải đạt 0 errors (clean type check)**.
   * `npm test` -> **Toàn bộ test suites phải PASS 100%**.


---

## 2. Quy Chuẩn Tách Thư Mục Cho Component (1 Component - 1 Thư Mục Chuẩn Chỉ)

Mỗi component trong toàn bộ ứng dụng (kể cả trong `src/components/common/`, `src/components/toast/`, hay component con của màn hình `src/screens/<ScreenName>/components/`) **BẮT BUỘC** phải nằm trong một thư mục riêng mang tên component đó theo cấu trúc:

```text
ComponentName/
├── ComponentName.tsx    # Chỉ chứa logic render và state nội bộ của component
├── styles.ts            # Chỉ chứa StyleSheet.create() và style generators, CẤM inline styles hay inline StyleSheet
├── types.ts             # Chứa toàn bộ Props, Interfaces, Enums liên quan đến component
├── constants.ts         # (Tùy chọn) Chứa giá trị mặc định, thời gian animation...
└── index.ts             # Re-export sạch sẽ ComponentName, types và styles
```

### Quy tắc kế thừa hiệu ứng Kính Mờ (Liquid Glass Inheritance):
1. **Nền Mesh Background tập trung tại Base Template (`ScreenWrapper`)**: Toàn bộ ứng dụng dùng chung nền `ScreenWrapper`. Khi `themeStyle === 'apple-glass'`, `ScreenWrapper` tự động hiển thị `AppleMeshBackground` và đặt nền màn hình trong suốt (`transparent`). Tuyệt đối không chèn `AppleMeshBackground` thủ công ở từng màn hình đơn lẻ.
2. **Component Base tự động thích ứng Glass**: Các Base components (`AppCard`, `AppInput`, `AppSelect`, `AppSearchBar`, `ConfirmDialog`, `ThemeStudioModal`) tự động phát hiện `themeStyle === 'apple-glass'` qua store và chuyển đổi phong cách sang hiệu ứng kính mờ (semi-translucent background, specular highlight reflection border) mà không cần can thiệp code thủ công ở từng trang con.


---

## 3. Hệ Thống Type Cho API & Services (API Response Types)

Toàn bộ phản hồi từ server hoặc AI model phải được định kiểu chặt chẽ trong `src/services/api/types.ts` và export ra `src/types/`:

* `ApiResponse<T>`: Chuẩn phản hồi tổng quát gồm `data`, `error`, `status`, `ok`.
* `ApiError`: Chi tiết lỗi gồm `code`, `message`, `statusCode`, `details`.
* `PaginatedResponse<T>`: Phân trang gồm `items`, `total`, `page`, `pageSize`, `totalPages`, `hasMore`.
* `PaginationParams`: Tham số truy vấn `page`, `limit`, `search`, `sortBy`, `order`.
* `RequestOptions`: Cấu hình fetch bổ sung `timeout`, `headers`, `params`.
* `AiChatRequest` & `AiChatResponse`: Tham số gửi và nhận từ các mô hình AI ngôn ngữ lớn.
* **`apiClient` (`src/services/api/apiClient.ts`)**: Universal HTTP Client hỗ trợ đầy đủ `get`, `post`, `put`, `patch`, `delete` và `upload` (multipart/form-data cho tải tệp/ảnh), tự động gán Bearer token và xử lý timeout bằng `AbortController`.
* **Cấu hình môi trường (`.env.example`)**: Tệp mẫu khai báo các biến môi trường (`API_BASE_URL`, `WEBSOCKET_URL`, `CRYPTO_SHARED_SECRET`, `AI_API_KEY`...).

---

## 4. Quản Lý State Tập Trung (Unified Global Store)

* **Toàn bộ dữ liệu dùng chung giữa các màn hình BẮT BUỘC nằm trong `useAppStore` (`src/hooks/useAppStore.ts`)**:
  * **Chế độ giao diện (Theme):** `themeMode` ('system' | 'light' | 'dark'), `setThemeMode()`, `toggleTheme()`.
  * **Ngôn ngữ (Language):** `language` ('vi' | 'en'), `setLanguage()` (tự động đồng bộ với `i18n.changeLanguage()`).
  * **Phiên người dùng (User Session):** `user` (User | null), `setUser()`, `logout()`.
  * **Chỉ số / Metrics:** `counter`, `increment()`, `reset()`.
* **Cơ chế lưu trữ:** `useAppStore` sử dụng middleware `persist` của Zustand kết hợp với `AsyncStorage`, tự động nạp lại dữ liệu (rehydrate) khi mở lại app.
* **Cài đặt Giọng nói & Cử chỉ Không gian (Voice & Gesture Protocols):**
  * `voiceSettings`: Quản lý kích hoạt giọng nói rảnh tay (`wakeWordEnabled`, wake word `"Hey Eve"`), tự động đọc phản hồi (`autoTtsEnabled`), chế độ hỏi đáp liên tục đa chiều (`continuousChatEnabled`), và giọng đọc AI Neural (`voicePersona`: `'eve-female'` | `'eve-male'` | `'eve-synth'`).
  * `gestureSettings`: Quản lý cảm biến gia tốc và ma trận gán cử chỉ thành Action Node: Lắc máy (`shakeToTrigger`, `shakeAction`: `'task_field' | 'task_expense' | 'task_inventory' | 'voice_assistant' | 'quick_capture' | 'none'`, `shakeSensitivity`: `'low' | 'medium' | 'high'`), chạm đúp khung ngắm (`doubleTapViewfinder`, `doubleTapAction`), nhấn giữ để đàm thoại (`holdToTalk`, `holdToTalkAction`), và phản hồi xúc giác không gian (`spatialHaptics`).
  * `dispatchTaskEvent`: Đóng gói ngữ cảnh cảm biến (`sensorContext`: `motion`, `batteryLevel`, `location`) và nguồn kích hoạt (`triggerSource`: `'manual_fab' | 'shake_gesture' | 'double_tap' | 'push_to_talk' | 'voice_wake' | 'quick_chip'`) vào payload gửi tới Webhook hoặc trạm Gateway E2EE.
  * `assistantMessages`: Lưu trữ lịch sử chuỗi tương tác hỏi đáp đa phương thức hai chiều giữa người dùng và Trợ lý AI (`AssistantMessage[]`).
* **Quy chuẩn Animation Sóng Âm & Hiệu Năng 60 FPS (Native Driver Protocol):**
  * Mọi hiệu ứng visualizer sóng âm động (Voice Waveform) **BẮT BUỘC** sử dụng `transform: [{ scaleY }]` kèm `useNativeDriver: true`. Tuyệt đối không animate trực tiếp thuộc tính `height` với `useNativeDriver: false` trên JS thread để giữ luồng giao diện hoàn toàn idle và 60 FPS mượt mà.
  * Mọi màn hình cài đặt cảm biến phải có công cụ kiểm thử trực tiếp (Thử Micro & Sóng âm, Thử lắc máy mô phỏng gia tốc kế).

---

## 5. Khả Năng Chống Sập & Ngoại Tuyến (Crash & Offline Resilience)

* **`ErrorBoundary` (`src/components/common/ErrorBoundary/`)**: Bọc ngoài cùng toàn bộ cây component trong `App.tsx`. Khi có lỗi crash JavaScript runtime, thay vì sập app ra màn hình chính, hệ thống sẽ hiện giao diện thông báo lỗi lịch sự kèm nút "Thử Lại".
* **`useDoubleBackExit` (`src/hooks/useDoubleBackExit.ts`)**: Hook tùy chọn cho luồng cần chặn thoát nhầm. `HomeScreen` hiện là showcase nằm dưới hub EveSense, dùng Back thông thường; không gắn handler thoát app vào màn hình con hoặc handler còn hoạt động khi màn hình mất focus.
* **`OfflineBanner` & `useNetworkStatus`**: Tự động phát hiện khi mất kết nối mạng và hiển thị cảnh báo mỏng, hỗ trợ chạm để thử kết nối lại.

---

## 6. Hộp Thoại & Điều Khiển Biểu Mẫu (Dialogs & Form Controls)

* **`ConfirmDialog` (`src/components/common/ConfirmDialog/`)**: Thay thế cho `Alert.alert` mặc định của hệ điều hành, hỗ trợ hành động phá hủy (nút đỏ), trạng thái chờ (loading spinner) và thiết kế hài hòa theo Theme.
* **`AppCheckbox` (`src/components/common/AppCheckbox/`)**: Hộp kiểm chọn tùy biến cho điều khoản sử dụng hoặc danh sách việc cần làm.
* **`AppSwitch` (`src/components/common/AppSwitch/`)**: Nút gạt bật/tắt thiết lập kèm nhãn và mô tả phụ.

---

## 7. Xác Thực Dữ Liệu Với Zod & Song Ngữ (Validation Protocol)

* **Bilingual Zod Schemas (`src/utils/schemas.ts`)**: Định nghĩa schema chặt chẽ cho toàn bộ biểu mẫu và API payload (`loginSchema`, `registerSchema`, `searchSchema`). Các thông điệp lỗi được liên kết trực tiếp với key đa ngôn ngữ (`validation.emailRequired`, `validation.passwordMin`...).
* **`validateWithZod(schema, data, t?)` Helper**: Parse dữ liệu và chuyển lỗi Zod thành dạng `Record<string, string>` ({ email: "Lỗi...", password: "..." }). Khi truyền hàm `t` từ `useTranslation()`, thông báo lỗi sẽ tự động dịch sang ngôn ngữ người dùng đang chọn (VI/EN).
* **Fast Regex Validators (`src/utils/validators.ts`)**: Cung cấp hàm kiểm tra nhanh không đồng bộ: `isValidEmail`, `isValidVietnamesePhone` (đầu 03, 05, 07, 08, 09 hoặc +84), `isValidPassword`, `isValidUrl`, `isNumberOnly`.

---

## 8. Chuẩn Hóa Đa Ngôn Ngữ Song Ngữ (Bilingual i18n Standardization)

* **Cấu trúc namespace chặt chẽ trong `src/i18n/locales/` (`vi.json` & `en.json`)**:
  * `common`: Các từ khóa thông dụng (`welcome`, `save`, `cancel`, `confirm`, `delete`, `retry`, `loading`, `empty`, `search`, `language`, `theme`, `dark`, `light`...).
  * `validation`: Toàn bộ thông báo kiểm tra dữ liệu đầu vào.
  * `network`: Trạng thái mất kết nối và thử lại.
  * `home`, `details`, `splash`: Nội dung hiển thị riêng theo từng màn hình.
  * `dialogs`: Tiêu đề và nội dung các hộp thoại xác nhận.
* **Quy tắc bất di bất dịch**: Tuyệt đối không hardcode văn bản hiển thị cho người dùng. Luôn gọi qua `t('namespace.key')`.

---

## 9. Cảm Biến Thiết Bị & Phản Hồi Rung (Haptics Vibration Feedback)

* **`haptics` (`src/utils/haptics.ts`)**: Tích hợp xúc giác rung phản hồi tự nhiên qua React Native `Vibration` API:
  * Cơ chế an toàn chủ động (Fault-tolerant): Tự động kiểm tra quyền `android.permission.VIBRATE` trên Android qua `PermissionsAndroid.check` trước khi gọi để ngăn ngừa crash `SecurityException` từ native Android Binder IPC.
  * `haptics.light()`: Rung nhẹ khi chạm nút, bật/tắt checkbox, switch, chuyển theme.
  * `haptics.medium()`: Rung vừa khi mở hộp thoại xác nhận, mở menu.
  * `haptics.heavy()`: Rung mạnh cho hành động quan trọng hoặc cảnh báo.
  * `haptics.success()`: Chuỗi xung nhịp đôi báo thành công.
  * `haptics.error()`: Chuỗi xung nhịp báo thao tác thất bại hoặc lỗi validate.
  * `haptics.cancel()`: Dừng rung ngay lập tức.

---

## 10. Quản Lý & Xuất Nhập File Cục Bộ (Local File I/O & Native Share)

* **`fileService` (`src/services/file/fileService.ts`)**: Quản lý lưu trữ tập tin cục bộ dựa trên C++ JSI SQLite (`app_files` table):
  * `saveFile(filename, content, mimeType)`: Lưu trữ văn bản, dữ liệu chuỗi hoặc base64.
  * `readFile(filename)`: Đọc nội dung file dạng string (trả về null nếu không tồn tại).
  * `saveJson<T>(filename, data)`: Lưu trữ Object dưới dạng file JSON chuẩn hóa.
  * `readJson<T>(filename)`: Đọc và tự động parse JSON thành Type an toàn.
  * `deleteFile(filename)`: Xóa file khỏi hệ thống lưu trữ.
  * `listFiles()`: Lấy danh sách toàn bộ file trong máy kèm kích thước và thời gian cập nhật.
  * `exportFile(filename)`: Xuất và chia sẻ file ra bên ngoài ứng dụng thông qua **Native OS Share Sheet** (`shareHelper.shareText`).

---

## 11. Tối Ưu Hiệu Năng & Tránh Spam Sự Kiện (Performance & UX)

* **`OptimizedList` (`src/components/common/OptimizedList/`)**:
  * FlatList bọc sẵn các cờ tối ưu: `removeClippedSubviews={true}`, `maxToRenderPerBatch={10}`, `windowSize={7}`, `initialNumToRender={10}`.
  * Tích hợp sẵn `ListEmptyComponent` (`EmptyState`), loading spinner, footer loading more và Pull-to-Refresh.
* **`AppSearchBar` (`src/components/common/AppSearchBar/`)**:
  * Tích hợp sẵn `useDebounce` (mặc định 350ms) để không bắn search query liên tục mỗi ký tự.
  * Tích hợp nút Xóa nhanh và nút Filter.
* **`removeVietnameseTones()` (`src/utils/formatters.ts`)**:
  * Chuẩn hóa chuỗi tiếng Việt có dấu thành không dấu để người dùng gõ "pho bo" vẫn tìm ra "Phở Bò".
* **`useThrottleCallback()` (`src/hooks/useThrottle.ts`)**:
  * Giới hạn tần suất bấm nút (ví dụ 1.5s/lần) để ngăn người dùng bấm liên tục nút "Đặt hàng", "Thanh toán", hoặc "Gửi form".

---

## 12. Quyền Thiết Bị & Deep Linking

* **`permissions` (`src/utils/permissions.ts`)**: Trợ thủ xin cấp quyền máy ảnh (`requestCamera`), thư viện ảnh (`requestPhotoLibrary`), thông báo (`requestNotifications`), microphone (`requestMicrophone`), và vị trí (`requestLocation`).
* **`linking` (`src/navigation/linking.ts`)**: Cấu hình mở màn hình từ URL scheme và universal link (`reactnative://` hoặc `https://...`).

---

## 13. Định Danh & Bảo Mật Dữ Liệu (ID Generation & Cryptography)

* **Tạo Khóa Định Danh (`src/utils/id.ts`)**:
  * `generateId(prefix?)`: Chuẩn RFC4122 UUID v4 cho unique keys và database primary keys.
  * `generateNanoId(size?)`: Chuỗi định danh ngắn gọn an toàn trên URL.
  * `generateShortCode(length?)`: Mã 6 ký tự viết hoa/số dành cho OTP, mã tra cứu.
  * `generateTimestampId(prefix?)`: Khóa định danh sắp xếp theo thứ tự thời gian.
* **Mã Hóa Đối Xứng & Băm Dữ Liệu (`src/utils/crypto.ts`)**:
  * `hashString(text)`: Tạo mã băm SHA-256 thuần TypeScript/JS.
  * `encryptString(text, key)` & `decryptString(cipher, key)`: Mã hóa bảo mật chuỗi nhạy cảm.
  * `secureStorage` (`src/services/storage/secureStorage.ts`): Tự động mã hóa trước khi ghi vào AsyncStorage và tự giải mã khi đọc ra.

---

## 14. Xác Thực Sinh Trắc Học (Biometric Authentication)

* **`biometricService` (`src/services/biometrics/`)**:
  * `isSensorAvailable()`: Tự động kiểm tra phần cứng cảm biến (Face ID / Fingerprint / Touch ID).
  * `authenticate(options)`: Mở hộp thoại quét sinh trắc học kèm phản hồi rung Haptic, hỗ trợ chuyển đổi mượt mà giữa môi trường giả lập (fallback confirmation) và thiết bị thật có native module.

---

## 15. Cử Chỉ Màn Hình & Chuyển Động Thông Minh (Smart Touch & Motion Gestures)

* Toàn bộ logic cử chỉ được gom gọn tập trung trong module `src/hooks/useGestures.ts`:
  * **`useSwipeGesture`**: Xây dựng trên nền `PanResponder` chuẩn New Architecture, nhận diện vuốt 4 hướng (Trái, Phải, Lên, Xuống) có ngưỡng cản `threshold` và phản hồi rung.
  * **`useDoubleTap`**: Nhận diện chạm 2 lần liên tiếp (dưới 300ms) để tương tác nhanh.
  * **`useShakeDetection`**: Lắng nghe cảm biến gia tốc lắc điện thoại, kích hoạt phản hồi xúc giác rung mạnh (`haptics.heavy()`), cơ chế Cooldown (mặc định 1000ms) chống lặp và hàm `simulateShake()` cho máy ảo / lập trình viên kiểm thử.
* **`GestureCard` (`src/components/common/GestureCard/`)**:
  * Component khung chứa cử chỉ trực quan chuẩn UI Mobile.

---

## 16. Cầu Nối Widget & In-App Webview (Widget Bridge & Webview)

* **`widgetBridgeService` (`src/services/widget/`)**:
  * `syncWidgetData()`: Đóng gói trạng thái ứng dụng (active count, status, headline) và xuất file `widget_snapshot.json` để Android `AppWidgetProvider` hoặc iOS `WidgetKit` đọc dữ liệu.
* **`AppWebView` (`src/components/common/AppWebView/`)**:
  * Khung sườn hiển thị web tích hợp sẵn thanh địa chỉ bảo mật, nút mở trình duyệt ngoài (`browserHelper.openUrl`) và sẵn sàng đón nhận `react-native-webview` khi kích hoạt native.

---

## 17. Phong Cách Thiết Kế Apple iOS 18 Cupertino & Liquid Glass (Apple Glass Theme)

* **Thiết kế mô-đun, có thể bật/tắt (Toggleable Theme Style)**:
  * Không làm phá vỡ cấu trúc CSS phẳng mặc định của ứng dụng.
  * Được điều khiển tập trung qua `useAppStore`: `themeStyle: 'default' | 'apple-glass'`, `toggleThemeStyle()`.
* **Design Tokens Chuẩn Apple (`src/constants/appleTheme.ts`)**:
  * `AppleColors`: Bảng màu hệ thống Apple (systemBlue, systemPurple, systemTeal, systemMint, systemOrange, glassLight, glassDark...).
  * `AppleGlassTokens`: Độ mờ Frosted Glass (`blurIntensity: 25`), viền phản xạ ánh sáng (Specular Highlight Border `glassBorderLight/Dark`), và độ cong liên tục (`borderRadius: 22` Apple Squircles).
* **Component `GlassCard` (`src/components/common/GlassCard/`)**:
  * Thẻ kính mờ chất lượng cao với viền phản quang và hiệu ứng hào quang góc (Subtle Corner Glow Accent).

---

## 18. Kiến Trúc Kết Nối Thời Gian Thực Đa Nền Tảng (Universal Real-Time)

* **Universal WebSocket Engine (`src/services/realtime/socketService.ts`)**:
  * **Tự động kết nối lại (Auto-reconnect with Exponential Backoff)**: Tự thử lại tối đa 5 lần với thời gian chờ lũy thừa (1s, 2s, 4s, 8s, 10s) khi mất mạng.
  * **Hàng đợi ngoại tuyến (Offline Message Queue)**: Tự động lưu tin nhắn khi mất kết nối và tự động gửi (flush) ngay khi kết nối lại thành công.
  * **Giám sát nhịp tim (Heartbeat Ping/Pong)**: Gửi gói tin ping định kỳ mỗi 30s để duy trì kết nối qua NAT / Firewall của nhà mạng.
  * **Bộ lắng nghe sự kiện có định kiểu (Typed Event Pub/Sub)**: `socketService.on(event, listener)`, `off(event, listener)`, `emit(event, data)`.
  * **Theo dõi trạng thái kết nối**: `socketService.onStateChange((state) => ...)`.
* **Tài liệu tham khảo chuyên sâu**: Chi tiết so sánh WebSocket vs. Server-Sent Events (SSE) vs. WebRTC nằm tại `docs/REALTIME_GUIDE.md`.

---

## 19. Chuẩn Mã Hóa Tương Thích Server Backend (Server Crypto Standard)

* **Định Dạng Payload Chuẩn `AESP256:iv:salt:ciphertext:tag` (`src/utils/crypto.ts`)**:
  * `cryptoHelper.encryptForServer(plainText, secretKey)`: Tạo payload chuẩn gồm IV 16 bytes, Salt 8 bytes ngẫu nhiên, Ciphertext Base64 và Auth Tag 16 ký tự băm kiểm tra tính toàn vẹn.
  * `cryptoHelper.decryptFromServer(payload, secretKey)`: Tự động xác thực Auth Tag trước khi giải mã. Nếu key sai hoặc dữ liệu bị sửa đổi, hàm trả về `null`.
* **Tương thích 100% với Backend**:
  * Sẵn sàng tích hợp ngay với Node.js, Python, Java Spring Boot và Go.
  * Chi tiết mã nguồn mẫu trên các ngôn ngữ backend nằm tại `docs/SERVER_ENCRYPTION_GUIDE.md`.

---

## 20. Nguyên Tắc Thiết Kế Giao Diện (Zero Inline Styles)

* **CẤM tuyệt đối viết Inline Styles** trong file JSX/TSX. Lỗi này bị kiểm soát nghiêm ngặt bởi ESLint rule `react-native/no-inline-styles`.
* Mỗi màn hình và mỗi component phải có file `styles.ts` riêng biệt và tạo qua `StyleSheet.create()`.
* Luôn sử dụng Design Tokens từ `@/constants`:
  * `Colors.light` / `Colors.dark`
  * `AppleColors` / `AppleGlassTokens`
  * `Spacing` (xxs: 2, xs: 4, sm: 8, md: 16, lg: 24, xl: 32, xxl: 48, huge: 64)
  * `BorderRadius` (none: 0, sm: 4, md: 8, lg: 12, xl: 16, xxl: 24, full: 999, pill: 9999)
  * `Typography` (header, title, subtitle, body, caption, overline)
  * `Shadows` (sm, md, lg)

---

## 21. Nguyên Tắc Đặt Tên (Naming Conventions)

| Đối tượng | Quy tắc | Ví dụ |
| :--- | :--- | :--- |
| **Thư mục Component** | PascalCase | `AppHeader/`, `OptimizedList/`, `GlassCard/` |
| **Component Files** | PascalCase | `AppHeader.tsx`, `OptimizedList.tsx`, `GlassCard.tsx` |
| **Hook Files** | camelCase, tiền tố `use` | `useAppStore.ts`, `useGestures.ts`, `useDebounce.ts` |
| **Service / Util Files** | camelCase | `apiClient.ts`, `socketService.ts`, `crypto.ts` |
| **Styles / Types Files** | camelCase | `styles.ts`, `types.ts`, `constants.ts` |
| **TypeScript Types/Interfaces** | PascalCase | `User`, `ServerEncryptedPayload`, `SocketMessage` |
| **Constants / Enums** | UPPER_SNAKE_CASE hoặc PascalCase | `AppleColors.systemBlue`, `STORAGE_KEYS.AUTH_TOKEN` |

---

## 22. Chuẩn Hóa Nút Bấm & Hệ Thống Icon SVG (AppButton & Lucide Icons)

* **Chuẩn hóa nút bấm qua `AppButton` (`src/components/common/AppButton/`)**:
  * **CẤM tuyệt đối sử dụng nút bấm từ thư viện `react-native-paper` (`<Button>`)**: Thư viện này sử dụng icon font vector truyền thống, trên kiến trúc mới (React Native 0.76+ New Architecture) sẽ bị lỗi mất font và hiển thị ô vuông rỗng `[ ]`.
  * Toàn bộ thao tác bấm trong ứng dụng phải dùng `AppButton`.
  * **7 Biến thể phong cách (Variants)**: `primary`, `secondary`, `outline`, `tonal`, `danger`, `ghost`, `glass`.
  * **3 Kích thước chuẩn (Sizes)**: `sm` (gọn gàng), `md` (chuẩn), `lg` (to nổi bật).
  * **Hỗ trợ Icon SVG**: Truyền trực tiếp qua `leftIcon` hoặc `rightIcon` sử dụng thư viện `lucide-react-native` (đảm bảo hiển thị sắc nét 100%, không phụ thuộc font linking native).
  * **Tích hợp xúc giác rung (Haptics)**: `AppButton` tự động kích hoạt phản hồi rung xúc giác nhẹ (`haptics.light()`) khi bấm, tạo cảm giác bấm chân thực như ứng dụng Apple gốc.

---

## 23. Đồng Bộ Hóa Toàn Diện Chế Độ Sáng/Tối (Theme Mode Synchronization)

* **CẤM gọi trực tiếp `useColorScheme()` từ `react-native` trong các components**:
  * `useColorScheme()` của hệ điều hành không nắm bắt được việc người dùng chủ động chuyển chế độ Sáng / Tối trong cài đặt app, dẫn đến xung đột màu sắc (giao diện nửa tối nửa sáng, nhấp nháy màn hình).
* **Bắt buộc dùng hook chuẩn `useThemeMode()` (`src/hooks/useThemeMode.ts`)**:
  * Hook này tự động lấy trạng thái từ Zustand Store `useAppStore` và kết hợp với chế độ hệ thống khi ở chế độ `'system'`.
  * Đảm bảo toàn bộ 20+ components và các màn hình chuyển đổi màu sắc đồng thời, mượt mà và chuẩn xác 100%.

---

## 24. Kiến Trúc Atomic Design (Atoms, Molecules, Organisms, Templates)

Toàn bộ hệ thống giao diện trong `src/components/` phân định rõ 4 tầng phân cấp:
1. **Atoms (Nguyên tử)**: `AppText`, `AppBadge`, `AppLogo`, `Skeleton`, `CupertinoIconTile`, `AppleMeshBackground`.
2. **Molecules (Phân tử)**: `AppButton`, `AppInput`, `AppSelect`, `AppSearchBar`, `AppSwitch`, `AppCheckbox`, `EmptyState`.
3. **Organisms (Sinh vật)**: `AppCard`, `GlassCard`, `AppleGlassCard`, `GlassTile`, `WidgetCard`, `GestureCard`, `AppHeader`, `ConfirmDialog`, `LoadingOverlay`, `OfflineBanner`, `OptimizedList`, `ThemeStudioModal`, `AppWebView`.
4. **Templates (Bố cục)**: `ScreenWrapper`.

---

## 25. Quy Chuẩn Tách File Style Độc Lập (Strict Style Separation)

* **CẤM viết inline `StyleSheet.create` bên trong file component `.tsx`**.
* Mọi component (kể cả showcase component trong màn hình) bắt buộc tách styles sang file riêng:
  * Component độc lập: `src/components/common/<ComponentName>/styles.ts`
  * Component con của màn hình: `src/screens/<ScreenName>/components/<ComponentName>/styles.ts`
* Luôn sử dụng hàm sinh style động nhận `(themeColors, radiusTokens, isDark)` để đảm bảo khả năng đáp ứng tức thì với các chế độ giao diện.

---

## 26. Chuẩn Nút Bấm & Bề Mặt Kính Mờ Apple Liquid Glass

* Nút bấm `AppButton` biến thể `variant="glass"` và các bề mặt `GlassCard`, `AppleGlassCard` bắt buộc tích hợp:
  * Bán trong suốt chống lóa: `rgba(255, 255, 255, 0.78)` (Light) và `rgba(255, 255, 255, 0.09)` (Dark).
  * Viền phản xạ Specular Highlight quang học (`height: 1.2px`) trên đỉnh cạnh vát.
  * Bóng đổ khuếch tán mềm (Ambient Occlusion).




## Kiểm thử với pnpm

- Jest phải cho phép đi qua `node_modules/.pnpm/` trước khi áp dụng danh sách package cần transform, để React Native preset chạy được với cả npm và pnpm.
- Kiểm tra Atomic Design theo public API hiện tại: `GlassTile`, `AppleGlassCard`; `GlassCard` cũ không còn được export.

## LayoutAnimation trên New Architecture

React Native 0.87 không cần bật `UIManager.setLayoutAnimationEnabledExperimental`. Không gọi API no-op này khi import module vì cảnh báo development có thể che giao diện; tiếp tục dùng `LayoutAnimation.configureNext` cho các thao tác cần animation.

## Chọn ngày, nhập dài và tích hợp điều hướng

Dùng `AppDateTimeInput` cho ngày/giờ native, `AppInput multiline` cho ghi chú/nội dung dài. Tích hợp navigator qua API `AppBottomNav`, phát cả tabPress và tabLongPress, giữ trạng thái selected/disabled. Tôn trọng cấu hình giảm chuyển động và haptics. AppHeader size dùng ControlSize và Spacing.

## Theme của NavigationContainer

Đồng bộ NavigationContainer với `useThemeMode()` bằng theme được memoize; giữ nguyên fonts và các thuộc tính mặc định của React Navigation. Màu nền kính phải trong suốt để không che mesh của base.

### Ô nhập dài, header căn trái và segmented control

AppInput nhiều dòng mặc định dùng bo góc card, kể cả preset pill; vẫn tôn trọng borderRadius truyền rõ ràng. AppHeader căn trái bỏ khoảng trống đầu nếu không có back/action. AppSegmentedControl cung cấp trạng thái chọn/vô hiệu hóa cho trợ năng và tôn trọng tùy chọn haptics toàn cục.


## Shared screen composition and product branches

Prefer the base UI before building product UI: AppScreenLayout/ScreenWrapper, AppHeader, AppNavigationTabBar/AppBottomNav, AppCard, AppListItem/AppListGroup, AppDivider, EmptyState and the existing form controls. Product screens own business data, translated labels and navigation destinations.

- AppScreenLayout composes ScreenWrapper + AppHeader, standard content spacing and a fixed footer. Conditional null/boolean footers reserve no space; Storybook demonstrates both variants. It owns the top safe area through AppHeader; set bottomInset=false when a tab bar handles the bottom inset. ScreenWrapper header/footer stay outside the scrolling body; keyboard avoidance uses padding on iOS and height on Android.
- AppNavigationTabBar connects AppBottomNav to React Navigation bottom-tabs v7. Item keys are route names; selection comes from navigator state, tabPress can be prevented, long press is emitted and the bar hides for the keyboard. Render it as a React element in a stable tabBar callback. Applications supply labels/icons and their own typed route lists.
- Use surface="solid" on AppScreenLayout, AppCard and AppListGroup for opaque semantic surfaces without resetting the saved glass theme or accent. The default surface="theme" preserves existing behavior. AppCard accepts token-based gap and forwards accessibility/test/disabled props. AppListItem preserves disabled button semantics and respects the global haptics preference.
- Storybook's shared layout preview uses a real independent tab navigator. Base component tests cover safe area composition, accessible disabled actions and navigation events.
- Develop generic improvements on main (or a dedicated base branch), update README/CONVENTIONS/SKILL/Storybook/tests, run lint + tsc + tests, then commit the base change. Merge main into product branches before using the new API. Keep branding, domain types/store data and product routes out of base commits. Synchronize shared changes through Git; do not maintain copied components in each app.

## EveSense Design Guidelines & Floating Dock Bottom Inset Standards

- **Minimal Ambient Canvas:** Khi thiết kế màn hình trải nghiệm cao cấp (EveSense/iOS 18), ưu tiên sử dụng `AppleMeshBackground` biến thể `'minimal'` với độ mờ radial quang học từ 5% đến 11% trên nền dịu nhẹ `#FAFBFD` (hoặc `#0B0F19` trong Dark Mode), tránh các mảng màu neon chói gắt gây rối mắt người dùng.
- **Hệ thống Flat Pastel Badge:** Biểu tượng danh mục tính năng (Hóa đơn, Lưu trữ đồ vật, Lịch hẹn, Sự cố...) sử dụng Icon vector Lucide phẳng đặt trên nền container pastel có độ trong suốt dịu `rgba(..., 0.08 - 0.14)`, bo góc chuẩn `BorderRadius.md` (12px), loại bỏ hoàn toàn dập nổi 3D hoặc bóng đổ cộm.
- **Khoảng đệm cuộn an toàn cho Floating Dock:** Khi sử dụng thanh điều hướng đáy dạng viên thuốc nổi (`floating-pill` / `frosted-glass`), mọi màn hình cuộn phải cấu hình `contentContainerStyle` có `paddingBottom: 120px - 140px` (hoặc `Spacing.massive * 2 + Spacing.lg`) để đảm bảo các thành phần cuối danh sách và các nút thao tác không bị thanh dock che khuất.
- **Đa ngôn ngữ hóa triệt để (100% i18n):** Mọi nhãn chuỗi, prompt hướng dẫn OCR, trạng thái cảm biến, và thông báo modal xác thực phải được định nghĩa đầy đủ trong cả `src/i18n/locales/vi.json` và `src/i18n/locales/en.json`.

## Swipe actions on list cards
Use `AppSwipeableRow` from the common barrel with controlled `open` and `onOpenChange`. Keep one open row ID in the list and close it on vertical scrolling, navigation, filters or busy state. Actions accept translated labels, icon slots, disabled/destructive flags and callbacks. Full swipes only reveal; deletion must still require explicit confirmation. Provide equivalent accessible card actions or a labelled menu button. Reuse PanResponder horizontal intent checks so vertical scrolling/taps remain native. The component uses global theme/accent/radius and both system and saved reduced-motion preferences.

- **Tài Liệu Vận Hành & Đấu Nối Master Guide:** Chi tiết toàn diện về phân tích kiến trúc 3 tầng, hướng dẫn đấu nối Make.com / n8n / Docker Gateway, payload JSON schema, và lộ trình phát triển được lưu tại [HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md](file:///home/tuant-ubuntu-hp/Projects/Study/App-CrossPlatform/docs/eveSense/HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md).

### Kho Kịch Bản Tự Động Hóa & Trợ Lý Ảo Gemini AI Copilot (2026-11-03)

- **Trợ Lý Ảo Đàm Thoại 2 Chiều & Đính Kèm File (`MultimodalDialogueSheet`):**
  - Mở rộng khung đối thoại trợ lý ảo với nút đính kèm file/ảnh (biểu tượng kẹp ghim `Paperclip`) kèm thanh xem trước định dạng viên thuốc (attachment preview pill) hiển thị tên tệp và kích cỡ.
  - Hỗ trợ đối thoại hỏi đáp ngữ cảnh tự nhiên (kiểm tra tính hợp lệ hóa đơn, đối soát thuế VAT, kiểm tra hạn mức ngân sách tháng, kiểm tra định mức xe công vụ).
  - Khi gửi tác vụ, trường `hasImage`, `imageUri`, `fileName` được đóng gói trong payload để chuyển tiếp sang hệ thống tự động hóa.
- **Quy Chuẩn Lọc Bỏ Gói Tin Ping Tự Động (Clean Ping Filter Rule):**
  - Mọi kịch bản kết nối Make.com hoặc webhook bên ngoài bắt buộc phải có Bộ lọc (`Filter: taskName Exists` hoặc `event != "evesense.ping"`). Các lệnh bấm "Gửi thử" (Test Ping) từ ứng dụng sẽ lập tức nhận phản hồi `HTTP 200 OK` mà không ghi các dòng trống `%` vào Google Sheets hay cơ sở dữ liệu.
- **Kho Blueprint Mẫu Chuẩn Cho Make.com (`deploy/make/workflows/`):**
  - `01_gemini_smart_expense_copilot.json`: Bóc tách hóa đơn, lọc sạch Ping, đối soát VAT 8% và ghi vào Google Sheets kèm lời khuyên tài chính từ Gemini 1.5 Flash.
  - `02_gemini_vision_drive_catalog.json`: Nhận ảnh đính kèm từ điện thoại, upload Google Drive, Gemini Vision phân tích thị giác và ghi bảng tính.
  - `03_field_incident_gemini_copilot.json`: Lắc máy báo sự cố hiện trường, Gemini AI phân tích rủi ro và bắn Gmail khẩn cấp kèm checklist an toàn.
  - `04_conversational_ai_chat.json`: Trợ lý đối thoại 2 chiều hỏi đáp trực tiếp qua Webhook với lịch sử ngữ cảnh.
  - Toàn bộ danh mục 4 blueprint này được đồng bộ và hiển thị trực quan trong màn hình **Thư viện mẫu (`TemplateLibraryScreen`)**.

### Reviewed Android build dependencies (2026-11-02)

Declare the Babel export-namespace plugin and RN-matched hermes-compiler directly for pnpm release bundles; cap Android bundle workers at two. Align root Kotlin2.2.10 with the resolved Gradle Kotlin/KSP toolchain. Keep main's existing scripts/android.js launcher and navigation versions: these fixes do not require downgrading dependencies or replacing the runner. Native dependencies require rebuilding the app.

### Quy Chuẩn Quang Học Liquid Glass & Bán Kính Đồng Tâm (2026-11-03)

- **Viền Kính Quang Học (Optical Refractive Rim):** Bề mặt kính `variant="glass"` tuyệt đối KHÔNG sử dụng nét kẻ tối màu than/đen (`rgba(0, 0, 0, 0.08)`). Ở Light Mode, viền kính bắt buộc là viền trắng phản quang `rgba(255, 255, 255, 0.80)` kết hợp với specular highlight trên đỉnh `rgba(255, 255, 255, 0.75)` và nền sứ quang học `#FFFFFF` (hoặc `rgba(24, 27, 38, 0.85)` ở Dark Mode). Mọi nét viền và mặt lưng phải tạo thành một khối thấu kính tinh khiết đồng nhất, triệt tiêu hoàn toàn hiện tượng lệch màu và đường xám đục bao quanh lòng card trắng.
- **Triệt tiêu Hiện tượng Android Elevation Bleed (Android Translucent Elevation Rule):** Trên Android, bất kỳ View nào mang hiệu ứng `variant="glass"` hoặc nền bán trong suốt đều phải đặt `elevation: 0` tuyệt đối (kể cả khi bật các cấp độ `shadow="sm" | "md" | "lg"`). Nếu đặt `elevation > 0`, RenderNode nguyên bản của Android sẽ kết xuất ambient shadow ngay bên dưới chu vi của View, khiến bóng đen xuyên thấu qua lớp kính tạo thành một vành xám đục bẩn (25px dirty gray shadow band) viền quanh mép thẻ.
- **Loại Bỏ Anti-pattern Container Lồng Nhau (Direct Card Layout Standard):** Tuyệt đối không lồng `AppListItem` hay các container phân cấp bên trong `<AppCard padding="none">`. Phải dàn layout phẳng trực tiếp bên trong thẻ (`AppCard padding="base"`) với `templateCardRow`, `templateCardContent` để toàn bộ diện tích bề mặt thẻ là một khối màu đồng nhất 100%, không sinh ra hai hình chữ nhật lọt thỏm lệch màu.
- **Công Thức Bán Kính Đồng Tâm (Concentric Corner Rule):** Mọi phần tử lồng bên trong góc card phải tuân thủ công thức $R_{\text{inner}} = R_{\text{outer}} - \text{padding}$. Thẻ có $R_{\text{outer}} = 16\text{px}$ và padding đều $14\text{px}$ thì khối icon lòng trong có $R_{\text{inner}} = 12\text{px}$ (`BorderRadius.md`), kèm viền vi sợi $1\text{px}$ màu pastel tương ứng.
- **Hợp Nhất Lớp Cảm Ứng (Unified Surface Touch):** Truyền `onPress` trực tiếp vào `AppCard` để hiệu ứng chạm và phản hồi xúc giác diễn ra trên toàn bộ bề mặt bo tròn $16\text{px}$, không lồng thêm `TouchableOpacity` bên trong `AppListItem`.
- **Cân Bằng Đối Xứng Cụm Nút Hành Động & Modal Trung Tâm (Centered Modal Dialog & Action Buttons 50/50 Standard):** 
  - Hộp thoại xác nhận Action Node / Trợ lý ảo (`MultimodalDialogueSheet`) được trình bày dưới dạng **Modal đặt chính giữa màn hình** (`justifyContent: 'center'`, `alignItems: 'center'`, `animationType="fade"`) với bán kính bo tròn 4 góc $24\text{px}$ (`BorderRadius.xl`), chiều rộng cân đối `maxWidth: 440`, tạo khoảng thở thanh thoát cân bằng cả trên và dưới so với thanh điều hướng nổi.
  - **Hợp Nhất Header Tinh Gọn (Streamlined Unified Header):** Hợp nhất tiêu đề, avatar AI, cột sóng âm thanh động (`waveBarsGroup`), kênh liên kết và chứng chỉ bảo mật (E2EE/TLS) vào một thanh header siêu gọn (~46px). Triệt tiêu việc xếp chồng 2 khối header cồng kềnh trước đây, tiết kiệm hơn 50px chiều dọc để ưu tiên không gian hiển thị tối đa cho đoạn chat đối thoại ở giữa.
  - **Tách Biệt Khu Vực Nhập Liệu & Triệt Tiêu Đè Lên Chat (Docked Interaction Section & Zero Overlap):** Khối nhập liệu (`interactionSection`) bao gồm nút đính kèm, micro và ô nhập văn bản được đưa ra ngoài ScrollView chat và ghim cố định ngay phía trên chân trang. Khung chat đối thoại (`modalBody`) sở hữu toàn bộ không gian cuộn độc lập, loại bỏ hoàn toàn giới hạn cứng `maxHeight: 260`, triệt tiêu triệt để tình trạng các thẻ gợi ý (quick reply chips) bị đè lấn hoặc va chạm với thanh nhập liệu.
  - **Chuẩn Màu Nút Primary Chữ Trắng Tinh Khiết (Crisp White Primary Button Text):** Nút hành động chính "Xác nhận gửi đi" bắt buộc sử dụng màu chữ trắng tinh khiết `#FFFFFF` (`confirmBtnText: { color: '#FFFFFF', fontWeight: '700' }`) đi cùng icon trắng đồng bộ trên nền màu chủ đạo `theme.primary`, tuyệt đối không để chữ bị chuyển sang màu đen gây tối và mất thẩm mỹ.
  - Chân trang (pinned footer) dành riêng trọn vẹn cho cụm nút đôi đối xứng 50/50: Nút "Hủy" bên trái (`variant="outline"`) và "Xác nhận gửi đi" bên phải (`variant="primary"`) với `paddingVertical` cân xứng.
- **Chuẩn Hóa Màn Hình Cài Đặt Theo Base UI (Settings Screen Base UI Standard):**
  - Màn hình cài đặt phải tích hợp đầy đủ công năng từ Base UI: bộ chọn 6 màu sắc chủ đạo (`AccentPalettes`), chuyển đổi phong cách bề mặt `apple-glass` vs `default`, nút mở nhanh `ThemeStudioModal`, và danh sách thông tin hệ thống chuẩn hóa bằng `AppListGroup` + `CupertinoIconTile` (hiển thị kiến trúc Fabric & TurboModules). Đáy cuộn trang phải thiết lập `contentBottomInset: 180` để không bị che bởi floating bottom nav.
- **Tiêu Chuẩn Icon Vector Phẳng (Triệt Tiêu Emoji Hệ Điều Hành):**
  - Mọi thành phần điều khiển, segmented control, nút bấm preset và nhãn kích hoạt cảm biến tuyệt đối KHÔNG sử dụng emoji hệ điều hành (`🍏`, `📱`, `⚡`, `👆`, `🎙️`, `📸`...). Bắt buộc sử dụng icon vector phẳng từ `lucide-react-native` (kích thước chuẩn 14-16px, strokeWidth 2-2.5) với màu sắc semantic hài hòa.
- **Quy Chuẩn Bán Kính Bo Góc Segment Đồng Tâm (Concentric Segment Control):**
  - Các khối Segmented Control nằm trong thẻ card $16\text{px}$ phải sử dụng `variant="standard"` (bán kính ray ngoài $12\text{px}$, con trượt trượt $10\text{px}$), triệt tiêu hoàn toàn dạng viên thuốc kéo dài 9999px gây xung đột hình học với khung thẻ bo vuông/squircle.
- **Phân Cấp Màu Sắc Nút Thao Tác (Button Contrast & Hierarchy):**
  - Trong các cụm nút hành động đôi: Nút Xác Nhận (Confirm) giữ vai trò Primary CTA nổi bật (nền `colors.primary`, chữ và icon `#FFFFFF`); Nút Hủy (Cancel) giữ vai trò Secondary trung tính (`variant="outline"`, viền mảnh hairline, màu chữ và icon theo `theme.text`), tránh hiện tượng hai nút cùng tranh chấp màu rực rỡ gây nhiễu thị giác.
- **Truyền Thuộc Tính Flex Toàn Cục Trong `AppButton` (Global Layout Forwarding):**
  - `AppButton` tự động trích xuất các thuộc tính dàn trang (`flex`, `flexGrow`, `flexShrink`, `flexBasis`, `width`, `minWidth`, `margin`, `alignSelf`) từ `style` và truyền vào `<Animated.View>` gốc, đảm bảo các nút bấm khai báo `style={{ flex: 1 }}` luôn giãn đều 50/50 tự nhiên trong hàng flex.
- **Kiến Trúc Module Mở Rộng & Sẵn Sàng Chợ Ứng Dụng (Extensible Modular Architecture & App Store Ready):**
  - **Hệ Thống Tiện Ích Mở Rộng (Extension Framework - `src/extensions/`):** Phân chia module theo 3 lớp: `trigger` (kích hoạt phần cứng/cảm biến), `processor` (xử lý dữ liệu/AI cục bộ hoặc cloud), `forwarder` (kết nối webhook, Make.com, n8n, self-hosted Docker container). Hỗ trợ đầy đủ cờ `standaloneSupported` và `selfHostSupported`.
  - **Bóc Tách Thực Thể & Hóa Đơn Cục Bộ On-Device (`src/services/ai/localParser.ts`):** Nhận diện tức thì số tiền (VND định dạng chuẩn, `175.000đ`, `175k`, `2.500.000`), ngày lập, mã số thuế (MST) và danh mục nhà cung cấp (Highlands, Phúc Long, Petrolimex, Grab...) trong <30ms, không phụ thuộc kết nối mạng.
  - **Hàng Đợi Ngoại Tuyến & Hầm Dữ Liệu An Toàn (`src/services/evesense/offlineQueue.ts`):** Khi ở chế độ Độc lập (Standalone) hoặc khi mất mạng, toàn bộ dữ liệu tự động lưu trữ mã hóa vào hầm AsyncStorage cục bộ và đồng bộ lại khi kết nối phục hồi, chống mất mát dữ liệu tuyệt đối.
  - **Phân Tuyến Ping Kiểm Tra Tuyệt Đối (Ping Separation & Clean Sheets):** Các kịch bản tự động hóa Make.com bắt buộc chia Router thành 2 nhánh: Nhánh Tác Vụ Thật (có điều kiện `taskName` tồn tại) xử lý AI và ghi Google Sheets; Nhánh Ping Kiểm Tra phản hồi ngay HTTP 200 `PING_OK`, tuyệt đối không ghi dòng rác (chỉ có `%` và timestamp) vào bảng tính.
  - **Tối Ưu Khối Hero Chi Tiết Mẫu (Streamlined Template Hero Card):** Gom toàn bộ cụm Icon, Tiêu đề (`variant="h2"`) và các Badge phiên bản/kênh điều phối vào một hàng ngang cân đối (`templateHeroTopRow`), mô tả tóm tắt đặt ngay phía dưới, triệt tiêu hoàn toàn hiện tượng phân tách 4 hàng lắt nhắt gây lãng phí không gian dọc.
  - **Chuẩn Chip Nút Phụ Trên Header (Floating Pill Header Action Chip):** Nút hành động phụ trên Header dạng viên thuốc (như `Studio UI`) phải sử dụng dạng Chip siêu gọn (`headerStudioChip`, height ~28px, paddingHorizontal: 10px, margin phải 4px) với màu nền bán trong suốt `${theme.primary}14`, triệt tiêu hoàn toàn việc dùng `AppButton` size lớn gây tràn viền đè lấn lên vỏ viên thuốc.
  - **Kiến Trúc Điều Hướng Đa Phương Thức Tam Tầng (Tri-Modal Master Intent Router Architecture):**
    - Chi tiết đặc tả tại `docs/eveSense/KIEN_TRUC_ROUTER_DA_PHUONG_THUC_MASTER.md`.
    - Hỗ trợ 3 chế độ linh hoạt có thể chuyển đổi:
      1. `Cloud-First AI Router`: Gửi toàn bộ ảnh và giọng nói lên 1 Webhook Make.com duy nhất, sử dụng Gemini 1.5 Flash làm Agentic Router tự động rẽ nhánh (Google Sheets, Calendar, Drive, Slack).
      2. `Edge / Local-First`: Sử dụng Speech-to-Text và `localParser.ts` phân loại và lưu trữ vào Offline Vault an toàn không phụ thuộc mạng.
      3. `Hybrid Adaptive (Master ⭐)`: Tự động kết hợp cả hai — Voice NLP nhận diện tức thì trên máy (<50ms) chuyển mode trực quan trên UI; Ảnh tĩnh gửi lên Cloud Gemini Router để rẽ nhánh thông minh. Hỗ trợ khóa thủ công (Manual Override Lock) khi cần thao tác hàng loạt.

### Reviewed shared UI surfaces (2026-11-02)

Keep appearance in the existing store and Theme Studio. The floating-pill header uses a real pill radius by default; explicit radius/variant overrides and stored preferences still win. Floating/frosted docks and the pill header use card-colored F5 surfaces and stronger borders; labels remain fully opaque. Selected nav fill/border is clearer without replacing the mesh background.

Use `readableAccentColor` for small accent labels on tonal surfaces: retain primary when it meets4.5:1, otherwise try primaryDark and finally black/white. Filled buttons use `readableOnColor`, preserving explicit caller colors; minimum button target is44dp. Light info text uses cyan700. These checks cover known opaque palette pairs, not arbitrary translucent/custom surfaces or full-app accessibility conformance.

Glass card highlights must follow the same radius as the card, with pointerEvents="none" so the decorative layer never captures touches. OfflineBanner placement="inline" reserves layout space for navigation shells; existing floating placement remains the default. Preserve main's AppCard surface/gap/disabled/accessibility API, ScreenWrapper slots, AppScreenLayout, AppNavigationTabBar and AppSwipeableRow when backporting; do not replace these with older study-branch files.

Validation messages (AppInput/AppSelect/AppDateTimeInput) and destructive list labels use errorText rather than fill-red; selected AppSelect/outline segments use readableAccentColor. Keep caller overrides available.

## Workspace local orchestration (03/11/2026)

Launcher riêng `scripts/local-dev.cjs` ở workspace điều phối app/Gateway/Docker bằng Node built-ins. Giữ launcher Android của base và dependencies của app nguyên vẹn. Chờ health đúng EveSense trước khi mở app, chỉ tái sử dụng Metro đúng project, dừng các tiến trình/container do phiên tạo và giữ volume/dịch vụ có sẵn. Cấu hình cá nhân ở `.env.local` được bỏ qua trong Git; không ghi secret vào hướng dẫn. Chi tiết tại [LOCAL_DEVELOPMENT.md](LOCAL_DEVELOPMENT.md).


## Workspace Git và onboarding team — 04/11/2026

Mobile vẫn là repo độc lập trên `feat/evesense`; repo workspace cha ghim `app/` và `server/` bằng Git submodules. Khi có workspace, đọc `docs/TEAM_SETUP.md` tại workspace root và chạy `npm run setup`, sau đó `npm run dev` tại root. Nếu chỉ clone mobile, dùng hướng dẫn mobile hiện có. Commit/push repo con trước rồi mới cập nhật con trỏ repo cha; không commit trong detached HEAD. Credentials và dữ liệu app/AVD không được chuyển bằng Git.

Remote workspace: `git@github.com:Tunhoclaptrinh/EveSense-Workspace.git`; remote backend: `git@github.com:Tunhoclaptrinh/EveSense-Gateway.git`. Chạy `git submodule sync --recursive` nếu cập nhật URL; bật `git config --local push.recurseSubmodules check` tại repo cha để kiểm tra gitlink trước push. Git SSH hoạt động độc lập với đăng nhập GitHub CLI.


## BA skill integration — 04/11/2026

Dùng pnpm tại workspace root (pnpm run setup, pnpm run dev; không dùng pnpm setup vì trùng lệnh tích hợp của pnpm). feat/ba-user chứa snapshot .agents/skills/bpmn-drawio theo ba/skill-lock.json; xác minh bằng pnpm run ba:verify. feat/ba-master bổ sung xưởng Git riêng, không sửa trực tiếp snapshot để phát triển. Runtime skill giữ license/NOTICE. .local/, ba-work/ và ba-output/ chứa dữ liệu local bị ignore. Tham khảo docs/BA_WORKSPACE.md; không đưa BA-Exam/PDF/bài nộp lên Git team.

Mô hình BA hiện hành: xưởng đầy đủ workshops/BA-Exam chỉ local/no remote; workshops/drawio-diagram-skills là repo sản phẩm trên master; nhánh user chỉ dùng snapshot. Các ghi chú trước đây coi product submodule là toàn bộ xưởng được thay bởi docs/BA_WORKSPACE.md.

BA master: xưởng workshops/drawio-diagram-skills là submodule được ghim; tạo nhánh source trước khi sửa. pnpm run ba:sync chỉ đọc xưởng đã commit/sạch và bảo vệ runtime/lock bằng kiểm tra hashes + rollback. Setup phải kiểm tra mọi submodule khai báo trong .gitmodules, gồm xưởng, trước checkout. Không merge cả nhánh master vào user; chuyển riêng snapshot/lock đã review.

Master có meta-skill ba-skill-maintainer cho nhiệm vụ phát triển skill; tác vụ vẽ/rà quy trình dùng bpmn-drawio. Metadata/README không thay thế tests hoặc xác nhận nghiệp vụ.

BA Master hỗ trợ push source đã kiểm thử trực tiếp main của repo skill khi được người dùng cho phép chia sẻ trong tác vụ và quyền GitHub cho phép. Không suy ra quyền từ tên nhánh/role, không bắt buộc PR nếu repo không yêu cầu. Push source trước, cập nhật snapshot/lock/gitlink rồi push repo cha; tag/release là thao tác riêng.


## Sửa mô hình xưởng BA — 04/11/2026

Các ghi chú trước đây gọi workshops/drawio-diagram-skills là xưởng được thay bằng: workshops/BA-Exam mới là xưởng local gốc đầy đủ, có .git và vendor/tài liệu/bài tập/agent fixtures; không có remote, không push. workshops/drawio-diagram-skills là submodule sản phẩm public. ba:source:check đọc BA-Exam; ba:factory:package đóng gói; ba:export gọi exporter gốc với --repo rõ ràng và --khong-vi-du; ba:sync chỉ đọc sản phẩm đã commit để lưu public SHA/hashes. Không yêu cầu xưởng local có origin. Trước khi làm việc trong xưởng phải đọc AGENTS.md của BA-Exam; giữ dữ liệu riêng và ba file sửa dở.


## User-only delivery và BA eval stage 0 — 04/11/2026

Chỉ push feat/ba-user theo yêu cầu mới; master mới chỉ commit local. Hook pre-push local của repo cha chặn ref khác và các đường dẫn master/private lẫn vào user; không sửa hook repo sản phẩm hay Git global. Xưởng/kit eval nằm local. Stage 0 chỉ validate config/evidence hashes, dry plan và render tài liệu; model profiles disabled, score/cost/latency null, không có runner API. Không merge kit hoặc meta-skill master vào user. Nguồn chính thức, hồ sơ EveSense, rubric và readiness gates nằm trong BA-Exam/bo-ba-agent-eval.

## BA diagram candidate — 04/11/2026

Theo yêu cầu làm rõ, đầu ra BA chính là biểu đồ. Source mới ở
`workshops/BA-Exam/skills/ba-diagram-design`: Use Case/ERD editable normal/color,
form ngắn và kiểm tra có phạm vi; BPMN tiếp tục dùng bpmn-drawio. `ba_factory.py`
thêm diagram/packet để pnpm chuyển đúng arguments tới source local, không tự
download/publish/sync runtime. Các bài thật nằm trong `bai-tap/<case>/bai-lam/by-<author>`;
package chỉ skill và synthetic fixtures. Screenshot/render phải gắn source hashes,
đã mở xem ảnh; không dùng BPMN auditor như bằng chứng UML/ERD đầy đủ. Đổi loại diagram
cần notation reference, positive/negative tests và ví dụ render thật. Tham khảo
[hướng dẫn](BA_DIAGRAM_SKILL_2026-11-04.md). Không có thay đổi mobile Core/Base.

Hồ sơ dự án app dùng `app/docs/eveSense/ho-so-du-an/` với bốn nhóm tai-lieu,
bao-cao, bieu-do và tai-nguyen. Chuyển có chọn lọc đầu ra EveSense cùng provenance;
không đưa môi trường xưởng, mã skill/vendor hoặc tài liệu private vào app. Gallery
và chỉ mục trong hồ sơ phải hoạt động khi clone riêng mobile.

Case nghiệp vụ chi tiết dùng scripts riêng của đề trong BA-Exam, hỗ trợ --workspace
khi xưởng ở máy/vị trí khác. Export chỉ artifact dự án; audit path chuyển thành
relative, cache/renderer/source xưởng không vào app. Chỉ diễn giải các operator
filter được hỗ trợ với dữ liệu tổng hợp, fail khi gặp operator lạ; phát hiện gap
không đồng nghĩa Make production đã chạy lỗi. Mock/local checks không ký thay UAT.


### Workflow catalog and deferred model artifacts — 2026-11-05

WorkflowCatalogPanel is feature-local to TemplateLibrary; styles use tokens in
styles.ts. Bundled manifests are generated from server/src/modules/workflows/catalog
by root pnpm workflows:sync; workflows:check verifies canonical blueprint hashes,
Gateway asset copies and app snapshot. Validate strict bounded schemas; metadata
cannot define executable/credential fields or mutate global routing/connections.
Keep Cloud setup_required until independently configured/UAT. GET catalog is public
reviewed metadata; manual reads never forward saved auth, cookies/device IDs or task
payloads. Retain current catalog on failure; remote state stays screen-local.
Sharing paths uses OS Share because existing Base clipboard is in-memory only.

Native dependency/runtime proposal is deferred by explicit user decision. No weights
or module integration. modelInstaller is an unwired port/guard factory with pinned
package revisions, consent, fresh checks, size/hash verification, partial/atomic
commit and scoped cancellation/removal; mock tests are not inference benchmarks.
Preserve current Core/store/native/dependencies; broader past archive approval does
not authorize this runtime. See the app dossier workflow-catalog-2026-11-05 report.


### Approved native runtime bridge — 2026-11-05

The owner explicitly approved the previously deferred native proposal: pin
llama.rn0.13.0-rc.9, update pnpm lock and necessary native autolink/build only.
Keep common/navigation/store/RN and OS permissions unchanged. The native runtime
probe lazily installs JSI and reads backend metadata, single-flight with a3s UI
deadline; it never creates a model context or downloads weights. Linked status
must remain distinct from hardware eligibility and inference readiness. The
installer remains unwired/canInstall=false, so no misleading download action.
Snapshot/foreground guards preserve screen lifecycle; fallback uses existing
parser. Follow the native-runtime-2026-11-05 dossier for verified build/runtime
scope, upstream checksum artifacts and pnpm postinstall recovery. iOS/physical
inference/release require separate evidence; never infer them from unit mocks.


### Recent activity refinement —2026-11-05

Keep dispatch-history behavior local to EveSenseHome/DispatchHistoryPanel. Sort a
copy and group visible results by device calendar day; show full year/time in
expanded details. Header search is on-demand and clears keywords when closed,
retaining status filter; reset scrolls the filter rail to All without animation.
Preserve loaded rows on read failure, stale-read guards,3/10paging and all7receipt
states. No resend/polling or storage protocol change. Row heading and explicit
Details button share one expanded ID. Header actions stack for large fonts/narrow
screens; all targets stay44dp and styles use companion StyleSheet/tokens.
Use React.ComponentRef<typeof ScrollView> for RN0.87 refs, not the old class type.
Android QA uses existing records only, restores exact preferences and compares all
storage hashes; never inject successful Cloud events for screenshots. Evidence is
in the ui-activity-refinement-2026-11-05 app dossier,30suites/313tests pass.


### Evidence archive panel refinement — 2026-11-05

Keep archive presentation in EveSenseHome/components/EvidenceArchivePanel;
ArchiveContents handles bounded conversation/media previews, presentation.ts
handles metadata search/status/size. Sort copies; preview3 entries, more10,
collapse. Search metadata only; never eagerly read every archive. Message
preview10/more10 must not truncate the full text sent to OS Share. Read/remove/
share/Drive errors are separate; single-flight and lifecycle/revision guards
prevent duplicate actions and stale reads. Deleting B preserves opened A.
Keep confirmation, original media, Drive metadata and existing privacy/quota
instructions. Pending Drive is not saved Drive or completed business work.
For keyboard visibility use the existing Home scrollRef, the native wrapper ref,
keyboardDidShow/onLayout and measured viewportTop + token spacing. Clean up
keyboard listeners; do not edit shared keyboard/Base/native behavior.
Styles stay in companion styles.ts. No store/schema/dependency changes.
Android evidence and mocked failure/paging coverage live in the app dossier
ui-archive-refinement-2026-11-05;31suites/324tests and workspace17 pass.


## Form trường động — 11/12/2026

Cấu hình form cục bộ của màn chat được sinh bằng `python3 -B scripts/gen_capture_fields.py` từ bảng schema workflow hiện có; chạy `--check` sau khi sửa bảng nguồn. Gateway chỉ chuyển tiếp các trường khai báo có giới hạn. Hợp đồng và kiểm chứng: `app/docs/eveSense/DYNAMIC_CAPTURE_FIELDS_2026-12-11.md`. Không cần sửa Core mobile hay triển khai workflow tự động.


## Interaction workflow contracts — 2026-12-25

The three Make adapters in server/deploy/make/workflows/11–13 use the shared Apps Script in server/deploy/make/interactions. Generate adapters/manifests with scripts/gen_make_interactions.py, then sync the existing catalog snapshots. Keep readiness setup_required until account/device UAT. Pings never call AI or write; completed replies echo eventId and use aiReply. Sheets values, fingerprint and acknowledgement share one locked row write so a lost response can retry without a second append. Explicit fields override text guesses; invalid explicit values ask for review. Conversation only answers text and never claims external actions. Preserve mobile Core/Base, manual confirmation and foreground mic/shake/TTS boundaries; shake-created captures still need the correct destination selected.


## Chốt học phần và nhánh base — 26/12/2026

Chủ dự án chọn giữ bản EveSense đầy đủ trên main và thêm nhánh base của App-CrossPlatform để tái sử dụng. Base lấy component hiện tại, tách domain sản phẩm khỏi shell/store/navigation và chia theme thành core dùng chung cùng hai preset: default (light/Apple Glass/Aurora theo tag archive/base/pre-evesense) và evesense (dark/Liquid/minimal). Hai preset dùng một store và cùng component, không sao chép UI theo theme. Xem hướng dẫn ở nhánh base; sửa shared code thành commit có phạm vi riêng trước khi đưa sang sản phẩm.

Bản chốt đồng bộ 36 workflow, gồm ba interaction workflow setup_required. Nguồn generator form được cập nhật để giữ metadata family/money/routerFields đã có ở app; 30 form nghiệp vụ và hai định nghĩa chỉ phục vụ router. Fixture setup giữ rõ ngoại lệ .env.local.example để không phụ thuộc ignore toàn cục của từng máy. Kiểm thử app bổ sung xác nhận ba workflow mới và vẫn giữ readiness chưa nghiệm thu.

Tài liệu cá nhân, cấu hình, bản sao và xưởng BA local được bảo toàn riêng; không đưa vào commit/push. Dọn local chỉ thực hiện sau khi kiểm tra bản GitHub và bộ khôi phục.
