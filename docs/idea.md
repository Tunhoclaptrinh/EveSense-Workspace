# TÀI LIỆU ĐẶC TẢ SẢN PHẨM & KIẾN TRÚC HỆ THỐNG

## Ứng dụng: EveSense (Ambient Multimodal Sensing & Action Node)
-- EveSense - Node cảm biến IO, điều khiển Agent/Tự động hóa



---

### MỤC LỤC

1. Bối cảnh ra đời và Vấn đề cốt lõi (The Why)
2. Định nghĩa sản phẩm & Triết lý thiết kế (The What)
3. Các luồng vận hành cốt lõi (Core Mechanisms)
4. Kịch bản ứng dụng thực tế chi tiết (Real-World Scenarios)
5. Thiết kế trải nghiệm người dùng (UX/UI Specifications)
6. Kiến trúc kỹ thuật & Ngăn xếp công nghệ (Tech Stack)
7. Cơ chế bảo mật, Ủy quyền & Tuân thủ chợ ứng dụng
8. Hệ sinh thái mẫu "Cắm và Chạy" (Plug & Play Templates)
9. Mô hình thương mại hóa & Lộ trình thực thi tinh gọn

---

### I. BỐI CẢNH RA ĐỜI VÀ VẤN ĐỀ CỐT LÕI (THE WHY)

#### 1. Sự đứt gãy giữa Trí tuệ Nhân tạo và Thế giới Vật lý

Trong kỷ nguyên phát triển của các mô hình ngôn ngữ lớn (LLM) và các tác tử tự trị (AI Agents), khả năng phân tích, tổng hợp và thực thi tác vụ số đã đạt mức độ rất cao. Người dùng có thể yêu cầu AI viết mã nguồn, phân tích báo cáo tài chính hoặc tự động hóa công việc qua các nền tảng như n8n, Make, Zapier hay Claude Desktop.

Tuy nhiên, toàn bộ các luồng tự động hóa này đang bị **"giam hãm" bên trong không gian số**. AI không thể tự mình nhìn thấy thế giới thực nếu không có người nhập dữ liệu thủ công:

* Một tờ hóa đơn ăn trưa trên bàn.


* Mã lỗi hiển thị nhấp nháy trên máy móc ở công xưởng.
* Một đồng hồ công tơ điện gắn trên tường.
* Góc phòng vừa cất tài liệu quan trọng.

Để đưa những thông tin này vào hệ thống tự động, người dùng hiện nay phải trải qua quy trình rất cồng kềnh: Mở ứng dụng chụp ảnh $\rightarrow$ Lưu vào thư viện $\rightarrow$ Mở ứng dụng chat hoặc web $\rightarrow$ Đính kèm ảnh $\rightarrow$ Gõ bàn phím giải thích bối cảnh $\rightarrow$ Chờ xử lý. Quy trình này triệt tiêu hoàn toàn tính tiện lợi của tự động hóa.

#### 2. Tại sao các trợ lý Big Tech (Siri, Google Assistant, Google Lens) không giải quyết được?

Nhiều người sẽ đặt câu hỏi: *"Tại sao không dùng luôn Hey Siri hay OK Google?"*. Câu trả lời nằm ở bản chất kiến trúc của các tập đoàn công nghệ lớn:

* **Hệ sinh thái đóng kín (Walled Gardens):** Google hay Apple xây dựng trợ lý nhằm giữ chân người dùng trong dịch vụ của họ. Dữ liệu chụp từ Google Lens chỉ để tìm kiếm mua sắm hoặc lưu vào Google Keep/Drive; Apple Visual Intelligence chỉ liên kết với Apple Notes, Calendar hay Reminders. Họ không cho phép người dùng bắn thẳng dữ liệu thô vào một cơ sở dữ liệu Notion cá nhân, một máy chủ n8n tự host hay một kho lưu trữ NAS tại nhà.


* **Thiếu tính tất định nghiệp vụ (Non-Deterministic):** Trợ lý của Big Tech vận hành theo kiểu trò chuyện xác suất. Hôm nay bạn bảo *"Lưu hóa đơn này"*, nó có thể tạo ghi chú; ngày mai nó lại mở trang tìm kiếm web. Trong quản lý công việc và tài chính, người dùng cần một quy trình **tất định 100%**: Hóa đơn chụp xong bắt buộc phải bóc tách đúng các trường dữ liệu và ghi đúng vào cột chỉ định.


