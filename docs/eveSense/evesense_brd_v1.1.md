# BUSINESS REQUIREMENTS DOCUMENT (BRD)

## EveSense – Ambient Multimodal Sensing & Action Node

> **Cập nhật định hướng 20/10/2026:** Product Owner xác nhận EveSense là hub input/output tùy biến theo tư tưởng template-first, phục vụ người dùng phổ thông đến power user; dữ liệu nghiệp vụ chính ở hệ thống đích. Xem [bản làm rõ sản phẩm và nghiệp vụ](evesense_product_refinement_v0_1.md) để phân biệt nội dung đã xác nhận với đề xuất phạm vi và các điểm cần sửa. BRD bên dưới chưa được đồng bộ thành đặc tả của định hướng mới.

| **Mục**             | **Nội dung**                                              |
| :------------------ | :-------------------------------------------------------- |
| Phiên bản           | 1.1 – Đã cập nhật theo các quyết định ở Mục 16            |
| Ngày lập            | 30/09/2026                                                |
| Nguồn               | `idea.md` – Tài liệu đặc tả sản phẩm & kiến trúc hệ thống |
| Người lập / Sponsor | *[điền tên]*                                              |
| Trạng thái          | Draft – chờ họp chốt KPI, giá bán, thị trường mục tiêu    |

**Thay đổi so với v1.0:** (1) tách phát hành v1.0 / v1.1; (2) chấp nhận push gateway phi trạng thái cho luồng MCP; (3) HITL dùng phản hồi đồng bộ ở v1.0; (4) gửi ảnh mặc định bằng multipart; (5) khai báo Data Safety theo từng gói, ưu tiên STT on-device; (6) bổ sung xử lý lỗi, quyền riêng tư và xóa dữ liệu. Các KPI vẫn để trống chờ họp.

---

## 1. Tóm tắt điều hành

EveSense là ứng dụng di động đa nền tảng (iOS/Android) biến camera + micro của điện thoại thành **nút cảm biến ngoại vi** cho các hệ thống tự động hóa (n8n, Make, Zapier) và AI Agent (Claude Desktop, Cursor qua MCP). Người dùng **chụp + nói một câu ngắn**, ứng dụng đóng gói ảnh đã tối ưu, văn bản giọng nói, OCR sơ bộ và metadata, ký số rồi gửi tới endpoint do **chính người dùng sở hữu**.

Giá trị cốt lõi: (1) giao thức mở, dữ liệu thuộc về người dùng; (2) quy trình tất định, không phụ thuộc trợ lý xác suất; (3) chi phí hạ tầng gần bằng 0 cho nhà phát triển; (4) chạy trên cả thiết bị đời thấp/cũ.

## 2. Bối cảnh và vấn đề kinh doanh

| **#** | **Vấn đề**                                                                                                               | **Hệ quả**                                                                                         |
| :---- | :----------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------- |
| P1    | Tự động hóa/AI bị "giam" trong không gian số; dữ liệu vật lý (hóa đơn, mã lỗi máy, công tơ, vị trí đồ vật) phải nhập tay | Quy trình 6 bước cồng kềnh (chụp → lưu → mở app → đính kèm → gõ ngữ cảnh → chờ), mất tính tiện lợi |
| P2    | Siri / Google Assistant / Lens / Visual Intelligence là hệ sinh thái đóng                                                | Không đẩy dữ liệu thô vào Notion, n8n tự host, NAS…                                                |
| P3    | Trợ lý Big Tech mang tính xác suất                                                                                       | Không đáp ứng nhu cầu nghiệp vụ tài chính/vận hành cần kết quả nhất quán                           |
| P4    | Phân mảnh thiết bị (Visual Intelligence chỉ máy cao cấp)                                                                 | Hộ gia đình/đội nhỏ dùng đa hệ điều hành bị loại trừ                                               |

## 3. Mục tiêu kinh doanh và chỉ số thành công

| **ID** | **Mục tiêu**                                                   | **KPI đề xuất *(cần xác nhận ngưỡng)***                                            |
| :----- | :------------------------------------------------------------- | :--------------------------------------------------------------------------------- |
| BO-1   | Rút ngắn thời gian từ "vật thể thật" đến "dữ liệu có cấu trúc" | Từ chụp đến ghi sổ ≤ 3 giây (kịch bản hóa đơn, mạng tốt, không tính bước xác nhận) |
| BO-2   | Onboarding nhanh, không kỹ thuật                               | ≥ 80% người dùng mới hoàn tất kết nối đầu tiên ≤ 3 phút (quét QR)                  |
| BO-3   | Chi phí vận hành cloud của developer xấp xỉ 0 với gói Free/Pro | 0 chi phí GPU/AI suy luận phía developer                                           |
| BO-4   | Tạo doanh thu bền vững cho solo dev                            | Tỷ lệ chuyển đổi Free → Lifetime Pro *[X%]*; số thuê bao Relay *[Y]* sau 6 tháng   |
| BO-5   | Xây cộng đồng và hệ sinh thái template                         | ≥ 4 template chính thức; số lượt import/tải *[Z]*                                  |
| BO-6   | Qua kiểm duyệt App Store / Google Play ngay lần đầu            | Không bị reject vì quyền riêng tư                                                  |

