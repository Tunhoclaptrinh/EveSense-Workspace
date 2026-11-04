# SOFTWARE REQUIREMENTS SPECIFICATION (SRS)

## EveSense – Ambient Multimodal Sensing & Action Node

> **Cập nhật định hướng 20/10/2026:** Xem [bản làm rõ sản phẩm và nghiệp vụ](evesense_product_refinement_v0_1.md) về hub tác vụ tùy biến, template-first, input/output và vòng đời kết quả. SRS bên dưới là bản nháp trước lần làm rõ này; các yêu cầu về camera mặc định, Profile, HITL, framework và phạm vi phát hành cần được đồng bộ sau khi chốt đề xuất.

| Mục | Nội dung |
| :-- | :-- |
| Phiên bản | 0.1 – Bản nháp để review |
| Ngày lập | 30/09/2026 |
| Căn cứ | BRD EveSense v1.1 (`evesense_brd_v1_1.md`) |
| Chuẩn tham chiếu | Cấu trúc theo ISO/IEC/IEEE 29148 |
| Phạm vi phát hành | **v1.0 (MVP)** và **v1.1 (Mở rộng)** – mỗi yêu cầu có gắn nhãn phát hành |
| Người lập / Duyệt | *[điền tên]* |
| Trạng thái | Draft – chờ giải quyết các điểm mở ở Mục 12 |

**Quy ước đọc tài liệu**

- **BR-xx / RL-xx / UC-xx**: ID gốc trong BRD, giữ nguyên để truy vết.
- **FR-xxx**: yêu cầu chức năng phần mềm (SRS). **NFR-xxx**: yêu cầu phi chức năng. **DR-xx**: yêu cầu dữ liệu. **IF-xx**: yêu cầu giao diện.
- **[ĐX]** = *đề xuất của người soạn SRS*, BRD chưa quy định. Cần Product Owner xác nhận trước khi khóa thiết kế.
- **[TBD]** = chưa có dữ liệu, giữ trống có chủ đích (theo BRD Q7, Q9, Q11).
- Từ khóa: **PHẢI** (Must), **NÊN** (Should), **CÓ THỂ** (Could) – khớp MoSCoW của BRD.

---

## MỤC LỤC

1. Giới thiệu
2. Mô tả tổng quan
3. Yêu cầu giao diện bên ngoài
4. Yêu cầu chức năng
5. Đặc tả use case chi tiết
6. Mô hình dữ liệu
7. Đặc tả giao thức (Protocol)
8. Máy trạng thái và luồng tuần tự
9. Yêu cầu phi chức năng
10. Ma trận truy vết BR → FR → UC → TC
11. Kế hoạch nghiệm thu và bộ test case chính
12. Điểm mở, mâu thuẫn và rủi ro phát hiện khi chuyển BRD → SRS
- Phụ lục A: Danh mục thông báo lỗi
- Phụ lục B: Quyền hệ điều hành và chuỗi mô tả
- Phụ lục C: Yêu cầu cho template (deliverable ngoài app)
- Phụ lục D: Thuật ngữ

---

## 1. GIỚI THIỆU

### 1.1 Mục đích

Tài liệu này đặc tả yêu cầu phần mềm cho EveSense: ứng dụng di động (iOS/Android) đóng vai trò **nút cảm biến ngoại vi**, thu ảnh + ngữ cảnh giọng nói, ký số và gửi tới endpoint do người dùng sở hữu; kèm gói `@evesense/mcp-relay` và push gateway phi trạng thái cho tích hợp AI Agent (v1.1). SRS là đầu vào cho thiết kế, lập trình, kiểm thử và nghiệm thu.

### 1.2 Phạm vi sản phẩm

Thuộc phạm vi SRS này:

| Thành phần | Mô tả | Phát hành |
| :-- | :-- | :-- |
| **EveSense App** | Flutter, iOS + Android: chụp, nắn viền, nén WebP, STT on-device, OCR thô, Profile, QR, hàng đợi offline, HITL, IAP | v1.0 |
| **Push Gateway** | Dịch vụ phi trạng thái, chỉ chuyển tín hiệu đánh thức không chứa nội dung | v1.1 |
| **MCP Relay** (`@evesense/mcp-relay`) | Node.js, mã nguồn mở, stdio/SSE, 3 tool cho Agent | v1.1 |
| **Managed MCP Relay Cloud** | Relay do developer vận hành, E2E, chỉ chuyển tiếp, thuê bao | v1.1 |
| **Template pack** | File `.json` n8n/Make/Zapier/MCP (xem Phụ lục C) | v1.0 / v1.1 |

Ngoài phạm vi: nguyên văn Mục 4.2 của BRD (trợ lý hội thoại, chụp/ghi ngầm, lưu nội dung người dùng trên máy chủ developer, vận hành GPU/AI, tự xây workflow thay người dùng).

### 1.3 Đối tượng đọc

| Vai trò | Dùng SRS để |
| :-- | :-- |
| Product Owner | Xác nhận phạm vi, ưu tiên, giải quyết điểm mở |
| Lập trình viên (Flutter, Node.js) | Triển khai theo FR/IF/DR và giao thức Mục 7 |
| QA | Viết test từ tiêu chí chấp nhận và Mục 11 |
| Người soạn template / tài liệu | Hiểu hợp đồng giao thức, HITL, chữ ký |
| Người chuẩn bị hồ sơ store | Đối chiếu Mục 3, 9 (quyền riêng tư), Phụ lục B |

### 1.4 Tài liệu tham chiếu

- BRD EveSense v1.1 (nguồn chính, gồm Phụ lục A – giao thức đề xuất, Phụ lục B – template).
- Model Context Protocol specification (phiên bản dùng: **[TBD]**).
- Nghị định 13/2023/NĐ-CP về bảo vệ dữ liệu cá nhân.
- Chính sách App Store Review Guidelines, Google Play Developer Program Policy, Data Safety / App Privacy Label (đối chiếu bản hiện hành khi nộp).

### 1.5 Phân chia phát hành

| Phát hành | Nội dung chính | Thời gian dự kiến (BRD) |
| :-- | :-- | :-- |
| **v1.0 – MVP** | Chụp/nói, Profile, QR, webhook multipart + HMAC, hàng đợi offline, HITL đồng bộ, xử lý lỗi, quyền riêng tư, IAP Lifetime Pro, template Expense + Second Brain | 6–8 tuần gồm duyệt store |
| **v1.1** | MCP relay + push gateway, Managed Relay, HITL bất đồng bộ, widget/Action Button, driver R2/S3/WebDAV, template Claude Desktop Eye, Quick Home Inventory, Field Incident | Sau v1.0 |

---

## 2. MÔ TẢ TỔNG QUAN

### 2.1 Bối cảnh hệ thống

```mermaid
flowchart LR
    U[Người dùng] --> APP[EveSense App<br/>iOS / Android]
    APP -- "Webhook multipart + HMAC" --> WF[Workflow của người dùng<br/>n8n / Make / Zapier]
    WF -- "HTTP response: HITL JSON" --> APP
    APP -- "Lựa chọn → callback_url" --> WF
    WF --> DEST[(Sheets / Drive / Notion / Jira / Slack)]

    AG[AI Agent<br/>Claude Desktop / Cursor] -- MCP --> RELAY[MCP Relay<br/>của người dùng hoặc Managed]
    RELAY -- "tín hiệu đánh thức<br/>(không nội dung)" --> GW[Push Gateway<br/>phi trạng thái]
    GW -- APNs / FCM --> APP
    APP -- "ảnh / lựa chọn (trực tiếp)" --> RELAY
```

Nguyên lý bất biến: **"zero content on cloud của developer"** – không ảnh, âm thanh, transcript nào đi qua hoặc nằm trên máy chủ do developer sở hữu, ngoại trừ Managed Relay ở dạng mã hóa đầu-cuối, chỉ chuyển tiếp (RL-02).

### 2.2 Chức năng tổng hợp

| Nhóm | Mã | Tóm tắt |
| :-- | :-- | :-- |
| Thu nhận | CAP | Chạm để chụp, giữ để chụp + nói; nắn viền; nén; OCR |
| Giọng nói | VOI | STT on-device ưu tiên, tiếng Việt/Anh, tắt được |
| Profile | PRF | Chế độ chụp + đích webhook; giới hạn theo gói |
| Ghép nối | PAI | Quét QR, gửi thử, chỉ báo trạng thái |
| Truyền dữ liệu | TXN | Đóng gói, ký, gửi, hàng đợi offline, thử lại, chống trùng |
| Xác nhận ngược | HTL | Bottom Sheet từ phản hồi đồng bộ; callback; "Chờ xác nhận" |
| Lỗi & bảo trì | ERR | Hiển thị lỗi, xoay secret, xuất/nhập cấu hình |
| Quyền riêng tư | PRV | Cảnh báo, HTTPS, xóa dữ liệu, khai báo theo gói |
| Thương mại | MON | Free, Lifetime Pro, Restore, Relay thuê bao |
| Trải nghiệm | UXR | Màn hình chụp, hai lớp UI, widget/Action Button |
| MCP (v1.1) | MCP | Tool, đánh thức, gửi trực tiếp về relay |

### 2.3 Lớp người dùng

| Lớp | Đặc điểm | Ảnh hưởng thiết kế |
| :-- | :-- | :-- |
| Người dùng phổ thông (Hoàng, Lan) | Không biết thuật ngữ, cần 1 chạm | UI mặc định không hiện HMAC, webhook, payload (BR-42) |
| Power User (Đức, Dev/Researcher) | Tùy biến payload, đa webhook, MCP | Lớp nâng cao ẩn trong Cài đặt (BR-16, BR-42) |
| Người soạn template | Tạo QR, cấu hình workflow | Cần hợp đồng giao thức ổn định (Mục 7) |

### 2.4 Môi trường vận hành

- Ứng dụng: Flutter một codebase; iOS và Android "đời phổ thông", **không** phụ thuộc chip AI cao cấp. Phiên bản OS tối thiểu: **[TBD]** [ĐX: chốt sau khi xác minh ML Kit/VisionKit và STT on-device tiếng Việt – BRD 16.3 mục 1].
- Ngôn ngữ giao diện: tiếng Việt, tiếng Anh; ngôn ngữ khác **[TBD – Q11]**.
- MCP relay: Node.js (phiên bản LTS tối thiểu **[TBD]**).

