# PROJECT CHARTER – ĐIỀU LỆ DỰ ÁN

## EveSense – Ambient Multimodal Sensing & Action Node

> **Cập nhật định hướng 20/10/2026:** Xem [bản làm rõ sản phẩm và nghiệp vụ](evesense_product_refinement_v0_1.md) theo phản hồi mới của Product Owner. Phạm vi hub tùy biến rộng hơn camera utility trong Charter này; mốc 6–8 tuần và danh mục bàn giao chưa phải cam kết cho phạm vi mới, cần ước lượng lại sau khi chốt.

> **Chuẩn bị triển khai 22/10/2026:** [Kế hoạch triển khai v0.1](evesense_implementation_plan_v0_1.md) ghi hiện trạng React Native, các quyết định cần khóa, thứ tự triển khai, backlog đợt đầu và tiêu chí nghiệm thu. Đây là kế hoạch đề xuất, chưa thay thế phạm vi và lịch cần được duyệt của Charter.

| **Mục** | **Nội dung** |
| :-- | :-- |
| Phiên bản | 0.1 – Bản nháp để Sponsor duyệt |
| Ngày lập | 30/09/2026 |
| Căn cứ | `evesense_brd_v1_1.md` (BRD v1.1); `evesense_srs_v1_0.md` (SRS, nội dung ghi phiên bản 0.1 – bản nháp) |
| Sponsor / Product Owner | *[điền tên]* |
| Project Manager / BA | *[điền tên]* |
| Trạng thái | Draft – chờ họp chốt KPI, giá bán, thị trường (BRD Q7, Q9, Q11) và các điểm mở SRS Mục 12 |

**Quy ước:** ID gốc (BO-x, BR-xx, RL-xx, UC-xx, FR-xxx, NFR-xxx, OI-xx, R-x) giữ nguyên từ BRD/SRS để truy vết. **[ĐX]** = đề xuất của người soạn Charter, BRD/SRS chưa quy định, cần Sponsor xác nhận. **[TBD]** = chưa có dữ liệu, để trống có chủ đích.

---

## 1. Tổng quan và mục đích của Charter

Tài liệu này cấp quyền chính thức cho dự án EveSense, xác định lý do tồn tại, mục tiêu, phạm vi, mốc chính, nguồn lực, rủi ro và cách ra quyết định. Charter **không thay thế** BRD/SRS: BRD trả lời "làm gì và vì sao", SRS trả lời "hệ thống phải hành xử thế nào", còn Charter trả lời "dự án được phép làm gì, với nguồn lực nào, đến khi nào, ai quyết định".

**Tóm tắt dự án.** EveSense là ứng dụng di động Flutter (iOS/Android) biến camera + micro của điện thoại thành *nút cảm biến ngoại vi* cho hệ thống tự động hóa (n8n, Make, Zapier) và AI Agent (Claude Desktop, Cursor qua MCP). Người dùng chụp + nói một câu ngắn; app đóng gói ảnh tối ưu (WebP < 300 KB), transcript giọng nói, OCR sơ bộ và metadata, ký HMAC-SHA256 rồi gửi tới endpoint **do chính người dùng sở hữu**.

**Nguyên lý bất biến:** *zero content on cloud của developer* – không ảnh, âm thanh, transcript nào nằm hoặc đi qua máy chủ của developer, ngoại trừ Managed Relay mã hóa đầu-cuối, chỉ chuyển tiếp (RL-02).

---

## 2. Lý do kinh doanh (Business Case)

| # | Vấn đề | Cơ hội mà EveSense nhắm tới |
| :-- | :-- | :-- |
| P1 | Dữ liệu vật lý (hóa đơn, mã lỗi máy, vị trí đồ vật) phải nhập tay qua quy trình 6 bước | Rút xuống "chụp + nói" một chạm |
| P2 | Siri / Google Assistant / Lens / Visual Intelligence là hệ sinh thái đóng | Giao thức mở, dữ liệu đi thẳng vào Notion, n8n tự host, NAS… |
| P3 | Trợ lý Big Tech mang tính xác suất | Quy trình tất định, kết quả nhất quán cho nghiệp vụ tài chính/vận hành |
| P4 | Phân mảnh thiết bị (Visual Intelligence chỉ máy cao cấp) | Chạy trên cả thiết bị đời thấp/cũ, đa hệ điều hành |