## 4. Phạm vi

### 4.1 Trong phạm vi (In-scope)

- Ứng dụng Flutter iOS + Android: chụp, quét/nắn viền tài liệu, nén WebP < 300KB, speech-to-text on-device, OCR thô.
- Outbound Webhook (HTTP POST JSON) kèm ký HMAC-SHA256, hàng đợi gửi offline.
- Human-in-the-Loop: nhận phản hồi có cấu trúc đồng bộ trong HTTP response của webhook và hiển thị Bottom Sheet xác nhận (v1.0); cơ chế bất đồng bộ ở v1.1.
- **(v1.1)** Inbound MCP: gói npm `@evesense/mcp-relay` với tool `capture_environment`, `scan_document`, `request_user_choice`.
- Quản lý Profile (Hóa đơn, Ghi nhớ đồ, Hiện trường), ghép nối bằng QR.
- Bộ template "cắm và chạy" (n8n/Make/Zapier/MCP).
- **(v1.1)** Push gateway phi trạng thái: chỉ gửi tín hiệu đánh thức không chứa nội dung.
- Mô hình Free / Lifetime Pro (IAP) / Managed MCP Relay Cloud (thuê bao, v1.1).
- Cảnh báo quyền riêng tư, xóa dữ liệu cục bộ, xử lý lỗi và xoay secret.

### 4.2 Ngoài phạm vi (Out-of-scope)

- Trợ lý hội thoại đa năng kiểu Siri/Assistant.
- Chụp/ghi âm ngầm hoặc khi màn hình tắt.
- Lưu trữ nội dung người dùng (ảnh, âm thanh, transcript) trên máy chủ của developer. Máy chủ của developer chỉ gồm push gateway phi trạng thái và Managed Relay mã hóa đầu-cuối (chỉ chuyển tiếp, không lưu).
- Tự vận hành GPU/AI suy luận đám mây; developer không cung cấp hộ API key AI.
- Xây workflow nghiệp vụ thay người dùng (ngoài các template mẫu).

## 5. Các bên liên quan và chân dung người dùng

| **Bên liên quan**                                 | **Vai trò / Mối quan tâm**                           |
| :------------------------------------------------ | :--------------------------------------------------- |
| Product Owner / Solo Dev                          | Ra quyết định sản phẩm, phát triển, vận hành, hỗ trợ |
| Người dùng phổ thông                              | Muốn thao tác 1 chạm, không thuật ngữ                |
| Power User / Automation builder                   | Cần tùy biến payload, đa webhook, MCP, mã hóa        |
| Apple App Store / Google Play                     | Kiểm duyệt quyền riêng tư, quyền camera/micro        |
| Cộng đồng n8n, Make, Notion, Obsidian, selfhosted | Kênh phân phối template, phản hồi                    |

| **Persona**                            | **Nhu cầu chính**                                    | **Kịch bản** |
| :------------------------------------- | :--------------------------------------------------- | :----------- |
| **Hoàng** – nhân viên kinh doanh       | Ghi chi phí tiếp khách nhanh, không thất lạc hóa đơn | UC-01        |
| **Lan** – người dùng gia đình          | Nhớ vị trí giấy tờ, đồ dùng quan trọng               | UC-02        |
| **Đức** – kỹ sư bảo trì                | Báo sự cố hiện trường, tạo ticket tức thì            | UC-03        |
| **Dev/Researcher** dùng Claude Desktop | Cho Agent "nhìn" vật thể trên bàn                    | UC-04        |

## 6. Quy trình nghiệp vụ AS-IS và TO-BE

**AS-IS:** Mở camera → chụp → lưu thư viện → mở app chat/web → đính kèm ảnh → gõ giải thích → chờ xử lý → (thủ công) nhập vào Excel/Notion/ERP.

**TO-BE (luồng chủ động):**

1. Người dùng chọn Profile → chạm (chụp) hoặc giữ (chụp + nói 2–5 giây).
2. App nắn viền, nén ảnh, STT on-device, OCR thô, gắn metadata (thiết bị, GPS nếu Profile yêu cầu).
3. Ký HMAC, gửi Webhook; nếu offline thì xếp hàng và gửi lại khi có mạng.
4. Workflow phía người dùng xử lý AI, ghi vào đích (Sheets, Drive, Notion, Jira, Slack…).
5. Nếu cần làm rõ: workflow trả JSON ngay trong HTTP response của webhook (đồng bộ, chờ tối đa 15 giây) → app hiện Bottom Sheet → người dùng chạm chọn → app gửi lựa chọn tới `callback_url` do response chỉ định. Nếu quá hạn, bản ghi chuyển sang trạng thái "Chờ xác nhận" trong app để xử lý sau.

