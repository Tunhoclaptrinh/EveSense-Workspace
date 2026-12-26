---
name: react-native-base
description: Standard architectural patterns, unified state management, code conventions, and maintenance rules for this Universal React Native Base codebase.
---

# React Native Universal Base App Skill

### On-device AI preflight — 2026-11-05

Settings reads volatile RAM/disk snapshots with existing FileAccess; no Core,
store, native or dependency changes. Android /proc errors/iOS unknown memory fail
closed; timeout and latest-request guards keep UI responsive. Initial language/
resource profiles are candidates, not benchmarks. Hardware eligibility cannot
enable installation without a tested runtime and pinned model artifacts. Current
runtime is not_integrated; builtin_rules remain active, no model download/Cloud
switch/preference writes. New native integration requires its own Rule0 approval.
Gates26suites/280tests plus lint/TypeScript clean; see app dossier
bao-cao/on-device-ai-2026-11-05/README.md and native proposal beside its tai-lieu.

### Evidence archive implementation — 2026-11-05

Owner approved exactly types/evesense.ts, constants/evesenseTemplates.ts,
utils/evesense.ts and hooks/useAppStore.ts. Four new presets stay opt-in/OFF.
Persist v2 migrates v0/v1 and keeps only a bounded metadata index; immutable
private files hold messages/media, with SHA-256, quota and transactional rollback.
Local commit precedes Cloud. Never replay attempted events after timeout; require
correlated event/policy and every requested Drive file ID before cloud_saved.
Edge/local save avoids Cloud, legacy queue and history; Drive-only retains metadata
without raw local messages/media. Backup remains configuration-only. Preserve
common/navigation/native/dependencies and existing capture/draft guards.
Gallery previews images/TXT and real captured messages/replies; PDF/audio are raw
storage only, video is deferred. Blueprint 06 is a manual expense setup sample;
other policies need configured workflows. Gates: 24 suites / 255 tests, lint and
TypeScript clean. See app dossier kho-minh-chung-2026-11-05/IMPLEMENTATION_STATUS.md
(use docs/eveSense/ho-so-du-an in app; prefix app/ in workspace).

### Mobile draft guard — 2026-11-05

EveSenseHome asks before discarding unsent drafts, including file-only/unfinished
advanced input and pending capture. Keep/Back preserve local state; viewer Back
closes the photo first. The inline footer keeps recorder stop controls available.
Do not implement persistence or change Core for this guard. Gates: 22 suites /
221 tests, lint/TypeScript clean. See app docs:
app/docs/eveSense/ho-so-du-an/bao-cao/ui-bao-ve-ban-nhap-2026-11-05/README.md.

### Mobile checkpoint — 2026-11-04

EveSense Home's dispatch history adds local metadata search, counted status
filters and expandable receipts using existing common components. This feature
does not authorize store/native/common changes. Keep query, filters and paging
in screen-local state; reading history must not replay or call Cloud. See the
app skill/conventions and app/docs/eveSense/ho-so-du-an/bao-cao/ui-nhat-ky-2026-11-04/README.md.
The friendly UI pass labels capture actions, presents short activity statuses and
keeps technical receipts expandable. Mic press-out is not a completed press.
Copilot owns its Modal status-bar/keyboard fix locally; do not change shared
ScreenWrapper/native. Evidence: app/docs/eveSense/ho-so-du-an/bao-cao/ui-than-thien-2026-11-04/README.md.
Photo/draft-chat pass: Home has a square photo-first frame; useDialogueDraft
preserves parked composer text during edits and requires confirmation to delete.
CapturePhotoViewer stays inside the existing modal, hides background accessibility
and preserves bytes/notes on cancelled retakes. Block opening during audio capture
so stop controls stay visible. No Core/store/native changes.
See app/docs/eveSense/ho-so-du-an/bao-cao/ui-telegram-locket-2026-11-04/README.md.
Photo checkpoint gates: 22 suites / 217 tests pass, lint/TypeScript clean; Android verified.

This skill documents the conventions, directory structure, state protocols, and development workflows for this project. Any AI assistant or developer working on this codebase must follow these guidelines.

## 0. Intact Mobile Repository & Decoupled Architecture

This repository (`App-CrossPlatform`) is the **primary, intact Git repository of the Mobile Application** (`Tunhoclaptrinh/App-CrossPlatform.git`). The mobile app code lives natively at the root level without any extra subfolder nesting:

```text
App-CrossPlatform/ (Git: Tunhoclaptrinh/App-CrossPlatform.git, feat/evesense)
├── android/              # Android Native Project (Strict HTTPS Network Security Config)
├── ios/                  # iOS Native Project (ITSAppUsesNonExemptEncryption = false)
├── src/                  # React Native Application Source (UI/UX, State, Dispatcher)
├── __tests__/            # 92 Jest Test Suites (100% Pass)
├── package.json          # Mobile App dependencies and scripts (start, android, ios, test, lint)
├── tsconfig.json         # TypeScript configuration
├── jest.config.js        # Jest testing configuration
├── metro.config.js       # Fast Metro Bundler configuration
├── docs/                 # Solution Documentation & User Guides
├── AGENTS.md             # AI Agent maintenance rules & Quality Gates
│
├── server/               # [DECOUPLED COMPANION] Enterprise Gateway (NestJS Container, .git riêng)
└── deploy/               # [DECOUPLED COMPANION] Docker Compose & n8n Self-Host Workflows
```

### Git Isolation & Clean Release Rule
- `server/` and `deploy/` are excluded via `.gitignore` in the Mobile App repository.
- Developers pushing `feat/evesense` will push ONLY the pure, pristine Mobile Application to GitHub without polluting the mobile codebase with backend or container assets.
- `server/` manages its own independent Git repository for backend microservices.

## 0.1. Codebase Protection & Anti-Drift Protocol (Chống Sửa Đổi Tùy Tiện Vùng Core)