**Mô hình doanh thu (BR-60..63):** Free (1 Profile) → Lifetime Pro (IAP một lần, 14,99 hoặc 19,99 USD, chờ chốt – Q7) → Managed MCP Relay Cloud (2,99 USD/tháng, v1.1).

**Lợi thế cạnh tranh:** giao thức mở + dữ liệu thuộc người dùng; chi phí hạ tầng gần bằng 0 cho developer (không vận hành GPU/AI, không lưu nội dung); cộng đồng template.

---

## 3. Mục tiêu dự án và thước đo thành công

| **ID** | **Mục tiêu** | **Thước đo (theo BRD)** | **Trạng thái ngưỡng** |
| :-- | :-- | :-- | :-- |
| BO-1 | Rút ngắn thời gian từ vật thể thật tới dữ liệu có cấu trúc | Chụp → ghi sổ ≤ 3 giây (kịch bản hóa đơn, mạng tốt, không tính xác nhận) | Đề xuất, **chờ xác nhận** (Q9) |
| BO-2 | Onboarding nhanh, không kỹ thuật | ≥ 80% người dùng mới kết nối lần đầu ≤ 3 phút (quét QR) | Đề xuất; **khó đo** nếu không có analytics (xem OI-13) |
| BO-3 | Chi phí cloud của developer xấp xỉ 0 với Free/Pro | 0 chi phí GPU/AI suy luận phía developer | Xác định |
| BO-4 | Doanh thu bền vững cho solo dev | Chuyển đổi Free → Lifetime Pro *[X%]*; thuê bao Relay *[Y]* sau 6 tháng | **[TBD]** (Q9) |
| BO-5 | Xây cộng đồng và hệ sinh thái template | ≥ 4 template chính thức; lượt import/tải *[Z]* | Một nửa xác định; *[Z]* **[TBD]** |
| BO-6 | Qua kiểm duyệt App Store / Google Play ngay lần đầu | Không bị reject vì quyền riêng tư | Xác định |

**Mục tiêu theo phát hành:**

- **v1.0 (MVP):** đạt BO-1, BO-2, BO-3, BO-6 và hai template đầu tiên (đóng góp BO-5).
- **v1.1:** hoàn thiện BO-5 (đủ ≥ 4 template), mở BO-4 phần thuê bao Relay, thêm luồng MCP.

---

## 4. Phạm vi

### 4.1 Trong phạm vi

**v1.0 – MVP**

- App Flutter iOS + Android: chụp (chạm/giữ), nắn viền tài liệu, nén WebP < 300 KB, STT on-device (vi/en), OCR thô.
- Profile (Hóa đơn, Ghi nhớ đồ, Hiện trường), ghép nối bằng QR, chỉ báo trạng thái kết nối.
- Webhook `multipart/form-data` + chữ ký HMAC-SHA256, hàng đợi gửi offline (Outbox), thử lại có kiểm soát, chống trùng theo `event_id`.
- Human-in-the-Loop **đồng bộ** (chờ tối đa 15 giây, quá hạn vào "Chờ xác nhận").
- Xử lý lỗi, xoay secret, xuất/nhập cấu hình Profile.
- Quyền riêng tư: cảnh báo lần đầu, chặn HTTP công cộng, xóa dữ liệu cục bộ, chính sách quyền riêng tư, Data Safety / Privacy Label theo từng gói.
- Thương mại: Free, Lifetime Pro (IAP), Restore Purchases.
- Template: *Smart Expense Autopilot*, *Physical Second Brain*.

**v1.1 – Mở rộng**

- `@evesense/mcp-relay` (Node.js, stdio/SSE) với 3 tool: `capture_environment`, `scan_document`, `request_user_choice`.
- Push Gateway phi trạng thái; tùy chọn ntfy/Pushover.
- Managed MCP Relay Cloud (E2E, chỉ chuyển tiếp, thuê bao).
- HITL bất đồng bộ; widget màn hình khóa / Action Button iPhone; driver R2/S3/WebDAV.
- Template: *Claude Desktop Eye*, *Quick Home Inventory*, *Field Incident* (Jira + Slack).

### 4.2 Ngoài phạm vi (nguyên văn tinh thần BRD Mục 4.2)