**TO-BE (luồng bị động qua MCP, v1.1):** Agent gọi tool → relay gửi tín hiệu đánh thức (không chứa nội dung) qua push gateway → điện thoại rung + thông báo → người dùng chạm thông báo → chụp → ảnh gửi thẳng từ điện thoại tới relay của người dùng → trả về cửa sổ chat.

## 7. Yêu cầu nghiệp vụ (Business Requirements)

Ưu tiên theo MoSCoW: **M** = Must, **S** = Should, **C** = Could.

### 7.1 Thu nhận đa phương thức

| **ID** | **Yêu cầu**                                                                                                                                                                                         | **Ưu tiên** | **Truy vết** |
| :----- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------- | :----------- |
| BR-01  | Hệ thống cho phép chụp ảnh bằng thao tác chạm nhanh, tự động phát hiện 4 góc, làm phẳng phối cảnh, khử bóng ngón tay                                                                                | M           | P1, BO-1     |
| BR-02  | Hệ thống cho phép nhấn giữ để vừa chụp vừa ghi âm ngữ cảnh 2–5 giây và chuyển thành văn bản ngay trên thiết bị                                                                                      | M           | P1           |
| BR-03  | Ảnh được nén WebP < 300KB trước khi gửi                                                                                                                                                             | M           | BO-3         |
| BR-04  | Hỗ trợ OCR thô on-device, gửi kèm dạng `ocr_preview_text`                                                                                                                                           | S           | BO-3         |
| BR-05  | Hỗ trợ tiếng Việt cho nhận dạng giọng nói, hoạt động khi mạng chập chờn                                                                                                                             | M           | P4           |
| BR-06  | Profile quyết định chế độ chụp: Hóa đơn (quét tài liệu, tương phản cao), Ghi nhớ đồ (toàn cảnh), Hiện trường (chi tiết sắc nét + GPS)                                                               | M           | UC-01..03    |
| BR-07  | Ưu tiên nhận dạng giọng nói on-device. Nếu ngôn ngữ/thiết bị không hỗ trợ on-device, app báo rõ rằng âm thanh có thể được hệ điều hành xử lý qua máy chủ Apple/Google và cho phép tắt tính năng nói | M           | Q1           |

### 7.2 Kết nối và truyền dữ liệu

| **ID** | **Yêu cầu**                                                                                                                                                                                                     | **Ưu tiên** | **Truy vết**  |
| :----- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------- | :------------ |
| BR-10  | Gửi HTTP POST tới webhook do người dùng cấu hình. Mặc định dùng `multipart/form-data` (phần JSON metadata + ảnh nhị phân); base64 trong JSON là tùy chọn cho nền tảng không nhận multipart (schema ở Phụ lục A) | M           | P2, P3        |
| BR-11  | Mỗi gói tin có chữ ký `X-EveSense-Signature` = HMAC-SHA256(secret, timestamp + payload); phía nhận từ chối nếu sai chữ ký hoặc lệch giờ > 5 phút                                                                | M           | Bảo mật       |
| BR-12  | Ghép nối bằng quét QR (URL, secret, cấu hình Profile), không yêu cầu nhập tay                                                                                                                                   | M           | BO-2          |
| BR-13  | Hàng đợi gửi offline, tự thử lại khi có mạng, không mất dữ liệu                                                                                                                                                 | M           | Độ tin cậy    |
| BR-14  | Hiển thị chỉ báo trạng thái kết nối (chấm xanh)                                                                                                                                                                 | S           | UX            |
| BR-15  | Cho phép nhiều Profile / nhiều đích webhook (giới hạn theo gói)                                                                                                                                                 | M           | BO-4          |
| BR-16  | Tùy biến cấu trúc JSON payload và điều phối webhook đa luồng (Power User)                                                                                                                                       | S           | Dual-Layer UX |
| BR-17  | Driver đẩy ảnh trực tiếp lên Cloudflare R2 / AWS S3 / WebDAV cá nhân rồi gửi URL trong payload (v1.1)                                                                                                           | S           | Pro           |
| BR-18  | Xử lý lỗi: hiển thị rõ khi webhook trả 4xx/5xx, thử lại có giới hạn; cho phép xoay `Shared_Secret` và ghép nối lại bằng QR; xuất/nhập cấu hình Profile khi đổi điện thoại                                       | M           | Q10           |

### 7.3 Xác thực ngược (Human-in-the-Loop)

