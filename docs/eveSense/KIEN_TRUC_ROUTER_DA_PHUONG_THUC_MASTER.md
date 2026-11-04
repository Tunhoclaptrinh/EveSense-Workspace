# KIẾN TRÚC ĐIỀU HƯỚNG ĐA PHƯƠNG THỨC MASTER (TRI-MODAL INTENT ROUTER ARCHITECTURE)

> **Tài liệu đặc tả kiến trúc kỹ thuật chuẩn — Dự án EveSense AI / App-CrossPlatform**  
> *Phiên bản: 1.0 (Master Release) | Trạng thái: Sẵn sàng triển khai*

---

## 1. Tổng Quan & Vấn Đề Cốt Lõi (The Friction Problem)

Trong các giao diện truyền thống, người dùng phải **chọn trước loại tác vụ thủ công** (ví dụ: bấm chip *"Hóa đơn / chi tiêu"* khi muốn quét hóa đơn, bấm chip *"Ghi nhớ đồ"* khi muốn lưu vị trí đồ vật, hoặc bấm *"Thêm lịch hẹn"*). Thao tác này tạo ra **ma sát nhận thức (cognitive friction)** khi người dùng đang di chuyển hoặc thao tác nhanh bằng một tay.

**Tầm nhìn Agentic Multimodal Sensing của EveSense:**
> Người dùng chỉ cần **đưa camera lên, chạm chụp hoặc vừa chụp vừa nói 1 câu tự nhiên**, hệ thống tự suy luận ngữ cảnh (Ảnh + Âm thanh/Transcript + Cảm biến con quay/Gia tốc kế) và **tự động rẽ luồng xử lý chính xác tuyệt đối mà không cần chọn thủ công**.

---

## 2. Mô Hình Điều Hướng Tam Tầng (Tri-Modal Router Architecture)

Để giải quyết tính đa dụng, bảo mật và khả năng hoạt động cả khi offline, EveSense thiết lập **Kiến trúc Chuyển đổi 3 Phương Án (Tri-Modal Switcher)**:

```mermaid
flowchart TD
    UserAction["Người dùng: Chụp ảnh + Nói lời dặn (Voice Note)"] --> Dispatcher["EveSense Mobile Dispatcher"]
    
    Dispatcher --> RouterSwitch{"Bộ Chọn Chế Độ Điều Hướng\n(Settings / Auto Switcher)"}

    %% PHƯƠNG ÁN 1: CLOUD AI
    RouterSwitch -->|"1. Cloud-First AI"| P1["Phương Án 1: Make.com / Cloud AI Gateway"]
    P1 --> GeminiCloud["Google Gemini 1.5 Flash (Vision & Language)"]
    GeminiCloud --> MakeRouter["Make.com Multi-Branch Router"]
    MakeRouter -->|"EXPENSE"| GSheet["Google Sheets (Bóc tách VAT/Số tiền)"]
    MakeRouter -->|"CALENDAR"| GCal["Google Calendar (Tạo sự kiện)"]
    MakeRouter -->|"INVENTORY"| GDrive["Google Drive (Lưu ảnh & vị trí)"]
    MakeRouter -->|"INCIDENT"| SlackAlert["Slack / Gmail Khẩn Cấp"]

    %% PHƯƠNG ÁN 2: EDGE / LOCAL FIRST
    RouterSwitch -->|"2. Edge / Local First"| P2["Phương Án 2: On-Device Local NLP & Offline Vault"]
    P2 --> LocalParser["Local Entity Parser (Regex / Heuristics)"]
    LocalParser --> LocalVault["Offline Resilient Vault (AsyncStorage / SQLite)"]
    LocalVault -.->|"Khi có mạng"| SyncQueue["Đồng bộ ngầm (Background Queue)"]

    %% PHƯƠNG ÁN 3: HYBRID ADAPTIVE (MASTER)
    RouterSwitch -->|"3. Hybrid Adaptive (Master)"| P3["Phương Án 3: Adaptive Hybrid Sensing (Đề Xuất ⭐)"]
    P3 --> VoiceCheck{"Có giọng nói kèm theo không?"}
    VoiceCheck -->|"Có giọng nói rõ ràng"| LocalVoiceMatch["Local Voice Matcher (>90% tin cậy)"]
    LocalVoiceMatch -->|"Match: 'hóa đơn...'"| FastPath["UI chuyển mode & Gửi trúng Webhook đích"]
    VoiceCheck -->|"Chỉ chụp ảnh / Lời nói mơ hồ"| CloudVisionRouter["Gửi lên Make.com Universal Router"]
    CloudVisionRouter --> GeminiCloud
```