### 2.5 Ràng buộc thiết kế và triển khai

| ID | Ràng buộc | Nguồn |
| :-- | :-- | :-- |
| CON-01 | Chỉ chụp/ghi âm khi người dùng chủ động thao tác ở foreground hoặc chạm thông báo tương tác | RL-01 |
| CON-02 | Nguồn lực một lập trình viên; v1.0 6–8 tuần | BRD Mục 11 |
| CON-03 | Xử lý nặng (AI/VLM) thuộc workflow/BYOK của người dùng; app không gọi API AI | RL-03 |
| CON-04 | Secret lưu Keychain (iOS) / Keystore (Android) | BRD Mục 9 |
| CON-05 | Phải dùng thành phần gốc: Google ML Kit Document Scanner, Apple VisionKit, SFSpeechRecognizer / SpeechRecognizer | BRD Mục 11 |
| CON-06 | Tuân thủ chính sách store và Nghị định 13/2023/NĐ-CP | BR-72, BR-73 |

### 2.6 Giả định và phụ thuộc

- Người dùng có (hoặc dùng template để có) endpoint webhook; tự chịu chi phí API AI.
- STT gốc của hệ điều hành đủ chính xác cho tiếng Việt (**chưa xác minh** – BRD 16.3).
- n8n/Make/Zapier chấp nhận `multipart/form-data` và kích thước body đủ cho ảnh < 300KB (**chưa xác minh** – BRD 16.3).
- Phụ thuộc bên thứ ba: ML Kit, VisionKit, STT gốc, APNs/FCM, StoreKit/Play Billing, MCP spec, Cloudflare R2/S3 (v1.1).

---

## 3. YÊU CẦU GIAO DIỆN BÊN NGOÀI

### 3.1 Giao diện người dùng (màn hình chính)

| ID | Màn hình | Nội dung bắt buộc | Truy vết |
| :-- | :-- | :-- | :-- |
| IF-UI-01 | **Chụp** (màn hình mặc định) | Khung ngắm ~90% màn hình không viền; nút tròn trung tâm (hiệu ứng sóng âm khi ghi); thanh Profile vuốt ngang phía trên nút; chấm trạng thái kết nối; lối vào Lịch sử/Cài đặt | BR-40, 41, 14 |
| IF-UI-02 | **Nắn viền tài liệu** | 4 góc tự phát hiện, kéo chỉnh tay, xác nhận | BR-01 |
| IF-UI-03 | **Bottom Sheet xác nhận (HITL)** | Tiêu đề, 2–3 trường tóm tắt, các nút do workflow trả về, nút Hủy; không che hoàn toàn ảnh; bộ đếm thời gian | BR-20, 21 |
| IF-UI-04 | **Lịch sử & hàng đợi** | Danh sách bản ghi theo trạng thái (Đang chờ gửi, Đã gửi, Lỗi, Chờ xác nhận); thao tác Gửi lại, Xóa | BR-13, 23, 71 |
| IF-UI-05 | **Quản lý Profile** | Danh sách, tạo/sửa/xóa, gửi thử, xoay secret | BR-06, 15, 18 |
| IF-UI-06 | **Quét QR ghép nối** | Camera quét; màn hình xác nhận thông tin trước khi lưu | BR-12 |
| IF-UI-07 | **Cảnh báo quyền riêng tư lần đầu** | URL đích, loại dữ liệu gửi, HTTPS/HTTP | BR-70 |
| IF-UI-08 | **Cài đặt** | Lớp phổ thông: ngôn ngữ, giọng nói bật/tắt, xóa dữ liệu, khôi phục mua. Lớp nâng cao: tùy biến payload, đa webhook, base64, MCP | BR-42, 16 |
| IF-UI-09 | **Nâng cấp Pro** | Quyền lợi; tách rõ quyền lợi *đã có* (v1.0) và *sắp có* (v1.1) | BR-61 |
| IF-UI-10 | **Xuất/nhập cấu hình** | Chọn Profile, đặt mật khẩu mã hóa file | BR-18 |

Nguyên tắc chung: một thao tác chính chỉ cần 1 chạm; văn bản lỗi bằng ngôn ngữ thường, mã kỹ thuật chỉ hiện trong chi tiết (lớp nâng cao).

### 3.2 Giao diện phần cứng và hệ điều hành

| ID | Yêu cầu |
| :-- | :-- |
| IF-HW-01 | Camera sau (bắt buộc); camera trước **CÓ THỂ**. |
| IF-HW-02 | Micro (chỉ khi Profile bật giọng nói). |
| IF-HW-03 | GPS (chỉ khi Profile yêu cầu, sau khi cấp quyền). |
| IF-HW-04 | Rung + thông báo cục bộ/đẩy (v1.1, MCP). |
| IF-HW-05 | Action Button iPhone, widget màn hình khóa (v1.1, Pro). |

### 3.3 Giao diện phần mềm

| ID | Đối tác | Mục đích | Phát hành |
| :-- | :-- | :-- | :-- |
| IF-SW-01 | ML Kit Document Scanner (Android), VisionKit (iOS) | Phát hiện viền, làm phẳng | v1.0 |
| IF-SW-02 | STT gốc (SFSpeechRecognizer / SpeechRecognizer) | Giọng nói → văn bản | v1.0 |
| IF-SW-03 | OCR gốc/ML Kit Text Recognition | `ocr_preview_text` | v1.0 |
| IF-SW-04 | StoreKit / Google Play Billing | IAP, khôi phục mua | v1.0 |
| IF-SW-05 | Webhook của người dùng | Gửi gói tin, nhận HITL | v1.0 |
| IF-SW-06 | APNs / FCM qua Push Gateway | Đánh thức | v1.1 |
| IF-SW-07 | MCP host (Claude Desktop, Cursor) | Tool call | v1.1 |
| IF-SW-08 | Cloudflare R2 / S3 / WebDAV | Tải ảnh, gửi URL | v1.1 |

### 3.4 Giao diện truyền thông

Toàn bộ dùng HTTPS (TLS). HTTP thuần chỉ được phép theo FR-PRV-03. Định dạng thông điệp: Mục 7.

---

## 4. YÊU CẦU CHỨC NĂNG

Mỗi yêu cầu có: ID, mô tả, ưu tiên, phát hành, truy vết BRD, tiêu chí chấp nhận (AC).

### 4.1 Thu nhận và xử lý ảnh (CAP)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-CAP-01 | **Chạm để chụp.** Chạm ngắn vào nút trung tâm chụp một ảnh theo chế độ của Profile đang chọn. Ngưỡng phân biệt chạm/giữ: 400 ms [ĐX]. | PHẢI | 1.0 | BR-01 |
| FR-CAP-02 | **Giữ để chụp + nói.** Giữ nút ≥ ngưỡng: chụp ảnh ngay khi bắt đầu giữ [ĐX], đồng thời ghi âm; tự dừng ở 5 giây hoặc khi thả; hiển thị sóng âm. Nếu Profile tắt giọng nói, giữ nút chỉ chụp. | PHẢI | 1.0 | BR-02, BR-40 |
| FR-CAP-03 | **Nắn viền tài liệu** (Profile Hóa đơn): tự phát hiện 4 góc, làm phẳng phối cảnh, giảm bóng ngón tay/lóa. Nếu không phát hiện được viền, chuyển sang chụp thường và cho kéo chỉnh tay. | PHẢI | 1.0 | BR-01, BR-06 |
| FR-CAP-04 | **Chế độ theo Profile:** *Hóa đơn* (quét tài liệu, tương phản cao); *Ghi nhớ đồ* (toàn cảnh); *Hiện trường* (chi tiết sắc nét + bắt buộc GPS). | PHẢI | 1.0 | BR-06 |
| FR-CAP-05 | **Nén WebP < 300 KB.** Nén lặp: giảm chất lượng rồi giảm cạnh dài tới ngưỡng sàn (cạnh dài tối thiểu 1280 px, chất lượng tối thiểu 45 [ĐX]). Nếu vẫn ≥ 300 KB, vẫn gửi và đánh cờ `oversize=true` trong metadata [ĐX]. | PHẢI | 1.0 | BR-03 |
| FR-CAP-06 | **OCR thô on-device** tạo `ocr_preview_text`; lỗi OCR không được chặn việc gửi (trường để rỗng). | NÊN | 1.0 | BR-04 |
| FR-CAP-07 | **Metadata tự động:** `event_id` (UUID v4), `timestamp` (lúc chụp, UTC ISO-8601), `profile`, `device.platform`, `device.device_name`, `device.battery_level`, `location` (chỉ khi Profile yêu cầu **và** đã cấp quyền). | PHẢI | 1.0 | BR-06, PL-A |
| FR-CAP-08 | **Ảnh tạm:** ảnh sau xử lý lưu ở vùng tạm của app, không ghi vào thư viện ảnh hệ thống. | PHẢI | 1.0 | BR-71 |
| FR-CAP-09 | **Huỷ bản ghi đang chờ gửi** ngay sau khi chụp (toast "Hoàn tác" 3 giây [ĐX]) hoặc từ Lịch sử. | CÓ THỂ | 1.0 | BR-71 |

**AC:**
- AC-CAP-01: chụp hóa đơn nghiêng ≤ 30° cho ảnh phẳng, 4 góc đúng trên ≥ 9/10 mẫu thử [ĐX; ngưỡng chính thức: TBD – Q9].
- AC-CAP-02: ảnh sau nén luôn là `image/webp`, `size_bytes` khớp kích thước thực và `sha256` khớp nội dung.
- AC-CAP-03: không có bất kỳ đường nào bắt đầu chụp/ghi mà không có thao tác của người dùng (RL-01).