| **ID** | **Yêu cầu**                                                                                                                                                | **Ưu tiên** |
| :----- | :--------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------- |
| BR-20  | App nhận phản hồi có cấu trúc **đồng bộ trong HTTP response** của webhook (tiêu đề, 2–3 trường tóm tắt, danh sách nút, `callback_url`); chờ tối đa 15 giây | M           |
| BR-21  | Hiển thị Bottom Sheet không che hoàn toàn ảnh; 1 chạm chọn thì đóng và phát âm báo thành công                                                              | M           |
| BR-22  | Lựa chọn của người dùng được gửi tới `callback_url` để workflow hoàn tất                                                                                   | M           |
| BR-23  | Hết thời gian chờ hoặc không có phản hồi: bản ghi chuyển sang "Chờ xác nhận" trong app, người dùng mở lại để chọn sau; nút Hủy luôn có                     | M           |
| BR-24  | (v1.1) Cơ chế bất đồng bộ (long-poll hoặc push) cho workflow xử lý quá 15 giây; hỗ trợ trắc nghiệm và thanh trượt                                          | S           |

### 7.4 Tích hợp AI Agent (MCP) – phát hành v1.1

| **ID** | **Yêu cầu**                                                                                                                                                                                                   | **Ưu tiên** |
| :----- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :---------- |
| BR-30  | Cung cấp `@evesense/mcp-relay` (Node.js, stdio/SSE), mã nguồn mở                                                                                                                                              | M (v1.1)    |
| BR-31  | Khai báo tool `capture_environment(prompt)`, `scan_document(category)`, `request_user_choice(question, options)`                                                                                              | M (v1.1)    |
| BR-32  | Khi Agent gọi tool: relay gửi tín hiệu đánh thức qua **push gateway phi trạng thái** (chỉ chứa mã yêu cầu, không chứa nội dung); điện thoại rung + thông báo tương tác; người dùng phải chủ động chạm để chụp | M (v1.1)    |
| BR-33  | Ảnh/kết quả chọn được gửi **trực tiếp từ điện thoại tới relay của người dùng**, không đi qua gateway, rồi trả về cùng phiên chat                                                                              | M (v1.1)    |
| BR-34  | Managed MCP Relay Cloud (thuê bao): mã hóa đầu-cuối, chỉ chuyển tiếp, không lưu nội dung                                                                                                                      | S (v1.1)    |
| BR-35  | Người dùng tự host có thể thay push gateway bằng kênh riêng (ntfy / Pushover)                                                                                                                                 | C (v1.1)    |

### 7.5 Trải nghiệm và onboarding

| **ID** | **Yêu cầu**                                                                                    | **Ưu tiên** |
| :----- | :--------------------------------------------------------------------------------------------- | :---------- |
| BR-40  | Màn hình chụp không viền (\~90% khung ngắm), nút tròn trung tâm có hiệu ứng sóng âm khi ghi âm | M           |
| BR-41  | Thanh chọn Profile vuốt ngang phía trên nút chụp                                               | M           |
| BR-42  | Lớp giao diện phổ thông không hiển thị thuật ngữ kỹ thuật; lớp Power User ẩn sâu trong cài đặt | M           |
| BR-43  | Widget màn hình khóa; gán Action Button iPhone                                                 | S (Pro)     |

### 7.6 Hệ sinh thái template

| **ID** | **Yêu cầu**                                                                  | **Ưu tiên** |
| :----- | :--------------------------------------------------------------------------- | :---------- |
| BR-50  | Template chính thức tải về dạng `.json`, import vào n8n sinh QR để ghép nối  | M           |
| BR-51  | Phát hành trước: *Smart Expense Autopilot*, *Physical Second Brain* (Tuần 3) | M           |
| BR-52  | Phát hành tiếp: *Claude Desktop Eye*, *Quick Home Inventory*                 | S           |
| BR-53  | Ví dụ mở rộng từ kịch bản: template Field Incident (Jira + Slack)            | C           |

### 7.7 Thương mại hóa

| **ID** | **Yêu cầu**                                                                                                                                                                                                                         | **Ưu tiên** |
| :----- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------- |
| BR-60  | **Free:** đủ tính năng chụp, nắn viền, giọng nói; 1 Profile webhook                                                                                                                                                                 | M           |
| BR-61  | **Lifetime Pro (IAP):** 14,99 hoặc 19,99 USD một lần *(giá chờ họp chốt)*; v1.0 mở khóa không giới hạn Profile, các quyền lợi còn lại (widget, Action Button, driver R2/S3/WebDAV) phát hành ở v1.1 và phải ghi rõ trên trang store | M           |
| BR-62  | **Managed MCP Relay Cloud:** 2,99 USD/tháng, thuê bao (v1.1)                                                                                                                                                                        | S           |
| BR-63  | Mua/khôi phục giao dịch (Restore Purchases) theo chuẩn store                                                                                                                                                                        | M           |

### 7.8 Quyền riêng tư và dữ liệu cá nhân