---

## 3. So Sánh Chi Tiết 3 Phương Án

| Tiêu Chí Đánh Giá | Phương Án 1: Cloud-First AI (Make.com) | Phương Án 2: Edge / Local First | Phương Án 3: Hybrid Adaptive (Master ⭐) |
| :--- | :--- | :--- | :--- |
| **Bản chất** | Toàn bộ ảnh + âm thanh gửi lên 1 Webhook Make.com, Gemini phân loại & rẽ nhánh. | Xử lý nhận dạng intent và bóc tách thực thể ngay trên chip điện thoại. | Kết hợp: Voice nhận diện tức thì trên máy, ảnh tĩnh gửi lên Gemini rẽ nhánh. |
| **Cấu hình người dùng** | **Tối giản nhất (1 click):** Chỉ cần Import đúng 1 Blueprint Make.com duy nhất. | **Tự chủ 100%:** Hoạt động không cần Internet hay tài khoản đám mây bên ngoài. | **Linh hoạt tối đa:** 1 Webhook duy nhất nhưng có phản hồi thị giác tức thì trên UI. |
| **Độ trễ phản hồi** | ~1.5s - 2.5s (Phụ thuộc mạng & thời gian gọi API Gemini). | **Gần như tức thì (< 50ms)** trên giao diện người dùng. | **Tức thì trên UI (< 100ms)** cho nhận diện giọng nói, ~1.5s cho luồng Cloud. |
| **Hoạt động Offline** | Không (phải vào hàng đợi chờ kết nối lại). | **100% Offline** với bộ nhớ đệm an toàn cục bộ. | **Tự động chuyển cấp (Graceful Degradation)** khi mất mạng. |
| **Độ chính xác hiểu ngữ cảnh**| Cực cao (> 98%) nhờ LLM đa phương thức hiểu được cả tiếng lóng. | Cao đối với từ khóa chuẩn hóa (hóa đơn, tiền, mai, cất ở). | Cực cao (> 99%) vì kết hợp cả 2 tầng phân loại. |

---

## 4. Chuẩn Hóa Cấu Trúc Gói Tin Đa Phương Thức (Universal Payload Schema)

Để cả 3 phương án có thể chuyển đổi mượt mà mà không làm thay đổi hợp đồng API, cấu trúc gói tin `UniversalMultimodalPayload` được quy chuẩn như sau:

```typescript
export interface UniversalMultimodalPayload {
  // 1. Định danh sự kiện
  eventId: string;                    // UUIDv4 duy nhất
  timestamp: string;                  // ISO 8601 (2026-11-03T12:00:00Z)
  source: 'manual_fab' | 'voice_push_to_talk' | 'double_tap' | 'shake_gesture';
  routingMode: 'cloud_ai' | 'edge_local' | 'hybrid_auto';

  // 2. Kênh Đa Phương Thức (Modalities)
  image?: {
    uri: string;
    base64?: string;                  // Base64 string khi cần gửi trực tiếp
    mimeType: 'image/jpeg' | 'image/png';
  };
  voice?: {
    audioUri?: string;
    transcript?: string;              // Văn bản chuyển thể từ giọng nói
    durationMs?: number;
  };

  // 3. Ngữ cảnh thiết bị & Cảm biến
  context: {
    deviceId: string;
    platform: 'android' | 'ios';
    batteryLevel?: number;
    location?: {
      latitude: number;
      longitude: number;
      accuracy?: number;
    };
    motion?: {
      shakeDetected: boolean;
      shakeMagnitude?: number;
    };
  };

  // 4. Suy luận Ý Định (Inferred Intent)
  inferredIntent?: 'auto' | 'expense' | 'inventory' | 'calendar' | 'incident' | 'custom';
  confidenceScore?: number;           // 0.0 -> 1.0 do Local Parser tính toán
  userNote?: string;
}
```

---

## 5. Thiết Kế Blueprint Make.com Universal Router (`05_gemini_universal_multimodal_router.json`)