### 4.2 Giọng nói (VOI)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-VOI-01 | STT ưu tiên on-device, hỗ trợ tiếng Việt và tiếng Anh; ngôn ngữ nhận dạng chọn trong Profile hoặc Cài đặt. | PHẢI | 1.0 | BR-05, BR-07 |
| FR-VOI-02 | Nếu ngôn ngữ/thiết bị **không hỗ trợ on-device**: hiển thị thông báo rõ rằng âm thanh có thể được hệ điều hành xử lý qua máy chủ Apple/Google, yêu cầu người dùng đồng ý trước khi dùng; luôn có tùy chọn tắt tính năng nói. | PHẢI | 1.0 | BR-07 |
| FR-VOI-03 | Khi mất mạng, STT on-device vẫn hoạt động; nếu chỉ có STT qua mạng thì tính năng nói chuyển sang trạng thái "không khả dụng" và ảnh vẫn gửi được (transcript rỗng). | PHẢI | 1.0 | BR-05 |
| FR-VOI-04 | **Chỉ transcript** được gửi; âm thanh thô bị xóa ngay sau khi nhận dạng, không lưu, không gửi ở v1.0 [ĐX – xem OI-09]. | PHẢI | 1.0 | RL-02 |
| FR-VOI-05 | Cho phép sửa transcript trước khi gửi (tùy chọn "Xem lại trước khi gửi", mặc định tắt để giữ luồng 1 chạm) và sửa với bản ghi đang chờ trong hàng đợi. | NÊN | 1.0 | R3 |

### 4.3 Profile (PRF)

**Định nghĩa** [ĐX]: *Profile* = tên + chế độ chụp (FR-CAP-04) + cấu hình đích webhook + bật/tắt giọng nói + có/không GPS + ngôn ngữ STT.

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-PRF-01 | Tạo, sửa, xóa, sắp xếp Profile; thanh Profile vuốt ngang trên màn hình chụp. | PHẢI | 1.0 | BR-41 |
| FR-PRF-02 | Cung cấp 3 mẫu Profile dựng sẵn: Hóa đơn, Ghi nhớ đồ, Hiện trường. | PHẢI | 1.0 | BR-06 |
| FR-PRF-03 | **Giới hạn gói:** Free tối đa 1 Profile; Pro không giới hạn. Vượt giới hạn thì mở màn hình nâng cấp (IF-UI-09). Cách hiểu "1 Profile" xem OI-02. | PHẢI | 1.0 | BR-15, 60, RL-05 |
| FR-PRF-04 | Power User: một Profile có thể gắn nhiều webhook (gửi song song) và tùy biến cấu trúc JSON payload. Mọi thay đổi payload **không được** phá trường bắt buộc ở Mục 7.2 (`event_id`, `timestamp`, `profile`, `media.sha256`). | NÊN | 1.0 | BR-16 |
| FR-PRF-05 | Khi hạ cấp/không còn quyền Pro (vd. hoàn tiền): giữ nguyên dữ liệu Profile, chỉ Profile đầu tiên còn dùng được, các Profile khác chuyển "Khóa – cần Pro"; không xóa dữ liệu. | PHẢI | 1.0 | RL-05 |

### 4.4 Ghép nối và kết nối (PAI)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-PAI-01 | Ghép nối bằng quét QR mã hóa: URL webhook, secret, cấu hình Profile (schema ở 7.5). Không yêu cầu nhập tay. | PHẢI | 1.0 | BR-12 |
| FR-PAI-02 | Sau khi quét: hiển thị tên Profile, **tên miền đích** và loại dữ liệu sẽ gửi, chờ người dùng bấm "Kết nối"; sau đó tự **gửi thử** (`event_type=ping`, không kèm ảnh thật). | PHẢI | 1.0 | BR-12, BR-70 |
| FR-PAI-03 | Chỉ báo trạng thái: **xanh** = gửi thử/gửi gần nhất thành công; **vàng** = còn bản ghi trong hàng đợi; **đỏ** = lần gần nhất lỗi; **xám** = chưa kiểm tra. | NÊN | 1.0 | BR-14 |
| FR-PAI-04 | Cho phép nhập tay URL + secret trong lớp nâng cao (không dùng QR). | NÊN | 1.0 | BR-16 |
| FR-PAI-05 | Mã QR chứa secret nên hết hạn hoặc dùng một lần ở phía tạo QR (template); app từ chối QR quá hạn (`exp`) [ĐX]. | NÊN | 1.0 | R5 |
| FR-PAI-06 | Mã QR không hợp lệ/phiên bản không hỗ trợ (`v` lạ): thông báo lỗi rõ, không lưu gì. | PHẢI | 1.0 | BR-18 |

**AC:** UC-06 – sau khi quét, chấm xanh, gửi thử thành công, người dùng không gõ URL.

### 4.5 Truyền dữ liệu (TXN)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-TXN-01 | Gửi HTTP POST tới webhook; mặc định `multipart/form-data` gồm phần `metadata` (JSON) và `media` (`image/webp`). Chế độ JSON với `file_base64` là tùy chọn trong lớp nâng cao. | PHẢI | 1.0 | BR-10 |
| FR-TXN-02 | Ký mỗi lần gửi bằng HMAC-SHA256 theo 7.3; header `X-EveSense-Signature`, `X-EveSense-Timestamp`, `X-EveSense-Event-Id`. | PHẢI | 1.0 | BR-11 |
| FR-TXN-03 | **Hàng đợi gửi offline (Outbox):** mọi bản ghi được ghi bền vào Outbox **trước** khi gửi; app bị tắt/khởi động lại không mất bản ghi. | PHẢI | 1.0 | BR-13 |
| FR-TXN-04 | Gửi tuần tự **FIFO theo từng Profile**. Bản ghi thất bại quá số lần thử tự động không được chặn các bản ghi phía sau (chuyển sang trạng thái Lỗi). | PHẢI | 1.0 | UC-07 |
| FR-TXN-05 | **Chính sách thử lại** [ĐX]: lỗi mạng, timeout, HTTP 408/429/5xx → thử lại theo backoff mũ (5 s, 30 s, 2 phút, 10 phút, 1 giờ), tối đa 5 lần tự động; tôn trọng `Retry-After`. HTTP 4xx khác → **không** tự thử lại. Sau đó chuyển "Lỗi", người dùng có thể "Gửi lại" thủ công. | PHẢI | 1.0 | BR-18 |
| FR-TXN-06 | **Chống trùng:** cùng `event_id` trong mọi lần thử; mỗi lần thử **ký lại với `X-EveSense-Timestamp` mới** (thời điểm gửi), còn `timestamp` trong metadata giữ nguyên (thời điểm chụp). Xem OI-04. | PHẢI | 1.0 | RL-04, UC-07 |
| FR-TXN-07 | Tự động gửi lại khi có mạng (lắng nghe thay đổi kết nối + khi mở app); không dùng nền để chụp/ghi (chỉ được dùng nền để gửi bản ghi đã có). | PHẢI | 1.0 | BR-13, RL-01 |
| FR-TXN-08 | Thành công = HTTP 2xx. Body 2xx có thể chứa phản hồi HITL (FR-HTL-01); không có body hợp lệ thì coi là hoàn tất. | PHẢI | 1.0 | BR-20 |
| FR-TXN-09 | Timeout kết nối 10 s; timeout đọc phản hồi theo FR-HTL-04 [ĐX]. | PHẢI | 1.0 | – |
| FR-TXN-10 | Ảnh tạm bị xóa sau khi gửi thành công (2xx); giữ nguyên khi còn trong hàng đợi/Lỗi. | PHẢI | 1.0 | BR-71 |
| FR-TXN-11 | Driver tải ảnh lên R2/S3/WebDAV cá nhân rồi gửi **URL** trong payload thay cho ảnh. | NÊN | 1.1 | BR-17 |

**AC:** UC-07 – tắt mạng, chụp 3 ảnh, bật mạng: cả 3 tới đúng thứ tự, mỗi `event_id` chỉ xuất hiện một lần ở phía nhận (khi phía nhận dedupe theo `event_id`, xem Phụ lục C).

### 4.6 Xác nhận ngược – Human-in-the-Loop (HTL)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-HTL-01 | Nhận phản hồi HITL **đồng bộ** trong HTTP response của webhook (schema 7.4): `action`, `title`, `summary[]`, `options[]`, `callback_url`, `timeout_seconds`. | PHẢI | 1.0 | BR-20 |
| FR-HTL-02 | Kiểm tra hợp lệ phản hồi: JSON đúng schema; `title` ≤ 60 ký tự; `summary` 0–3 mục; `options` 2–5 mục [ĐX]; `callback_url` HTTPS. Sai schema → bỏ qua, ghi nhật ký cục bộ, bản ghi coi như hoàn tất, **không** hiện giao diện lỗi cho người dùng phổ thông. | PHẢI | 1.0 | BR-20 |
| FR-HTL-03 | Hiển thị Bottom Sheet (IF-UI-03): tiêu đề, tóm tắt, các nút theo đúng `options`, nút Hủy luôn có; không che hoàn toàn ảnh; bộ đếm ngược tới `timeout_seconds`. | PHẢI | 1.0 | BR-21, RL-06 |
| FR-HTL-04 | **Cửa sổ chờ:** giao diện chờ tối đa **15 giây** (`timeout_seconds` bị chặn trần 15 ở v1.0). Sau 15 giây bản ghi không chặn thao tác chụp tiếp theo (RL-07). Kết nối HTTP tiếp tục đọc phản hồi tới 60 giây [ĐX]; nếu phản hồi HITL tới muộn, lưu vào bản ghi và chuyển "Chờ xác nhận". Xem OI-01. | PHẢI | 1.0 | BR-23, RL-07 |
| FR-HTL-05 | Người dùng chạm một lựa chọn: đóng sheet, phát âm báo thành công, POST lựa chọn tới `callback_url` (7.4.2), ký HMAC như FR-TXN-02. | PHẢI | 1.0 | BR-21, 22 |
| FR-HTL-06 | Callback thất bại: áp dụng chính sách FR-TXN-05; trạng thái hiển thị "Đang gửi lựa chọn"/"Lỗi gửi lựa chọn"; lựa chọn được giữ bền. | PHẢI | 1.0 | BR-22 |
| FR-HTL-07 | Mục "Chờ xác nhận" trong Lịch sử: mở lại Bottom Sheet để chọn sau; có nút Hủy; huy hiệu số lượng trên biểu tượng Lịch sử. Bản ghi hết hạn phía workflow (callback trả 410/404) chuyển "Hết hạn". | PHẢI | 1.0 | BR-23 |
| FR-HTL-08 | An toàn `callback_url`: mặc định chỉ chấp nhận cùng **host** với webhook đã ghép; khác host → hỏi xác nhận người dùng hoặc từ chối [ĐX]. | PHẢI | 1.0 | R5, R6 |
| FR-HTL-09 | App không tự suy diễn hay chọn thay người dùng (RL-06). | PHẢI | 1.0 | RL-06 |
| FR-HTL-10 | **Bất đồng bộ** (long-poll hoặc push) cho workflow > 15 giây; hỗ trợ trắc nghiệm và thanh trượt. | NÊN | 1.1 | BR-24 |