| **ID** | **Yêu cầu**                                                                                                                                                                                                                      | **Ưu tiên** |
| :----- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :---------- |
| BR-70  | Trước lần gửi đầu tiên, app hiển thị cảnh báo nêu rõ ảnh/âm thanh sẽ gửi tới URL nào; cảnh báo (và chặn với endpoint công cộng) khi không dùng HTTPS                                                                             | M           |
| BR-71  | Cho phép xóa hàng đợi gửi, lịch sử cục bộ, ảnh tạm và cấu hình Profile ngay trong app; ảnh tạm tự xóa sau khi gửi thành công                                                                                                     | M           |
| BR-72  | Có chính sách quyền riêng tư công khai mô tả luồng dữ liệu theo từng gói (Free/Pro/Relay) và trách nhiệm của người dùng với dữ liệu nhạy cảm (mã số thuế, ảnh nhà, hợp đồng); tuân thủ Nghị định 13/2023/NĐ-CP và quy định store | M           |
| BR-73  | Khai báo Data Safety / Privacy Label theo từng gói, đối chiếu với định nghĩa "thu thập" hiện hành của Apple/Google trước khi nộp                                                                                                 | M           |

## 8. Quy tắc nghiệp vụ (Business Rules)

| **ID** | **Quy tắc**                                                                                                                                                                                                                                                |
| :----- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| RL-01  | Mọi lần chụp/ghi âm **bắt buộc do người dùng chủ động thao tác** ở foreground hoặc chạm vào thông báo tương tác; cấm chụp ngầm                                                                                                                             |
| RL-02  | EveSense không lưu nội dung người dùng (ảnh, âm thanh, transcript) trên máy chủ của developer. Nội dung đi thẳng tới đích người dùng cấu hình; máy chủ của developer chỉ gồm push gateway (tín hiệu không chứa nội dung) và Managed Relay (E2E, không lưu) |
| RL-03  | Tác vụ nhẹ xử lý trên thiết bị; tác vụ AI nặng do API của người dùng (BYOK) hoặc hệ thống tự động hóa của họ đảm nhiệm                                                                                                                                     |
| RL-04  | Gói tin không hợp lệ chữ ký hoặc quá 5 phút bị phía nhận hủy                                                                                                                                                                                               |
| RL-05  | Gói Free tối đa 1 Profile webhook; tính năng Pro chỉ mở khóa sau giao dịch hợp lệ                                                                                                                                                                          |
| RL-06  | Nút lựa chọn trong Bottom Sheet hoàn toàn do workflow trả về; app không tự suy diễn lựa chọn                                                                                                                                                               |
| RL-07  | Phản hồi HITL đồng bộ phải trả về trong 15 giây; quá hạn thì chuyển sang "Chờ xác nhận" và không chặn thao tác chụp tiếp theo                                                                                                                              |

## 9. Yêu cầu phi chức năng (mức nghiệp vụ)

| **Nhóm**       | **Yêu cầu**                                                                                                                                                                                                                                             |
| :------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Hiệu năng      | UI 60fps; ảnh gửi < 300KB; độ trễ chụp → gửi ≈ vài giây trong điều kiện mạng tốt                                                                                                                                                                        |
| Độ tin cậy     | Không mất gói tin khi mất mạng; thử lại có kiểm soát; chống gửi trùng qua `event_id`                                                                                                                                                                    |
| Bảo mật        | HMAC-SHA256, chống replay, secret lưu an toàn (Keychain/Keystore), HTTPS bắt buộc, relay mã hóa đầu-cuối                                                                                                                                                |
| Quyền riêng tư | Khai báo quyền camera/micro minh bạch; Data Safety khai báo theo từng gói: Free/Pro "No Data Collected" (dữ liệu đi thẳng tới máy chủ của người dùng); Managed Relay khai báo riêng (chỉ truyền qua, mã hóa đầu-cuối, không lưu); STT ưu tiên on-device |
| Tương thích    | iOS và Android đời phổ thông, không phụ thuộc chip AI cao cấp                                                                                                                                                                                           |
| Khả dụng       | Onboarding ≤ 3 phút; thao tác chính 1 chạm                                                                                                                                                                                                              |
| Bảo trì        | Một codebase Flutter; MCP relay mã nguồn mở, có tài liệu                                                                                                                                                                                                |
| Tuân thủ       | Chính sách App Store / Google Play; pháp luật bảo vệ dữ liệu cá nhân địa phương (VN: Nghị định 13/2023/NĐ-CP)                                                                                                                                           |

## 10. Các trường hợp sử dụng (User stories)