Mọi AI Agent làm việc trên mã nguồn ứng dụng (`app/`) **BẮT BUỘC** phải tuân theo giao thức bảo vệ mã nguồn:
1. **Phạm Vi Cục Bộ (Local-First Principle):** Khi nhận được phản hồi chỉnh sửa giao diện hoặc tính năng, Agent **chỉ được phép sửa đổi trong phạm vi màn hình tương ứng** (`src/screens/<ScreenName>/`). Tuyệt đối không can thiệp lan sang các màn hình hoặc linh kiện khác.
2. **Khu Vực Bất Khả Xâm Phạm (Sacred Core):** Các thành phần cốt lõi sau đây **NGHIÊM CẤM TỰ Ý SỬA ĐỔI**:
   - `src/components/common/*` (`AppHeader`, `AppButton`, `AppScreenLayout`, `ScreenWrapper`, `AppCard`, `AppText`, `AppInput`, `AppBottomNav`, `AppSearchBar`...).
   - `src/navigation/*` (MainTabs, RootNavigator).
   - `src/hooks/useAppStore.ts` (Store toàn cục).
   - `src/constants/*` (Design tokens, Colors, Typography).
   - `android/` và `ios/` (Cấu hình native, Build Gradle, Manifest, Info.plist).
   - `package.json` (Dependencies).
3. **Quy Trình Xin Phép (Approval Gate):** Nếu phát hiện lỗi hoặc cần tối ưu tại vùng Core, Agent **BẮT BUỘC PHẢI DỪNG LẠI, HỎI Ý KIẾN VÀ ĐƯỢC NGƯỜI DÙNG PHÊ DUYỆT RÕ RÀNG TRƯỚC** khi chạm vào mã nguồn Core.
4. **Không Đơn Phương Xóa Bỏ Tính Năng:** Không được tự ý xóa các nút (như nút quay lại, nút tìm kiếm), icon, hoặc props với lý do "tối giản hóa".
5. **Nghiêm Cấm Ép Pass Test:** Không xóa assertion, không xóa file test, không dùng `as any` hay `// @ts-ignore` để che giấu lỗi.

## 1. Project Directory Structure (`src/`)

- `src/assets/`: Static assets (images, custom icons, fonts). Export centrally via `src/assets/index.ts`.
- `src/constants/`:
  - `colors.ts`: Semantic color system (Light & Dark mode) and Palette (50–950). Standardizes all 6 AccentPalettes (`cyan`, `blue`, `emerald`, `violet`, `amber`, `rose`) to WCAG AA compliant primary shades ($\ge 4.7:1$ contrast ratio against `#FFFFFF`) so solid primary buttons always display crisp white text.
  - `theme.ts`: Spacing (0–64), BorderRadius (none to pill), Typography, Shadows (cross-platform), Layout.
  - `appleTheme.ts`: Apple iOS 18 Cupertino System Colors (`AppleColors`) & Liquid Glass Tokens (`AppleGlassTokens`).
  - `config.ts`: AppConfig (version, build, API base URL, timeout, feature flags).
- `src/components/`:
  - `common/`: Reusable atomic UI. Each component is an isolated folder:
    - `AppText/`: `AppText.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppButton/`: `AppButton.tsx`, `styles.ts`, `types.ts`, `index.ts` (Agency-grade button: 7 variants, 3 sizes, left/right Lucide SVG icons, built-in tactile haptics).
    - `AppInput/`: `AppInput.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppCard/`: `AppCard.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppBadge/`: `AppBadge.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppLogo/`: `AppLogo.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppHeader/`: `AppHeader.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppSearchBar/`: `AppSearchBar.tsx`, `styles.ts`, `types.ts`, `constants.ts`, `index.ts`.
    - `AppCheckbox/`: `AppCheckbox.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppSwitch/`: `AppSwitch.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `ConfirmDialog/`: `ConfirmDialog.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `OfflineBanner/`: `OfflineBanner.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `OptimizedList/`: `OptimizedList.tsx`, `styles.ts`, `types.ts`, `constants.ts`, `index.ts`.
    - `ScreenWrapper/`: `ScreenWrapper.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `Skeleton/`: `Skeleton.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `EmptyState/`: `EmptyState.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `LoadingOverlay/`: `LoadingOverlay.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `ErrorBoundary/`: `ErrorBoundary.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `WidgetCard/`: `WidgetCard.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `GestureCard/`: `GestureCard.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `AppWebView/`: `AppWebView.tsx`, `styles.ts`, `types.ts`, `index.ts`.
    - `GlassCard/`: `GlassCard.tsx`, `styles.ts`, `types.ts`, `index.ts` (Apple Cupertino Liquid Glass UI).
  - `toast/`: In-app spring notification system (`ToastProvider.tsx`, `styles.ts`, `types.ts`, `index.ts`, `useToast`).
- `src/services/`:
  - `api/`: `apiClient.ts` for universal REST APIs & AI endpoints (`get`, `post`, `put`, `patch`, `delete`, `upload` multipart/form-data).
  - `realtime/`: `socketService.ts` for universal WebSocket connection, auto-reconnect, offline queue, and pub/sub.
  - `storage/`: `appStorage.ts` for AsyncStorage persistence, and `secureStorage.ts` for encrypted storage.
  - `database/`: `sqlite.ts` for ultra-fast C++ JSI relational database via `@op-engineering/op-sqlite`.
  - `file/`: `fileService.ts` for local document management (read, write, list, delete, JSON storage, and export via Native Share Sheet).
  - `biometrics/`: `biometricService.ts` for Fingerprint / Face ID authentication with interactive fallback.
  - `widget/`: `widgetBridgeService.ts` for exporting snapshot data to home screen widgets.
  - `update/`: `appUpdate.ts` for version tracking and update prompting.
- `src/types/`:
  - `api.ts`: Re-export API request & response types (`ApiResponse`, `ApiError`, `PaginatedResponse`, `AiChatRequest`, etc.).
  - `models.ts`: Core domain models (`User`, `MenuItem`).
  - `index.ts`: Re-export all type declarations.