### 4.7 Xử lý lỗi và bảo trì (ERR)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-ERR-01 | Hiển thị lỗi theo Phụ lục A cho HTTP 4xx/5xx, lỗi mạng, chữ ký bị từ chối (401/403), lệch giờ. Người dùng phổ thông thấy lời nhắc hành động; chi tiết kỹ thuật (mã HTTP, phần thân phản hồi rút gọn) trong lớp nâng cao. | PHẢI | 1.0 | BR-18 |
| FR-ERR-02 | **Xoay `Shared_Secret`:** tạo qua ghép nối lại bằng QR mới (phía workflow cập nhật secret). Trong lúc chuyển đổi, Profile ở trạng thái "Chờ ghép nối lại", bản ghi trong Outbox giữ nguyên và gửi bằng secret mới sau khi ghép. | PHẢI | 1.0 | BR-18 |
| FR-ERR-03 | **Xuất/nhập cấu hình Profile** khi đổi điện thoại: file mã hóa bằng mật khẩu do người dùng đặt; không chứa ảnh hay lịch sử; secret nằm trong file mã hóa [ĐX]. | PHẢI | 1.0 | BR-18 |
| FR-ERR-04 | Cảnh báo khi phát hiện lệch đồng hồ thiết bị (phản hồi 401 kèm mã `timestamp_skew`) và hướng dẫn bật giờ tự động. | NÊN | 1.0 | BR-11 |
| FR-ERR-05 | Bản ghi lỗi giữ đến khi người dùng xử lý hoặc xóa; không bị dọn tự động. | PHẢI | 1.0 | BR-13 |

### 4.8 Quyền riêng tư và dữ liệu (PRV)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-PRV-01 | Trước lần gửi **đầu tiên** của mỗi Profile: hiển thị IF-UI-07 nêu rõ URL đích và loại dữ liệu (ảnh, transcript, OCR, vị trí nếu có); cần bấm đồng ý. | PHẢI | 1.0 | BR-70 |
| FR-PRV-02 | Yêu cầu quyền OS theo nhu cầu (camera khi lần đầu chụp, micro khi lần đầu giữ, vị trí khi Profile yêu cầu) kèm chuỗi mô tả rõ ràng (Phụ lục B). | PHẢI | 1.0 | R1 |
| FR-PRV-03 | **HTTPS bắt buộc** với endpoint công cộng (chặn gửi). Endpoint mạng nội bộ (địa chỉ riêng RFC 1918, `localhost`, `*.local`) được phép dùng HTTP sau cảnh báo rõ ràng, người dùng xác nhận từng Profile [ĐX]. | PHẢI | 1.0 | BR-70, R6 |
| FR-PRV-04 | Xóa từ trong app: hàng đợi gửi, lịch sử cục bộ, ảnh tạm, cấu hình Profile; có xác nhận trước khi xóa; xóa xong không còn dữ liệu dư trong bộ nhớ app. | PHẢI | 1.0 | BR-71 |
| FR-PRV-05 | Lịch sử cục bộ lưu metadata + transcript + ảnh thu nhỏ (thumbnail); giữ tối đa 30 ngày hoặc cấu hình được [ĐX]. Ảnh gốc đã nén bị xóa sau khi gửi (FR-TXN-10). | PHẢI | 1.0 | BR-71 |
| FR-PRV-06 | Liên kết Chính sách quyền riêng tư công khai trong app và trang store; nội dung theo BR-72. | PHẢI | 1.0 | BR-72 |
| FR-PRV-07 | Khai báo Data Safety / Privacy Label **theo từng gói**: Free/Pro "No Data Collected"; Managed Relay khai báo riêng. Không tích hợp SDK phân tích/crash bên thứ ba ở bản Free/Pro v1.0 [ĐX]. | PHẢI | 1.0 | BR-73, D1 |
| FR-PRV-08 | Không ghi ảnh/transcript/secret vào log; log chẩn đoán (nếu có) chỉ ở cục bộ và đã lọc dữ liệu nhạy cảm. | PHẢI | 1.0 | R6 |
| FR-PRV-09 | Secret chỉ ở Keychain/Keystore; không đưa vào sao lưu đám mây của hệ điều hành ở dạng thô [ĐX]. | PHẢI | 1.0 | R5 |

### 4.9 Thương mại hóa (MON)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-MON-01 | **Free:** chụp, nắn viền, giọng nói, 1 Profile; không hạn chế số lần chụp. | PHẢI | 1.0 | BR-60 |
| FR-MON-02 | **Lifetime Pro** (IAP không tiêu hao, giá 14,99 hoặc 19,99 USD – Q7): mở khóa số Profile không giới hạn ở v1.0. Trang store và IF-UI-09 phải ghi rõ widget, Action Button, driver R2/S3/WebDAV là **v1.1**. | PHẢI | 1.0 | BR-61 |
| FR-MON-03 | **Khôi phục giao dịch** (Restore Purchases) đặt ở vị trí dễ thấy theo chuẩn store. | PHẢI | 1.0 | BR-63 |
| FR-MON-04 | Quyền Pro xác định cục bộ từ giao dịch hợp lệ của store; không cần tài khoản hay máy chủ của developer ở v1.0. | PHẢI | 1.0 | RL-05 |
| FR-MON-05 | **Managed MCP Relay Cloud:** 2,99 USD/tháng, thuê bao. Kiểm tra quyền thuê bao phía relay (cần cơ chế xác thực giao dịch – OI-08). | NÊN | 1.1 | BR-62 |

### 4.10 Trải nghiệm (UXR)

| ID | Yêu cầu | Ưu tiên | Rel | BRD |
| :-- | :-- | :-- | :-- | :-- |
| FR-UXR-01 | Màn hình mở app vào thẳng chế độ chụp (không màn hình chào sau lần đầu). | PHẢI | 1.0 | BR-40 |
| FR-UXR-02 | Giao diện phổ thông không có thuật ngữ HMAC/Webhook/Payload; lớp Power User đặt trong Cài đặt nâng cao. | PHẢI | 1.0 | BR-42 |
| FR-UXR-03 | Onboarding lần đầu ≤ 3 phút tới kết nối thành công (quét QR). | PHẢI | 1.0 | BO-2 |
| FR-UXR-04 | Widget màn hình khóa và gán Action Button iPhone (Pro). | NÊN | 1.1 | BR-43 |
| FR-UXR-05 | Phản hồi xúc giác + âm báo khi gửi thành công/lỗi; có thể tắt. | CÓ THỂ | 1.0 | BR-21 |

### 4.11 Tích hợp AI Agent – MCP (v1.1)

| ID | Yêu cầu | Ưu tiên | BRD |
| :-- | :-- | :-- | :-- |
| FR-MCP-01 | Gói `@evesense/mcp-relay` (Node.js, transport stdio và SSE), mã nguồn mở, có tài liệu. | PHẢI | BR-30 |
| FR-MCP-02 | Khai báo 3 tool theo 7.6: `capture_environment(prompt)`, `scan_document(category)`, `request_user_choice(question, options)`. | PHẢI | BR-31 |
| FR-MCP-03 | Khi tool được gọi, relay gửi **tín hiệu đánh thức** tới Push Gateway chỉ chứa `request_id` (không chứa `prompt`, câu hỏi hay lựa chọn). | PHẢI | BR-32 |
| FR-MCP-04 | Điện thoại nhận thông báo tương tác + rung; **chỉ thực hiện khi người dùng chạm thông báo** (RL-01). Nội dung `prompt` được app **lấy trực tiếp từ relay** sau khi người dùng chạm, không đi qua gateway. | PHẢI | BR-32, RL-01 |
| FR-MCP-05 | Ảnh/kết quả chọn gửi **trực tiếp từ điện thoại tới relay**, rồi relay trả về cùng phiên chat của Agent. | PHẢI | BR-33 |
| FR-MCP-06 | Yêu cầu hết hạn sau thời gian cấu hình (mặc định 120 giây [ĐX]); tool trả lỗi `timeout` cho Agent; app từ chối `request_id` đã hết hạn. | PHẢI | – |
| FR-MCP-07 | Push Gateway phi trạng thái: không lưu nội dung; chỉ ánh xạ `route_id` ↔ push token (xem OI-07); xác thực yêu cầu từ relay bằng HMAC. | PHẢI | BR-32, D2 |
| FR-MCP-08 | Người dùng tự host có thể thay Gateway bằng kênh riêng (ntfy/Pushover). | CÓ THỂ | BR-35 |
| FR-MCP-09 | Managed Relay: mã hóa đầu-cuối (khóa nằm ở điện thoại và host MCP của người dùng), chỉ chuyển tiếp, không lưu. | NÊN | BR-34 |
| FR-MCP-10 | Mỗi lần chụp qua MCP phải hiện cho người dùng thấy rõ **ai/Agent nào** đang yêu cầu và mục đích trước khi chụp. | PHẢI | RL-01, R6 |

---

## 5. ĐẶC TẢ USE CASE CHI TIẾT

### UC-01 – Ghi chi phí từ hóa đơn (chụp + nói)

| Mục | Nội dung |
| :-- | :-- |
| Tác nhân | Hoàng (người dùng), Workflow n8n |
| Tiền điều kiện | Đã ghép nối Profile *Hóa đơn*; đã cấp quyền camera/micro; đã đồng ý cảnh báo lần đầu |
| Hậu điều kiện | Có dòng trong Google Sheets và ảnh lưu Drive theo thư mục tháng; Outbox rỗng |