* **Phân mảnh thiết bị:** Apple Visual Intelligence chỉ hỗ trợ các dòng máy cao cấp nhất (như iPhone 15 Pro trở lên). Một hộ gia đình hay một đội ngũ nhỏ dùng nhiều hệ điều hành khác nhau (người dùng Android tầm trung, người dùng iPhone đời cũ) hoàn toàn bị cô lập.



**$\rightarrow$ EveSense ra đời để lấp đầy khoảng trống này:** Trở thành một **chiếc cầu nối mở**, biến camera và micro của mọi chiếc điện thoại thông minh thành một **nút cảm biến ngoại vi chuyên dụng** cho mọi hệ thống tự động hóa.

---

### II. ĐỊNH NGHĨA SẢN PHẨM & TRIẾT LÝ THIẾT KẾ (THE WHAT)

**EveSense** (*Ambient Environmental Vision & Event Sensing Node*) là ứng dụng di động đa nền tảng đóng vai trò là một **mắt xích thu nhận thị giác và âm thanh ngữ cảnh** cho các quy trình tự động hóa cá nhân và tác tử AI.

#### Ba nguyên lý thiết kế tối thượng:

1. **Giao thức Mở & Toàn quyền Dữ liệu (Open Protocol & Data Sovereignty):**
EveSense không sở hữu dữ liệu của người dùng. Ứng dụng không bắt buộc lưu dữ liệu trên đám mây của nhà phát triển. Người dùng có toàn quyền định tuyến dữ liệu về bất kỳ máy chủ nào họ muốn: n8n, Make, webhook cá nhân, Claude Desktop qua Model Context Protocol (MCP), hoặc lưu thẳng lên Google Drive, S3, NAS cá nhân.


2. **Thiết kế phân tầng "Hai bộ mặt" (Dual-Layer UX):**
* *Mặt ngoài (Dành cho người dùng phổ thông):* Giao diện như một chiếc camera chụp ảnh tối giản, chỉ có nút chụp và nút nói. Hoạt động theo cơ chế 1-chạm, không chứa bất kỳ thuật ngữ kỹ thuật phức tạp nào.
* *Mặt sâu (Dành cho dân công nghệ & Power Users):* Bộ điều phối webhook đa luồng, trình tùy biến cấu trúc JSON Payload, máy chủ MCP cục bộ, cấu hình mã hóa bảo mật.




3. **Tối ưu chi phí hạ tầng (Zero Cloud Compute Burden):**
Ứng dụng được thiết kế để nhà phát triển độc lập (Solo Dev) không phải gánh chi phí GPU suy luận AI đám mây đắt đỏ. Các tác vụ nhẹ (nắn viền tài liệu, OCR chữ thô, nhận diện giọng nói) được xử lý ngay trên chip của điện thoại; các tác vụ thông minh chuyên sâu được chuyển giao cho API của người dùng (BYOK) hoặc hệ thống tự động hóa tự host.



---

### III. CÁC LUỒNG VẬN HÀNH CỐT LÕI (CORE MECHANISMS)

Hệ thống hoạt động dựa trên 3 cơ chế tương tác linh hoạt:

#### 1. Luồng Chủ động: Chụp + Nói (Outbound Snap & Talk Trigger)

* **Thao tác:** Người dùng mở app, giơ máy về phía vật thể.
* **Cử chỉ:**
* *Chạm nhanh (Tap):* Camera chụp và tự động căn chỉnh tài liệu.
* *Nhấn giữ và Nói (Press-to-Talk):* Vừa chụp ảnh, vừa ghi âm câu lệnh bối cảnh ngắn trong 2–5 giây.




* **Thực thi:** Điện thoại chuyển âm thanh thành văn bản ngay lập tức, đóng gói cùng bức ảnh đã tối ưu dung lượng và gửi thẳng tới Webhook của người dùng.



#### 2. Luồng Xác thực ngược: Con người kiểm duyệt (Human-in-the-Loop Dialog)

* **Vấn đề:** Khi AI xử lý ảnh, có những thông tin không chắc chắn hoặc cần quyết định phân loại mang tính chủ quan của con người.


* **Giải pháp của EveSense:** Khi Webhook nhận ảnh và AI phân tích xong, nếu hệ thống tự động hóa cần làm rõ, nó sẽ gửi một phản hồi HTTP có cấu trúc ngược lại cho app.


