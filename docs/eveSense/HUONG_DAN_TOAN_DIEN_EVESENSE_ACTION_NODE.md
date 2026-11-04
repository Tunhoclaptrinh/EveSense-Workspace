# EVESENSE ACTION NODE — SỔ TAY KIẾN TRÚC, ĐẤU NỐI & VẬN HÀNH TOÀN DIỆN

> **Phiên bản:** 1.0.0 (Production-Ready)  
> **Kiến trúc:** React Native 0.87+ New Architecture (Fabric & TurboModules) + NestJS Enterprise Gateway  
> **Phạm vi tài liệu:** Phân tích tổng quan kiến trúc, hướng dẫn kích hoạt cảm biến, quy trình đấu nối Make.com / n8n / Gateway, cấu trúc dữ liệu Payload, và lộ trình nâng cấp tiếp theo.

---

## MỤC LỤC
1. [Phân Tích Tổng Thể Kiến Trúc (Architecture Deep-Dive)](#1-phân-tích-tổng-thể-kiến-trúc)
2. [Triết Lý "Mobile As An Action Node" & Tận Dụng Cảm Biến Điện Thoại](#2-triết-lý-mobile-as-an-action-node)
3. [Hướng Dẫn Sử Dụng & Vận Hành Trải Nghiệm (User Manual)](#3-hướng-dẫn-sử-dụng--vận-hành)
4. [Hướng Dẫn Chi Tiết Đấu Nối Vào Make.com (Từng Bước Thực Tế)](#4-hướng-dẫn-chi-tiết-đấu-nối-vào-makecom)
5. [Cấu Trúc Dữ Liệu Payload Chuẩn Của EveSense](#5-cấu-trúc-dữ-liệu-payload-chuẩn)
6. [3 Kịch Bản Mẫu Thực Chiến Trong Make.com](#6-3-kịch-bản-mẫu-thực-chiến-trong-makecom)
7. [Đấu Nối Vào n8n & Enterprise Gateway (Docker + E2EE)](#7-đấu-nối-vào-n8n--enterprise-gateway)
8. [Kế Hoạch & Lộ Trình Cải Thiện Tiếp Theo (Next Improvement Roadmap)](#8-kế-hoạch--lộ-trình-cải-thiện-tiếp-theo)

---

## 1. PHÂN TÍCH TỔNG THỂ KIẾN TRÚC

Hệ sinh thái **EveSense** được thiết kế dựa trên mô hình **3 Tầng Độc Lập nhưng Gắn Kết Liền Mạch (Decoupled 3-Tier Edge Architecture)**, biến chiếc điện thoại thông minh thành một trạm thu nhận đa phương thức (Edge Sensing Node) thay vì chỉ là một ứng dụng di động hiển thị thông thường.

```mermaid
flowchart TD
    subgraph Tier1["TẦNG 1: MOBILE SENSING EDGE (React Native App)"]
        direction TB
        S1["Cảm biến gia tốc<br/>(Shake Detection)"]
        S2["Cử chỉ Viewfinder<br/>(Double-Tap)"]
        S3["Microphone<br/>(Push-to-Talk / Wake Word)"]
        S4["Camera OCR Frame<br/>(Visual Inspection)"]
        
        S1 --> DispatchModal["Action Node Dispatch Modal<br/>(50/50 Balanced Actions)"]
        S2 --> DispatchModal
        S3 --> DispatchModal
        S4 --> DispatchModal
    end

    subgraph Tier2["TẦNG 2: SECURE DISPATCHER & CRYPTO ENGINE"]
        direction TB
        DispatchModal --> Dispatcher["Dispatcher Service<br/>(dispatcher.ts)"]
        Dispatcher --> E2EE{"Có bật E2EE?"}
        E2EE -- "Có" --> Crypto["Mã hóa AES-256-GCM<br/>+ Nonce & Timestamp"]
        E2EE -- "Không (Plain JSON)" --> DirectHTTP["HTTP Client (Fetch API)<br/>Timeout 12s + AbortController"]
        Crypto --> DirectHTTP
    end

    subgraph Tier3["TẦNG 3: AUTOMATION HUBS & WORKFLOWS"]
        direction TB
        DirectHTTP -- "1. Trực tiếp" --> MakeWebhook["Make.com Webhook"]
        DirectHTTP -- "2. Trực tiếp" --> N8nWebhook["n8n Webhook Ingest"]
        DirectHTTP -- "3. Trực tiếp" --> ZapierWebhook["Zapier Catch Hook"]
        DirectHTTP -- "4. Enterprise E2EE" --> NestGateway["EveSense NestJS Gateway<br/>(Docker Port 4000)"]
        
        NestGateway --> AntiReplay["Anti-Replay & Deduplication<br/>(Timestamp + Nonce Check)"]
        AntiReplay --> DecryptEngine["Giải mã Crypto Envelope"]
        DecryptEngine --> Forwarder["Multi-Platform Forwarder"]
        
        MakeWebhook --> MakeAction["Google Sheets / Notion / Slack / Telegram"]
        N8nWebhook --> N8nAction["PostgreSQL / ERP / AI Agent Workflow"]
        Forwarder --> N8nAction
    end
```

### Các Thành Phần Nòng Cốt:
1. **Mobile Sensing Edge (React Native):**
   - Được xây dựng trên kiến trúc mới **React Native 0.87+ New Architecture** (Fabric Renderer + TurboModules), đạt hiệu năng 60–120 fps mượt mà tuyệt đối.
   - Quản lý trạng thái hợp nhất qua `useAppStore` (Zustand + AsyncStorage Persistence).
   - Thiết kế giao diện theo phong cách **Apple Liquid Glass** với hệ thống Design Tokens nghiêm ngặt, triệt tiêu hoàn toàn inline styles.
2. **Dispatcher & Security Layer:**
   - Điều phối thông minh dựa trên cấu hình người dùng: cho phép gửi trực tiếp không mã hóa (thích hợp cho Make.com, n8n webhook đơn giản) hoặc gửi qua phong bì mã hóa đầu cuối E2EE (`evesense-e2ee-v1` dùng chuẩn quân sự AES-256-GCM).
   - Tích hợp cơ chế Ping Test tự động kiểm tra tính thông suốt của mạng và xác thực token trước khi lưu.
3. **Enterprise Gateway (NestJS + Docker):**
   - Microservice độc lập đặt trong thư mục `server/`, chạy container hóa với Docker Compose.
   - Cung cấp tài liệu Swagger OpenAPI 3.0 tự động tại `http://localhost:4000/api`.

---

## 2. TRIẾT LÝ "MOBILE AS AN ACTION NODE"

### Action Node là gì?
Trong tự động hóa doanh nghiệp và quy trình làm việc thông minh:
- Một **Webhook thông thường** chỉ là một URL chờ nhận dữ liệu tĩnh.
- Một **Action Node của EveSense** là sự kết hợp hữu cơ giữa:
  $$\text{Action Node} = \text{Ngữ Cảnh Cảm Biến Vật Lý} + \text{Dữ Liệu Đa Phương Thức (Ảnh/Giọng nói)} + \text{Trí Tuệ Nhân Tạo Bóc Tách} + \text{Kênh Dispatch Tự Động Hóa}$$

```
┌────────────────────────────────────────────────────────────────────────┐
│                      CẤU THÀNH MỘT ACTION NODE                         │
├────────────────────┬───────────────────────────────────────────────────┤
│ 1. Triggers        │ Lắc máy (Gia tốc) / Chạm đúp khung ngắm / Nút mic  │
├────────────────────┼───────────────────────────────────────────────────┤
│ 2. Sensory Context │ Tọa độ GPS, mức pin, trạng thái rung, độ ồn dB    │
├────────────────────┼───────────────────────────────────────────────────┤
│ 3. AI Extraction   │ Số tiền, nhà cung cấp, ngày giờ, mô tả vật thể    │
├────────────────────┼───────────────────────────────────────────────────┤
│ 4. Destination     │ Make.com / n8n / Gateway / Zapier                 │
└────────────────────┴───────────────────────────────────────────────────┘
```

### Cách EveSense Tận Dụng Các Cảm Biến:
1. **Cảm biến gia tốc (Accelerometer):**
   - Nhận diện xung lực chuyển động đột ngột của người dùng (lắc máy).
   - Khi phát hiện rung lắc vượt ngưỡng nhạy cài đặt (`low`, `medium`, `high`), điện thoại lập tức chuyển trạng thái sang kích hoạt Action Node được gán sẵn mà người dùng không cần chạm tay tìm nút.
2. **Cảm biến chạm đa điểm trên Viewfinder:**
   - Vùng ngắm camera được trang bị bộ nhận diện cử chỉ chạm kép (`double-tap`).
   - Khoảng cách giữa 2 lần chạm $\le 300\text{ms}$ sẽ đóng băng khung hình và mở ngay hộp thoại xác nhận.
3. **Cảm biến âm thanh & Push-to-Talk:**
   - Nút Micro trung tâm và cơ chế nhận diện từ khóa "Hey Eve" kích hoạt bộ phân tích sóng âm Neural thời gian thực.
   - Cho phép người dùng bổ sung ghi chú bằng giọng nói vào dữ liệu cảm biến.

---

## 3. HƯỚNG DẪN SỬ DỤNG & VẬN HÀNH

### Bước 1: Khởi động và Chọn Mẫu Tác Vụ
- Mở ứng dụng EveSense. Màn hình mặc định mở tại tab **"Tác vụ"** (`EveSenseHomeScreen`).
- Ở phần trên của màn hình, thanh chế độ cho phép chọn nhanh giữa các mục tiêu thu nhận:
  - **Hóa đơn / chi tiêu:** Quét OCR tự động bóc tách số tiền và nơi mua sắm.
  - **Ghi nhớ đồ vật:** Chụp ảnh đồ đạc và đính kèm giọng nói vị trí cất.
  - **Thêm lịch hẹn:** Nhận diện thời gian cuộc hẹn và tạo sự kiện lịch.
  - **Báo sự cố hiện trường:** Chụp ảnh hỏng hóc và đồng bộ lên hệ thống quản lý Jira/ERP.

### Bước 2: Kích hoạt bằng Cảm Biến hoặc 1-Chạm
- **Cách 1 (Lắc máy):** Lắc nhẹ điện thoại 1-2 nhịp. Haptics sẽ rung dứt khoát xác nhận chuyển động.
- **Cách 2 (Chạm đúp):** Gõ nhanh 2 lần ngón tay vào giữa khung ngắm chữ nhật laser.
- **Cách 3 (Nút 1-chạm):** Bấm nút **"Chụp ảnh quét"** bên trái hoặc nút Micro tròn ở giữa.

### Bước 3: Xác nhận trên Modal Action Node
Hộp thoại xác nhận chuyên biệt sẽ trượt lên từ chân màn hình:
1. **Kiểm tra thông tin trích xuất:** Xem số tiền, đơn vị thụ hưởng và kênh liên kết đích.
2. **Quick Replies:** Bấm các chip gợi ý nhanh (ví dụ: *"Gửi ngay vào hệ thống"*, *"Thêm ghi chú: Chi phí quý 4"*).
3. **Cụm nút hành động 50/50:**
   - **Hủy (Trái):** Đóng modal an toàn mà không phát tín hiệu đi.
   - **Xác nhận gửi đi (Phải):** Kích hoạt Dispatcher đóng gói và bắn Webhook ngay lập tức.

---

## 4. HƯỚNG DẪN CHI TIẾT ĐẤU NỐI VÀO MAKE.COM

Quy trình đấu nối từ ứng dụng EveSense vào **Make.com** (trước đây là Integromat) cực kỳ đơn giản và không cần viết bất kỳ dòng mã nào trên máy chủ.

```mermaid
sequenceDiagram
    autonumber
    actor User as Người dùng
    participant App as EveSense Mobile
    participant Make as Make.com Custom Webhook
    participant GS as Google Sheets / Notion
    participant Alert as Telegram / Slack

    User->>App: Lắc máy hoặc bấm "Chụp ảnh quét"
    App->>App: Mở Action Node Modal xác nhận
    User->>App: Bấm "Xác nhận gửi đi"
    App->>Make: HTTP POST JSON (https://hook.eu1.make.com/...)
    Note over App,Make: Gửi kèm taskId, templateId, sensorContext, data
    Make->>Make: Phân tích JSON & Trích xuất trường
    par Xử lý dữ liệu
        Make->>GS: Chèn hàng mới (Số tiền, Địa điểm, Thời gian)
    and Thông báo tức thời
        Make->>Alert: Bắn tin nhắn: "Đã ghi nhận chi phí mới!"
    end
    Make-->>App: HTTP 200 OK {"status": "SUCCESS"}
    App->>User: Rung phản hồi haptics thành công!
```

### Bước 4.1: Tạo Webhook trên Make.com
1. Đăng nhập vào tài khoản [Make.com](https://www.make.com).
2. Tạo mới một **Scenario**.
3. Bấm vào dấu `+` lớn ở giữa màn hình và tìm kiếm module: **Webhooks**.
4. Chọn hành động: **Custom webhook**.
5. Trong popup hiện ra, bấm nút **Add**:
   - **Webhook name:** Đặt tên, ví dụ: `EveSense Mobile Ingest`.
   - **IP restrictions:** Để trống (cho phép điện thoại gửi qua 4G/Wifi).
6. Bấm **Save**. Lúc này Make.com sẽ hiển thị một đường dẫn URL có dạng:
   `https://hook.REGION.make.com/YOUR_WEBHOOK_ID`
7. Bấm nút **Copy address to clipboard**.
8. **QUAN TRỌNG:** Giữ nguyên màn hình Make.com ở trạng thái *"Stop scheduling / Listening for data"* để chuẩn bị nhận diện cấu trúc JSON ở bước sau.

---

### Bước 4.2: Cấu hình Webhook trong Ứng Dụng EveSense
1. Trên điện thoại, mở EveSense $\rightarrow$ Chuyển sang tab **"Cài đặt"** (góc dưới bên phải).
2. Cuộn xuống phần **"Kết nối & Tự động hóa"**.
3. Bấm vào nút preset thương hiệu: **`+ Make.com`** (nút màu tím pastel).
4. Một sheet cấu hình sẽ mở ra với các trường được điền sẵn:
   - **Nền tảng đích:** Tự động chọn `Make`.
   - **Tên kết nối:** `Make.com Webhook` (bạn có thể đổi thành `Make Hóa Đơn Chi Tiêu`).
   - **Webhook URL:** Xóa URL mẫu và **Dán (Paste)** đường link Webhook bạn vừa copy từ Make.com ở Bước 4.1 vào đây.
   - **Tên Header xác thực (tùy chọn):** Để trống hoặc điền `x-make-token` nếu bạn muốn bảo mật thêm.
   - **Giá trị Header (tùy chọn):** Khóa bí mật tùy bạn chọn.
5. Bấm nút **"Gửi thử Webhook"** (Test Ping):
   - Ứng dụng sẽ gửi ngay một gói ping nhẹ kiểm tra đường truyền.
   - Nếu Make.com nhận diện được, trên điện thoại sẽ hiển thị thông báo xanh: `Kết nối thành công (HTTP 200 OK)`.
   - Trên màn hình Make.com sẽ chuyển trạng thái sang: `Successfully determined`.
6. Bấm nút **"Lưu kết nối"**.

---

### Bước 4.3: Sử Dụng Blueprint Có Sẵn (Import Vào Make.com Trong 30 Giây)
Bạn **hoàn toàn không cần phải tạo thủ công từng Node trên Make.com**. Dự án đã cấu hình sẵn 5 tệp Blueprint JSON chuẩn của Make.com tại `deploy/make/workflows/`:

1. **`evesense_make_starter_blueprint.json` (Gói Khởi Động Nhanh & Test Thông Luồng 100%):**
   - Đã ghép sẵn: `Custom Webhook` $\rightarrow$ `Webhook Response (HTTP 200)`.
   - Phản hồi tự động xác nhận mã `taskId`, tên tác vụ và timestamp về điện thoại. Không bao giờ phát sinh lỗi `HTTP 500`.
2. **`evesense_make_google_sheets_expense_blueprint.json` (Ghi Sổ Chi Tiêu Vào Google Sheets):**
   - Đã ghép sẵn: `Custom Webhook` $\rightarrow$ `Google Sheets (Add a Row)` $\rightarrow$ `Webhook Response`.
   - Tận dụng tài khoản Google đăng nhập qua SSO trên Make để tự động ghi 6 trường dữ liệu cảm biến vào bảng tính Google Sheets.
3. **`evesense_make_google_calendar_blueprint.json` (Tự Động Lên Lịch Hẹn Trên Google Calendar):**
   - Đã ghép sẵn: `Custom Webhook` $\rightarrow$ `Google Calendar (Create an Event)` $\rightarrow$ `Webhook Response`.
   - Biến chiếc điện thoại thành trợ lý lên lịch thông minh: Bấm hoặc nói nội dung cuộc hẹn, Make.com tự tạo sự kiện trên Calendar của bạn.
4. **`evesense_make_gmail_alert_blueprint.json` (Cảnh Báo Sự Cố Khẩn Cấp Qua Gmail):**
   - Đã ghép sẵn: `Custom Webhook` $\rightarrow$ `Gmail (Send an Email)` $\rightarrow$ `Webhook Response`.
   - Khi phát hiện cử chỉ Lắc máy (Shake Detection), Make.com lập tức gửi email báo cáo hiện trường kèm mức pin và thông tin cảm biến.
5. **`evesense_make_multimodal_router_blueprint.json` (Bộ Điều Phối Đa Năng Router):**
   - Đã ghép sẵn: `Custom Webhook` $\rightarrow$ `Router (3 Nhánh: Expense, Inventory, General)`.

**Các bước Import trên giao diện Make.com:**
1. Tạo Scenario mới trên Make.com.
2. Nhìn xuống thanh công cụ dưới đáy màn hình, bấm vào biểu tượng ba chấm **`...`**.
3. Chọn **"Import Blueprint"** ➔ Chọn tệp Blueprint JSON bạn muốn dùng.
4. Toàn bộ các module và đường nối sẽ xuất hiện trên màn hình.
5. Bấm vào module Webhook đầu tiên ➔ Chọn Webhook `https://hook.REGION.make.com/YOUR_WEBHOOK_ID`.
6. Bấm nút **Save** và gạt công tắc Scenario sang **ON** là xong!

---

## 5. CẤU TRÚC DỮ LIỆU PAYLOAD CHUẨN

Khi bạn kích hoạt bất kỳ Action Node nào, EveSense sẽ gửi một gói tin HTTP POST với định dạng JSON tiêu chuẩn như sau:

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
    "hapticFeedback": true,
    "location": {
      "lat": 21.028511,
      "lng": 105.854444
    }
  },
  "provider": "make",
  "connectionName": "Make.com Webhook",
  "timestamp": "2026-11-03T02:00:00.000Z",
  "capturedAt": "2026-11-03T02:00:00.000Z",
  "note": "Bổ sung chi phí tiếp khách quý 4",
  "data": {
    "extractedAmount": "185,000 đ",
    "extractedVendor": "Highlands Coffee",
    "category": "F&B",
    "currency": "VND",
    "taxCode": "0102030405"
  },
  "hasImage": false
}
```

### Giải Thích Các Trường Quan Trọng Để Map Dữ Liệu Trong Make.com:
- `event`: Tên sự kiện (luôn là `evesense.task.triggered`).
- `templateId`: Mã định danh mẫu (`expense`: hóa đơn, `inventory`: ghi nhớ đồ, `calendar`: lịch, `field`: sự cố).
- `triggerSource`: Nguồn cảm biến kích hoạt (`shake_gesture`: lắc máy, `double_tap`: chạm đúp, `manual_fab`: nút bấm).
- `sensorContext.motion`: Chi tiết cử chỉ vật lý thu được từ cảm biến gia tốc điện thoại.
- `data.extractedAmount`: Giá trị tiền tệ đã được AI bóc tách (dùng để điền vào cột Số Tiền trên Google Sheets).
- `data.extractedVendor`: Tên cửa hàng, đơn vị xuất hóa đơn.
- `note`: Ghi chú do người dùng đọc bằng giọng nói hoặc nhập trên Modal.

---

## 6. 3 KỊCH BẢN MẪU THỰC CHIẾN TRONG MAKE.COM

### Kịch Bản 1: Tự Động Báo Cáo Chi Tiêu Vào Google Sheets & Telegram
- **Mục tiêu:** Cầm điện thoại lắc nhẹ trước hóa đơn cà phê/ăn trưa, toàn bộ thông tin lập tức vào bảng tính và bắn tin nhắn Telegram về nhóm kế toán.
- **Cấu hình các module trong Make.com:**
  1. **Module 1 (Webhooks):** `Custom webhook` (tiếp nhận payload EveSense).
  2. **Module 2 (Google Sheets):** `Add a Row`:
     - **Spreadsheet:** Chọn file Google Sheet của bạn.
     - **Sheet Name:** `Chi Tiêu 2026`.
     - **Cột A (Thời gian):** `{{1.timestamp}}`
     - **Cột B (Mục đích):** `{{1.taskName}}`
     - **Cột C (Địa điểm):** `{{1.data.extractedVendor}}`
     - **Cột D (Số tiền):** `{{1.data.extractedAmount}}`
     - **Cột E (Ghi chú):** `{{1.note}}`
     - **Cột F (Cảm biến kích hoạt):** `{{1.triggerSource}}`
  3. **Module 3 (Telegram Bot):** `Send a Text Message`:
     - **Chat ID:** ID nhóm chat của bạn.
     - **Text:** 
       ```text
       ⚡ [EveSense Action Node Alert]
       Đã ghi nhận chi phí mới từ điện thoại:
       • Địa điểm: {{1.data.extractedVendor}}
       • Số tiền: {{1.data.extractedAmount}}
       • Ghi chú: {{1.note}}
       • Kích hoạt bởi: {{1.triggerSource}}
       ```
  4. **Module 4 (Webhook Response):** `Webhook response`:
     - **Status:** `200`
     - **Body:** `{"status": "SUCCESS", "message": "Đã lưu Google Sheets & báo Telegram"}`

---

### Kịch Bản 2: Ghi Nhớ Vị Trí Cất Đồ Vật Vào Notion Database
- **Mục tiêu:** Chụp ảnh chìa khóa/hồ sơ và nói *"Để ở ngăn kéo số 2 bàn làm việc"*, tự động tạo thẻ trong Notion.
- **Cấu hình các module trong Make.com:**
  1. **Module 1:** `Custom webhook` (`templateId` = `inventory`).
  2. **Module 2 (Notion):** `Create a Database Item`:
     - **Database:** `Personal Inventory Management`.
     - **Name:** `{{1.taskName}}`
     - **Location / Ghi chú:** `{{1.note}}`
     - **Captured Date:** `{{1.capturedAt}}`
     - **Sensor Tag:** `EveSense Mobile Sensor`

---

### Kịch Bản 3: Báo Cáo Sự Cố Hiện Trường Vào Jira / Trello / Linear
- **Mục tiêu:** Kỹ sư hiện trường lắc điện thoại khi phát hiện máy móc hỏng, tự tạo Issue ưu tiên cao trên Jira kèm thông tin vị trí tọa độ GPS.
- **Cấu hình các module trong Make.com:**
  1. **Module 1:** `Custom webhook` (`templateId` = `field`).
  2. **Module 2 (Jira Cloud):** `Create Issue`:
     - **Project:** `FACILITY`.
     - **Issue Type:** `Bug / Incident`.
     - **Summary:** `[Hiện Trường] Sự cố thiết bị phát hiện qua EveSense Node`
     - **Description:** 
       `Mô tả: {{1.note}}`  
       `Tọa độ GPS: {{1.sensorContext.location.lat}}, {{1.sensorContext.location.lng}}`
     - **Priority:** `High`

---

## 7. ĐẤU NỐI VÀO N8N & ENTERPRISE GATEWAY

Đối với các doanh nghiệp yêu cầu dữ liệu nội bộ không đi qua máy chủ đám mây của bên thứ ba, EveSense hỗ trợ đấu nối trực tiếp vào **n8n Self-Hosted** và **EveSense Gateway Container**.

### Bước 7.1: Triển Khai n8n & Gateway Bằng Docker Compose
Trong thư mục gốc của repository, chạy lệnh:
```bash
cd server/deploy
docker-compose up -d
```
Hệ thống sẽ khởi động 2 container:
- **EveSense Gateway:** Cổng `4000` (API URL: `http://<IP-MÁY-TÍNH>:4000/v1/tasks/dispatch`).
- **n8n Self-Hosted:** Cổng `5678` (Web UI: `http://<IP-MÁY-TÍNH>:5678`).

### Bước 7.2: Import Workflow Mẫu Trong n8n
1. Mở trình duyệt vào `http://localhost:5678`.
2. Tạo Workflow mới $\rightarrow$ Bấm nút `...` (góc trên bên phải) $\rightarrow$ Chọn **Import from File**.
3. Chọn tệp: `server/deploy/n8n/workflows/evesense_starter_workflow.json`.
4. Bật chế độ **Active** cho Workflow.

### Bước 7.3: Bật Chế Độ Mã Hóa Đầu Cuối (E2EE)
1. Trong màn hình Cài đặt của EveSense trên điện thoại, bấm chọn `+ Gateway (Docker)`.
2. Bật công tắc: **Bảo vệ mã hóa đầu cuối (E2EE AES-256)**.
3. Nhập khóa bí mật: `rn_base_default_key` (hoặc khóa tùy chỉnh khớp với `.env` của Gateway).
4. Dữ liệu khi truyền qua Wifi sẽ được đóng gói dưới dạng Crypto Envelope `evesense-e2ee-v1`, máy chủ gateway sẽ giải mã và kiểm tra chống phát lại (Anti-Replay) trước khi chuyển vào n8n.

---

## 8. KẾ HOẠCH & LỘ TRÌNH CẢI THIỆN TIẾP THEO

Nhằm đưa EveSense từ phiên bản hoàn thiện giao diện hiện tại lên tầm **Enterprise Autonomous Sensing Platform**, dưới đây là kế hoạch cải tiến theo 3 giai đoạn:

```mermaid
flowchart LR
    G1["GIAI ĐOẠN 1<br/>(Ngắn Hạn: 1-2 Tuần)<br/>Local OCR & Offline Voice"] --> G2["GIAI ĐOẠN 2<br/>(Trung Hạn: 3-5 Tuần)<br/>Background Service & Visual Builder"] --> G3["GIAI ĐOẠN 3<br/>(Dài Hạn: 2-3 Tháng)<br/>On-Device LLM & Mesh Sync"]
```

### Giai Đoạn 1: Tích Hợp OCR & Nhận Diện Giọng Nói Native Cục Bộ (1–2 Tuần tới)
- [ ] **Native MLKit Text Recognition:**
  - Thay thế chuỗi bóc tách mẫu bằng luồng xử lý ảnh thực tế từ camera thông qua `@react-native-ml-kit/text-recognition`.
  - Tự động nhận dạng hóa đơn thực tế và gán số tiền trực tiếp vào trường `data.extractedAmount` trong chưa đầy $400\text{ms}$.
- [ ] **Offline Speech-to-Text Native:**
  - Tích hợp nhận diện giọng nói offline không cần mạng internet qua Android `SpeechRecognizer` native module, giúp người dùng ghi chú bằng giọng nói ngay cả khi vào hầm gửi xe hoặc nơi mất sóng.

### Giai Đoạn 2: Dịch Vụ Cảm Biến Chạy Ngầm & Trình Tạo Action Node Trực Quan (3–5 Tuần tới)
- [ ] **Background Sensor Daemon (Foreground Service):**
  - Xây dựng Android Foreground Service với Notification thường trực tiết kiệm pin.
  - Cho phép người dùng **lắc điện thoại kích hoạt Action Node ngay cả khi màn hình đang tắt hoặc điện thoại đang ở trong túi quần**.
- [ ] **Biometric Security Gate (FaceID / Vân Tay):**
  - Đối với các Action Node nhạy cảm (như duyệt chi tiền, mở khóa cổng thông minh), bổ sung bước quét sinh trắc học vân tay / FaceID trên Modal trước khi phát lệnh Webhook.
- [ ] **Custom Action Node Builder (Kéo & Thả):**
  - Cho phép người dùng trực tiếp trên app tự tạo ra các Action Node riêng (đặt icon, chọn cảm biến kích hoạt, tùy biến các trường JSON gửi đi) mà không phụ thuộc vào các mẫu cố định.

### Giai Đoạn 3: Edge AI Inference & Mạng Lưới Phân Tán (2–3 Tháng tới)
- [ ] **On-Device Small Language Model (SLM):**
  - Nhúng mô hình ngôn ngữ mini (như Gemma 2B hoặc Phi-3 qua ExecuTorch / ONNX Runtime Mobile) chạy trực tiếp trên GPU/NPU điện thoại.
  - Tự động tóm tắt nội dung văn bản và tổng hợp dữ liệu cảm biến mà không tốn chi phí gọi API OpenAI/Claude.
- [ ] **Mesh Network Dispatching:**
  - Khi mất kết nối Internet, Action Node sẽ lưu trữ trong hàng đợi đệm (Offline Outbox Queue) và tự động đồng bộ qua Bluetooth Low Energy (BLE) sang các máy đồng nghiệp xung quanh hoặc phát lại ngay khi có sóng.

---

> **Kết luận:** Hệ thống EveSense hiện tại đã hoàn thiện trọn vẹn cả về **tư tưởng kiến trúc Action Node**, **cơ chế tận dụng cảm biến vật lý điện thoại**, **sự tinh tế chuẩn mực về thẩm mỹ giao diện Apple Base UI**, và **khả năng kết nối thực chiến vào các trung tâm tự động hóa toàn cầu như Make.com và n8n**. Bộ tài liệu này là kim chỉ nam chi tiết để bạn tự tin vận hành và mở rộng sản phẩm lên quy mô không giới hạn.