- `src/hooks/`:
  - `useAppStore.ts`: **Unified Global Store (Zustand + AsyncStorage persistence)**:
    - Theme Mode (`themeMode`: `'system' | 'light' | 'dark'`, `setThemeMode`, `toggleTheme`)
    - Theme Style (`themeStyle`: `'default' | 'apple-glass'`, `setThemeStyle`, `toggleThemeStyle`)
    - Language (`language`, `setLanguage` -> auto syncs with `i18n`)
    - User session (`user`, `setUser`, `logout`)
    - Metrics (`counter`, `increment`, `reset`)
    - Voice Settings (`voiceSettings`: wake word, auto-read TTS, continuous Q&A, neural AI voice)
    - Gesture Settings & Sensor-to-Action Binding Matrix (`gestureSettings`: shakeToTrigger, shakeAction, shakeSensitivity, doubleTapViewfinder, doubleTapAction, holdToTalk, holdToTalkAction, spatialHaptics)
    - Multimodal Dialogue Thread (`assistantMessages`: interactive user & AI assistant Q&A history, file attachments, and Gemini AI advisory)
    - Multimodal Sensor Dispatcher (`dispatchTaskEvent`: packages `triggerSource` and `sensorContext` with motion, battery, location, and HMAC/E2EE encryption)
    - Make.com Automation Catalog (`deploy/make/workflows/`: 4 production Gemini AI blueprints with clean ping filtering)
    - Tri-Modal Master Intent Router (`docs/eveSense/KIEN_TRUC_ROUTER_DA_PHUONG_THUC_MASTER.md`: Cloud AI, Edge Local, and Adaptive Hybrid switching architecture)
  - Gestures & Interaction:
    - `useSwipeGesture`: PanResponder 4-direction swipe detection.
    - `useDoubleTap`: Multi-tap gesture detection with threshold.
    - `useShakeDetection`: Hardware accelerometer shake detection with Haptic buzz & simulation.
  - Utilities & Performance:
    - `useNetworkStatus`: Internet connectivity detection with auto-recheck.
    - `useDebounce`: Delays state updates until typing/input stops.
    - `useThrottle`: Throttles high-frequency numeric/state updates.
    - `useThrottleCallback`: Throttles button actions to prevent duplicate spam clicks.
    - `useToggle`: Boolean state toggle.
    - `usePrevious`: Tracks previous render values.
  - Hardware & Device:
    - `useThemeMode`: Theme mode resolution.
    - `useKeyboard`: Keyboard visibility and height.
    - `useAppState`: App foreground/background lifecycle.
    - `useBackHandler`: Custom hardware back press handling.
    - `useDoubleBackExit`: Double-tap back exit guard for Android home screen.
  - Asynchronous:
    - `useAsync`: Handles loading, data, and error state for async promises.
  - In-App Toast:
    - `useToast`: Trigger in-app toast alerts from any component.
- `src/utils/`:
  - `id.ts`: `generateId` (UUID v4), `generateNanoId`, `generateShortCode`, `generateTimestampId`.
  - `crypto.ts`: `hashString` (SHA-256), `encryptString`, `decryptString` (symmetric cipher).
  - `image.ts`: `formatDataUri`, `validateImageSize`, `getImageExtension`, `generatePlaceholder`.
  - `file.ts`: `getMimeType`, `isImageFile`, `isDocumentFile`, `checkFileConstraints`.
  - `clipboard.ts`: `clipboardHelper.setString`, `clipboardHelper.getString`.
  - `browser.ts`: `browserHelper.openUrl`.
  - `haptics.ts`: Hardware tactile vibration feedback (`light`, `medium`, `heavy`, `success`, `error`, `cancel`) with Android runtime/manifest permission check guard (`android.permission.VIBRATE`) to avoid native Binder `SecurityException`.
  - `share.ts`: Native OS Share Sheet helper (`shareText`, `shareUrl`).
  - `permissions.ts`: Mobile runtime permissions helper (Camera, Photos, Notifications, Microphone, Location).
  - `helpers.ts`: Currency, date formatters.
  - `formatters.ts`: `removeVietnameseTones` (accent stripper for search), `timeAgo` (Vietnamese relative time), `truncate`, `formatFileSize`.
  - `validators.ts`: Regex-based fast validation (email, VN phone, password, url, numbers).
  - `schemas.ts`: Bilingual Zod schemas (`loginSchema`, `registerSchema`, `searchSchema`) and `validateWithZod(schema, data, t?)` UI error helper.
- `src/i18n/`: Multilingual system (vi, en) via `i18next` with structured namespaces (`common`, `validation`, `network`, `home`, `details`, `dialogs`, `splash`, `crypto`, `gestures`, `biometrics`, `widget`).
- `src/navigation/`: React Navigation v7 Native Stack & 4-Tab MainTabs (`EveSenseHome` Tasks, `GestureVoiceSettings` Gestures & Macro, `TemplateLibrary` Templates & Make Blueprints, `EveSenseSettings` Settings) with `AppBottomNav` and deep linking (`linking.ts`).
- `src/screens/`: Feature screens (`Splash/`, `Home/`, `Details/`, `EveSenseHome/` with `MultimodalDialogueSheet`, `GestureVoiceSettings/`). Each screen has `Screen.tsx`, `styles.ts`, `types.ts`, `index.ts`.

## 2. Mandatory Maintenance & Refactoring Rules

### Branch ownership
- `main` contains the shared React Native base. Develop EveSense on `feat/evesense`, and other products on their own branches.
- Commit product changes on their branch before returning to the base so uncommitted work does not follow a checkout. Keep product branding/domain/navigation out of `main`; promote reusable base improvements separately with review and the full quality gates.
- Product branches must continue following all base architecture, styling, i18n, documentation and verification rules below.

0. **Strict Prohibition on Arbitrary Core/Base Code Modification (Phải xin phép trước khi sửa Core/Base)**:
   - **TUYỆT ĐỐI KHÔNG ĐƯỢC TỰ Ý SỬA ĐỔI** mã nguồn Base, kiến trúc nền tảng, hoặc các component core dùng chung (`src/components/common/`, `AppHeader`, `AppButton`, `ScreenWrapper`, store protocols...) khi chưa có sự cho phép rõ ràng từ người dùng.
   - Khi người dùng yêu cầu chỉnh sửa giao diện ở một tính năng/màn hình cụ thể, Agent phải xử lý cục bộ trên phạm vi màn hình đó.
   - Nếu phát hiện vấn đề cần cải tiến hoặc tối ưu ở tầng Core/Base, AI Agent **BẮT BUỘC PHẢI HỎI Ý KIẾN VÀ ĐƯỢC NGƯỜI DÙNG PHÊ DUYỆT RÕ RÀNG TRƯỚC** khi chạm vào mã nguồn Core.
1. **Documentation Synchronization**:
   - Whenever you add, modify, or refactor code:
     - **MUST update** this file: `.agents/skills/react-native-base/SKILL.md`
     - **MUST update**: `docs/CONVENTIONS.md`
     - **MUST update**: `README.md`
2. **Component Isolation Protocol**:
   - Every reusable component must reside in its own folder under `src/components/common/ComponentName/` with separate `ComponentName.tsx`, `styles.ts`, `types.ts`, and `index.ts`.
3. **Crash Resilience & Error Boundary**:
   - `App.tsx` must always wrap the component tree with `<ErrorBoundary>` to catch unhandled JS render errors and prevent native app crashes.
4. **Unified Global State Protocol**:
   - All shared cross-screen state (Theme, Language, User, Tokens) must be managed centrally in `useAppStore`.