**Luồng chính**
1. Hoàng chọn Profile *Hóa đơn*, giữ nút tròn trên hóa đơn.
2. App chụp, nắn viền, bắt đầu ghi âm; Hoàng nói "Ăn trưa tiếp khách anh Tuấn công ty Nam Á"; thả tay.
3. App chạy STT on-device, OCR thô, nén WebP, tạo metadata, ghi vào Outbox.
4. App ký và POST multipart tới webhook.
5. Workflow xử lý AI, ghi Sheets/Drive, trả 200 (không có HITL).
6. App đánh dấu "Đã gửi", xóa ảnh tạm, chấm xanh.

**Luồng thay thế**
- 3a. STT không khả dụng: gửi với `voice_transcript` rỗng, thông báo ngắn.
- 4a. Không có mạng: bản ghi ở "Đang chờ gửi" (chuyển UC-07).
- 5a. Workflow trả HITL: chuyển UC-05.
- 5b. Workflow trả 401: hiển thị lỗi chữ ký/lệch giờ (FR-ERR-01, 04); bản ghi ở "Lỗi".

**Tiêu chí chấp nhận:** payload có ảnh + transcript + OCR; workflow tạo đúng dòng, đúng cột, đúng thư mục theo tháng; từ chụp tới ghi sổ ≤ 3 giây (mạng tốt, không tính xác nhận) – ngưỡng đo: **[TBD – Q9]**.

### UC-05 – Xác nhận danh mục chi tiêu (HITL)

| Mục | Nội dung |
| :-- | :-- |
| Tác nhân | Người dùng, Workflow |
| Tiền điều kiện | UC-01 bước 4 đã gửi; workflow không chắc danh mục |
| Hậu điều kiện | Lựa chọn tới `callback_url`; workflow hoàn tất ghi sổ |

**Luồng chính**
1. Workflow trả 200 + JSON HITL (Phụ lục 7.4.1) trong vòng ≤ 15 giây.
2. App kiểm tra schema (FR-HTL-02), hiện Bottom Sheet với các nút do workflow trả.
3. Người dùng chạm "Chi phí tiếp khách".
4. App đóng sheet, phát âm báo, POST `{event_id, option_id}` tới `callback_url` kèm chữ ký.
5. Workflow tiếp tục, ghi sổ; callback trả 200.

**Luồng thay thế**
- 1a. Phản hồi tới sau 15 giây: xem FR-HTL-04; bản ghi vào "Chờ xác nhận" nếu phản hồi HITL đến muộn; người dùng không bị chặn chụp tiếp.
- 3a. Người dùng chạm "Hủy bỏ" (`cancel`): vẫn gửi callback với `option_id=cancel`; workflow tự quyết định xử lý.
- 4a. Callback lỗi: thử lại theo FR-TXN-05; lựa chọn được giữ bền.
- 4b. Callback 404/410: bản ghi "Hết hạn".

### UC-06 – Ghép nối bằng QR từ template n8n

**Tiền điều kiện:** đã import template vào n8n, n8n hiển thị QR. **Luồng chính:** (1) mở app → "Thêm kết nối"; (2) quét QR; (3) app kiểm tra `v`, `exp`, hiển thị tên miền đích; (4) người dùng bấm Kết nối; (5) app lưu secret vào Keychain/Keystore, tạo Profile; (6) gửi thử `ping`; (7) chấm xanh. **Ngoại lệ:** QR sai định dạng/hết hạn (FR-PAI-05, 06); gửi thử thất bại (chấm đỏ + gợi ý kiểm tra workflow đang bật); vượt giới hạn Free (mở IF-UI-09). **AC:** không nhập URL tay, thời gian tổng ≤ 3 phút (BO-2).

### UC-07 – Chụp khi offline, tự gửi khi có mạng

**Luồng chính:** (1) mất mạng; (2) người dùng chụp 3 lần, mỗi bản ghi ghi bền vào Outbox, trạng thái "Đang chờ gửi", chấm vàng; (3) có mạng; (4) app gửi lần lượt theo FIFO, mỗi lần ký lại `X-EveSense-Timestamp`; (5) mỗi bản ghi chuyển "Đã gửi", ảnh tạm bị xóa. **Ngoại lệ:** app bị hệ điều hành tắt giữa chừng → khôi phục Outbox khi mở lại, bản ghi đang "Đang gửi" quay về "Đang chờ gửi"; phía nhận dedupe theo `event_id`. **AC:** đúng thứ tự, không trùng, không mất.

### UC-04 – Agent yêu cầu điện thoại chụp vật thể (v1.1)

**Tác nhân:** AI Agent, MCP Relay, Push Gateway, người dùng. **Luồng chính:** (1) Agent gọi `capture_environment("Chụp cái mạch trên bàn")`; (2) relay tạo `request_id`, gửi wake-up tới Gateway; (3) Gateway đẩy thông báo qua APNs/FCM; (4) điện thoại rung; người dùng chạm thông báo; (5) app lấy `prompt` trực tiếp từ relay, hiện màn hình chụp kèm tên Agent yêu cầu (FR-MCP-10); (6) người dùng chụp; (7) app gửi ảnh thẳng tới relay; (8) relay trả ảnh về Agent, hiện trong chat. **Ngoại lệ:** người dùng không chạm trong thời hạn → tool trả `timeout`; người dùng từ chối → tool trả `declined`. **AC:** ảnh không đi qua gateway; gateway không lưu nội dung.

### UC-02, UC-03

- **UC-02 (Ghi nhớ đồ):** dùng cùng luồng UC-01 với Profile *Ghi nhớ đồ*. Phần "tìm lại bằng câu hỏi" thuộc workflow/template (D6), **không** thuộc ứng dụng; ứng dụng chỉ phải đảm bảo payload có ảnh, transcript, thời điểm, vị trí (nếu bật).
- **UC-03 (Sự cố hiện trường):** Profile *Hiện trường* bắt buộc GPS; payload chứa `location`. Việc tạo ticket Jira/Slack thuộc template Field Incident (hoãn v1.1 – D6).

---

## 6. MÔ HÌNH DỮ LIỆU

### 6.1 Thực thể

```mermaid
erDiagram
    PROFILE ||--o{ ENDPOINT : "có"
    PROFILE ||--o{ CAPTURE_EVENT : "sinh ra"
    CAPTURE_EVENT ||--o| OUTBOX_ITEM : "đang chờ gửi"
    CAPTURE_EVENT ||--o| HITL_REQUEST : "có thể có"
    SETTINGS ||--|| ENTITLEMENT : "gắn với"

    PROFILE {
        uuid id PK
        string name
        enum capture_mode "invoice|item_memory|field"
        bool voice_enabled
        string stt_locale
        bool require_gps
        bool review_before_send
        int sort_order
        enum lock_state "active|locked_needs_pro"
    }
    ENDPOINT {
        uuid id PK
        uuid profile_id FK
        string url
        enum body_mode "multipart|json_base64"
        string secret_ref "khóa trong Keychain/Keystore"
        string callback_host_allow
        datetime paired_at
        enum status "unknown|ok|error|needs_repair"
    }
    CAPTURE_EVENT {
        uuid event_id PK
        uuid profile_id FK
        datetime captured_at
        string transcript
        string ocr_preview_text
        float lat
        float lng
        string image_temp_path
        string image_sha256
        int image_size_bytes
        bool oversize
        enum status "queued|sending|retry_wait|sent|failed|awaiting_confirm|confirmed|cancelled|expired"
        string last_error
    }
    OUTBOX_ITEM {
        uuid id PK
        uuid event_id FK
        int attempt_count
        datetime next_attempt_at
        enum kind "capture|callback"
    }
    HITL_REQUEST {
        uuid id PK
        uuid event_id FK
        json payload
        string callback_url
        datetime received_at
        datetime expires_at
        string chosen_option_id
    }
    SETTINGS {
        string locale
        bool haptics
        int history_retention_days
    }
    ENTITLEMENT {
        bool lifetime_pro
        datetime verified_at
    }
```

### 6.2 Yêu cầu dữ liệu

| ID | Yêu cầu |
| :-- | :-- |
| DR-01 | Cơ sở dữ liệu cục bộ mã hóa (SQLite, khóa bảo vệ bởi Keychain/Keystore) [ĐX]. |
| DR-02 | `event_id` là UUID v4, bất biến, dùng làm khóa chống trùng. |
| DR-03 | Secret **không** nằm trong DB; chỉ tham chiếu `secret_ref`. |
| DR-04 | Thời gian lưu UTC ISO-8601, hiển thị theo múi giờ thiết bị. |
| DR-05 | Xóa Profile → xóa Endpoint, secret, Outbox và Lịch sử liên quan (có xác nhận). |
| DR-06 | Không có dữ liệu nào rời thiết bị ngoại trừ các gói gửi tới endpoint người dùng cấu hình (và relay/gateway ở v1.1). |

---

## 7. ĐẶC TẢ GIAO THỨC

> Toàn bộ mục này là **đề xuất triển khai** dựa trên Phụ lục A của BRD; các điểm khác/bổ sung so với BRD được đánh dấu [ĐX].

### 7.1 Request gửi capture

`POST {webhook_url}` – `Content-Type: multipart/form-data`

| Phần | Kiểu | Nội dung |
| :-- | :-- | :-- |
| `metadata` | `application/json` | JSON metadata (7.2) |
| `media` | `image/webp` | Ảnh nhị phân, tên file `{event_id}.webp` |

**Header**

| Header | Giá trị |
| :-- | :-- |
| `X-EveSense-Timestamp` | Epoch giây (UTC) của **lần gửi này** [ĐX] |
| `X-EveSense-Signature` | `v1=<hex chữ thường>` |
| `X-EveSense-Event-Id` | `event_id` |
| `User-Agent` | `EveSense/<version> (<platform>)` |

Chế độ JSON tùy chọn: `Content-Type: application/json`, thân = metadata + `media.file_base64`.

### 7.2 Metadata (JSON)