- Trợ lý hội thoại đa năng kiểu Siri/Assistant.
- Chụp/ghi âm ngầm hoặc khi màn hình tắt (cấm theo RL-01).
- Lưu ảnh/âm thanh/transcript của người dùng trên máy chủ developer.
- Tự vận hành GPU/AI suy luận đám mây; cung cấp hộ API key AI (mô hình BYOK).
- Xây workflow nghiệp vụ thay người dùng (ngoài template mẫu).
- Tìm kiếm qua Telegram/ô tìm kiếm (UC-02) – thuộc phía workflow/template (quyết định D6).

### 4.3 Ranh giới cần giữ

Mọi đề xuất thay đổi chạm tới **luồng dữ liệu** (thêm SDK analytics/crash, gửi âm thanh thô, lưu nội dung phía server) phải được coi là thay đổi phạm vi mức cao, vì ảnh hưởng trực tiếp tới khai báo "No Data Collected" và khả năng qua kiểm duyệt store (R1, OI-07, OI-13).

---

## 5. Sản phẩm bàn giao (Deliverables)

| **ID** | **Sản phẩm bàn giao** | **Phát hành** | **Tiêu chí hoàn thành** |
| :-- | :-- | :-- | :-- |
| DL-01 | EveSense App (iOS + Android) | v1.0 | Qua Go/No-Go v1.0 (Mục 11) |
| DL-02 | Template pack: *Smart Expense Autopilot*, *Physical Second Brain* (file `.json`, README vi/en, ảnh workflow, test vector HMAC, nhánh HITL mẫu, sinh QR) | v1.0 | SRS Phụ lục C (TPL-01..08); TC-23 đạt |
| DL-03 | Hồ sơ store: video demo 45 giây, chính sách quyền riêng tư công khai, Data Safety / Privacy Label theo gói, chuỗi mô tả quyền OS | v1.0 | TC-29 đạt; checklist quyền riêng tư nội bộ đạt |
| DL-04 | Bộ tài liệu: BRD, SRS, báo cáo kết quả test (bộ TC-01..29), tài liệu hướng dẫn người dùng/FAQ | v1.0 | Được duyệt, đồng bộ phiên bản |
| DL-05 | `@evesense/mcp-relay` (mã nguồn mở, có tài liệu) | v1.1 | UC-04 chạy được với Claude Desktop |
| DL-06 | Push Gateway phi trạng thái | v1.1 | TC-31, TC-32: gateway không chứa nội dung, ảnh không đi qua gateway |
| DL-07 | Managed MCP Relay Cloud | v1.1 | Kiểm thử E2E độc lập (NFR-SEC-04) |
| DL-08 | Tính năng app v1.1: HITL bất đồng bộ, widget/Action Button, driver R2/S3/WebDAV | v1.1 | FR-HTL-10, FR-UXR-04, FR-TXN-11 đạt |
| DL-09 | Template v1.1: *Claude Desktop Eye*, *Quick Home Inventory*, *Field Incident* | v1.1 | Theo TPL-01..08 |

---

## 6. Lộ trình và cột mốc

### 6.1 Cột mốc v1.0

Thời gian dự kiến của BRD: **6–8 tuần gồm duyệt store**, cần đối chiếu lại sau prototype tuần 1. Ngày bắt đầu: *[điền]*.

| **Tuần** | **Cột mốc** | **Nội dung chính** | **Yêu cầu** |
| :-- | :-- | :-- | :-- |
| 1 | M1 – Core Engine + **Spike** | Chụp, nắn viền, nén, STT, màn hình chụp; chạy spike 3 việc: STT tiếng Việt on-device, nắn viền/khử bóng, multipart trên n8n/Make/Zapier | BR-01..03, 05..07, 40, 41 |
| 2 | M2 – Giao thức | Webhook multipart, HMAC, Outbox, xử lý lỗi | BR-10, 11, 13, 18 |
| 3 | M3 – HITL và QR | HITL đồng bộ, ghép nối QR; kiểm thử end-to-end hóa đơn → Sheets | BR-12, 20..23 |
| 4 | M4 – Template, quyền riêng tư, IAP | Template v1.0, cảnh báo/xóa dữ liệu, Lifetime Pro | BR-50, 51, 60, 61, 63, 70..73 |
| 5 | M5 – Hoàn thiện, nộp store | Video demo 45 giây, hồ sơ store, chạy bộ test | – |
| 6–8 | M6 – Duyệt store và ra mắt | Ra mắt cộng đồng: n8n forum, r/n8n, r/selfhosted, r/LocalLLaMA, Notion/Obsidian, Indie Hackers | – |