5. **Strictly No Inline Styles**:
   - Always create a companion `styles.ts` using `StyleSheet.create()`.
   - Use tokens from `@/constants` (`Spacing`, `BorderRadius`, `Colors`, `Typography`, `Shadows`).
6. **Quality Verification Rules**:
   - Always verify changes with:
     1. `npm run lint` (ESLint: must pass with 0 errors and 0 warnings)
     2. `npx tsc --noEmit` (TypeScript: must pass with 0 errors)
     3. `npm test` (Jest: all test suites must pass)

## 3. How to Use Common Features

### 3.1. Form Validation with Zod & Bilingual i18n
```typescript
import { validateWithZod, loginSchema } from '@/utils';
import { useTranslation } from 'react-i18next';

const { t } = useTranslation();

const handleLogin = () => {
  // Pass t translator to automatically translate error messages based on active language
  const result = validateWithZod(loginSchema, { email, password }, t);
  if (!result.success) {
    setFieldErrors(result.errors);
    return;
  }
};
```

### 3.2. ConfirmDialog Modal
```typescript
import { ConfirmDialog } from '@/components';

<ConfirmDialog
  visible={isOpen}
  title="Xóa bản ghi?"
  message="Hành động này không thể hoàn tác."
  destructive={true}
  confirmText="Xóa"
  onConfirm={handleDelete}
  onCancel={() => setIsOpen(false)}
/>
```

### 3.3. Requesting Device Permissions
```typescript
import { permissions } from '@/utils';

const handleScanQr = async () => {
  const hasPermission = await permissions.requestCamera();
  if (hasPermission) {
    // Open scanner
  }
};
```

### 3.4. High-Performance List
```typescript
import { OptimizedList } from '@/components';

<OptimizedList
  data={items}
  keyExtractor={(item) => item.id}
  renderItem={({ item }) => <ProductCard item={item} />}
  loading={isLoading}
  refreshing={isRefreshing}
  onRefresh={fetchLatestData}
/>
```

### 3.5. Device Vibration & Haptic Feedback
```typescript
import { haptics } from '@/utils';

// Trigger on button clicks, form toggles, or action completions
haptics.light();   // subtle tap
haptics.success(); // double light buzz for success
haptics.error();   // heavy buzz for validation failure
```

### 3.6. Local File I/O & Native Sharing
```typescript
import { fileService } from '@/services/file';

// Save and read files in SQLite JSI storage
await fileService.saveFile('report.txt', 'Content...');
const content = await fileService.readFile('report.txt');

// Save and read typed JSON
await fileService.saveJson('config.json', { theme: 'dark', version: 1 });
const config = await fileService.readJson<{ theme: string }>('config.json');

// Export or share file externally via OS Share Sheet
await fileService.exportFile('report.txt');
```

### 3.7. ID Generation & Data Encryption
```typescript
import { generateId, generateNanoId, cryptoHelper } from '@/utils';
import { secureStorage } from '@/services/storage';

// Generate UUID v4
const newId = generateId('order'); // order_3b241101-...

// Encrypt & Decrypt strings
const encrypted = cryptoHelper.encrypt('Secret_API_Key', 'my_key');
const decrypted = cryptoHelper.decrypt(encrypted, 'my_key');

// Transparent Encrypted Storage
await secureStorage.setItem('api_token', { token: 'xyz' });
const data = await secureStorage.getItem('api_token');
```

### 3.8. Smart Gestures (Touch & Device Motion Gestures: Swipe, Double Tap, Shake)
```typescript
import { useSwipeGesture, useDoubleTap, useShakeDetection } from '@/hooks';

// 1. 4-direction swipe responder (PanResponder)
const swipeHandlers = useSwipeGesture({
  onSwipeLeft: () => console.log('Swiped left'),
  onSwipeRight: () => console.log('Swiped right'),
});

// 2. Double tap gesture (<300ms)
const handleDoubleTap = useDoubleTap(() => {
  console.log('Double tapped!');
});

// 3. Device motion shake detection (with Cooldown & Haptic feedback)
const { shakeCount, lastShakeTime, simulateShake, resetShakeCount } = useShakeDetection({
  timeout: 1000,
  onShake: () => console.log('Phone shaken!'),
});
```

### 3.9. Biometric Authentication
```typescript
import { biometricService } from '@/services/biometrics';

const handleAuth = async () => {
  const result = await biometricService.authenticate({
    promptMessage: 'Xác thực vân tay hoặc Face ID',
  });
  if (result.success) {
    // Navigate to protected screen
  }
};
```

### 3.10. Widget Bridge Data Synchronization
```typescript
import { widgetBridgeService } from '@/services/widget';

// Synchronize app state snapshot for external home screen widget
await widgetBridgeService.syncWidgetData({
  activeCount: 15,
  headline: 'Universal Base App',
  status: 'online',
});
```

### 3.11. Apple Liquid Glass Cupertino Styling & Theme Toggle
```typescript
import { GlassCard } from '@/components';
import { AppleColors } from '@/constants/appleTheme';
import { useAppStore } from '@/hooks';

// Toggle between default Flat UI and Apple Liquid Glass UI
const { themeStyle, toggleThemeStyle } = useAppStore();

// Liquid Glass Card with specular highlight border and subtle glow
<GlassCard accentColor={AppleColors.systemBlue} glowEffect={true}>
  <AppText variant="subtitle">Frosted Glass Content</AppText>
</GlassCard>
```

### 3.12. Universal Real-Time WebSocket Communication
```typescript
import { socketService } from '@/services/realtime';

// Connect to WebSocket server with auto-reconnect & offline queue
socketService.connect('wss://echo.websocket.org');

// Subscribe to typed events
socketService.on('chat_message', (payload) => {
  console.log('Received message:', payload);
});

// Emit event (automatically queued if offline)
socketService.emit('send_chat', { text: 'Hello!' });

// Listen to connection state
const unsubscribe = socketService.onStateChange((state) => {
  console.log('Socket State:', state); // 'connected' | 'connecting' | 'disconnected'
});
```

### 3.13. Server-Compatible AES-256 Symmetric Encryption
```typescript
import { cryptoHelper } from '@/utils';

// Encrypt payload for backend (Node.js, Python, Java, Go)
const payload = cryptoHelper.encryptForServer('SensitiveData', 'SharedSecretKey');
console.log(payload.combined); // AESP256:iv:salt:ciphertext:tag

// Decrypt payload returned from backend
const decrypted = cryptoHelper.decryptFromServer(payload.combined, 'SharedSecretKey');
console.log(decrypted); // SensitiveData
```