Trong kịch bản Make.com, một luồng tự động hóa Master chỉ bao gồm **4 bước logic chính**:

```text
[Node 1: Custom Webhook]
       │
       ▼
[Node 2: Google Gemini 1.5 Flash (Multimodal Ingestion)]
       │ (Prompt: Nhận diện Intent & trích xuất JSON Schema)
       │
       ▼
[Node 3: Router Rẽ Nhánh]
       ├── Nhánh 1 (Filter: intent == 'expense')  ──> [Google Sheets: Thêm dòng chi tiêu]
       ├── Nhánh 2 (Filter: intent == 'calendar') ──> [Google Calendar: Tạo sự kiện]
       ├── Nhánh 3 (Filter: intent == 'inventory')──> [Google Drive / Sổ ghi chép: Lưu đồ]
       ├── Nhánh 4 (Filter: intent == 'incident') ──> [Slack / Gmail: Báo sự cố khẩn cấp]
       └── Nhánh 5 (Fallback: Mọi trường hợp khác) ──> [AI Trả lời tự do / Log hệ thống]
       │
       ▼
[Node 4: Webhook Response]
       (Trả về body JSON có định dạng đẹp mắt để Mobile hiển thị hộp thoại xác nhận)
```

### Prompt Hệ Thống Cho Gemini 1.5 Flash:
```text
Bạn là Trợ lý Điều hướng Đa phương thức (Multimodal Router Copilot) của EveSense.
Hãy phân tích bức ảnh và đoạn văn bản/giọng nói đính kèm từ người dùng:
1. Phân loại vào 1 trong các Intent sau:
   - "expense": Nếu là hóa đơn thanh toán, biên lai, menu giá tiền, chuyển khoản ngân hàng.
   - "calendar": Nếu là vé xem phim, vé máy bay, thư mời, giấy hẹn, nhắc nhở có ngày giờ.
   - "inventory": Nếu là ảnh chụp đồ đạc kèm vị trí cất giữ (chìa khóa, sách, hợp đồng, dụng cụ).
   - "incident": Nếu là hỏng hóc máy móc, tai nạn, sự cố hiện trường cần cảnh báo.
   - "qna": Nếu là câu hỏi thông thường.
2. Trích xuất các trường dữ liệu có cấu trúc theo mẫu JSON:
   {
     "intent": "expense" | "calendar" | "inventory" | "incident" | "qna",
     "confidence": 0.98,
     "title": "Tên vắn tắt của sự việc",
     "summary": "Tóm tắt trong 1 câu",
     "expenseData": { "vendor": "Tên quán", "amount": 150000, "vat": 8, "currency": "VND" },
     "calendarData": { "title": "...", "startTime": "YYYY-MM-DDTHH:mm:ss", "location": "..." },
     "inventoryData": { "itemName": "...", "location": "..." },
     "incidentData": { "severity": "HIGH | MEDIUM | LOW", "description": "..." }
   }
Chỉ trả về duy nhất chuỗi JSON hợp lệ, không kèm markdown giải thích.
```

---

## 6. Kế Hoạch Chuyển Đổi Trên Ứng Dụng Mobile

1. **Giao diện Trang Chủ (`EveSenseHome`):**
   * Đặt chip **`✨ Tự động (Auto)`** làm chip đầu tiên và được kích hoạt mặc định.
   * Khi người dùng giữ mic nói *"Lưu hóa đơn..."*, `localParser` bắt từ khóa và animate chip tự nhảy từ `✨ Tự động` sang `Hóa đơn / chi tiêu` một cách trực quan.
2. **Cài Đặt Chế Độ Điều Hướng (`EveSenseSettings`):**
   * Cho phép người dùng chuyển đổi linh hoạt giữa 3 chế độ:
     * `Hybrid Tự Động (Khuyên Dùng)`
     * `Chỉ Dùng Make.com Cloud AI`
     * `Chỉ Dùng Cục Bộ (Edge Offline)`
3. **Đồng Bộ Dữ Liệu Tự Động:**
   * Dù người dùng sử dụng chế độ nào, dữ liệu đã lưu đều được ghi vào lịch sử cục bộ và đồng bộ an toàn theo chuẩn E2EE đã thiết lập.

---

## 7. Khả Năng Tự Custom & Kiểm Soát Doanh Nghiệp (Enterprise Self-Control & Customization)