> Lưu ý lịch: BRD Mục 13 xếp template ở Tuần 4 nhưng BR-51 ghi "Tuần 3" (SRS OI-10). Charter theo Mục 13; cần thống nhất.

### 6.2 Cổng quyết định (Gate) [ĐX]

| **Gate** | **Thời điểm** | **Câu hỏi quyết định** | **Nếu không đạt** |
| :-- | :-- | :-- | :-- |
| G0 | Trước khi bắt đầu | Charter được ký; các điểm mở "Cao" đã có hướng xử lý (Mục 10) | Không khởi động |
| G1 | Cuối tuần 1 (sau spike) | STT tiếng Việt on-device khả thi? Multipart chạy được trên n8n/Make/Zapier? Ước lượng 6–8 tuần còn đúng? | Điều chỉnh phạm vi/lịch; xem lại tuyên bố "No Data Collected" cho tính năng nói (OI-03) |
| G2 | Cuối tuần 3 | Luồng hóa đơn → Sheets end-to-end chạy ổn? | Cắt giảm hạng mục "NÊN"/"CÓ THỂ" |
| G3 | Cuối tuần 5 | Đạt toàn bộ tiêu chí G1–G8 (Mục 11)? | Không nộp store |
| G4 | Sau duyệt store | Bản v1.0 được duyệt? | Sửa theo phản hồi, nộp lại |

### 6.3 v1.1

Bắt đầu sau khi v1.0 ổn định; lịch chi tiết **[TBD]**. Điều kiện đầu vào [ĐX]: (1) đã xác minh cách Apple/Google xét gateway và Relay theo định nghĩa "thu thập dữ liệu" hiện hành (BRD 16.3 mục 2, OI-07); (2) đã chọn cơ chế xác thực thuê bao cho Managed Relay (OI-08).

---

## 7. Nguồn lực và ngân sách

### 7.1 Nhân sự

BRD quy định **một lập trình viên độc lập**, kiêm Product Owner, phát triển, vận hành và hỗ trợ.

| **Vai trò** | **Người đảm nhiệm** | **Ghi chú** |
| :-- | :-- | :-- |
| Sponsor / Product Owner | *[điền]* | Quyết định phạm vi, giá, ưu tiên |
| Project Manager / BA | *[điền]* | Có thể kiêm với PO |
| Lập trình viên Flutter / Node.js | *[điền]* | 1 FTE trong 6–8 tuần cho v1.0 |
| QA | *[điền]* | Có thể kiêm; cần ≥ 2 đời máy thấp/cũ iOS/Android (SRS 11.3) |
| Rà soát pháp lý về dữ liệu cá nhân | *[điền / bên ngoài]* | Theo NFR-PRI-03 (Nghị định 13/2023/NĐ-CP) |

### 7.2 Ngân sách

BRD/SRS chưa nêu con số nào; Charter chỉ liệt kê các khoản cần lập dự toán **[ĐX]**.

| **Hạng mục** | **Ghi chú** | **Số tiền** |
| :-- | :-- | :-- |
| Tài khoản nhà phát triển Apple / Google Play | Cần cho nộp store và IAP | **[TBD]** |
| Thiết bị kiểm thử (iOS/Android, gồm máy đời thấp/cũ) | SRS 11.3 | **[TBD]** |
| Hạ tầng test: n8n tự host, Make/Zapier | Cho TC-09, TC-23 | **[TBD]** |
| Push Gateway và Managed Relay (v1.1) | Chi phí vận hành gần bằng 0 là mục tiêu, cần ước lượng thực tế | **[TBD]** |
| Rà soát pháp lý / kiểm thử bảo mật độc lập (v1.1, NFR-SEC-04) | | **[TBD]** |
| Video demo, tài liệu, chi phí cộng đồng | | **[TBD]** |

---

## 8. Các bên liên quan và trách nhiệm