* **Hiển thị:** Màn hình điện thoại lập tức nảy lên một hộp thoại ngắn (Bottom Sheet) với các nút bấm trắc nghiệm hoặc thanh trượt xác nhận. Người dùng chỉ cần chạm chọn phương án là dữ liệu hoàn tất quy trình.



#### 3. Luồng Bị động: Agent kích hoạt Camera (Inbound MCP Tool Node)

* **Bối cảnh:** Người dùng đang ngồi làm việc trên máy tính với Claude Desktop hoặc Cursor.


* **Cơ chế:** Thông qua chuẩn **Model Context Protocol (MCP)**, EveSense đăng ký một công cụ có tên `capture_environment` hoặc `scan_document` với AI Agent trên máy tính.


* **Thực thi:** Khi người dùng chat trên máy tính: *"Claude ơi, hãy xem giúp tôi linh kiện trên bàn là loại nào"*, Claude tự gọi công cụ MCP. Điện thoại của người dùng rung nhẹ kèm thông báo đẩy. Chạm vào thông báo, camera bật lên chụp một bức ảnh và đẩy ngược lại vào cửa sổ trò chuyện trên máy tính.



---

### IV. KỊCH BẢN ỨNG DỤNG THỰC TẾ CHI TIẾT (REAL-WORLD SCENARIOS)

#### Kịch bản 1: Số hóa Chi tiêu & Hóa đơn tự động (Automated Expense Tracker)

* **Nhân vật:** Anh Hoàng – nhân viên kinh doanh thường xuyên đi ăn tiếp khách và thanh toán chứng từ.
* **Cách làm truyền thống:** Giữ một xấp hóa đơn giấy trong ví, cuối tháng ngồi gõ từng số tiền vào Excel, tìm xem hóa đơn nào của khách hàng nào, dễ thất lạc.
* **Với EveSense:**
1. Sau bữa ăn trưa tại quán cà phê, anh Hoàng mở EveSense.
2. Anh giữ nút chụp, hướng vào hóa đơn và nói: *"Tiếp khách công ty – Anh Tuấn đối tác Nam Á"*.
3. Anh thả tay. Máy ảnh tự động nắn thẳng góc tờ hóa đơn, khử bóng bàn ăn, trích xuất text thô.


4. Gói tin được gửi tới máy chủ n8n cá nhân của anh Hoàng. Mô hình AI bóc tách:


* *Đơn vị:* The Coffee House.
* *Tổng tiền:* 165.000 VNĐ.
* *Mã số thuế:* 0313...
* *Ngữ cảnh âm thanh:* "Tiếp khách công ty – Anh Tuấn đối tác Nam Á".




5. AI tự động ghi một dòng mới vào Google Sheets tài chính, tự gán danh mục "Chi phí ngoại giao", đồng thời lưu bức ảnh hóa đơn rõ nét vào thư mục Google Drive mang tên `Hoa_Don_Thang_09_2026`. Toàn bộ quá trình diễn ra trong 3 giây.



#### Kịch bản 2: Bộ nhớ Vật lý Cá nhân (Physical Second Brain)

* **Nhân vật:** Chị Lan – người thường xuyên quên vị trí các giấy tờ quan trọng và đồ dùng gia đình.
* **Với EveSense:**
1. Khi cất hợp đồng bảo hiểm nhân thọ vào ngăn tủ thứ hai của bàn làm việc, chị Lan mở app, lia máy vào ngăn kéo, giữ nút nói: *"Cất hợp đồng bảo hiểm Manulife ở ngăn kéo thứ hai bàn làm việc phòng ngủ"*.
2. EveSense chụp ảnh ngăn tủ, đính kèm câu nói và tọa độ vị trí trong nhà, gửi vào cơ sở dữ liệu Notion cá nhân.


3. Ba tháng sau, khi cần tìm lại hợp đồng, chị chỉ cần gõ vào ô tìm kiếm trên máy tính hoặc hỏi bot Telegram: *"Hợp đồng Manulife để ở đâu?"*. Hệ thống lập tức trả về bức ảnh chụp ngăn kéo kèm thời gian chính xác đã cất.



#### Kịch bản 3: Kỹ thuật viên Ghi nhận Sự cố Hiện trường (Field Incident Logging)