| **ID**       | **Câu chuyện**                                                                                                          | **Tiêu chí nghiệm thu chính**                                                                                         |
| :----------- | :---------------------------------------------------------------------------------------------------------------------- | :-------------------------------------------------------------------------------------------------------------------- |
| UC-01        | Là nhân viên kinh doanh, tôi giữ nút chụp hóa đơn và nói ngữ cảnh để hệ thống tự ghi Google Sheets và lưu ảnh lên Drive | Payload có ảnh + transcript + OCR; workflow tạo dòng đúng cột, đúng thư mục theo tháng; ≤ 3 giây (không gồm xác nhận) |
| UC-02        | Là người dùng gia đình, tôi chụp nơi cất giấy tờ kèm mô tả để sau này tìm lại bằng câu hỏi                              | Bản ghi Notion có ảnh, mô tả, thời điểm, vị trí; truy vấn trả đúng ảnh + thời gian cất                                |
| UC-03        | Là kỹ sư bảo trì, tôi chụp thiết bị lỗi kèm mô tả để tạo ticket và báo kênh khẩn cấp                                    | Gói tin có GPS; ticket Jira và thông báo Slack được tạo tự động                                                       |
| UC-04 (v1.1) | Là người dùng Claude Desktop, tôi để Agent yêu cầu điện thoại chụp vật thể trên bàn                                     | Tool được gọi → điện thoại nhận thông báo → chụp → ảnh xuất hiện trong chat                                           |
| UC-05        | Là người dùng, tôi xác nhận danh mục chi tiêu bằng một chạm khi AI chưa chắc chắn                                       | Bottom Sheet hiện đúng nút do workflow trả; chọn xong dữ liệu hoàn tất, app báo thành công                            |
| UC-06        | Là người dùng mới, tôi quét QR từ template n8n để kết nối ngay                                                          | Sau quét, chấm trạng thái xanh; gửi thử thành công, không nhập URL tay                                                |
| UC-07        | Là người dùng offline, tôi vẫn chụp được và dữ liệu tự gửi khi có mạng                                                  | Gói tin nằm trong hàng đợi, gửi lại đúng thứ tự, không trùng lặp                                                      |

## 11. Giả định, ràng buộc, phụ thuộc

**Giả định:** người dùng có (hoặc dùng template để có) endpoint webhook/n8n/Make; người dùng tự chịu chi phí API AI; STT gốc của OS đủ chính xác cho tiếng Việt.

**Ràng buộc:** nguồn lực một lập trình viên độc lập; v1.0 dự kiến 6–8 tuần gồm duyệt store (xem Mục 13); luật của Apple/Google về camera nền và quyền riêng tư.

**Phụ thuộc bên thứ ba:** Google ML Kit Document Scanner, Apple VisionKit, SFSpeechRecognizer/SpeechRecognizer, n8n/Make/Zapier, MCP spec, Apple/Google IAP, Cloudflare R2/S3, dịch vụ push notification (APNs/FCM).

## 12. Rủi ro và giảm thiểu

| **ID** | **Rủi ro**                                                     | **Mức**    | **Giảm thiểu**                                                                                                                     |
| :----- | :------------------------------------------------------------- | :--------- | :--------------------------------------------------------------------------------------------------------------------------------- |
| R1     | Bị reject vì quyền riêng tư/camera                             | Cao        | Foreground-only, mô tả quyền rõ, Data Safety khai báo theo từng gói (D1), STT on-device ưu tiên, chuẩn bị video demo               |
| R2     | Luồng MCP cần push gateway của developer                       | Cao        | Đã quyết định (D2): gateway phi trạng thái, chỉ gửi tín hiệu không chứa nội dung, ảnh không đi qua gateway; tùy chọn ntfy/Pushover |
| R3     | Độ chính xác STT tiếng Việt / OCR hóa đơn kém                  | Trung bình | Cho phép sửa transcript; dùng VLM phía workflow làm nguồn chính                                                                    |
| R4     | Người dùng khó thiết lập n8n/MCP                               | Cao        | Template + QR + hướng dẫn video; Managed Relay                                                                                     |
| R5     | Lộ webhook/secret                                              | Cao        | HMAC, timestamp, xoay secret, lưu Keychain/Keystore                                                                                |
| R6     | Lộ dữ liệu nhạy cảm (hóa đơn, mã số thuế, hợp đồng, ảnh nhà)   | Cao        | Mã hóa truyền tải, cảnh báo khi dùng endpoint không HTTPS, E2E cho relay                                                           |
| R7     | Lịch quá chặt cho một người                                    | Trung bình | Đã tách v1.0 / v1.1 (D5); dự phòng thời gian duyệt store                                                                           |
| R8     | Big Tech mở rộng tích hợp, thu hẹp khoảng trống                | Trung bình | Bám cộng đồng mở, template, tính tất định                                                                                          |
| R9     | Hỗ trợ khách hàng cho người dùng ít kỹ thuật vượt tải solo dev | Trung bình | FAQ, template kiểm thử sẵn, cộng đồng hỗ trợ                                                                                       |

## 13. Lộ trình và cột mốc

Chia hai giai đoạn phát hành. v1.0 dự kiến 6–8 tuần gồm cả duyệt store; ước lượng cần xác nhận lại sau prototype tuần 1.

**v1.0 – MVP**