| **Bên liên quan** | **Vai trò / Mối quan tâm** | **Mức ảnh hưởng** |
| :-- | :-- | :-- |
| Product Owner / Solo Dev | Ra quyết định, phát triển, vận hành, hỗ trợ | Cao |
| Apple App Store / Google Play | Kiểm duyệt quyền riêng tư, quyền camera/micro, IAP | **Cao** (quyết định ra mắt) |
| Người dùng phổ thông (Hoàng, Lan) | Thao tác 1 chạm, không thuật ngữ | Trung bình |
| Power User / Automation builder (Đức, Dev/Researcher) | Tùy biến payload, đa webhook, MCP, mã hóa | Trung bình |
| Cộng đồng n8n, Make, Notion, Obsidian, self-hosted | Kênh phân phối template, phản hồi | Trung bình |
| Nhà cung cấp phụ thuộc: ML Kit, VisionKit, STT gốc, n8n/Make/Zapier, MCP spec, APNs/FCM, Cloudflare R2/S3 | Thay đổi API/chính sách có thể ảnh hưởng thiết kế | Trung bình |

**Ma trận trách nhiệm (RACI) [ĐX]** – R: thực hiện, A: chịu trách nhiệm cuối, C: tham vấn, I: được thông báo.

| **Hoạt động** | **Sponsor/PO** | **PM/BA** | **Dev** | **QA** | **Pháp lý** |
| :-- | :-- | :-- | :-- | :-- | :-- |
| Chốt phạm vi, giá, KPI (Q7, Q9, Q11) | A | R | C | I | I |
| Giải quyết điểm mở SRS | A | R | C | C | C |
| Phát triển app / relay / gateway | I | C | A/R | C | I |
| Template và tài liệu | A | R | R | C | I |
| Bộ test và báo cáo Go/No-Go | A | R | C | R | I |
| Hồ sơ store, chính sách quyền riêng tư, Data Safety | A | R | C | C | R |
| Ra mắt cộng đồng | A | R | I | I | I |

Khi một người đảm nhiều vai trò, vẫn ghi lại người **ra quyết định** cho từng hạng mục để không lẫn giữa vai trò kiểm tra và vai trò thực hiện.

---

## 9. Giả định, ràng buộc và phụ thuộc

**Giả định** (nguồn BRD Mục 11 và SRS 2.6)

- Người dùng có (hoặc dùng template để có) endpoint webhook/n8n/Make; tự chịu chi phí API AI.
- STT gốc của hệ điều hành đủ chính xác cho tiếng Việt – **chưa xác minh**.
- n8n/Make/Zapier chấp nhận `multipart/form-data` với ảnh < 300 KB – **chưa xác minh**.

**Ràng buộc**

- Một lập trình viên; v1.0 trong 6–8 tuần gồm duyệt store.
- Chỉ chụp/ghi âm khi người dùng chủ động ở foreground hoặc chạm thông báo tương tác (RL-01).
- Xử lý AI nặng thuộc workflow/BYOK của người dùng; app không gọi API AI (RL-03).
- Secret lưu Keychain/Keystore; dùng thành phần gốc của OS (ML Kit Document Scanner, VisionKit, STT gốc).
- Tuân thủ chính sách Apple/Google và Nghị định 13/2023/NĐ-CP.

**Phụ thuộc bên thứ ba:** Google ML Kit, Apple VisionKit, SFSpeechRecognizer/SpeechRecognizer, n8n/Make/Zapier, MCP spec (phiên bản dùng **[TBD]**), StoreKit / Google Play Billing, APNs/FCM, Cloudflare R2/S3.

**Việc cần xác minh kỹ thuật** (BRD 16.3) – gắn vào spike tuần 1 và Gate G1:

1. STT tiếng Việt on-device trên iOS/Android ở máy mục tiêu.
2. Định nghĩa "thu thập dữ liệu" hiện hành của Apple/Google áp dụng thế nào cho gói Relay.
3. Giới hạn kích thước body và hỗ trợ multipart của n8n/Make/Zapier.
4. Ước lượng 6–8 tuần sau prototype tuần 1.

---

## 10. Rủi ro chính

Mức: **Cao** = ảnh hưởng thiết kế lõi hoặc khả năng qua store.