* **Nhân vật:** Anh Đức – kỹ sư bảo trì máy móc tại nhà máy sản xuất.
* **Với EveSense:**
1. Phát hiện một máy nén khí báo đèn đỏ mã lỗi `E-402`, anh giơ máy lên, giữ nút nói: *"Bơm thủy lực số 3 quá áp, dầu rò nhẹ ở van xả"*.
2. EveSense gửi hình ảnh hiện trường kèm đoạn thoại mô tả ngắn đến hệ thống ERP nội bộ.


3. Workflow kích hoạt: AI nhận diện biển số máy từ ảnh chụp, tổng hợp văn bản mô tả của anh Đức thành phiếu yêu cầu bảo trì chuẩn mực (Maintenance Ticket), tự động tạo công việc trên Jira và gửi thông báo khẩn cấp vào kênh Slack của đội bảo dưỡng.





---

### V. THIẾT KẾ TRẢI NGHIỆM NGƯỜI DÙNG (UX/UI SPECIFICATIONS)

#### 1. Màn hình Chụp thông minh (Smart Capture Viewport)

* **Thiết kế không viền:** 90% diện tích màn hình là khung ngắm camera trực tiếp.
* **Nút bấm trung tâm (Multimodal Action Trigger):**
* Thiết kế hình tròn lớn đặt ở đáy màn hình.
* Vòng tròn có hiệu ứng sóng âm (Audio Visualizer Waves) nhấp nháy phát sáng khi người dùng giữ nút và nói, tạo phản hồi thị giác trực quan rằng giọng nói đang được ghi nhận.




* **Thanh chọn Hồ sơ nhanh (Profile Carousel):**
* Nằm ngay phía trên nút chụp, cho phép trượt ngang để đổi mục đích:
* `[Hóa đơn]` $\rightarrow$ Bật chế độ quét tài liệu, lọc tương phản cao.
* `[Ghi nhớ đồ]` $\rightarrow$ Bật chế độ chụp vật thể toàn cảnh.
* `[Hiện trường]` $\rightarrow$ Bật chế độ chụp chi tiết sắc nét cao kèm GPS.




* **Chỉ báo trạng thái kết nối:** Một chấm tròn nhỏ màu xanh lá góc trên bên phải báo hiệu hệ thống tự động hóa (Webhook/MCP) đang sẵn sàng tiếp nhận.

#### 2. Khung Tương tác Xác thực Ngược (Dynamic Confirmation Sheet)

* Khi workflow phía sau cần người dùng xác nhận thông tin, một tấm thẻ (Modal Bottom Sheet) sẽ trượt lên từ đáy màn hình mà không che khuất hoàn toàn ảnh vừa chụp:
* **Tiêu đề:** Tên tác vụ (Ví dụ: *"Kiểm tra danh mục chi tiêu"*).
* **Thông tin tóm tắt:** Hiển thị 2–3 trường dữ liệu then chốt do AI trích xuất (Tên cửa hàng, Số tiền).


* **Các nút lựa chọn nhanh (Quick Action Chips):** Các nút bấm do chính workflow trả về dưới dạng JSON, ví dụ: `[Chi tiêu cá nhân]`, `[Chi phí tiếp khách]`, `[Hủy bỏ]`.


* Người dùng bấm 1 chạm, tấm thẻ trượt xuống và biến mất. Ứng dụng phát một tiếng "bíp" nhẹ báo hiệu thành công.



#### 3. Trải nghiệm Ghép nối 1 Giây (Zero-Touch Onboarding)

* Người dùng không bao giờ phải nhập các chuỗi ký tự loằng ngoằng như `[https://my-automation.domain/webhook/v1/abc-xyz](https://my-automation.domain/webhook/v1/abc-xyz)`.
* Toàn bộ việc cài đặt diễn ra bằng cách: **Bấm nút Quét mã $\rightarrow$ Quét mã QR do Template n8n hoặc Claude Desktop sinh ra $\rightarrow$ Xong.**

---

### VI. KIẾN TRÚC KỸ THUẬT & NGĂN XẾP CÔNG NGHỆ (TECH STACK)

Sơ đồ khối cấu trúc toàn hệ thống:

```
[ THẾ GIỚI VẬT LÝ: Hóa đơn, Vật thể, Giọng nói ]
                       │
                       ▼
┌─────────────────────────────────────────────────────────────┐
│              ỨNG DỤNG DI ĐỘNG EVESENSE                      │
│                                                             │
│  [ Google ML Kit Scanner ]  ───►  [ Nắn viền / Khử bóng ]   │
│  [ Native Speech Framework] ───►  [ Chuyển Voice -> Text ]  │
│  [ SQLite / Isar Cache ]    ───►  [ Hàng đợi gửi Offline ]  │
│  [ Crypto Engine ]          ───►  [ Ký số HMAC-SHA256 ]     │
└──────────────┬───────────────────────────────▲──────────────┘
               │                               │
       (Gửi Webhook Payload)           (Phản hồi hỏi đáp ngược)
               │                               │
               ▼                               │
┌──────────────────────────────────────────────┴──────────────┐
│        CỔNG TỰ ĐỘNG HÓA & AGENT (DO NGƯỜI DÙNG SỞ HỮU)      │
│                                                             │
│  ┌────────────────────────┐    ┌─────────────────────────┐  │
│  │     Máy chủ n8n / Make │    │  Claude Desktop / Local │  │
│  │    (Workflow Automation│    │   (MCP Server Relay)    │  │
│  └───────────┬────────────┘    └────────────┬────────────┘  │
│              │                              │               │
│              ▼                              ▼               │
│     [ Mô hình VLM/LLM ]            [ CSDL / Lưu trữ ]       │
│    (OpenAI / Claude / Qwen)       (Notion, Sheets, Drive)   │
└─────────────────────────────────────────────────────────────┘

```

#### 1. Tầng Thiết bị Di động (Mobile Edge Layer)

* **Framework giao diện:** Flutter (Dart). Lựa chọn Flutter giúp solo dev duy trì một codebase duy nhất cho cả iOS và Android mà vẫn đảm bảo hiệu năng 60fps mượt mà.
* **Xử lý tài liệu chuyên dụng:**
* *Android:* Google ML Kit Document Scanner API.
* *iOS:* Apple VisionKit (`VNDocumentCameraViewController`).
* *Chức năng:* Tự phát hiện bốn góc của tờ giấy, thực hiện phép biến đổi phối cảnh 2D để trải phẳng tài liệu, khử bóng ngón tay và nén ảnh về định dạng WebP với dung lượng dưới 300KB.


* **Xử lý Giọng nói Cục bộ (Edge Speech-to-Text):**
* Tận dụng Speech Recognizer tích hợp sẵn của iOS (SFSpeechRecognizer) và Android (SpeechRecognizer).


* Độ trễ nhận diện cực thấp, hoạt động ổn định kể cả khi mạng chập chờn, hỗ trợ tiếng Việt rất chuẩn xác mà không tốn chi phí API của bên thứ ba.





#### 2. Tầng Giao thức Mạng & Truyền dữ liệu (Protocol Layer)

##### Chế độ Webhook Outbound:

* Payload gửi đi được cấu trúc theo định dạng JSON chuẩn mực:

```json
{
  "event_id": "evt_987fbc82-7104-4b53",
  "timestamp": "2026-09-23T09:15:30.000Z",
  "profile": "expense_manager",
  "device": {
    "platform": "ios",
    "device_name": "iPhone 16",
    "battery_level": 82
  },
  "context": {
    "voice_transcript": "Ăn trưa tiếp khách anh Tuấn công ty Nam Á",
    "ocr_preview_text": "THE COFFEE HOUSE\nHOA DON BAN HANG\nTong: 165.000VND",
    "location": { "lat": 10.7769, "lng": 106.7009 }
  },
  "media": {
    "mime_type": "image/webp",
    "file_base64": "UklGRiQAAABXRUJQVlA4IBgAAAAwAQCdASoBAAEAAQAcJaQAA3AA..."
  }
}

```

##### Chế độ Model Context Protocol (MCP Server):

* Để kết nối với Claude Desktop hoặc Cursor, một tiến trình Node.js siêu nhẹ được cung cấp: `@evesense/mcp-relay`.


* Tiến trình này đóng vai trò MCP Server qua giao thức chuẩn stdio hoặc Server-Sent Events (SSE).


* Các công cụ (Tools) được khai báo cho LLM:
* `capture_environment(prompt)`: Kích hoạt điện thoại chụp góc nhìn xung quanh.


* `scan_document(category)`: Kích hoạt chế độ quét tài liệu độ nét cao.


* `request_user_choice(question, options)`: Đẩy câu hỏi trắc nghiệm lên điện thoại người dùng.





---

### VII. CƠ CHẾ BẢO MẬT, ỦY QUYỀN & TUÂN THỦ CHỢ ỨNG DỤNG

