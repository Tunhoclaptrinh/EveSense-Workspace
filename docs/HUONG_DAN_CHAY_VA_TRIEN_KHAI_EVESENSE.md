# Sổ Tay Vận Hành & Hướng Dẫn Triển Khai Toàn Diện — EveSense v1.2.0

> **Tài liệu hướng dẫn kỹ thuật chuẩn chỉ (A-Z)** dành cho Lập trình viên, Quản trị viên hệ thống (DevOps), Power Users và Doanh nghiệp tự lưu trữ (Self-Hosted).

---

## 📑 Mục Lục
1. [Tổng Quan Mô Hình Triển Khai (Deployment Architecture)](#1-tổng-quan-mô-hình-triển-khai)
2. [Yêu Cầu Môi Trường (System Prerequisites)](#2-yêu-cầu-môi-trường)
3. [Hướng Dẫn Khởi Chạy Mobile App (Development)](#3-hướng-dẫn-khởi-chạy-mobile-app)
4. [Hướng Dẫn Cấu Hình Kết Nối Tự Động Hóa Trong App](#4-hướng-dẫn-cấu-hình-kết-nối-tự-động-hóa-trong-app)
5. [Hướng Dẫn Khởi Chạy Enterprise Gateway Server (Docker)](#5-hướng-dẫn-khởi-chạy-enterprise-gateway-server)
6. [Quy Trình Ghép Nối Thiết Bị & Khóa Mã Hóa E2EE](#6-quy-trình-ghép-nối-thiết-bị--khóa-mã-hóa-e2ee)
7. [Quy Chuẩn Kiểm Thử Chất Lượng (Quality Verification Gates)](#7-quy-chuẩn-kiểm-thử-chất-lượng)
8. [Hướng Dẫn Đóng Gói Phát Hành Chợ Ứng Dụng (Production Release)](#8-hướng-dẫn-đóng-gói-phát-hành-chợ-ứng-dụng)
9. [Xử Lý Sự Cố Thường Gặp (Troubleshooting & FAQ)](#9-xử-lý-sự-cố-thường-gặp)

---

## 1. Tổng Quan Mô Hình Triển Khai

Hệ sinh thái EveSense hoạt động theo **2 mô hình linh hoạt**:

```mermaid
flowchart TD
    subgraph ModelA ["Mô hình 1: Phổ thông (Zero-Server / Local-First)"]
        AppA["📱 EveSense Mobile App"] -->|"Gửi trực tiếp qua HTTPS (Không cần Server/Docker)"| WebhookExt["🌐 Make.com / n8n Cloud / Zapier / Custom Webhook"]
    end

    subgraph ModelB ["Mô hình 2: Doanh nghiệp & Power User (E2EE Gateway + Self-Hosted)"]
        AppB["📱 EveSense Mobile App"] -->|"Payload mã hóa AES-256 + HMAC-SHA256 (E2EE)"| Gateway["🛡️ EveSense Enterprise Gateway (NestJS Docker)"]
        Gateway -->|"Anti-Replay & Idempotency Check"| Router["🔀 Universal Router"]
        Router -->|"Forward nội bộ"| LocalN8N["⚡ Self-Hosted n8n Container"]
        Router -->|"Forward bảo mật"| DifyAI["🤖 Dify.ai AI Agent API"]
        Router -->|"Forward ra ngoài"| MakeCloud["🌍 Make / Zapier / ERP Webhook"]
    end
```

- **Mô hình 1 (Phổ thông):** Người dùng chỉ cần tải ứng dụng di động về máy, dán Webhook URL (Make, n8n, Zapier) là chạy ngay lập tức. Không yêu cầu cài đặt Docker, không tốn tài nguyên máy chủ.
- **Mô hình 2 (Power User / Doanh nghiệp):** Triển khai trạm trung chuyển Gateway nội bộ qua Docker Compose, kích hoạt mã hóa đầu cuối E2EE, phòng chống tấn công phát lại (Anti-Replay Attack) và điều phối đa nền tảng linh hoạt.

---

## 2. Yêu Cầu Môi Trường (System Prerequisites)

### Dành cho Phát triển Mobile App:
- **Node.js**: Phiên bản `>=22.11` theo `app/package.json` (đã kiểm tra local `v22.23.4`).
- **Package Manager**: `pnpm` phiên bản `>= 9.x` (đang chạy `12.15.0`).
- **Java Development Kit (JDK)**: OpenJDK 17.
- **Android SDK**: Cài API Level và Build Tools theo cấu hình `app/android/build.gradle` của project.
- **Thiết bị chạy thử**: Android Emulator (Android 13/14/15) hoặc thiết bị Android thật bật chế độ `USB Debugging`.
- **macOS (cho iOS)**: Xcode 16+, CocoaPods 1.14+.

### Dành cho Triển khai Gateway & Docker:
- **Docker Engine**: `>= 24.0.0` (đang chạy `29.9.2`).
- **Docker Compose**: `>= v2.20.0` (đang chạy `v5.6.1`).

---

## 3. Hướng Dẫn Khởi Chạy Local: Chạy Đơn Hoặc Chạy Tất

Chạy từ workspace gốc chứa `app/`, `server/` và `package.json`:

```bash
npm run dev
```

Một lệnh mở Android + Metro + Gateway Node. Chạy riêng app: `npm run dev:app`; riêng server: `npm run dev:server`; cả Docker/n8n: `npm run dev:docker`; chỉ Docker/n8n: `npm run dev:services`.

Chi tiết cổng, cấu hình riêng `.env.local`, mở AVD, dừng bằng Ctrl+C và các trường hợp lỗi: [Hướng dẫn local một lệnh](LOCAL_DEVELOPMENT.md).

Nếu chỉ clone repo mobile và không có workspace launcher, dùng lệnh gốc trong `app/`: `npm run android` (tự mở Metro); hoặc `npm start` khi chỉ cần Metro. iOS dùng `npm run ios` trên macOS.

---

## 4. Hướng Dẫn Cấu Hình Kết Nối Tự Động Hóa Trong App

EveSense hỗ trợ thiết lập kết nối cực kỳ trực quan tại màn hình **Cài đặt (Settings)**:

1. Mở ứng dụng EveSense ➔ Chọn tab **Cài đặt** (Settings) ở thanh Dock phía dưới.
2. Tại mục **Kênh Tự Động Hóa** (Automation Connections), nhấn **+ Thêm Kết Nối**.
3. Chọn mẫu nhanh hoặc tự nhập:
   - **Make.com**: Nhập Webhook URL dạng `https://hook.eu1.make.com/...`
   - **n8n Webhook**: Nhập Webhook URL dạng `https://n8n.yourdomain.com/webhook/...`
   - **Zapier**: Nhập Catch Hook URL dạng `https://hooks.zapier.com/hooks/catch/...`
   - **Custom Webhook**: Nhập URL endpoint máy chủ riêng hoặc ngrok URL.
   - **Gateway (Docker)**: Nhập URL máy chủ Gateway (ví dụ: `http://192.168.1.100:4000/v1/tasks/dispatch` hoặc `http://10.0.2.2:4000/v1/tasks/dispatch` khi dùng máy ảo Android).
4. **Bật mã hóa đầu cuối (E2EE):** Nếu chọn kết nối Gateway, gạt bật **Mã Hóa Đầu Cuối (E2EE)** và dán chuỗi bí mật **Encryption Key** (mặc định: `rn_base_default_key`).
5. Nhấn **Kiểm Tra Kết Nối** (Ping Test). Sau khi màn hình báo `Thành công (200 OK)`, nhấn **Lưu Kết Nối**.

### 4.1. Hướng Dẫn Chi Tiết Đấu Nối Vào Make.com (Từng Bước)

Đấu nối với **Make.com** là cách nhanh nhất để đưa dữ liệu cảm biến từ điện thoại vào hệ sinh thái Google Sheets, Notion, Slack hoặc Telegram mà không cần cài đặt máy chủ:

1. **Tạo Webhook trên Make.com:**
   - Đăng nhập vào Make.com ➔ Tạo mới Scenario.
   - Thêm module **Webhooks** ➔ Chọn **Custom webhook** ➔ Nhấn **Add** để tạo webhook mới (đặt tên ví dụ: `EveSense Webhook Ingest`).
   - Sao chép đường dẫn Webhook URL có dạng: `https://hook.REGION.make.com/YOUR_WEBHOOK_ID`.
   - Giữ nguyên màn hình Make.com ở trạng thái chờ dữ liệu (*"Listening for data"*).
2. **Cấu hình trên ứng dụng EveSense:**
   - Mở app EveSense ➔ Tab Cài đặt ➔ Nhấn nút preset màu tím **`+ Make.com`**.
   - Dán URL Webhook vừa copy vào ô **Webhook URL**.
   - Nhấn **Gửi thử Webhook** (Ping Test). Trên điện thoại sẽ báo `200 OK` và Make.com sẽ xác nhận `Successfully determined`.
   - Nhấn **Lưu kết nối**.
3. **Cấu trúc JSON Payload gửi sang Make.com:**
   ```json
   {
     "event": "evesense.task.triggered",
     "taskId": "task-expense-001",
     "taskName": "Hóa đơn / chi tiêu",
     "templateId": "expense",
     "triggerSource": "shake_gesture",
     "sensorContext": {
       "motion": "shake_detected",
       "batteryLevel": 92,
       "hapticFeedback": true
     },
     "provider": "make",
     "connectionName": "Make.com Webhook",
     "timestamp": "2026-11-03T02:00:00.000Z",
     "note": "Bổ sung chi phí tiếp khách quý 4",
     "data": {
       "extractedAmount": "185,000 đ",
       "extractedVendor": "Highlands Coffee"
     }
   }
   ```
4. **Ánh xạ trường vào kịch bản Make.com:**
   - Thêm module tiếp theo (ví dụ: **Google Sheets: Add a Row**).
   - Ánh xạ: Cột Số tiền $\leftarrow$ `{{1.data.extractedAmount}}`, Cột Nơi chi $\leftarrow$ `{{1.data.extractedVendor}}`, Cột Cảm biến $\leftarrow$ `{{1.triggerSource}}`.
   - Thêm module **Webhook Response** với Status 200: `{"status": "SUCCESS"}` để phản hồi lại điện thoại.
   - Chi tiết 3 kịch bản mẫu xem tại [HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md](eveSense/HUONG_DAN_TOAN_DIEN_EVESENSE_ACTION_NODE.md).
5. **Cách Import Blueprint Có Sẵn Vào Make.com Trong 30 Giây (Zero-Config):**
   - Dự án đã chuẩn bị sẵn 2 tệp Blueprint JSON tại `server/deploy/make/workflows/`:
     - `evesense_make_starter_blueprint.json`: Tự động tiếp nhận Webhook và phản hồi HTTP 200 về app kèm timestamp.
     - `evesense_make_multimodal_router_blueprint.json`: Sơ đồ Router 3 nhánh hoàn chỉnh (Phân loại Hóa đơn, Ghi nhớ đồ vật, và Tác vụ mặc định).
   - **Thao tác:** Trên Make.com, tạo Scenario mới ➔ Bấm biểu tượng `...` (thanh công cụ dưới đáy) ➔ Chọn **Import Blueprint** ➔ Chọn tệp JSON ➔ Nhấn vào module Webhook đầu tiên để chọn hoặc tạo Webhook URL ➔ Sao chép URL dán vào app EveSense là chạy ngay!

---

## 5. Hướng Dẫn Khởi Chạy Enterprise Gateway Server

Thư mục `deploy/` cung cấp sẵn các kịch bản Docker Compose production-ready.

### 5.1. Tùy Chọn A: Cụm Full-Stack (Gateway NestJS + n8n Tự Host)
Phù hợp cho người dùng muốn sở hữu 100% dữ liệu, chạy cả trạm Gateway và bộ xử lý luồng n8n trên cùng một máy chủ:

```bash
# Từ thư mục gốc dự án
pnpm deploy:up

# Hoặc thực thi trực tiếp bằng Docker Compose
docker compose -f server/deploy/docker-compose.yml up -d
```

Các dịch vụ sẽ tự động khởi động:
- **EveSense Gateway:** Cổng `4000` (URL: `http://localhost:4000`)
- **n8n Automation Engine:** Cổng `5678` (URL: `http://localhost:5678`)

### 5.2. Tùy Chọn B: Gateway Độc Lập (Standalone Gateway)
Phù hợp cho người dùng muốn dùng Gateway bảo mật E2EE nhưng chuyển tiếp dữ liệu tới Make.com, Dify AI Agent API hoặc Webhook cloud bên ngoài:

```bash
# Từ thư mục gốc dự án
pnpm deploy:gateway

# Hoặc thực thi trực tiếp bằng Docker Compose
docker compose -f server/deploy/docker-compose.gateway-only.yml up -d
```

### 5.3. Xem Giao Diện Quản Trị & Tài Liệu API Swagger

Sau khi container khởi động:
- **Swagger OpenAPI 3.0 Documentation:** Mở trình duyệt truy cập `http://localhost:4000/api/docs`. Tại đây bạn có thể trực tiếp test mọi endpoint (`/v1/tasks/dispatch`, `/v1/devices/invite`, `/v1/admin/audit-logs`).
- **Web Admin Dashboard:** Mở trình duyệt truy cập `http://localhost:4000` để xem giao diện quản lý thiết bị ghép nối, tạo mã mời và nhật ký kiểm tra audit log.

### 5.4. Dừng Cụm Dịch Vụ
```bash
pnpm deploy:down
# Hoặc: docker compose -f server/deploy/docker-compose.yml down
```

---

## 6. Quy Trình Ghép Nối Thiết Bị & Khóa Mã Hóa E2EE

Nhằm đảm bảo an toàn tối đa cho môi trường doanh nghiệp, Gateway áp dụng cơ chế ghép nối 2 lớp (Two-Factor Pairing):

```mermaid
sequenceDiagram
    autonumber
    actor Admin as Quản Trị Viên (Web Dashboard)
    actor User as Người Dùng (Mobile App)
    participant GW as Enterprise Gateway (NestJS)
    
    Admin->>GW: POST /v1/devices/invite (Tạo mã mời ghép nối)
    GW-->>Admin: Trả về mã mời INV-XXXX (Thời hạn 15 phút, dùng 1 lần)
    Admin->>User: Gửi mã mời INV-XXXX và Encryption Key qua kênh an toàn
    User->>GW: POST /v1/devices/claim { inviteCode: "INV-XXXX", deviceId: "UUID" }
    GW-->>User: Xác thực hợp lệ -> Cấp deviceToken bí mật
    User->>GW: POST /v1/tasks/dispatch (Gửi task kèm E2EE Payload + Nonce + Timestamp)
    GW->>GW: Giải mã AES-256 + HMAC-SHA256, kiểm tra Anti-Replay
    GW-->>User: Phản hồi kết quả xử lý (200 OK)
```

1. **Tạo mã mời:** Quản trị viên truy cập `http://localhost:3000/dashboard` ➔ Nhấn **Tạo Mã Ghép Nối (Invite Code)**. Hệ thống sẽ sinh mã dạng `INV-A1B2C3` có hiệu lực trong 15 phút và chỉ được dùng 1 lần duy nhất.
2. **Kích hoạt trên App:** Người dùng nhập mã mời vào app để nhận `deviceToken` tự động.
3. **Mã hóa E2EE:** Khi tác vụ được gửi đi, payload chứa ảnh, audio, tọa độ GPS được mã hóa đối xứng AES-256-CBC/GCM với chữ ký HMAC-SHA256. Dù dữ liệu có bị nghe lén trên đường truyền mạng, không ai có thể giải mã được nội dung nếu không có khóa bí mật.

---

## 7. Quy Chuẩn Kiểm Thử Chất Lượng (Quality Verification Gates)

Trước khi thực hiện commit mã nguồn hoặc đóng gói ứng dụng, **bắt buộc** phải vượt qua 100% các cổng kiểm định chất lượng:

```bash
# 1. Kiểm tra Linting (Yêu cầu 0 lỗi, 0 cảnh báo)
pnpm run lint

# 2. Kiểm tra TypeScript Strict Typing (Yêu cầu 0 lỗi)
pnpm run tsc

# 3. Chạy toàn bộ Unit Tests của cả Mobile App và Gateway (Yêu cầu 100% PASS)
pnpm test
```

### Bảng Kết Quả Kiểm Thử Tiêu Chuẩn Hiện Tại:
- **Mobile App:** `12 passed / 12 test suites`, `92 passed / 92 tests` (Jest).
- **Gateway Server:** `5 passed / 5 test suites`, `6 passed / 6 tests` (Node Test Runner).
- **Tổng cộng:** `98/98 tests đạt 100%`.

---

## 8. Hướng Dẫn Đóng Gói Phát Hành Chợ Ứng Dụng

### 8.1. Đóng gói Android (Google Play Store)

1. **Chuẩn bị Keystore Ký Ứng Dụng:**
   File mẫu debug đã có tại `android/app/debug.keystore`. Với bản release thương mại, tạo keystore riêng:
   ```bash
   keytool -genkeypair -v -storetype PKCS12 -keystore release.keystore -alias evesense-key -keyalg RSA -keysize 2048 -validity 10000
   ```
2. **Cấu hình ký trong `android/app/build.gradle`:** Khai báo thông tin keystore trong khối `signingConfigs.release`.
3. **Đóng gói Android App Bundle (AAB):**
   ```bash
   cd android
   ./gradlew clean bundleRelease
   ```
   Tệp tin kết quả sẵn sàng upload lên Google Play Console:
   `android/app/build/outputs/bundle/release/app-release.aab`
4. **Đóng gói Universal APK (Dành cho kiểm thử nội bộ hoặc cài trực tiếp):**
   ```bash
   cd android
   ./gradlew assembleRelease
   ```
   Tệp tin kết quả:
   `android/app/build/outputs/apk/release/app-release.apk`

### 8.2. Đóng gói iOS (Apple App Store)

1. **Cài đặt Pods:**
   ```bash
   cd ios
   pod install
   ```
2. **Mở Xcode:**
   ```bash
   open ReactNative.xcworkspace
   ```
3. **Cấu hình Signing & Capabilities:**
   - Chọn Team Apple Developer của bạn.
   - Bundle Identifier: `com.reactnative.evesense`.
4. **Tạo Archive:**
   - Chọn thiết bị đích: **Any iOS Device (arm64)**.
   - Menu bar chọn **Product** ➔ **Archive**.
   - Sau khi hoàn tất, mở Organizer chọn **Distribute App** ➔ **App Store Connect**.

---

## 9. Xử Lý Sự Cố Thường Gặp (Troubleshooting & FAQ)

### Q1: App báo lỗi `Unable to load script. Make sure you're either running Metro...`
- **Nguyên nhân:** Điện thoại / Máy ảo chưa kết nối được với Metro Bundler cổng 8081.
- **Khắc phục:**
  1. Kiểm tra xem `pnpm start` đã chạy chưa.
  2. Chạy lệnh: `adb reverse tcp:8081 tcp:8081` để chuyển tiếp cổng từ máy ảo sang máy tính.
  3. Lắc nhẹ thiết bị ảo (hoặc nhấn phím `R` hai lần) để Reload ứng dụng.

### Q2: Máy ảo Android không kết nối được tới Gateway `http://localhost:3000`
- **Nguyên nhân:** Trên máy ảo Android Emulator, `localhost` trỏ về chính máy ảo chứ không phải máy tính host của bạn.
- **Khắc phục:** Trong màn hình Cài đặt của App, đổi địa chỉ URL từ `http://localhost:3000` thành `http://10.0.2.2:3000` (đây là IP loopback trỏ về máy tính host trong mạng Android Emulator).

### Q3: Khi gửi task sang Gateway bị báo lỗi `Anti-replay verification failed`
- **Nguyên nhân:** Đồng hồ trên điện thoại của bạn bị lệch quá 5 phút so với đồng hồ của máy chủ Gateway, hoặc task đó bị gửi lặp lại nonce.
- **Khắc phục:** Đồng bộ lại giờ trên điện thoại tự động theo múi giờ mạng (`Automatic date & time`).