| **ID** | **Rủi ro** | **Mức** | **Giảm thiểu** | **Chủ rủi ro** |
| :-- | :-- | :-- | :-- | :-- |
| R1 | Bị reject vì quyền riêng tư/camera | Cao | Foreground-only, mô tả quyền rõ, Data Safety theo từng gói, STT on-device ưu tiên, video demo | Sponsor/PO |
| R2 / OI-07 | Push Gateway "phi trạng thái" vẫn phải giữ ánh xạ `route_id` ↔ push token, có thể bị xem là "thu thập" dữ liệu | Cao | Khai báo riêng cho tính năng MCP (v1.1), nêu trong chính sách, xác minh với định nghĩa hiện hành | Sponsor/PO |
| R4 | Người dùng khó thiết lập n8n/MCP | Cao | Template + QR + video hướng dẫn; Managed Relay | PM/BA |
| R5 | Lộ webhook/secret (gồm secret trong mã QR – OI-06) | Cao | HMAC, timestamp, xoay secret, Keychain/Keystore; QR có hạn `exp`, dùng một lần | Dev |
| R6 | Lộ dữ liệu nhạy cảm (hóa đơn, mã số thuế, hợp đồng, ảnh nhà) | Cao | TLS, cảnh báo/chặn HTTP, E2E cho relay, không log nội dung | Dev |
| R7 | Lịch quá chặt cho một người | Trung bình | Tách v1.0/v1.1; spike tuần 1; dự phòng thời gian duyệt store; sẵn danh sách hạng mục có thể cắt | PM/BA |
| R3 | Độ chính xác STT tiếng Việt / OCR hóa đơn kém | Trung bình | Cho phép sửa transcript; dùng VLM phía workflow làm nguồn chính | Dev |
| R8 | Big Tech mở rộng tích hợp, thu hẹp khoảng trống | Trung bình | Bám cộng đồng mở, template, tính tất định | Sponsor/PO |
| R9 | Hỗ trợ khách hàng vượt tải solo dev | Trung bình | FAQ, template kiểm thử sẵn, cộng đồng hỗ trợ | PM/BA |

**Rủi ro thiết kế phát hiện khi chuyển BRD → SRS** (cần Sponsor quyết định trước khóa thiết kế):

| **ID** | **Mức** | **Vấn đề** | **Đề xuất trong SRS** |
| :-- | :-- | :-- | :-- |
| OI-01 | Cao | HITL đồng bộ và "Chờ xác nhận" mâu thuẫn ngầm: khi kết nối đã đóng, app không có `options`/`callback_url` để hiển thị lại | UI thôi chờ sau 15 giây nhưng vẫn đọc phản hồi tới 60 giây; phản hồi tới muộn thì lưu vào "Chờ xác nhận" (FR-HTL-04) |
| OI-02 | Cao | "Free tối đa 1 Profile" xung đột với 3 Profile dựng sẵn và thanh vuốt Profile | Phương án A: Free 1 Profile (chọn 1 trong 3 mẫu). Phương án B: Free có 3 chế độ chụp, chỉ 1 đích webhook |
| OI-04 | Cao | Quy tắc lệch 5 phút mâu thuẫn hàng đợi offline: gửi bù sau > 5 phút sẽ luôn bị từ chối | `X-EveSense-Timestamp` = thời điểm gửi, ký lại mỗi lần thử; `timestamp` trong metadata = lúc chụp; chống replay nhờ dedupe `event_id` |
| OI-07 | Cao | (xem R2 ở trên) | FR-MCP-07 |

Các điểm mở mức Trung bình/Thấp (OI-03, 05, 06, 08, 09, 10, 11, 12, 13) nằm trong SRS Mục 12.

---

## 11. Tiêu chí thành công và Go/No-Go

### v1.0 (theo BRD Mục 14, gắn test theo SRS 11.1)

| **#** | **Tiêu chí** | **Test case** |
| :-- | :-- | :-- |
| G1 | Luồng hóa đơn khép kín: chụp/nói → n8n → (HITL nếu cần) → Google Sheets + Drive ổn định | TC-09, 19, 20 |
| G2 | HMAC được phía nhận xác minh đúng; gói lệch > 5 phút bị từ chối | TC-10, 11 |
| G3 | Gửi offline/online không mất, không trùng | TC-13 |
| G4 | Quá 15 giây không phản hồi: bản ghi vào "Chờ xác nhận", không mất dữ liệu | TC-21 |
| G5 | Ghép nối QR thành công trên cả iOS và Android | TC-12 |
| G6 | Cảnh báo quyền riêng tư, xóa dữ liệu, xoay secret hoạt động | TC-17, 26, 28 |
| G7 | Qua checklist quyền riêng tư nội bộ; Data Safety khai báo đúng từng gói | TC-29 |
| G8 | Hai template chính thức được kiểm thử và có tài liệu | TC-23 |