| Trường | Kiểu | Bắt buộc | Mô tả |
| :-- | :-- | :-- | :-- |
| `event_id` | string | Có | UUID/`evt_…`, bất biến |
| `event_type` | string | Có [ĐX] | `capture` \| `ping` \| `choice` |
| `timestamp` | string | Có | Thời điểm **chụp**, UTC ISO-8601 |
| `profile` | string | Có | Mã/slug Profile |
| `device.platform` | string | Có | `ios` \| `android` |
| `device.device_name` | string | Không | |
| `device.battery_level` | int | Không | 0–100 |
| `context.voice_transcript` | string | Không | Rỗng nếu tắt/không khả dụng |
| `context.ocr_preview_text` | string | Không | Rỗng nếu OCR lỗi |
| `context.location.lat/lng` | number | Điều kiện | Chỉ khi Profile yêu cầu và có quyền |
| `media.mime_type` | string | Có | `image/webp` |
| `media.size_bytes` | int | Có | |
| `media.sha256` | string | Có | Băm nội dung ảnh |
| `media.oversize` | bool | Không [ĐX] | |
| `media.url` | string | Điều kiện | Chỉ khi dùng driver R2/S3/WebDAV (v1.1) |

Ví dụ giữ nguyên Phụ lục A.1 của BRD, bổ sung `"event_type": "capture"`.

### 7.3 Chữ ký HMAC

```
signing_input = X-EveSense-Timestamp + "." + <byte thô của phần metadata>
signature     = HMAC_SHA256(Shared_Secret, signing_input)   // hex, chữ thường
header        = "v1=" + signature
```

- Chữ ký bao phủ ảnh gián tiếp qua `media.sha256` (đúng ý BRD A.1); phía nhận **nên** tự tính SHA-256 phần `media` và so khớp.
- Phía nhận: (1) tính lại chữ ký trên **byte thô** nhận được (không parse lại rồi serialize); (2) so sánh thời gian không đổi (constant-time); (3) từ chối nếu |now − Timestamp| > **5 phút** (RL-04, BR-11); (4) dedupe theo `event_id`.
- Chế độ JSON: `metadata` = toàn bộ thân request.
- Mã lỗi khuyến nghị cho phía nhận: 401 `invalid_signature`, 401 `timestamp_skew`.

### 7.4 Phản hồi HITL

#### 7.4.1 Response của webhook (v1.0)

`HTTP 200`, `Content-Type: application/json`

| Trường | Kiểu | Bắt buộc | Ràng buộc |
| :-- | :-- | :-- | :-- |
| `action` | string | Có | v1.0 chỉ nhận `confirm` |
| `title` | string | Có | ≤ 60 ký tự |
| `summary[]` | `{label, value}` | Không | 0–3 mục |
| `options[]` | `{id, label}` | Có | 2–5 mục; `id` duy nhất; `label` ≤ 30 ký tự |
| `callback_url` | string | Có | HTTPS; cùng host với webhook (FR-HTL-08) |
| `timeout_seconds` | int | Không | Mặc định và trần 15 (v1.0) |

Ví dụ: Phụ lục A.2 của BRD.

#### 7.4.2 Callback lựa chọn

`POST {callback_url}` – `application/json`, có `X-EveSense-Timestamp` và `X-EveSense-Signature` như 7.3.

```json
{
  "event_id": "evt_987fbc82-7104-4b53",
  "event_type": "choice",
  "option_id": "client",
  "chosen_at": "2026-09-30T09:15:41.000Z"
}
```

Mã trả về: 200 nhận; 404/410 hết hạn; 4xx khác lỗi không thử lại; 5xx thử lại.

### 7.5 Payload mã QR ghép nối [ĐX]

`evesense://pair?d=<base64url(JSON)>`

```json
{
  "v": 1,
  "name": "Smart Expense Autopilot",
  "webhook_url": "https://n8n.example.com/webhook/evesense",
  "secret": "<chuỗi ngẫu nhiên ≥ 32 byte, base64url>",
  "profile": { "capture_mode": "invoice", "voice": true, "gps": false, "locale": "vi-VN" },
  "exp": 1790000000
}
```

App **phải** từ chối `v` không hỗ trợ, `exp` đã qua, URL không hợp lệ hoặc HTTP tới host công cộng (FR-PRV-03).

### 7.6 Giao thức MCP (v1.1)

**Tool**

| Tool | Tham số | Kết quả trả về Agent |
| :-- | :-- | :-- |
| `capture_environment` | `prompt: string` | Ảnh (+ transcript nếu có) hoặc lỗi `timeout` / `declined` |
| `scan_document` | `category: string` | Ảnh tài liệu đã nắn + `ocr_preview_text` |
| `request_user_choice` | `question: string`, `options: string[]` | Lựa chọn của người dùng hoặc `timeout` / `declined` |

**Luồng**

1. Relay tạo `request_id`, lưu yêu cầu tạm trong bộ nhớ (kèm `prompt`/`question`).
2. `POST {gateway}/v1/wake` `{route_id, request_id}` ký HMAC – **không** có nội dung khác.
3. Gateway gửi APNs/FCM (payload chỉ có `request_id` và văn bản thông báo cố định, ví dụ "Có yêu cầu từ Agent của bạn").
4. Người dùng chạm thông báo → app `GET {relay}/v1/requests/{request_id}` (xác thực bằng token ghép nối) để lấy `prompt`.
5. App gửi kết quả `POST {relay}/v1/requests/{request_id}/result` (multipart cho ảnh).
6. Relay trả kết quả cho Agent; xóa yêu cầu khỏi bộ nhớ.

Chi tiết ghép nối MCP (cách app nhận `route_id`, token relay) **[TBD – thiết kế ở v1.1]**; xem OI-07.

---

## 8. MÁY TRẠNG THÁI VÀ LUỒNG TUẦN TỰ

### 8.1 Trạng thái `CAPTURE_EVENT`

```mermaid
stateDiagram-v2
    [*] --> queued: chụp xong, ghi Outbox
    queued --> sending: có mạng, tới lượt FIFO
    sending --> sent: HTTP 2xx, không có HITL
    sending --> awaiting_confirm: 2xx + HITL hợp lệ
    sending --> retry_wait: lỗi mạng / 408 / 429 / 5xx
    retry_wait --> sending: hết backoff
    retry_wait --> failed: quá 5 lần
    sending --> failed: 4xx khác
    failed --> queued: người dùng "Gửi lại"
    awaiting_confirm --> confirmed: chọn + callback 200
    awaiting_confirm --> cancelled: chọn Hủy / xóa
    awaiting_confirm --> expired: callback 404/410
    queued --> cancelled: người dùng hoàn tác / xóa
    sent --> [*]
    confirmed --> [*]
    cancelled --> [*]
    expired --> [*]
```

Trạng thái phụ: gửi callback dùng cùng cơ chế Outbox với `kind=callback` (FR-HTL-06).

### 8.2 Tuần tự luồng chính có HITL

```mermaid
sequenceDiagram
    actor U as Người dùng
    participant A as EveSense App
    participant W as Workflow (n8n)
    participant D as Đích (Sheets/Drive)

    U->>A: Giữ nút, nói ngữ cảnh
    A->>A: Nắn viền, nén WebP, STT, OCR, ghi Outbox
    A->>W: POST multipart + HMAC (Timestamp mới)
    W->>W: Xác minh chữ ký, xử lý AI
    alt Cần làm rõ (≤ 15 giây)
        W-->>A: 200 + JSON HITL
        A->>U: Bottom Sheet
        U->>A: Chạm lựa chọn
        A->>W: POST callback_url {option_id} + HMAC
        W->>D: Ghi sổ, lưu ảnh
        W-->>A: 200
    else Không cần
        W->>D: Ghi sổ, lưu ảnh
        W-->>A: 200 (không body HITL)
    end
    A->>A: Xóa ảnh tạm, chấm xanh
```

---

## 9. YÊU CẦU PHI CHỨC NĂNG

Các ngưỡng KPI do BRD để trống có chủ đích (Q9) được giữ **[TBD]**; phần có số liệu lấy nguyên từ BRD.

| ID | Nhóm | Yêu cầu | Đo bằng |
| :-- | :-- | :-- | :-- |
| NFR-PERF-01 | Hiệu năng | Giao diện chụp mượt 60 fps trên thiết bị mục tiêu | Profiler; thiết bị mục tiêu **[TBD]** |
| NFR-PERF-02 | Hiệu năng | Ảnh gửi < 300 KB | Kiểm tra `size_bytes` |
| NFR-PERF-03 | Hiệu năng | Chụp → gửi xong ≈ vài giây khi mạng tốt; mục tiêu ≤ 3 giây tới ghi sổ trong kịch bản hóa đơn (không tính HITL) | Đo end-to-end UC-01; ngưỡng chính thức **[TBD – BO-1/Q9]** |
| NFR-PERF-04 | Hiệu năng | Độ chính xác STT / OCR | **[TBD – Q9]** |
| NFR-REL-01 | Tin cậy | Không mất bản ghi khi mất mạng, tắt app, hết pin | Test kill-app, chế độ máy bay |
| NFR-REL-02 | Tin cậy | Không gửi trùng ở tầng app; phía nhận dedupe theo `event_id` | UC-07 |
| NFR-REL-03 | Tin cậy | Thử lại có kiểm soát theo FR-TXN-05 | Test đơn vị + tích hợp |
| NFR-SEC-01 | Bảo mật | HMAC-SHA256, chống replay (5 phút + `event_id`) | Test vector Phụ lục C |
| NFR-SEC-02 | Bảo mật | Secret trong Keychain/Keystore; không log | Rà soát mã, test |
| NFR-SEC-03 | Bảo mật | TLS bắt buộc với host công cộng; xác minh chứng chỉ chuẩn (không tắt kiểm tra) | Test tích hợp |
| NFR-SEC-04 | Bảo mật | Relay E2E (v1.1), kiểm thử độc lập | Báo cáo kiểm thử |
| NFR-PRI-01 | Quyền riêng tư | Foreground-only, không chụp ngầm | Rà soát + test vòng đời app |
| NFR-PRI-02 | Quyền riêng tư | Khai báo Data Safety theo từng gói | Checklist trước nộp |
| NFR-PRI-03 | Quyền riêng tư | Tuân thủ Nghị định 13/2023/NĐ-CP (thông báo mục đích, quyền xóa, trách nhiệm dữ liệu nhạy cảm) | Rà soát pháp lý |
| NFR-USA-01 | Khả dụng | Onboarding ≤ 3 phút; ≥ 80% người dùng mới kết nối thành công lần đầu (BO-2) | Thử nghiệm người dùng / số liệu (nếu có, không vi phạm FR-PRV-07) |
| NFR-USA-02 | Khả dụng | Thao tác chính 1 chạm; văn bản lỗi dễ hiểu | Heuristic review |
| NFR-COM-01 | Tương thích | iOS/Android đời phổ thông, không cần chip AI cao cấp | Ma trận thiết bị **[TBD]** |
| NFR-ACC-01 | Tiếp cận | Hỗ trợ VoiceOver/TalkBack cho luồng chụp và Bottom Sheet; cỡ chữ hệ thống [ĐX] | Test thủ công |
| NFR-I18N-01 | Đa ngôn ngữ | Giao diện vi/en; chuỗi tách khỏi mã | Kiểm tra bản địa hóa |
| NFR-MNT-01 | Bảo trì | Một codebase Flutter; MCP relay mã nguồn mở có tài liệu | Rà soát |
| NFR-CMP-01 | Tuân thủ | Đạt checklist App Store / Google Play (BO-6) | Checklist nội bộ |