| **Tuần** | **Cột mốc**                     | **Yêu cầu chính**                                                            |
| :------- | :------------------------------ | :--------------------------------------------------------------------------- |
| 1        | Core Engine                     | BR-01..03, 05..07, 40, 41                                                    |
| 2        | Giao thức                       | BR-10, 11, 13, 18                                                            |
| 3        | HITL đồng bộ và QR              | BR-12, 20..23; kiểm thử end-to-end hóa đơn → Sheets                          |
| 4        | Template, quyền riêng tư, IAP   | BR-50, 51, 60, 61, 63, 70..73                                                |
| 5        | Hoàn thiện, nộp store           | Video demo 45 giây, hồ sơ store                                              |
| 6–8      | Duyệt store và ra mắt cộng đồng | n8n forum, r/n8n, r/selfhosted, r/LocalLLaMA, Notion/Obsidian, Indie Hackers |

**v1.1 – Mở rộng:** MCP relay và push gateway (BR-30..33, 35), Managed Relay (BR-34, 62), HITL bất đồng bộ (BR-24), widget / Action Button / driver R2-S3-WebDAV (BR-17, 43), template *Claude Desktop Eye*, *Quick Home Inventory* (BR-52), template Field Incident (BR-53).

## 14. Tiêu chí nghiệm thu tổng thể (Go/No-Go)

**v1.0**

1. Luồng khép kín hóa đơn: chụp/nói → n8n → (xác nhận đồng bộ nếu cần) → Google Sheets + Drive chạy ổn định.
2. Chữ ký HMAC được phía nhận xác minh đúng; gói lệch quá 5 phút bị từ chối.
3. Gửi offline/online lại không mất, không trùng.
4. Quá 15 giây không phản hồi thì bản ghi vào "Chờ xác nhận", không mất dữ liệu.
5. Ghép nối QR thành công trên cả iOS và Android.
6. Có cảnh báo quyền riêng tư, xóa dữ liệu cục bộ, xoay secret hoạt động.
7. Qua checklist quyền riêng tư nội bộ theo Apple/Google; Data Safety khai báo đúng từng gói.
8. Hai template chính thức được kiểm thử và có tài liệu.

**v1.1**

1. Tool MCP hoạt động với Claude Desktop ở ít nhất một kịch bản (UC-04).
2. Ảnh không đi qua push gateway; gateway không lưu nội dung.
3. Managed Relay mã hóa đầu-cuối, được kiểm thử độc lập.

## 15. Ma trận truy vết rút gọn

| **Vấn đề**    | **Mục tiêu** | **Yêu cầu**                   | **Use case**      |
| :------------ | :----------- | :---------------------------- | :---------------- |
| P1            | BO-1, BO-2   | BR-01, 02, 06, 12             | UC-01, 02, 03, 06 |
| P2            | BO-3, BO-5   | BR-10, 16, 17, 50             | UC-01, 02         |
| P3            | BO-1         | BR-10, 11, 20–22              | UC-01, 05         |
| P4            | BO-2         | BR-05, cross-platform Flutter | UC-06             |
| Agent bị "mù" | BO-5         | BR-30–35 (v1.1)               | UC-04             |
| Doanh thu     | BO-4         | BR-60–63                      | –                 |

## 16. Nhật ký quyết định và điểm còn mở

### 16.1 Đã quyết định (áp dụng trong v1.1)

| **ID** | **Vấn đề**                                                                  | **Quyết định**                                                                                                                                                                              | **Áp dụng tại**                |
| :----- | :-------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :----------------------------- |
| D1     | "No Data Collected" mâu thuẫn với Relay và STT hệ điều hành                 | Khai báo theo từng gói: Free/Pro "No Data Collected"; Managed Relay khai báo riêng (chỉ truyền qua, E2E, không lưu). STT ưu tiên on-device, báo rõ khi không hỗ trợ                         | RL-02, BR-07, BR-73, Mục 9, R1 |
| D2     | Luồng MCP cần push, trái "zero cloud"                                       | Chấp nhận push gateway phi trạng thái, chỉ gửi tín hiệu không chứa nội dung; ảnh đi thẳng phone → relay của người dùng; tùy chọn ntfy/Pushover. Nguyên lý đổi thành "zero content on cloud" | BR-32..35, R2, Mục 4.2         |
| D3     | HITL không có endpoint gọi vào app                                          | v1.0: phản hồi đồng bộ trong HTTP response, chờ 15 giây, quá hạn thì "Chờ xác nhận". v1.1: bất đồng bộ                                                                                      | BR-20..24, RL-07               |
| D4     | `file_base64` làm phình payload                                             | Mặc định `multipart/form-data`; base64 là tùy chọn; upload R2/S3 rồi gửi URL ở v1.1                                                                                                         | BR-10, BR-17, Phụ lục A        |
| D5     | Lịch 4 tuần quá chặt                                                        | Tách v1.0 (MVP, 6–8 tuần gồm duyệt store) và v1.1                                                                                                                                           | Mục 13, 14, R7                 |
| D6     | Tìm kiếm qua Telegram/ô tìm kiếm (UC-02) và template Field Incident (UC-03) | Thuộc phía workflow/template, không phải chức năng app; Field Incident hoãn tới v1.1                                                                                                        | BR-53                          |
| D7     | Tuân thủ dữ liệu cá nhân; xử lý lỗi và đổi máy                              | Bổ sung mục 7.8 và BR-18                                                                                                                                                                    | BR-18, BR-70..73               |