**Quy tắc quyết định [ĐX]:** dự án chỉ nộp store khi đạt cả 8 tiêu chí. Riêng G7 là điều kiện cứng, vì ảnh hưởng BO-6.

### v1.1

1. Tool MCP hoạt động với Claude Desktop ở ít nhất một kịch bản (UC-04; TC-30).
2. Ảnh không đi qua push gateway; gateway không lưu nội dung (TC-31, 32).
3. Managed Relay mã hóa đầu-cuối, được kiểm thử độc lập.

### Thước đo sau ra mắt

Bám BO-1..BO-6. Lưu ý: SRS FR-PRV-07 không tích hợp SDK analytics/crash ở v1.0 để giữ "No Data Collected", nên BO-2 và BO-4 chỉ đo được qua kênh gián tiếp (khảo sát, số liệu store, phản hồi cộng đồng) – Sponsor cần chấp nhận sự đánh đổi này (OI-13).

---

## 12. Điểm cần chốt trước khi ký Charter

| **#** | **Nội dung** | **Loại** | **Hạn chốt [ĐX]** |
| :-- | :-- | :-- | :-- |
| Q7 | Giá Lifetime Pro: 14,99 hay 19,99 USD; giá theo vùng | Thương mại | Trước tuần 4 (M4 – IAP) |
| Q9 | KPI định lượng (BO-4, BO-5) và ngưỡng hiệu năng/độ chính xác OCR-STT | KPI | Trước G3 |
| Q11 | Thị trường ưu tiên và ngôn ngữ ngoài vi/en | Phạm vi | Trước tuần 4 |
| OI-01, 02, 04 | HITL muộn; cách hiểu "1 Profile"; timestamp khi gửi bù | Thiết kế lõi | Trước G0 / đầu tuần 1 |
| OI-07, 08 | Khai báo dữ liệu cho gateway; xác thực thuê bao Relay | Store / v1.1 | Trước bắt đầu v1.1 |
| OI-09, 13 | Có gửi âm thanh thô không; có tích hợp analytics/crash không | Quyền riêng tư | Trước G0 |
| OI-10 | Template ở Tuần 3 hay Tuần 4 | Lịch | Trước G0 |
| – | Ngày bắt đầu, ngân sách, tên các vai trò | Charter | Trước G0 |

---

## 13. Quản trị dự án

**Ra quyết định.** Sponsor/PO quyết định phạm vi, giá, ưu tiên và Go/No-Go. PM/BA đề xuất, ghi nhật ký quyết định (tiếp nối nhật ký D1–D7 của BRD Mục 16).

**Quản lý thay đổi [ĐX].**

- Mọi thay đổi yêu cầu đi theo ID (BR/FR/NFR) và ghi lại: nội dung, lý do, ảnh hưởng lịch, ảnh hưởng luồng dữ liệu.
- Thay đổi chạm luồng dữ liệu, quyền OS, hoặc khai báo Data Safety → xếp mức **cao**, phải rà lại hồ sơ store và chính sách quyền riêng tư (R1).
- Thay đổi phạm vi làm dịch lịch v1.0 quá 1 tuần → đưa về Sponsor; ưu tiên cắt hạng mục "NÊN"/"CÓ THỂ" trước, giữ nguyên "PHẢI"/Must.
- Cập nhật đồng bộ BRD ↔ SRS ↔ Charter; đặc biệt BRD Phụ lục A cần sửa theo quyết định OI-04.

**Theo dõi và báo cáo [ĐX].** Tự rà soát hằng tuần với 4 mục: tiến độ theo mốc, rủi ro mới, thay đổi yêu cầu, quyết định đang chờ. Báo cáo tại mỗi Gate (G0–G4).

**Tài liệu.** Bộ tài liệu chuẩn: BRD v1.1, SRS (cần thống nhất số phiên bản – tệp đặt tên v1_0 nhưng nội dung ghi 0.1), Charter v0.1, báo cáo test.