### 3.14. Agency-Tier AppButton & Lucide SVG Icons Standard
```typescript
import { AppButton } from '@/components';
import { Save, Share2, Bell } from 'lucide-react-native';

// Standard Agency Button with Crisp SVG Icons (NO broken font square boxes [ ])
<AppButton
  title="Lưu Thay Đổi"
  variant="primary" // 'primary' | 'secondary' | 'outline' | 'tonal' | 'danger' | 'ghost' | 'glass'
  size="md"         // 'sm' | 'md' | 'lg'
  leftIcon={<Save size={18} color="#FFFFFF" />}
  onPress={handleSave}
/>

<AppButton
  title="Chia Sẻ"
  variant="tonal"
  size="sm"
  leftIcon={<Share2 size={16} color={textColor} />}
  onPress={handleShare}
/>
```

### 3.15. Unified Global Theme Synchronization
- **Rule**: NEVER use React Native's `useColorScheme()` directly in individual components or screens. OS-level color scheme does not reflect in-app theme switches (Light/Dark/System) managed by `useAppStore`.
- **Standard**: Always import `useThemeMode()` from `@/hooks`. It resolves user preference from `useAppStore` with system fallback, ensuring 100% synchronized styling across all 20+ components without flickering or mismatched background colors.




### Jest with pnpm
- Keep `.pnpm/` traversable in `transformIgnorePatterns` so React Native and React Navigation sources are transformed under both npm and pnpm layouts.
- Atomic export tests must reflect the current public API: `GlassTile` and `AppleGlassCard` are the glass organisms; the removed `GlassCard` is not an export.

### New Architecture LayoutAnimation
- React Native 0.87 enables LayoutAnimation without `UIManager.setLayoutAnimationEnabledExperimental`. Do not call that legacy no-op at module import: its development warning can obscure bottom navigation. Keep `LayoutAnimation.configureNext` where animations are requested.

### Reusable inputs and navigation integration
- `AppDateTimeInput` wraps the native datetimepicker with base buttons/sheets/theme; cancellation leaves values unchanged and selecting a date preserves time. Rebuild native apps after installing dependencies.
- `AppInput multiline` grows above the standard control height and aligns long text at the top.
- `AppBottomNav` items expose long press; hapticFeedback and reduced motion are honored. AppHeader size uses ControlSize/Spacing tokens.

### Navigation theme synchronization
- NavigationContainer must receive a memoized theme built from useThemeMode, including background/card/text/primary colors. Preserve React Navigation fonts/default fields; glass backgrounds stay transparent so base mesh surfaces remain visible.

### Shared screen composition and base-first changes
- Reuse AppScreenLayout (ScreenWrapper + AppHeader + fixed footer), AppNavigationTabBar (React Navigation bottom-tabs adapter for AppBottomNav), AppCard, AppListItem/AppListGroup, AppDivider, EmptyState and existing form controls. Product screens supply domain data, translated labels and destinations instead of copying chrome or control styles.
- ScreenWrapper header/footer slots stay outside the scroll body; keyboard avoidance uses iOS padding / Android height. AppScreenLayout owns the top inset through AppHeader; bottomInset=false delegates bottom safe area to a tab navigator. Conditional null/boolean footer values reserve no empty action area. Both templates remain available through Templates exports.
- AppNavigationTabBar item keys are route names. Navigator state owns selection; tabPress cancellation and tabLongPress are preserved, keyboard hiding is enabled by default. Render the adapter as a React element through a stable tabBar callback. Route lists and branding belong to each product.
- AppScreenLayout, AppCard and AppListGroup support surface="solid" for opaque semantic surfaces while preserving the active accent and saved theme. Defaults keep theme inheritance. AppCard supports token gap, test IDs, disabled/accessibility props; disabled AppListItem actions retain button semantics and honor the global haptics setting.
- Shared changes belong in main or a dedicated base branch first, with README/CONVENTIONS/SKILL/design standards/Storybook/tests and all quality gates. Commit the base change, merge main into each product branch, then adopt its API. Keep product domain, state and routes out of the base commit; do not maintain app-specific copies of base components.
- StorybookShowcase includes a real independent tab navigator for these templates; components.test.tsx and base-app-shell.test.tsx cover exports, slots, accessible actions and navigation events.

### Multiline inputs and compact choices
- Multiline AppInput defaults to radiusTokens.card, preserving explicit radius overrides; pill controls must not turn textareas into ovals. Left-aligned AppHeader collapses empty leading space, preserving back/actions. AppSegmentedControl exposes tablist/tab selected/disabled accessibility and respects global hapticsEnabled.