#### 1. Cơ chế Ủy quyền & Ký số HMAC (Zero-Trust Security)

Để ngăn chặn việc kẻ xấu bắn các gói tin rác vào Webhook của người dùng:

* Trong quá trình quét mã QR ghép nối ban đầu, điện thoại và máy chủ tự động thống nhất một chuỗi bí mật ngẫu nhiên: `Shared_Secret_Key`.
* Mỗi khi gửi dữ liệu, EveSense tính toán một chữ ký mật mã theo chuẩn HMAC-SHA256:

$$\text{X-EveSense-Signature} = \text{HMAC-SHA256}(\text{Shared\_Secret\_Key}, \text{Timestamp} + \text{Payload})$$


* Phía máy chủ n8n/Make chỉ cần so khớp chữ ký này. Nếu không trùng khớp hoặc timestamp bị lệch quá 5 phút (chống tấn công Replay Attack), gói tin sẽ bị hủy ngay lập tức.

#### 2. Tuân thủ Quy định Kiểm duyệt của Apple & Google (Store Compliance)

Một trong những lý do khiến các app camera bị từ chối duyệt (App Rejection) là vấn đề xâm phạm quyền riêng tư. EveSense tuân thủ nghiêm ngặt các ranh giới kỹ thuật:

* **Chính sách Không chụp lén (Foreground Operation Policy):** Cả iOS và Android đều cấm ứng dụng chụp ảnh ngầm khi màn hình tắt. EveSense không cố gắng luồn lách qua các lỗ hổng hệ thống. Mọi hành vi chụp ảnh **bắt buộc phải do người dùng chủ động bấm** trên màn hình, hoặc bấm từ một thông báo tương tác (Actionable Notification) do hệ thống gửi về.


* **Khai báo Minh bạch Quyền hạn:**
* `NSCameraUsageDescription`: *"EveSense sử dụng camera để quét tài liệu và ghi nhận hình ảnh vật thể theo quy trình tự động hóa cá nhân do bạn thiết lập."*
* `NSMicrophoneUsageDescription`: *"EveSense sử dụng microphone để thu âm câu lệnh bối cảnh ngắn khi bạn nhấn giữ nút chụp."*


* **Chính sách Dữ liệu An toàn (Data Safety Declaration):** Khai báo trạng thái **"No Data Collected"** (Không thu thập dữ liệu về máy chủ nhà phát triển), vì toàn bộ hình ảnh và âm thanh được gửi trực tiếp đến URL máy chủ do chính người dùng sở hữu.

---

### VIII. HỆ SINH THÁI MẪU "CẮM VÀ CHẠY" (PLUG & PLAY TEMPLATES)

Để người dùng không am hiểu kỹ thuật vẫn có thể sử dụng ngay sau 3 phút, bạn cần cung cấp sẵn các gói Template cấu hình 1-chạm:

| Bộ Template | Công nghệ tự động | Đích đến của dữ liệu | Mô tả luồng vận hành |
| --- | --- | --- | --- |
| **Smart Expense Autopilot** | n8n / Make | Google Sheets & Google Drive | Bóc tách hóa đơn, phân loại thuế/tiền, tự ghi sổ và lưu file ảnh.

 |
| **Physical Second Brain** | n8n | Notion Database / Obsidian | Lưu vị trí đồ đạc, hợp đồng, số seri thiết bị vào kho tri thức cá nhân.

 |
| **Claude Desktop Eye** | Claude MCP | Cửa sổ trò chuyện Claude Desktop | Biến camera điện thoại thành mắt đọc cho Claude khi đang lập trình hoặc nghiên cứu.

 |
| **Quick Home Inventory** | Make / Zapier | Airtable | Chụp tem thiết bị điện tử, tự động trích xuất mã model, hạn bảo hành và giá tiền. |

*Người dùng chỉ cần tải file `.json` của template về, bấm nút Import vào n8n, màn hình n8n sẽ hiện ra một mã QR. Người dùng mở app EveSense quét mã này là hệ thống lập tức thông suốt.*

---

### IX. MÔ HÌNH THƯƠNG MẠI HÓA & LỘ TRÌNH THỰC THI TINH GỌN

#### 1. Mô hình Doanh thu Tinh gọn (Monetization Strategy)

* **Bản Miễn phí (Free Tier):**
* Đầy đủ tính năng chụp, nắn viền tài liệu và nhận diện giọng nói.