---

## 14. Truyền thông và ra mắt

| **Đối tượng** | **Kênh** | **Thời điểm** |
| :-- | :-- | :-- |
| Cộng đồng automation | n8n forum, r/n8n, r/selfhosted | Tuần 6–8 (sau/cùng lúc duyệt store) |
| Cộng đồng AI/dev | r/LocalLLaMA, Indie Hackers | Tuần 6–8; nhắc v1.1 cho luồng MCP |
| Người dùng ghi chú/tri thức | Notion, Obsidian | Tuần 6–8, gắn với *Physical Second Brain* |
| Người dùng cuối | Trang store (ghi rõ quyền lợi Pro *đã có* và *sắp có* ở v1.1) | Khi nộp store |

**Thông điệp cần nhất quán:** dữ liệu thuộc về người dùng; giao thức mở; kết quả tất định; không lưu nội dung trên máy chủ developer (nói chính xác theo từng gói, không khẳng định quá mức vì Relay/gateway khai báo riêng).

---

## 15. Phê duyệt

Bằng việc ký dưới đây, Sponsor cho phép dự án khởi động theo phạm vi, mốc và nguyên tắc trong Charter, và ghi nhận các điểm ở Mục 12 sẽ được chốt theo hạn nêu trên.

| **Vai trò** | **Họ tên** | **Chữ ký** | **Ngày** |
| :-- | :-- | :-- | :-- |
| Sponsor / Product Owner | *[điền]* | | |
| Project Manager / BA | *[điền]* | | |
| Trưởng nhóm kỹ thuật | *[điền]* | | |

---

## Phụ lục A – Truy vết Charter ↔ BRD ↔ SRS

| **Mục tiêu** | **Yêu cầu BRD chính** | **Yêu cầu SRS chính** | **Sản phẩm bàn giao** | **Test/Gate** |
| :-- | :-- | :-- | :-- | :-- |
| BO-1 | BR-01, 02, 10, 11, 20..22 | FR-CAP-01..05, FR-TXN-01..02, NFR-PERF-03 | DL-01, DL-02 | G1; TC-09 |
| BO-2 | BR-12, 40..42, 50 | FR-PAI-01..02, FR-UXR-01..03, NFR-USA-01 | DL-01, DL-02 | G5; TC-12 |
| BO-3 | BR-03, 04, RL-02, RL-03 | FR-CAP-05, FR-CAP-06, CON-03 | DL-01 | TC-04 |
| BO-4 | BR-60..63 | FR-MON-01..05, FR-PRF-03 | DL-01, DL-07 | TC-15, 24, 25 |
| BO-5 | BR-50..53 | SRS Phụ lục C (TPL-01..08) | DL-02, DL-09 | G8; TC-23 |
| BO-6 | BR-70..73, RL-01 | FR-PRV-01..09, NFR-PRI-01..03, NFR-CMP-01 | DL-03 | G6, G7; TC-26..29 |

## Phụ lục B – Điểm chưa đồng bộ giữa các tài liệu cần xử lý

| **#** | **Vấn đề** | **Hành động đề xuất [ĐX]** |
| :-- | :-- | :-- |
| 1 | Tên tệp SRS ghi `v1_0` nhưng nội dung ghi "Phiên bản 0.1 – Bản nháp" | Thống nhất một số phiên bản |
| 2 | BRD Mục 13 xếp template ở Tuần 4, BR-51 ghi Tuần 3 (OI-10) | Sửa BR-51 hoặc Mục 13 |
| 3 | BRD Phụ lục A và BR-11 mô tả chữ ký chưa nhất quán (`timestamp + payload` và `Timestamp + metadata`); SRS đề xuất ký byte thô, phân cách bằng dấu chấm (OI-05) | Cập nhật BRD Phụ lục A sau khi Sponsor xác nhận OI-04, OI-05 |
| 4 | BR-70 và RL-02 nhắc "âm thanh" nhưng schema chỉ có `voice_transcript` (OI-09) | Xác nhận v1.0 không gửi âm thanh thô |
| 5 | BO-2 yêu cầu đo tỷ lệ kết nối lần đầu, nhưng FR-PRV-07 không cho tích hợp SDK phân tích (OI-13) | Chọn cách đo gián tiếp hoặc chấp nhận đo thủ công |