Đối với các khách hàng Doanh nghiệp (B2B, Nhà máy sản xuất, Bán lẻ chuỗi, Logistics, Y tế, Xây dựng), hệ thống cung cấp quyền **Tự Kiểm Soát Tuyệt Đối (Absolute Sovereignty)** về cả luồng dữ liệu, nghiệp vụ tùy biến và bảo mật:

```mermaid
flowchart TD
    subgraph EnterpriseDevice["Thiết Bị Nhân Viên (Field Device)"]
        Scanner["App EveSense (Chế Độ Doanh Nghiệp)"]
        PrivateCert["Private Enterprise Token / E2EE Key"]
    end

    subgraph CorporateFirewall["Hạ Tầng Tự Host Nội Bộ (On-Premise / Private VPC)"]
        CorpGateway["EveSense Private Gateway (Docker / Kubernetes)"]
        
        subgraph PrivateAI["Cụm AI Riêng Biệt (Không Thoát Ra Ngoài)"]
            PrivateVLM["Private VLM (vLLM / Ollama: Qwen2-VL / Llama-Vision)"]
            AzurePrivate["Hoặc Azure OpenAI / AWS Bedrock (Dedicated Private Link)"]
        end

        subgraph CoreSystems["Hệ Thống Lõi Doanh Nghiệp"]
            SAP["SAP / ERP"]
            Odoo["Odoo / CRM"]
            InternalDB["PostgreSQL / Data Lake Nội Bộ"]
        end
    end

    Scanner -->|"HTTPS + E2EE AES-256 (Khóa riêng của công ty)"| CorpGateway
    CorpGateway --> PrivateAI
    PrivateAI -->|"Trích xuất theo Custom JSON Schema"| CorpGateway
    CorpGateway --> CoreSystems
```

### 7.1. Tự Định Nghĩa Ý Định & Nghiệp Vụ Riêng (Custom Business Intents & Dynamic Schema)
Doanh nghiệp không bị giới hạn trong 4 tác vụ cá nhân mặc định mà có thể tự tạo bộ kịch bản riêng:
* **Logistics & Kho bãi:** `LOGISTICS_POD` (Quét biên bản giao hàng, ký nhận, số kiện, tình trạng kiện hàng).
* **Xây dựng & Thi công:** `SITE_AUDIT` (Biên bản nghiệm thu công trình, mã cấu kiện, mức độ an toàn).
* **Bảo trì nhà máy (OEE):** `MACHINE_CHECKLIST` (Mã QR thiết bị, thông số đồng hồ đo áp suất, tiếng ồn/rung lắc).
* **Bán lẻ / Chuỗi F&B:** `STORE_INSPECTION` (Tiêu chuẩn trưng bày kệ hàng, nhiệt độ tủ đông, chấm công ca trực).

Doanh nghiệp chỉ cần cung cấp **JSON Schema** và bộ câu lệnh mẫu (Prompt Template) trên trang Admin của Gateway, ứng dụng trên điện thoại nhân viên sẽ tự động đồng bộ cấu hình này.

### 7.2. Tự Kiểm Soát Dữ Liệu & Bảo Mật Tuyệt Đối (Air-Gapped & On-Premise)
* **Private Docker Gateway:** Dữ liệu nhân viên đi thẳng vào máy chủ nội bộ của công ty (`https://gateway.congty.vn`), không qua bất kỳ máy chủ bên thứ ba nào.
* **Chạy AI Tự Doanh (Self-Hosted Vision LLM):** Kết nối với cụm máy chủ GPU nội bộ chạy Ollama / vLLM (Qwen2-VL, Llama-3.2-Vision), đảm bảo **hóa đơn, chứng từ mật, bảng vẽ kỹ thuật 100% không bao giờ rời khỏi tường lửa doanh nghiệp**.
* **Phân Quyền Theo Phòng Ban (Department RBAC):** Cấp mã ghép nối theo nhóm (ví dụ: `INV-KHO-01`, `INV-SALE-02`), chỉ cho phép nhân viên quét các mẫu thuộc thẩm quyền của họ.
* **Nhật Ký Kiểm Toán (Audit Trail):** Toàn bộ lịch sử quét, tọa độ GPS, ảnh gốc và định danh nhân viên được lưu vết phục vụ thanh tra, kiểm toán nội bộ và tuân thủ ISO.