* Cung cấp sẵn 1 Profile kết nối Webhook duy nhất (đáp ứng trọn vẹn nhu cầu ghi chép hóa đơn cá nhân hàng ngày).


* **Bản Trả phí một lần (EveSense Lifetime Pro - In-App Purchase):**
* *Mức giá đề xuất:* 14.99 USD hoặc 19.99 USD (Mua đứt trọn đời).
* *Quyền lợi:* Tạo không giới hạn số lượng Profile; mở khóa Widget màn hình khóa; hỗ trợ gán phím Action Button trên iPhone; tích hợp driver đẩy ảnh trực tiếp lên Cloudflare R2 / AWS S3 / WebDAV cá nhân mà không qua trung gian.




* **Dịch vụ Đám mây Ủy thác (Managed MCP Relay Cloud - Thuê bao):**
* *Mức giá đề xuất:* 2.99 USD / tháng.
* *Đối tượng:* Dành cho những người dùng muốn kết nối điện thoại với Claude Desktop hoặc các dịch vụ đám mây từ xa mà không biết cách cấu hình máy chủ cục bộ hoặc không muốn mở port modem mạng. Bạn vận hành một máy chủ chuyển tiếp mã hóa đầu-cuối (E2E Encrypted Relay Server) để cung cấp đường truyền ổn định.



#### 2. Lộ trình Triển khai 4 Tuần dành cho Solo Dev

* **Tuần 1: Xây dựng Nhân Ứng dụng & Xử lý Cảm biến (Core Engine)**
* Khởi tạo dự án Flutter đa nền tảng.


* Tích hợp bộ công cụ Google ML Kit Document Scanner cho camera.
* Tích hợp bộ lắng nghe giọng nói gốc (Native Speech-to-Text).


* Hoàn thiện cơ chế chụp: Giữ nút để ghi âm, thả tay để đóng gói ảnh và chữ.




* **Tuần 2: Xây dựng Giao thức Kết nối & Tương tác Xác thực**
* Lập trình mô-đun gửi HTTP POST Webhook kèm chữ ký số HMAC-SHA256.
* Xây dựng giao diện thẻ trượt (Dynamic Bottom Sheet) để nhận phản hồi từ n8n và hiển thị các nút bấm xác nhận cho người dùng.


* Kiểm thử luồng khép kín: Chụp hóa đơn $\rightarrow$ n8n bóc tách $\rightarrow$ Trả câu hỏi xác nhận về app $\rightarrow$ Người dùng bấm chọn $\rightarrow$ Dữ liệu vào Google Sheets.




* **Tuần 3: Đóng gói Bản mẫu (Templates) & Cầu nối MCP**
* Xây dựng tính năng quét mã QR để nạp toàn bộ thông tin kết nối chỉ trong 1 giây.
* Xuất bản mã nguồn mở gói thư viện npm `@evesense/mcp-relay` cho người dùng Claude Desktop.


* Hoàn thiện 2 bộ template mẫu n8n: *Hóa đơn chi tiêu* và *Ghi nhớ đồ đạc*.


* **Tuần 4: Phát hành Chợ Ứng dụng & Ra mắt Cộng đồng**
* Chuẩn bị tài liệu hình ảnh, video mô tả ngắn 45 giây và gửi duyệt ứng dụng lên App Store và Google Play.
* Đăng bài giới thiệu chi tiết kèm mã nguồn template lên các diễn đàn công nghệ:
* Cộng đồng n8n (Diễn đàn n8n, subreddit `r/n8n`).


* Cộng đồng Tự động hóa và Tự host (`r/selfhosted`, `r/LocalLLaMA`).
* Các hội nhóm Notion, Obsidian và cộng đồng Indie Hackers.





---

### TỔNG KẾT

EveSense không cố gắng trở thành một trợ lý toàn năng trò chuyện phiếm đàm như Siri hay Google Assistant. Sức mạnh và giá trị cốt lõi của EveSense nằm ở tính **kỷ luật, sự mở rộng và trao quyền tự chủ**: Biến một thao tác đời thực đơn giản *(Chụp một bức ảnh + Nói một câu ngắn)* thành một gói dữ liệu chuẩn mực kích hoạt hàng loạt chuỗi hành động tự động phức tạp phía sau. Đây là sản phẩm có phạm vi triển khai vừa vặn cho một lập trình viên độc lập, giải quyết đúng nỗi đau thực tế của cộng đồng tự động hóa hiện đại.