### 16.2 Còn mở – chờ họp

| **#** | **Nội dung**                                                             | **Ghi chú**          |
| :---- | :----------------------------------------------------------------------- | :------------------- |
| Q7    | Giá Lifetime Pro: 14,99 hay 19,99 USD; giá theo vùng                     | Chốt sau khi họp     |
| Q9    | Các KPI định lượng (BO-4, BO-5 và ngưỡng hiệu năng/độ chính xác OCR-STT) | Để trống có chủ đích |
| Q11   | Thị trường ưu tiên và ngôn ngữ ngoài tiếng Việt/Anh                      | Chốt sau khi họp     |

### 16.3 Cần xác minh kỹ thuật trước khi khóa thiết kế

1. STT tiếng Việt có chạy on-device được trên iOS và Android ở các máy mục tiêu không.
2. Định nghĩa "thu thập dữ liệu" hiện hành của Apple/Google áp dụng thế nào cho gói Relay.
3. Giới hạn kích thước body và hỗ trợ multipart của n8n / Make / Zapier.
4. Ước lượng 6–8 tuần, đối chiếu lại sau prototype tuần 1.

## 17. Thuật ngữ

| **Thuật ngữ** | **Giải thích**                                                |
| :------------ | :------------------------------------------------------------ |
| Webhook       | Endpoint HTTP nhận dữ liệu do EveSense gửi tới                |
| MCP           | Model Context Protocol – chuẩn để Agent gọi công cụ bên ngoài |
| BYOK          | Bring Your Own Key – dùng API key AI của chính người dùng     |
| HMAC-SHA256   | Cơ chế ký xác thực toàn vẹn và nguồn gốc gói tin              |
| Replay Attack | Tấn công gửi lại gói tin hợp lệ cũ                            |
| HITL          | Human-in-the-Loop – con người xác nhận giữa quy trình tự động |
| STT / OCR     | Chuyển giọng nói thành văn bản / nhận dạng ký tự              |

---

## Phụ lục A – Giao thức gửi và phản hồi (đề xuất)

### A.1 Request mặc định: `multipart/form-data`

- Phần `metadata` (application/json) và phần `media` (image/webp, nhị phân).
- Chữ ký: `X-EveSense-Signature = HMAC-SHA256(Shared_Secret_Key, Timestamp + metadata)`; `metadata` chứa `sha256` của ảnh nên chữ ký bao phủ cả ảnh.
- Tùy chọn: chế độ JSON với `file_base64` cho nền tảng không nhận multipart.

```json
{
  "event_id": "evt_987fbc82-7104-4b53",
  "timestamp": "2026-09-23T09:15:30.000Z",
  "profile": "expense_manager",
  "device": { "platform": "ios", "device_name": "iPhone 16", "battery_level": 82 },
  "context": {
    "voice_transcript": "Ăn trưa tiếp khách anh Tuấn công ty Nam Á",
    "ocr_preview_text": "THE COFFEE HOUSE\nHOA DON BAN HANG\nTong: 165.000VND",
    "location": { "lat": 10.7769, "lng": 106.7009 }
  },
  "media": { "mime_type": "image/webp", "size_bytes": 184320, "sha256": "..." }
}

```

### A.2 Phản hồi HITL đồng bộ (đề xuất)

```json
{
  "action": "confirm",
  "title": "Kiểm tra danh mục chi tiêu",
  "summary": [
    { "label": "Cửa hàng", "value": "The Coffee House" },
    { "label": "Số tiền", "value": "165.000 VND" }
  ],
  "options": [
    { "id": "personal", "label": "Chi tiêu cá nhân" },
    { "id": "client", "label": "Chi phí tiếp khách" },
    { "id": "cancel", "label": "Hủy bỏ" }
  ],
  "callback_url": "https://example.com/webhook/evesense/confirm/evt_987fbc82",
  "timeout_seconds": 15
}

```

## Phụ lục B – Bộ template ban đầu

| **Template**            | **Công nghệ** | **Đích**              | **Mô tả**                                           |
| :---------------------- | :------------ | :-------------------- | :-------------------------------------------------- |
| Smart Expense Autopilot | n8n / Make    | Google Sheets & Drive | Bóc tách hóa đơn, phân loại, ghi sổ, lưu ảnh        |
| Physical Second Brain   | n8n           | Notion / Obsidian     | Lưu vị trí đồ đạc, hợp đồng, số seri                |
| Claude Desktop Eye      | Claude MCP    | Claude Desktop        | Camera điện thoại thành "mắt" cho Agent             |
| Quick Home Inventory    | Make / Zapier | Airtable              | Trích xuất model, hạn bảo hành, giá từ tem thiết bị |