---

## 10. MA TRẬN TRUY VẾT

| BRD | FR / IF tương ứng | UC | Test case |
| :-- | :-- | :-- | :-- |
| BR-01 | FR-CAP-01, 03 | UC-01 | TC-01, 02 |
| BR-02 | FR-CAP-02, FR-VOI-01 | UC-01 | TC-03 |
| BR-03 | FR-CAP-05 | UC-01 | TC-04 |
| BR-04 | FR-CAP-06 | UC-01 | TC-05 |
| BR-05 | FR-VOI-01, 03 | UC-01, 07 | TC-06 |
| BR-06 | FR-CAP-04, FR-PRF-02 | UC-01..03 | TC-07 |
| BR-07 | FR-VOI-02 | UC-01 | TC-08 |
| BR-10 | FR-TXN-01 | UC-01 | TC-09 |
| BR-11 | FR-TXN-02, 06, FR-ERR-04 | UC-01 | TC-10, 11 |
| BR-12 | FR-PAI-01, 02, 05, 06 | UC-06 | TC-12 |
| BR-13 | FR-TXN-03, 04, 07 | UC-07 | TC-13 |
| BR-14 | FR-PAI-03 | UC-06 | TC-14 |
| BR-15 | FR-PRF-03, 04 | – | TC-15 |
| BR-16 | FR-PRF-04, FR-PAI-04 | – | TC-15 |
| BR-17 | FR-TXN-11 | – | (v1.1) |
| BR-18 | FR-TXN-05, FR-ERR-01..05 | UC-01, 07 | TC-16, 17, 18 |
| BR-20 | FR-HTL-01, 02 | UC-05 | TC-19 |
| BR-21 | FR-HTL-03, 05 | UC-05 | TC-20 |
| BR-22 | FR-HTL-05, 06 | UC-05 | TC-20 |
| BR-23 | FR-HTL-04, 07 | UC-05 | TC-21 |
| BR-24 | FR-HTL-10 | – | (v1.1) |
| BR-30..35 | FR-MCP-01..10 | UC-04 | (v1.1) TC-30..33 |
| BR-40, 41 | IF-UI-01, FR-UXR-01, FR-PRF-01 | UC-01 | TC-22 |
| BR-42 | FR-UXR-02 | – | TC-22 |
| BR-43 | FR-UXR-04 | – | (v1.1) |
| BR-50..53 | Phụ lục C (deliverable) | UC-06 | TC-23 |
| BR-60..63 | FR-MON-01..05 | – | TC-24, 25 |
| BR-70 | FR-PRV-01, 03 | UC-01, 06 | TC-26, 27 |
| BR-71 | FR-PRV-04, 05, FR-TXN-10, FR-CAP-08 | – | TC-28 |
| BR-72 | FR-PRV-06 | – | TC-29 |
| BR-73 | FR-PRV-07 | – | Checklist store |
| RL-01 | CON-01, AC-CAP-03, FR-MCP-04 | UC-04 | TC-02, 33 |
| RL-04 | FR-TXN-06, 7.3 | – | TC-10, 11 |
| RL-05 | FR-PRF-03, 05, FR-MON-04 | – | TC-15, 24 |
| RL-06 | FR-HTL-03, 09 | UC-05 | TC-20 |
| RL-07 | FR-HTL-04 | UC-05 | TC-21 |

---

## 11. KẾ HOẠCH NGHIỆM THU VÀ TEST CASE CHÍNH

### 11.1 Tiêu chí Go/No-Go v1.0 (nguyên văn từ BRD Mục 14, gắn test)

| # | Tiêu chí | Test case |
| :-- | :-- | :-- |
| G1 | Luồng khép kín hóa đơn → n8n → (HITL) → Sheets + Drive ổn định | TC-09, 19, 20 |
| G2 | HMAC được xác minh đúng; gói lệch > 5 phút bị từ chối | TC-10, 11 |
| G3 | Gửi offline/online không mất, không trùng | TC-13 |
| G4 | Quá 15 giây, bản ghi không mất | TC-21 |
| G5 | Ghép nối QR thành công trên iOS và Android | TC-12 |
| G6 | Cảnh báo quyền riêng tư, xóa dữ liệu, xoay secret hoạt động | TC-17, 26, 28 |
| G7 | Qua checklist quyền riêng tư; Data Safety đúng từng gói | TC-29 |
| G8 | Hai template chính thức được kiểm thử và có tài liệu | TC-23 |

### 11.2 Test case chính (v1.0)

| ID | Mô tả | Kết quả mong đợi |
| :-- | :-- | :-- |
| TC-01 | Chụp hóa đơn nghiêng | Ảnh phẳng, 4 góc đúng |
| TC-02 | Thử mọi cách để chụp khi app ở nền/màn hình tắt | Không chụp, không ghi âm |
| TC-03 | Giữ nút 5+ giây | Tự dừng ở 5 giây, transcript đầy đủ |
| TC-04 | Ảnh phức tạp (nhiều chữ nhỏ) | < 300 KB hoặc `oversize=true` theo FR-CAP-05 |
| TC-05 | OCR lỗi | Vẫn gửi, `ocr_preview_text` rỗng |
| TC-06 | Máy bay + nói tiếng Việt | STT on-device hoạt động hoặc thông báo không khả dụng |
| TC-07 | Đổi 3 Profile mẫu | Đúng chế độ chụp; Hiện trường yêu cầu GPS |
| TC-08 | Thiết bị không hỗ trợ on-device | Hiện thông báo và xin đồng ý; có thể tắt nói |
| TC-09 | Gửi multipart tới n8n | Nhận đủ `metadata` + `media`, SHA-256 khớp |
| TC-10 | Đổi 1 byte metadata | Phía nhận từ chối chữ ký |
| TC-11 | Gói có Timestamp lệch 6 phút | Phía nhận từ chối; app báo lệch giờ |
| TC-12 | Ghép nối QR iOS + Android | Chấm xanh, gửi thử thành công |
| TC-13 | Offline 3 ảnh rồi bật mạng | Đúng thứ tự, không trùng, không mất |
| TC-14 | Chuyển trạng thái xanh/vàng/đỏ | Chấm hiển thị đúng |
| TC-15 | Free tạo Profile thứ 2 | Mở màn hình nâng cấp; Pro không giới hạn |
| TC-16 | Webhook trả 500 rồi 200 | Thử lại theo backoff, cuối cùng thành công |
| TC-17 | Xoay secret bằng QR mới | Gửi lại thành công với secret mới; bản ghi Outbox không mất |
| TC-18 | Webhook trả 403 | Không tự thử lại; hiện lỗi dễ hiểu |
| TC-19 | Phản hồi HITL sai schema | Bỏ qua yên lặng, bản ghi hoàn tất |
| TC-20 | Chạm lựa chọn Bottom Sheet | Callback ký đúng, âm báo, workflow hoàn tất |
| TC-21 | Workflow trả HITL sau 20 giây | UI không bị chặn; bản ghi vào "Chờ xác nhận" khi phản hồi tới; xử lý sau được |
| TC-22 | Rà soát UI phổ thông | Không có thuật ngữ kỹ thuật |
| TC-23 | Import template vào n8n → QR → chạy end-to-end | Chạy đúng theo tài liệu |
| TC-24 | Mua Lifetime Pro | Mở khóa Profile ngay |
| TC-25 | Restore Purchases trên máy mới | Khôi phục quyền Pro |
| TC-26 | Gửi lần đầu | Hiện cảnh báo nêu URL và loại dữ liệu |
| TC-27 | Endpoint `http://` công cộng | Bị chặn; `http://192.168.x.x` được cảnh báo rồi cho phép |
| TC-28 | Xóa lịch sử/hàng đợi/cấu hình | Dữ liệu biến mất; ảnh tạm bị xóa |
| TC-29 | Rà soát chính sách quyền riêng tư, Data Safety | Khớp hành vi thực tế từng gói |

Test v1.1 (MCP): TC-30 Agent gọi tool → nhận thông báo; TC-31 gateway không chứa nội dung (kiểm tra gói mạng); TC-32 ảnh không qua gateway; TC-33 yêu cầu quá hạn/không chạm thì không thể chụp.

### 11.3 Điều kiện đầu vào cần chuẩn bị

Bộ hóa đơn mẫu (in nghiêng, nhàu, ánh sáng yếu), thiết bị iOS/Android tối thiểu 2 đời máy thấp/cũ, n8n bản tự host, workflow test có nhánh HITL và nhánh chậm > 15 giây.

---

## 12. ĐIỂM MỞ, MÂU THUẪN VÀ RỦI RO PHÁT HIỆN

Khi chuyển BRD → SRS, các điểm sau cần Product Owner quyết định. Mức độ: **Cao** = ảnh hưởng thiết kế lõi/khả năng qua store.