### EveSense task configuration foundation
- App opens directly at `MainTabs` (React Navigation bottom-tabs v7): EveSenseHome, TemplateLibrary, EveSenseSettings. AppBottomNav reads navigator state and respects tabPress cancellation and long press. Render the tab bar as a React element through a callback so hooks run inside a component. Android Back returns to the first tab. Details/editor are root stack screens; save/delete uses popTo MainTabs + screen EveSenseHome. Keep nested linking typed and validate template IDs at runtime.
- EveSense uses ScreenWrapper and AppScreenLayout with surface="theme" to fully leverage the base Apple Liquid Glass aesthetic, refined dynamic AppleMeshBackground (defaulting to the subtle, airy 'minimal' palette with 5%–11% atmospheric opacities), and floating AppBottomNav with a sleek, self-contained lifted center FAB. Tab screens set bottomInset=false, and content uses contentBottomInset (paddingBottom: 120–140px) for comfortable scrolling over the floating dock. Icons employ clean flat pastel badges (0.08–0.14 opacity with BorderRadius.md) instead of heavy 3D embossing, perfectly matching the base demo aesthetic.
- Reuse AppCard, AppListItem/AppListGroup, AppDivider, flat pastel icon badges and EmptyState throughout the product, plus the base form/dialog controls. Promote shared improvements to main with independent gates, commit there and merge main before adopting new APIs in EveSense. Shared components/Storybook/tests must match main exactly; do not keep feature-specific forks.
- Settings controls theme/system/language/haptics/reduced motion via useAppStore. Ordering controls appear in Organize mode. Legacy Home/Splash/demo routes and the base showcase link in Settings are development-only. Product display name is EveSense.
- Domain: `src/types/evesense.ts`; versioned catalog: `src/constants/evesenseTemplates.ts`; validation: `src/utils/evesense.ts`. Master Guide: [HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md](file:///home/tuant-ubuntu-hp/Projects/Study/App-CrossPlatform/docs/eveSense/HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md).
- Universal Automation & Enterprise Gateway (`deploy/` & `server/`):
  - Supported providers: `'make' | 'n8n' | 'zapier' | 'custom' | 'device' | 'gateway'`.
  - Enterprise Gateway (`server/`): NestJS v10 + TypeScript service, running as non-root user in Docker, equipped with E2EE payload decryption, Anti-Replay protection (nonce + timestamp validation), multi-platform routing (n8n, Make, Dify, Generic Webhooks), and auto-generated Swagger OpenAPI 3.0 documentation.
  - End-to-End Encryption (E2EE): Encrypts multimodal task payloads using AES-256 + HMAC-SHA256 (`cryptoHelper.encryptForServer`), creating a Crypto Envelope (`evesense-e2ee-v1`) before transmission.
  - Deployment Orchestration (`deploy/`): Docker Compose stacks featuring full-stack Gateway + n8n (`docker-compose.yml`) or standalone Gateway (`docker-compose.gateway-only.yml`).
  - Store Compliance: Google Play network security config (`res/xml/network_security_config.xml`) enforcing HTTPS with local private LAN exceptions; Apple App Store export compliance (`ITSAppUsesNonExemptEncryption = false` in `Info.plist`) and complete hardware permission descriptions.
- Shared tasks live exclusively in `useAppStore.quickTasks`. Promise-returning save/pin/move/remove actions serialize mutations, await the Zustand persist write, roll back task state on failure, and report errors. Do not replace these with fire-and-forget writes or add a separate task store/storage listener.
- Persist version 1 migrates the base v0 state while preserving preferences. Task schemas validate hydration, including IDs/versions and required calendar review. Hydration status uses the original setter without writing storage after a read failure; task mutations are blocked until ready. Do not silently drop malformed or unsupported saved tasks.
- Store non-sensitive configuration only: no media, transcript, credentials, or claimed transport security. Local configuration IDs are not security tokens. Reorder within the same pinned group. Editor drafts remain local until committed; usePreventRemove protects unsaved edits and deletion requires confirmation.
- All EveSense screens use ScreenWrapper, companion token-based styles, useThemeMode and vi/en `evesense` strings. Behavioral coverage: `__tests__/evesense-store.test.ts`, `__tests__/evesense-navigation.test.tsx`.
- Android development requires a running Metro server: `pnpm start` in one terminal, `pnpm android` in another. JS/TS edits use Fast Refresh; native changes require rebuilding. Diagnose `Unable to load script` by checking Metro port 8081, device connectivity/ADB reverse, and the Dev Menu toggle (`Disable Fast Refresh` means enabled). Native Gradle `up-to-date` tasks do not indicate stale JS. Component edits and restoration have been verified to refresh automatically on the emulator.

### Android and Metro in one terminal
- Keep `android`, `android:fast`, and `android:device` routed through `scripts/android.js`. It starts Metro in the same terminal, waits for `/status`, then invokes `run-android --no-packager`; keep owned Metro alive after a successful launch.
- Reuse Metro only when its project-root header matches this workspace. Preserve CLI arguments, `--port` / `RCT_METRO_PORT`, help, and explicit `--no-packager`. Ctrl+C/failures stop owned CLI process trees, without stopping an existing external Metro.
- When reusing external Metro, keep the Android session alive by polling `/status` every 2 seconds after CLI installation exits. Report server failure, clear the monitor on cancellation/build errors, and leave external Metro running on Ctrl+C. Explain that its logs remain in the original terminal. Regression tests cover successful-build persistence, cancellation cleanup, server mismatch and failed builds.

### Reusable swipe action rows
- `src/components/common/AppSwipeableRow/` exports `AppSwipeableRow`, `SwipeAction` and props. Core is PanResponder + Animated, controlled open state, horizontal intent, clamped movement, spring settle/cancel and disabled guards. No full-swipe auto actions. Hidden trays are excluded from accessibility and touches.
- Product owns one open row ID, action confirmation, domain state/persistence and equivalent accessible actions/menu buttons. The base adapter respects useThemeMode theme/accent/radius/customCardRadius/reduceMotion plus system reduced motion.
- Storybook SwipeableRowPreview demonstrates translated archive/delete/reset; `__tests__/swipeableRow.test.tsx` verifies gesture intent, cancellation and explicit actions. LibraryApp selectively reuses the same core under its exam dependency limits.

### Reviewed Android build dependencies (2026-11-02)

Declare the Babel export-namespace plugin and RN-matched hermes-compiler directly for pnpm release bundles; cap Android bundle workers at two. Align root Kotlin2.2.10 with the resolved Gradle Kotlin/KSP toolchain. Keep main's existing scripts/android.js launcher and navigation versions: these fixes do not require downgrading dependencies or replacing the runner. Native dependencies require rebuilding the app.

### Reviewed shared UI surfaces (2026-11-02)

Keep appearance in the existing store and Theme Studio. The floating-pill header uses a real pill radius by default; explicit radius/variant overrides and stored preferences still win. Floating/frosted docks and the pill header use card-colored F5 surfaces and stronger borders; labels remain fully opaque. Selected nav fill/border is clearer without replacing the mesh background.

### Liquid Glass Optical Harmonization & Concentric Geometry (2026-11-03)
- **Optical Rim Refraction Standard**: Glass cards (`variant="glass"`) must NEVER use muddy dark borders (`rgba(0, 0, 0, 0.08)`). In Light Mode, borders are luminous white refractive strokes (`rgba(255, 255, 255, 0.80)`) harmonized with specular highlights (`rgba(255, 255, 255, 0.75)`) and solid luminous `#FFFFFF` backing (or `rgba(24, 27, 38, 0.85)` in Dark Mode). This completely eliminates splotchy mesh bleed-through.
- **Android Translucent Elevation Rule**: On Android, any glass or translucent card MUST have `elevation: 0` (even when `shadow` levels `sm | md | lg` are passed). Setting `elevation > 0` causes Android's native RenderNode to project an ambient shadow underneath the view that bleeds through the edges as an ugly 25px muddy gray rim.
- **Direct Card Layout Standard (No Nested Container Anti-Pattern)**: Do not wrap an `AppListItem` or nested card container inside `<AppCard padding="none">`. Use direct row layout (`AppCard padding="base"` with `templateCardRow`, `templateCardContent`) so that the surface is a single, uninterrupted, 100% color-uniform surface.
- **Concentric Corner Radius Rule**: Inner element radius must strictly follow $R_{\text{inner}} = R_{\text{outer}} - \text{padding}$. For cards with $R_{\text{outer}} = 16\text{px}$ and $14\text{px}$ balanced padding, inner icon badges use $R_{\text{inner}} = 12\text{px}$ (`BorderRadius.md`) with a 1px matching translucent border (`rgba(accent, 0.22)`).
- **Unified Touch Feedback**: Pass `onPress` directly to `AppCard` rather than nesting `<TouchableOpacity>` inside `AppListItem`. This ensures touch ripple and active opacity smoothly dim the entire 16px rounded surface as a single physical glass tile without clipping or subpixel boundary aliasing.
- **Centered Modal Dialog & Action Buttons Symmetry Standard**: Action Node and Assistant dialogues (such as `MultimodalDialogueSheet`) must be presented as **centered modal dialogs** (`justifyContent: 'center'`, `alignItems: 'center'`, `animationType="fade"`) with full 4-corner rounded geometry ($24\text{px}$, `BorderRadius.xl`), balanced `maxWidth: 440`, and symmetric vertical backdrop spacing. The modal header is streamlined into a single compact bar (~46px) unifying title, live audio wavebars, and security/destination metadata. The multimodal input bar and attachment previews are docked outside the chat ScrollView into a dedicated `interactionSection`, preventing layout collision with quick reply chips. Primary CTA buttons must strictly use crisp white text (`#FFFFFF`, `fontWeight: '700'`) and matching white vector icons on `theme.primary` surfaces. The pinned footer maintains 50/50 symmetric [Hủy] and [Xác nhận gửi đi] actions.
- **Settings Screen Base UI Standard**: Settings screen must expose Base UI power: 6-color accent palette selector (`AccentPalettes`), surface style toggle (`apple-glass` vs `default`), one-tap access to `ThemeStudioModal` (60+ live controls), and Apple squircle `CupertinoIconTile` list items highlighting Fabric/TurboModules New Architecture. Set `contentBottomInset: 180` to prevent floating dock occlusion.
- **Flat Vector Icon Standard (Zero OS Emoji Anti-Pattern)**: Mobile UI controls, segmented controls, quick reply chips, and action node trigger labels must NEVER use OS emojis (`🍏`, `📱`, `⚡`, `👆`, `🎙️`, `📸`, etc.). All icons must use flat SVG vector icons from `lucide-react-native` with consistent sizing (14-16px) and semantic tinting.
- **Concentric Segment Geometry Standard**: Segmented controls placed inside rectangular cards (16px outer radius) must use `variant="standard"` (concentric $R_{\text{track}} = 12\text{px}$, $R_{\text{thumb}} = 10\text{px}$) instead of `variant="pill"` ($R = 9999\text{px}$), eliminating geometric disharmony.
- **Button Color & Contrast Hierarchy**: Action dialogues must present a balanced visual hierarchy: Primary Action (Confirm) uses `variant="primary"` with `#FFFFFF` text and vector icon; Secondary Action (Cancel) uses `variant="outline"` with neutral border and `theme.text` color, eliminating chromatic confusion.
- **Global Flex Layout Forwarding in `AppButton`**: `AppButton` extracts layout styles (`flex`, `flexGrow`, `flexShrink`, `flexBasis`, `width`, `minWidth`, `margin`, `alignSelf`) and applies them to the root `<Animated.View>`, guaranteeing that `style={{ flex: 1 }}` seamlessly stretches buttons in flex rows.
- **Extension Framework & Offline-Resilient Standalone Architecture (Store Ready)**: Support modular 3-tier extension ecosystem (`trigger`, `processor`, `forwarder`) in `src/extensions/`. Provide on-device instant entity/receipt parsing (<30ms, regex-based, zero internet required) in `src/services/ai/localParser.ts`, local AsyncStorage offline dispatch queue in `src/services/evesense/offlineQueue.ts`, and strict ping-isolation router in Make.com scenarios to avoid empty spreadsheet rows. All screens follow strict WCAG AA contrast standards.

Use `readableAccentColor` for small accent labels on tonal surfaces: retain primary when it meets4.5:1, otherwise try primaryDark and finally black/white. Filled buttons use `readableOnColor`, preserving explicit caller colors; minimum button target is44dp. Light info text uses cyan700. These checks cover known opaque palette pairs, not arbitrary translucent/custom surfaces or full-app accessibility conformance.

Glass card highlights must follow the same radius as the card, with pointerEvents="none" so the decorative layer never captures touches. OfflineBanner placement="inline" reserves layout space for navigation shells; existing floating placement remains the default. Preserve main's AppCard surface/gap/disabled/accessibility API, ScreenWrapper slots, AppScreenLayout, AppNavigationTabBar and AppSwipeableRow when backporting; do not replace these with older study-branch files.

Validation messages (AppInput/AppSelect/AppDateTimeInput) and destructive list labels use errorText rather than fill-red; selected AppSelect/outline segments use readableAccentColor. Keep caller overrides available.


## Parent workspace onboarding — 04/11/2026

The orchestration repo tracks app/ and server/ as Git submodules with independent histories. Canonical deployment assets live in server/deploy/. Follow docs/TEAM_SETUP.md at workspace root. Run npm run setup once (Corepack pnpm frozen lockfile for mobile, npm ci for server); npm run dev starts Android, Metro and Gateway. Setup refuses dirty or mismatched existing child repositories and preserves .env.local. Commit/push child revisions before updating parent gitlinks. Never publish personal secrets, app backups or chat history. Run npm run workspace:test for workspace scripts and the mobile gates for app changes.

Workspace/Gateway remotes are now provided by the owner: git@github.com:Tunhoclaptrinh/EveSense-Workspace.git and git@github.com:Tunhoclaptrinh/EveSense-Gateway.git. Use SSH Git for push/fetch/clone; gh authentication is not required for these operations. Keep parent push.recurseSubmodules=check, push children first, and verify with a real remote recursive clone. Gateway ignores local .env files independently of the parent.


## BA user branch — 04/11/2026

feat/ba-user ships a hash-locked published bpmn-drawio snapshot under .agents/skills/bpmn-drawio. Use pnpm run ba:verify and pnpm run ba:check; Python >=3.10 is required. feat/ba-master adds an independent skill workshop submodule. Read docs/BA_WORKSPACE.md. Keep app Core protected; skill development does not authorize app changes. Never ship .local/ba-archive, private coursework/PDFs or generated ba-output/ba-work data.

Correction: the full BA factory is local workshops/BA-Exam (Git, draw.io vendor, docs, assignments and agent tests), not the published-product submodule. The owner keeps the factory local/no remote. User branches ship only a pinned product snapshot. Read docs/BA_WORKSPACE.md.

BA master adds workshops/drawio-diagram-skills as an independent Git submodule and EveSense-BA-Master.code-workspace. pnpm run ba:source:check tests workshop source; pnpm run ba:sync requires a clean committed workshop, checks a packaged manifest and updates runtime/lock with rollback. setup-workspace.cjs now checks all declared submodules before checkout, including workshop edits. See workshops/README.md for standalone cloning and source-first push order; never publish the private BA-Exam archive.

On BA master, ba-skill-maintainer routes skill-development work; bpmn-drawio handles ordinary BPMN modeling. Cross-machine clone/setup and standalone workshop clone were verified; results are in docs/BA_WORKSPACE_VERIFICATION_2026-11-04.md.

BA Master/owner may push reviewed/tested skill source directly to the skill repository main when sharing is authorized and GitHub permits it; see workshops/README.md. Push the source first, then sync snapshot/lock/gitlink and push the workspace. Workspace branch names do not grant GitHub permissions, and source push does not imply tag/release creation.


## Correct full BA factory integration — 04/11/2026

Earlier notes naming the public-product submodule as the full workshop are superseded. The actual full factory is workshops/BA-Exam: local independent Git without remote, including draw.io vendor, private reference docs/PDFs, assignments and agent work areas. It is ignored and is never pushed. The submodule workshops/drawio-diagram-skills is only the published product. ba:source:check now runs the local factory; ba:factory:package and ba:export use its original release tools, exporting only allowed skill products. ba:sync still pins the clean committed public product. Read factory AGENTS.md and workshops/README.md; preserve its original unfinished work. GitHub clones need a separate private factory transfer.

Current user-only publication policy: only feat/ba-user may be pushed; all new master work stays local. The parent pre-push hook blocks other refs and known master/private paths. BA-Exam/bo-ba-agent-eval is an initialized local design kit with config/evidence validation, dry planning and docs preview only; no live model execution or BA scoring. Root pnpm ba:eval:validate/plan/docs commands route to it. Keep app and runtime skill unchanged; do not publish this kit as a completed skill.

BA diagram-first candidate (04/11/2026): the owner clarified that BA skills mainly
produce diagrams. Local BA-Exam/skills/ba-diagram-design now builds editable UML Use
Case and conceptual ERD with normal/color variants, source mapping and review forms.
BPMN remains in bpmn-drawio. Root pnpm ba:diagram:check/build/packet/package commands
route to this private source through ba_factory.py; no automatic export/runtime sync.
EveSense has a draft case with three diagrams, six variants and actual PNG/SVG/PDF
plus a captured gallery. Selected structural checks, image inspection, owner signoff
and model evaluation are distinct; this is not a full UML validator or benchmark.
Read docs/BA_DIAGRAM_SKILL_2026-11-04.md. The candidate/factory/master remain local;
no mobile code, Core or existing user snapshot is changed.

App-owned project outputs now use app/docs/eveSense/ho-so-du-an/README.md as the
central index (tai-lieu, bao-cao, bieu-do, tai-nguyen). The selected EveSense diagram
handover is copied there with provenance and portable links; it works without the
private factory. Keep reusable skill source/vendor in BA-Exam and project drafts
clearly labeled. No runtime behavior or Core change is implied by this docs layout.

The detailed EveSense case in BA-Exam/bai-tap/evesense-business-flows creates five
new BPMN views, restricted offline filter probes, findings and review/UAT/pilot
forms. Its app-owned outputs live under dated *2026-11-04-chi-tiet* dossier groups.
Use --workspace for private-factory portability. Keep production/multi-model runs
pending, preserve the original diagrams and skill versions, and keep master local.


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

### Dynamic capture forms — 2026-12-11
EveSenseHome and Gateway support bounded declarative workflow fields. App contract and implementation notes live in `app/docs/eveSense/DYNAMIC_CAPTURE_FIELDS_2026-12-11.md`. Generate the 30 screen-local form definitions with `python3 -B scripts/gen_capture_fields.py`; check with `--check`. Preserve the mobile Core/store/native/dependency boundary, manual-send behavior, user corrections and draft metadata.


### Interaction workflows — 2026-12-25

Three new setup_required Make catalog entries: shake-memory (inventory), voice-conversation (conversation_journal), speaker-expense (expense). Source: server/deploy/make/interactions/Code.gs, adapters 11–13 generated by scripts/gen_make_interactions.py; sync existing catalog/blueprint snapshots after generation. No Core, store, native, dependency or gesture-protocol changes. Ping is side-effect-free; replies correlate eventId and aiReply; missing/ambiguous fields ask back. Sheet data/event fingerprint/reply share one locked row write; explicit form values override parsing. Conversation has bounded text/history and configurable server-side Gemini credentials; it performs no external actions. Never equate local mocks with Make/Google/device UAT. See server/deploy/make/interactions/README.md for manual destination selection on shake captures and the Auth Gateway 8-second upstream limit.


## Chốt học phần và nhánh base — 26/12/2026

Chủ dự án chọn giữ bản EveSense đầy đủ trên main và thêm nhánh base của App-CrossPlatform để tái sử dụng. Base lấy component hiện tại, tách domain sản phẩm khỏi shell/store/navigation và chia theme thành core dùng chung cùng hai preset: default (light/Apple Glass/Aurora theo tag archive/base/pre-evesense) và evesense (dark/Liquid/minimal). Hai preset dùng một store và cùng component, không sao chép UI theo theme. Xem hướng dẫn ở nhánh base; sửa shared code thành commit có phạm vi riêng trước khi đưa sang sản phẩm.

Bản chốt đồng bộ 36 workflow, gồm ba interaction workflow setup_required. Nguồn generator form được cập nhật để giữ metadata family/money/routerFields đã có ở app; 30 form nghiệp vụ và hai định nghĩa chỉ phục vụ router. Fixture setup giữ rõ ngoại lệ .env.local.example để không phụ thuộc ignore toàn cục của từng máy. Kiểm thử app bổ sung xác nhận ba workflow mới và vẫn giữ readiness chưa nghiệm thu.

Tài liệu cá nhân, cấu hình, bản sao và xưởng BA local được bảo toàn riêng; không đưa vào commit/push. Dọn local chỉ thực hiện sau khi kiểm tra bản GitHub và bộ khôi phục.