| ID | Mức | Vấn đề | Đề xuất trong SRS | Cần quyết định |
| :-- | :-- | :-- | :-- | :-- |
| OI-01 | **Cao** | **HITL đồng bộ và "Chờ xác nhận" mâu thuẫn ngầm.** BRD nói quá 15 giây thì bản ghi vào "Chờ xác nhận", nhưng khi kết nối đã bị đóng, app không có `options` lẫn `callback_url` để hiển thị lại. | FR-HTL-04: UI thôi chờ sau 15 giây nhưng vẫn đọc phản hồi tới 60 giây; nếu HITL tới muộn thì lưu và đưa vào "Chờ xác nhận". Nếu không có phản hồi thì bản ghi là "Đã gửi". Workflow tự chịu trách nhiệm nếu cần luồng dài (chờ v1.1). | Chấp nhận cách hiểu này hay đưa HITL bất đồng bộ (BR-24) về v1.0? |
| OI-02 | Cao | **"Free tối đa 1 Profile"** (BR-60, RL-05) xung đột với 3 Profile dựng sẵn (BR-06) và thanh vuốt Profile (BR-41). | FR-PRF-03: Free được 1 Profile (chọn 1 trong 3 mẫu). Phương án B: Free có 3 chế độ chụp nhưng chỉ 1 đích webhook. | Chọn A hay B (ảnh hưởng chuyển đổi sang Pro). |
| OI-03 | Trung bình | BR-05 yêu cầu STT tiếng Việt hoạt động khi mạng chập chờn, nhưng BRD 16.3 chưa xác minh được STT tiếng Việt on-device. | FR-VOI-02, 03: fallback + minh bạch + tắt được. | Kết quả spike tuần 1; nếu không có on-device tiếng Việt, cân nhắc bỏ "Free/Pro No Data Collected" cho tính năng nói. |
| OI-04 | Cao | **Quy tắc lệch 5 phút mâu thuẫn hàng đợi offline.** Nếu chữ ký dùng thời điểm chụp thì bản ghi gửi bù sau > 5 phút luôn bị từ chối (UC-07). | 7.1/7.3: header `X-EveSense-Timestamp` = thời điểm gửi, ký lại mỗi lần thử; `timestamp` metadata = lúc chụp; chống replay nhờ dedupe `event_id` phía nhận. | Xác nhận thiết kế; cập nhật Phụ lục A của BRD. |
| OI-05 | Trung bình | BRD viết chữ ký = `timestamp + payload` (BR-11) và `Timestamp + metadata` (A.1) – chưa xác định chuẩn hóa. | 7.3: ký trên byte thô, phân tách bằng dấu chấm. | Xác nhận. |
| OI-06 | Trung bình | **Secret nằm trong mã QR**: ai chụp được QR (màn hình n8n, ảnh chụp màn hình) đều có secret. | FR-PAI-05: QR có hạn `exp`, dùng một lần phía template; hỗ trợ xoay secret. | Chấp nhận mức rủi ro hay dùng trao đổi khóa hai bước. |
| OI-07 | Cao | **Push Gateway "phi trạng thái" vẫn phải giữ ánh xạ `route_id` ↔ push token** (định danh thiết bị). Điều này có thể bị xem là "thu thập" trong Data Safety/Privacy Label và mâu thuẫn "No Data Collected" cho gói Pro khi bật MCP. | FR-MCP-07: nêu rõ trong chính sách; khai báo riêng cho tính năng MCP (v1.1). | Xác minh với định nghĩa hiện hành (BRD 16.3 mục 2). |
| OI-08 | Trung bình | Managed Relay thuê bao cần xác thực quyền thuê bao phía máy chủ – chưa có mô tả (tài khoản? receipt?). | FR-MON-05 đánh dấu, thiết kế ở v1.1. | Chọn cơ chế xác thực. |
| OI-09 | Trung bình | BR-70 và RL-02 nhắc "âm thanh" nhưng schema chỉ có `voice_transcript`; không rõ có gửi âm thanh thô không. | FR-VOI-04: v1.0 không gửi âm thanh thô. | Xác nhận. |
| OI-10 | Thấp | BR-51 phát hành template ở "Tuần 3", nhưng lộ trình Mục 13 xếp BR-50/51 ở Tuần 4. | Theo lộ trình Mục 13. | Thống nhất lịch. |
| OI-11 | Trung bình | Các KPI (BO-4, BO-5, Q9), giá Pro (Q7), thị trường/ngôn ngữ (Q11) còn trống. | Giữ [TBD]; không chặn thiết kế. | Họp chốt. |
| OI-12 | Trung bình | BR-16 cho tùy biến payload; nếu người dùng bỏ trường bắt buộc thì phía workflow (template) sẽ hỏng. | FR-PRF-04: khóa trường bắt buộc. | Xác nhận danh sách trường khóa. |
| OI-13 | Thấp | Chưa có yêu cầu analytics/crash reporting; thêm SDK sẽ ảnh hưởng khai báo dữ liệu. | FR-PRV-07: không tích hợp SDK ở v1.0. | Xác nhận (đồng nghĩa hạn chế đo BO-2, BO-4). |

**Rủi ro lịch:** bảy nhóm chức năng của v1.0 (Mục 4.1–4.10) cộng bộ test và hồ sơ store cho 1 người trong 6–8 tuần rất chặt, đặc biệt FR-HTL, FR-TXN (retry/queue) và FR-ERR-02/03. Nên chạy spike tuần 1 cho: STT tiếng Việt on-device, nắn viền/khử bóng, multipart trên n8n/Make/Zapier (BRD 16.3).

---

## PHỤ LỤC A – DANH MỤC THÔNG BÁO LỖI (v1.0)

| Tình huống | Thông báo người dùng phổ thông | Hành động |
| :-- | :-- | :-- |
| Không có mạng | "Chưa có mạng. Đã lưu, sẽ tự gửi khi kết nối." | Tự động |
| Timeout / 5xx | "Máy chủ chưa phản hồi. Đang thử lại." | Tự thử lại tối đa 5 lần |
| 401 `invalid_signature` | "Mã kết nối không khớp. Hãy ghép nối lại." | Nút "Ghép nối lại" |
| 401 `timestamp_skew` | "Đồng hồ máy lệch giờ. Bật giờ tự động." | Mở cài đặt |
| 403 | "Đích từ chối truy cập." | Nút "Xem chi tiết" |
| 404 | "Không tìm thấy địa chỉ nhận. Kiểm tra workflow đang bật." | Nút "Sửa kết nối" |
| 413 | "Ảnh quá lớn cho đích nhận." | Gợi ý bật chế độ khác / xem chi tiết |
| 429 | "Đích đang quá tải. Thử lại sau." | Tự thử lại, tôn trọng `Retry-After` |
| HITL sai schema | (không hiển thị cho người dùng phổ thông) | Ghi nhật ký cục bộ |
| QR không hợp lệ/hết hạn | "Mã QR không hợp lệ hoặc đã hết hạn." | Quét lại |
| HTTP tới host công cộng | "Địa chỉ này không mã hóa. EveSense không gửi dữ liệu tới đó." | Sửa địa chỉ |

## PHỤ LỤC B – QUYỀN HỆ ĐIỀU HÀNH VÀ CHUỖI MÔ TẢ

| Quyền | Khi nào xin | Chuỗi mô tả gợi ý (vi) |
| :-- | :-- | :-- |
| Camera | Lần đầu chụp | "EveSense dùng camera để chụp ảnh khi bạn chạm nút chụp. Ảnh chỉ được gửi tới địa chỉ bạn cấu hình." |
| Micro + nhận dạng giọng nói | Lần đầu giữ nút | "EveSense dùng micro khi bạn giữ nút để chuyển lời nói thành văn bản ghi chú. Không ghi âm khi bạn không thao tác." |
| Vị trí (khi dùng ứng dụng) | Chỉ khi Profile yêu cầu GPS | "Đính kèm vị trí vào bản ghi của Profile này." |
| Thông báo | Lần đầu ghép MCP (v1.1) | "Nhận yêu cầu từ Agent của bạn. Chỉ chụp khi bạn chạm thông báo." |

Không xin quyền: danh bạ, thư viện ảnh (ghi), theo dõi quảng cáo.

## PHỤ LỤC C – YÊU CẦU CHO TEMPLATE (DELIVERABLE NGOÀI APP)

Áp dụng cho BR-50..53 và Phụ lục B của BRD.

| ID | Yêu cầu |
| :-- | :-- |
| TPL-01 | Mỗi template là file `.json` import được vào n8n/Make/Zapier, kèm README (vi/en) và ảnh chụp workflow. |
| TPL-02 | Có bước **xác minh HMAC** (byte thô) và kiểm tra Timestamp ±5 phút; có test vector (secret, timestamp, metadata mẫu → chữ ký mong đợi). |
| TPL-03 | Có bước **dedupe theo `event_id`**. |
| TPL-04 | Có nhánh HITL mẫu dùng node trả phản hồi (ví dụ *Respond to Webhook* trong n8n) với JSON đúng 7.4.1 và cấu hình `callback_url`. |
| TPL-05 | Sinh **mã QR ghép nối** theo 7.5 (có `exp`). |
| TPL-06 | Ghi rõ hạn mức kích thước body/multipart của nền tảng (xác minh theo BRD 16.3 mục 3). |
| TPL-07 | Ghi rõ trách nhiệm dữ liệu: API key AI (BYOK) và dữ liệu nhạy cảm do người dùng chịu. |
| TPL-08 | Phát hành v1.0: *Smart Expense Autopilot*, *Physical Second Brain*. v1.1: *Claude Desktop Eye*, *Quick Home Inventory*, *Field Incident* (Jira + Slack). |

## PHỤ LỤC D – THUẬT NGỮ

| Thuật ngữ | Giải thích |
| :-- | :-- |
| Profile | Cấu hình chế độ chụp + đích webhook |
| Outbox | Hàng đợi gửi bền trong app |
| HITL | Human-in-the-Loop – người dùng xác nhận giữa quy trình tự động |
| Push Gateway | Dịch vụ chuyển tín hiệu đánh thức APNs/FCM, không mang nội dung người dùng |
| Managed Relay | Relay MCP do developer vận hành, E2E, chỉ chuyển tiếp |
| BYOK | Dùng API key AI của chính người dùng |
| MoSCoW | Phân loại ưu tiên Must/Should/Could |
| [ĐX] / [TBD] | Đề xuất của SRS / Chưa có dữ liệu |
