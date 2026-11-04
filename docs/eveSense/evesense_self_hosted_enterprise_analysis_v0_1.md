# EveSense — Phân tích self-host, bảo mật hai đầu và hướng doanh nghiệp

| Mục | Nội dung |
| :-- | :-- |
| Phiên bản / ngày | 0.1 — 22/10/2026 |
| Trạng thái | Phân tích phương án sản phẩm, chưa khóa kiến trúc hoặc gói thương mại |
| Căn cứ | Ý tưởng mới của Product Owner về bộ tự triển khai và khách hàng doanh nghiệp; [bản làm rõ sản phẩm](evesense_product_refinement_v0_1.md); [kế hoạch triển khai](evesense_implementation_plan_v0_1.md) |
| Phạm vi lượt này | Phân tích và cập nhật tài liệu |

**Đề xuất chính:** phát triển EveSense thành một bộ gồm **ứng dụng di động + EveSense Gateway do khách tự chạy + giao thức/SDK kết nối**. Gateway cung cấp đầu nhận đáng tin cậy và giao diện quản trị vừa đủ; workflow nghiệp vụ vẫn nằm trong hệ thống khách đã chọn. Khả năng bán cho doanh nghiệp cần kiểm chứng qua một quy trình cụ thể và pilot có người chịu trách nhiệm mua.

Các khả năng mô tả dưới đây là đề xuất, chưa phải tính năng đã có. Nguồn kỹ thuật chính thức được đối chiếu ngày 22/10/2026; nhận định về thị trường và giá trị thương mại là giả thuyết sản phẩm.

## 1. Ý tưởng mới giải quyết thêm vấn đề gì?

Người dùng tự host hiện phải tự ghép webhook, xác thực, lưu trạng thái, chống trùng và phản hồi. Mỗi workflow tự làm một kiểu khiến app khó biết tác vụ đã xong chưa, khó phục hồi sau mất mạng và khó hỗ trợ khi cấu hình sai.

Gateway có thể đóng gói phần chung đó. Người dùng cài một bộ chuẩn, app ghép nối với bộ này, sau đó chọn dữ liệu được phép gửi và workflow xử lý. Việc cài container trở thành một phần của trải nghiệm sản phẩm có hướng dẫn, kiểm tra và khôi phục.

| Lớp sản phẩm | Giá trị cụ thể |
| :-- | :-- |
| App | Thu nhận có chủ đích; thao tác nhanh; xem tiến độ/kết quả; xử lý yêu cầu xác nhận |
| Gateway tự host | Nhận và giải mã; kiểm tra danh tính/quyền; lưu bền; theo dõi; chống trùng; chuyển đến đích được phép |
| Admin UI đi kèm | Ghép nối/thu hồi thiết bị; cấu hình kết nối; cấp mẫu; xem lỗi; quản lý lưu giữ |
| Protocol + SDK | Giúp khách nối backend riêng bằng cùng hợp đồng, không bắt buộc dùng một workflow engine |
| Gói doanh nghiệp | Quản trị người dùng/thiết bị/chính sách, audit, vận hành và hỗ trợ theo thỏa thuận |

Một Gateway tối thiểu có thể là một service và một kho lưu bền. Chỉ tách worker, database riêng hoặc triển khai nhiều node khi tải và yêu cầu vận hành chứng minh cần thiết.

Tác vụ cục bộ như mở trình soạn lịch vẫn chạy trên điện thoại. Gateway là lựa chọn cho kết nối và quản trị tương ứng; không bắt người chỉ dùng hành động cục bộ phải vận hành server.

## 2. “Mã hóa hai đầu” cần xác định hai đầu nào

**Self-host nói ai vận hành hệ thống. E2EE nói bên nào giữ khóa và đọc được nội dung.** Khách tự chạy server chưa đủ để kết luận có mã hóa đầu cuối; ngược lại, một relay do nhà cung cấp chạy vẫn có thể chỉ chuyển ciphertext nếu khóa nằm ở các đầu đã xác thực.

### 2.1 Bốn việc khác nhau trong bảo mật

| Cơ chế | Vai trò |
| :-- | :-- |
| HTTPS/TLS | Bảo vệ đường truyền tới điểm kết thúc TLS; cần xác thực chứng thư và bảo vệ các chặng tiếp theo |
| HMAC hoặc chữ ký | Kiểm tra tính toàn vẹn và xác thực thông điệp theo mô hình khóa đã chọn |
| Mã hóa nội dung ở tầng ứng dụng | Giữ payload kín qua các trung gian không giữ khóa giải mã |
| Mã hóa dữ liệu lưu trữ | Bảo vệ file, DB, backup theo mô hình đe dọa và quyền truy cập khóa |

HMAC không che nội dung. TLS có phạm vi bảo vệ theo kết nối; điểm giải mã TLS thuộc ranh giới tin cậy. Xem [RFC 2104 về HMAC](https://www.rfc-editor.org/rfc/rfc2104.html) và [OWASP về TLS](https://cheatsheetseries.owasp.org/cheatsheets/Transport_Layer_Security_Cheat_Sheet.html).

### 2.2 Ranh giới đề xuất cho EveSense

```mermaid
flowchart LR
    A[App của người dùng] -->|Payload mã hóa + HTTPS| R[Relay tùy chọn: chỉ ciphertext]
    R -->|Payload mã hóa| G[Gateway của khách: giải mã và kiểm tra quyền]
    A -->|Kết nối trực tiếp: payload mã hóa + HTTPS| G
    G --> W[Workflow hoặc API được khách cho phép]
    W --> D[Hệ thống lưu nghiệp vụ]
    W --> AI[AI tùy chọn theo chính sách]
    G -->|Kết quả mã hóa về đúng thiết bị| A
```

**Hai đầu của E2EE trong phương án này là app và Gateway của khách.** Gateway được phép đọc nội dung để kiểm tra và chuyển xử lý. Workflow, kho đích hoặc AI cũng đọc phần dữ liệu được gửi cho chúng. Việc bảo vệ từng chặng sau Gateway phải được mô tả riêng.

Ví dụ: điện thoại mã hóa ảnh hóa đơn; relay EveSense chỉ chuyển tiếp; Gateway trên server công ty giải mã; workflow gửi nội dung đến AI và ghi ERP. Cam kết phù hợp là “relay EveSense không có khóa đọc nội dung”, không phải “chỉ điện thoại đọc được” hay “dữ liệu không rời công ty” nếu vẫn gọi AI bên ngoài.

Nếu khách muốn Gateway cũng không đọc ảnh, phải đưa đầu giải mã tới một processor/thiết bị khác. Gateway khi đó chỉ quản lý phong bì và tuyến gửi; khả năng kiểm tra nội dung, tạo preview và xử lý tập trung sẽ khác. Nhu cầu này cần một chế độ riêng.

### 2.3 Các tình huống cần bảo vệ

| Tình huống | Yêu cầu thiết kế đề xuất |
| :-- | :-- |
| Người nghe trộm đường truyền | HTTPS; kiểm tra chứng thư; mã hóa payload nếu cần giữ kín qua trung gian |
| Relay hoặc proxy bị lộ | Khóa nội dung chỉ ở app/Gateway đã xác thực; giới hạn metadata, thời gian giữ và kích thước hàng đợi |
| Thiết bị lạ hoặc tài khoản bị thu hồi | Danh tính từng thiết bị, quyền theo tác vụ và trạng thái thu hồi kiểm tra tại Gateway |
| Payload bị sửa/phát lại | Mã hóa có xác thực, liên kết danh tính/ngữ cảnh; kiểm tra ID và dedupe lưu bền |
| Lộ DB/backup | Mã hóa lưu trữ, quyền khóa tách biệt, quản lý bản sao và kiểm thử khôi phục |
| Gateway hoặc điện thoại bị chiếm quyền khi đang giải mã | Cần bảo vệ endpoint, hạn quyền và giảm lưu giữ; mã hóa đường truyền không giải quyết được quyền truy cập tại đầu đọc |
| Template gửi sang đích ngoài ý muốn | Chính sách đích/input; xác nhận khi thay đổi; workflow không được tự mở rộng quyền |

Danh sách này định hướng threat model; chưa phải chứng nhận bảo mật.

## 3. Ghép nối và quản lý khóa phải là trải nghiệm sản phẩm

### 3.1 Luồng ghép nối đề xuất

1. Người quản trị mở Gateway, tạo lời mời thiết bị có hạn và quyền dự kiến.
2. QR chứa địa chỉ, định danh Gateway/workspace, public key hoặc fingerprint, phiên bản giao thức và mã mời dùng một lần; không nhúng master secret dùng chung lâu dài.
3. App hiển thị tổ chức, đích và dữ liệu được phép gửi. Khóa Gateway được xác thực qua QR lấy từ phiên quản trị tin cậy hoặc kênh tin cậy tương đương; không chỉ tải khóa từ cùng relay cần tránh tin cậy.
4. Thiết bị tạo bộ khóa theo thiết kế đã chọn, đăng ký public key và chứng minh giữ private key. Gateway tiêu thụ mã mời theo cách nguyên tử; có thể yêu cầu admin duyệt.
5. Hai bên lưu danh tính và quyền đã gắn; gửi thử nội dung không nhạy cảm theo cả hai chiều.
6. App chỉ bật những capability đã thương lượng và được chính sách cho phép. Gateway/khóa đổi bất thường cần luồng xác minh lại.

Public key không cần giữ bí mật nhưng cần bảo đảm đúng danh tính. Base64 của QR không phải mã hóa bảo mật; mã mời vẫn là secret ngắn hạn và có rủi ro nếu bị chụp lại trước khi dùng.

### 3.2 Chính sách khóa cần chốt

| Quyết định sản phẩm | Phương án đề xuất để thảo luận |
| :-- | :-- |
| Khóa từng điện thoại | Danh tính riêng từng thiết bị; private key được bảo vệ bằng cơ chế native phù hợp, tận dụng phần cứng khi nền tảng/thuật toán hỗ trợ |
| Khóa Gateway | Khách tạo và giữ; phương án backup/recovery do khách kiểm soát; doanh nghiệp có thể tích hợp secret manager/KMS |
| Xác thực và mã hóa | Tách vai trò khóa; không dùng một secret cố định cho mọi khách, thiết bị và mục đích |
| Đổi khóa | Có `key_id`, phiên bản và khoảng chuyển tiếp được kiểm soát; xử lý run/outbox còn dùng khóa cũ |
| Mất điện thoại | Thu hồi thiết bị và phiên; không hứa xóa từ xa bản rõ đã tồn tại trên máy offline |
| Mất khóa giải mã | Phục hồi bằng cơ chế đã chuẩn bị trước hoặc chấp nhận mất khả năng đọc dữ liệu tương ứng |
| Thay Gateway | Di chuyển danh tính, khóa, trạng thái và policy theo quy trình; không tự chuyển outbox sang server khác |
| Doanh nghiệp giữ quyền phục hồi | Vai trò quản lý khóa tổ chức được định nghĩa rõ; có log và phê duyệt phù hợp. Quyền phục hồi cũng là quyền có thể đọc dữ liệu |

Tham khảo vòng đời, backup, rotation và phục hồi trong [OWASP Key Management](https://cheatsheetseries.owasp.org/cheatsheets/Key_Management_Cheat_Sheet.html). “BYOK AI” là khách cấp API key cho AI; “khóa mã hóa do khách quản lý” là một yêu cầu khác, cần đặt tên riêng trong gói bán.

### 3.3 Lựa chọn kỹ thuật ở mức định hướng

Đánh giá thư viện được duy trì triển khai hybrid encryption có xác thực, thay vì tự ghép thuật toán. [RFC 9180 — HPKE](https://www.rfc-editor.org/rfc/rfc9180.html) là một phương án cần spike: base mode không xác thực người gửi; mã hóa không tự cung cấp phân quyền, chống replay hay forward secrecy khi khóa người nhận bị lộ. Chiều phản hồi cần thiết kế xác thực và mã hóa riêng về đúng thiết bị/người được cấp quyền.

Envelope nên có phiên bản, định danh khóa/người nhận, ID thông điệp và ngữ cảnh được bảo vệ toàn vẹn. Danh tính gửi phải được liên kết với envelope; tránh cho relay tráo payload giữa workspace, tác vụ hoặc thiết bị. Việc chọn mode, thư viện, nonce, streaming media và wire format cần review và test vector tương thích app/Gateway trước khi dùng dữ liệu thật.

Với kết nối trực tiếp hoàn toàn trong phạm vi khách tin cậy, HTTPS + xác thực phù hợp có thể là chế độ tối thiểu sau threat model. Mã hóa payload cần có trước khi quảng bá chế độ relay không đọc nội dung. Giữ mô tả chính xác cho từng chế độ. Cơ sở chọn lớp bảo vệ và tránh mật mã tự chế: [OWASP Cryptographic Storage](https://cheatsheetseries.owasp.org/cheatsheets/Cryptographic_Storage_Cheat_Sheet.html).

## 4. Nên cung cấp container, framework hay SDK?

Ba hình thức phục vụ ba nhu cầu khác nhau và có thể dùng chung một giao thức:

| Hình thức | Người sử dụng | Giá trị / chi phí duy trì |
| :-- | :-- | :-- |
| Container + bộ cài | Người dùng kỹ thuật, IT doanh nghiệp | Có endpoint chạy được, ghép nối, lưu trạng thái, quản trị; cần tài liệu vận hành và hỗ trợ nâng cấp |
| SDK/adapter server | Đội phát triển có backend sẵn | Thực hiện protocol, kiểm tra envelope và ánh xạ kết quả; khách chịu trách nhiệm tích hợp/lưu bền |
| Framework mở rộng Gateway | Đội cần handler đặc thù | Mở rộng có cấu trúc, nhưng tăng bề mặt API, tương thích và rủi ro chạy mã; làm sau khi có nhu cầu lặp lại |

**Ưu tiên sản phẩm đề xuất:** container cài được + protocol có tài liệu + một adapter mẫu. SDK phát triển từ nhu cầu tích hợp thực; chưa cần hứa framework plugin tổng quát.

### 4.1 Bản Gateway đầu tiên nên có

- CLI hoặc trình khởi tạo cấu hình: địa chỉ truy cập, TLS, kho lưu bền, tạo admin và khóa ban đầu.
- Ghép nối, liệt kê, thu hồi thiết bị; quyền từng connection/tác vụ.
- Discovery capability; nhận run; xác nhận đã lưu bền; status lookup; câu hỏi/quyết định và hạn trả lời.
- Nhận ID nguyên tử, lưu trạng thái từng bước và outbox chuyển workflow. Chống trùng tại Gateway chưa bảo đảm “exactly once” ở ERP/Sheets; adapter và hệ thống đích cần cơ chế idempotency hoặc đối soát phù hợp.
- Adapter webhook đầu tiên; danh sách đích được cho phép; credential hệ thống đích nằm phía khách, không phân phối khóa ERP/AI dùng chung xuống mọi điện thoại.
- Health/readiness; hạn mức; backup/restore; migration; lịch sử thay đổi cấu hình; log mặc định không chứa ảnh/transcript/secret.

Gateway quản lý hợp đồng giao tiếp và trạng thái có thể kiểm chứng. Workflow vẫn quyết định nghiệp vụ: trích xuất gì, duyệt khi nào, ghi trường nào và sửa lỗi từng bước ra sao. Không cần xây lại n8n trong Gateway.

### 4.2 Đóng gói và vận hành

Đề xuất bộ cài Compose cho một máy Linux trước; image có version cố định, có thể bổ sung `amd64`/`arm64` sau kiểm thử. Hỗ trợ NAS chỉ công bố cho model/kiến trúc đã thử. Cấu hình production cần volume bền, restart/health, giới hạn tài nguyên, log và quy trình cập nhật. [Docker có hướng dẫn Compose trên một server](https://docs.docker.com/compose/how-tos/production/).

Compose secrets có thể đưa secret vào container theo quyền service qua file mount; cơ chế đó không tự mã hóa file nguồn trên host và không thay thế secret manager/KMS. Xem [Docker Compose secrets](https://docs.docker.com/compose/how-tos/use-secrets/).

Mỗi bản phát hành cần đi kèm danh sách phiên bản app/protocol tương thích, hướng dẫn backup trước migration, quy trình phục hồi nếu nâng cấp lỗi, nguồn image được xác thực và lịch sửa lỗi bảo mật. Không giả định rollback image sẽ đảo ngược được migration DB.

## 5. Các mô hình triển khai và đánh đổi

| Mô hình | Đường đi | Điểm mạnh | Trách nhiệm / giới hạn |
| :-- | :-- | :-- | :-- |
| Webhook trực tiếp | App → endpoint khách đã có | Ít thành phần; phù hợp tích hợp đơn giản | Endpoint phải tự hỗ trợ giải mã nếu bật payload encryption; capability/status tùy contract; không có E2EE “tự nhiên” với webhook bất kỳ |
| Gateway trong LAN/VPN | App → Gateway nội bộ → workflow | Phù hợp mạng công ty/NAS; kiểm soát đích tập trung | Khách quản lý mạng, TLS và khả năng truy cập ngoài công ty; app không được dùng ping Internet làm điều kiện chặn LAN |
| Gateway có HTTPS công khai | App → Gateway trên VPS/VPC/on-prem được mở truy cập | Thuận tiện cho thiết bị di động ở ngoài | Cần vận hành public endpoint, xác thực, giới hạn tải và vá lỗi |
| Gateway + relay tùy chọn | App → relay → kết nối outbound của Gateway | Có thể giảm nhu cầu mở cổng inbound | Cần thiết kế xác thực tuyến/kết nối outbound; E2EE hai chiều; relay vẫn biết một phần metadata và có chi phí băng thông/hàng đợi |

Một reverse tunnel kết thúc TLS ở nhà cung cấp không mặc nhiên có cùng ranh giới bảo mật với relay chỉ ciphertext. Nếu khách cần môi trường không ra Internet, phải xác định riêng đường mạng di động vào nội bộ, cấp phép offline, cập nhật thủ công, AI nội bộ và giới hạn push. “Gateway không cần cloud EveSense” và “toàn bộ giải pháp air-gapped” là hai mức sản phẩm khác nhau.

## 6. Quyền kiểm soát dữ liệu cần đi xuyên suốt luồng

| Vị trí | Câu hỏi sản phẩm phải trả lời |
| :-- | :-- |
| Điện thoại | Giữ ảnh/bản nháp bao lâu? Ai xem được? Xóa app/mất máy ảnh hưởng gì? Hồ sơ công việc tách dữ liệu cá nhân ra sao? |
| Relay | Có giữ ciphertext khi Gateway offline không? TTL/quota? Ai thấy IP, thời điểm, kích thước và định danh tuyến? |
| Gateway | Giữ input/output trong bao lâu, có mã hóa DB/file/backup không? Ai quản lý khóa? |
| Workflow/AI | Dữ liệu có rời hạ tầng khách không? Execution history, log lỗi và request AI giữ gì? |
| Hệ thống nghiệp vụ | Ai có quyền đọc/sửa/xóa? Bản ghi có link và chính sách lưu giữ riêng nào? |
| Hỗ trợ và quản trị | Support bundle có được xem trước? Có loại nội dung/secret không? Kênh hỗ trợ có quyền truy cập tạm thời hay thường trực? |

n8n có cấu hình lưu và dọn execution data; cần xem cả lần chạy lỗi, dữ liệu binary và lịch sử debug khi thiết kế template. Không suy ra mã hóa app → Gateway đồng nghĩa các bản sao trong workflow cũng được mã hóa tương tự. [Tài liệu quản lý execution data của n8n](https://docs.n8n.io/deploy/host-n8n/configure-n8n/scaling/manage-execution-data).

Đề xuất tách về mặt trách nhiệm: **đường xử lý nội dung** ở hạ tầng khách; **quản trị/cấp phép/cập nhật** có thể do khách tự chạy hoặc dùng dịch vụ EveSense. Không bắt buộc nội dung đi qua máy chủ cấp phép. Metadata quản trị, telemetry và dữ liệu billing phải có danh mục rõ; một control plane có thể thay đích hoặc khóa cũng có thể ảnh hưởng bảo mật dù không trực tiếp nhận ảnh.

Mẫu “AI nội bộ” cần kiểm tra cả OCR/STT, embedding và mọi adapter, không chỉ địa chỉ mô hình chính. “Không có khóa đọc nội dung ở relay” cũng cần được kiểm chứng ở log, crash reporting, backup và quy trình support.

## 7. Có thể bán cho doanh nghiệp theo bài toán nào?

**Có cơ sở để thử hướng B2B, nhưng mã hóa/self-host là điều kiện phục vụ một số khách, chưa tự chứng minh nhu cầu mua.** Giá trị cần kiểm chứng là giảm thao tác nhập lại, giảm thất lạc và biết việc đã tới đúng hệ thống. Người mua thường cần thấy kết quả của một quy trình, chi phí triển khai và người chịu trách nhiệm khi lỗi.

### 7.1 Một số phân khúc ứng viên

| Kịch bản | Input → kết quả | Người dùng / người có thể duyệt mua | Điều cần kiểm chứng |
| :-- | :-- | :-- | :-- |
| Bảo trì / vận hành hiện trường | Ảnh + mã tài sản + mô tả → ticket/biên bản trong hệ thống hiện có | Kỹ thuật viên / trưởng vận hành + IT | Có phải nhập cùng dữ liệu nhiều nơi? Có API? Offline thường xuyên không? |
| Kiểm tra kho / chất lượng | Ảnh + mã lô/vị trí + checklist → phiếu kiểm tra và yêu cầu xử lý | Nhân viên kho/QA / quản lý kho hoặc chất lượng | Có cần truy xuất nguồn gốc, sửa/duyệt nhiều bước và thiết bị dùng chung? |
| Chứng từ / chi phí nội bộ | Ảnh + ngữ cảnh → bản ghi chờ duyệt trong hệ thống tài chính | Nhân viên/kế toán / phụ trách tài chính + IT | Quy trình đang dùng đã giải quyết phần này chưa? Độ chính xác và yêu cầu lưu chứng từ nào là bắt buộc? |
| Đơn vị tích hợp / MSP | Cấu hình một bộ giải pháp lặp lại cho nhiều khách | Kỹ sư tích hợp / chủ đơn vị dịch vụ | Có đủ cấu hình dùng lại? Ai vận hành, hỗ trợ và chịu trách nhiệm ở từng khách? |

Các dòng trên là giả thuyết để phỏng vấn, chưa phải thị trường hay phân khúc đã được xác nhận.

**Ưu tiên khám phá đề xuất:** một đội vận hành/bảo trì đã có hệ thống ticket hoặc biểu mẫu điện tử. Chọn một quy trình ảnh + mô tả + xác nhận, một đích ghi và một người quản lý kết quả. Đánh giá lợi thế so với biểu mẫu web/mobile sẵn có, app của hệ thống đích và giải pháp low-code; nếu app đích đã làm đủ tốt thì cần tìm điểm nghẽn khác.

### 7.2 Ví dụ một quy trình để bán thử

1. IT cài Gateway trong hạ tầng công ty, kết nối hệ thống ticket và duyệt đích dữ liệu.
2. Trưởng đội phát hành mẫu “Ghi nhận sự cố máy”; nhân viên chỉ thay những trường được phép, không sửa endpoint hoặc chính sách AI.
3. Kỹ thuật viên chụp ảnh, nhập mã máy và mô tả. Mất mạng thì app giữ bản đã lưu bền, hiển thị rõ đang chờ.
4. Gateway kiểm tra thiết bị/quyền, giải mã, ghi nhận ID rồi chuyển workflow. Workflow tạo ticket hoặc yêu cầu bổ sung.
5. Người được giao xác nhận nhận câu hỏi trên thiết bị đã đăng ký; Gateway kiểm tra quyền và phiên bản câu hỏi khi nhận quyết định.
6. App hiện mã ticket và link mở trong hệ thống đích. Quản lý xem các tác vụ lỗi/chờ, IT có thể thu hồi thiết bị mất.

Kết quả bán thử là “ghi nhận sự cố vào hệ thống của công ty và theo dõi được”, với bộ triển khai và hỗ trợ tương ứng. Chưa cần xây một hệ thống quản lý bảo trì hoàn chỉnh.

### 7.3 Những khả năng doanh nghiệp làm thay đổi sản phẩm

| Khía cạnh | Thiết kế đề xuất / câu hỏi phải xác nhận |
| :-- | :-- |
| Chủ sở hữu | Tác vụ/kết nối công việc thuộc tổ chức; xác định quyền của nhân viên, quản lý và admin đối với nội dung |
| Người dùng và thiết bị | Tách user identity khỏi device identity; hỗ trợ bài toán máy dùng chung nếu pilot cần; một QR thiết bị không thay thế đăng nhập nhân viên |
| Phân quyền | Tối thiểu admin cấu hình, người chạy và người duyệt; quyền kiểm tra phía server cho từng run/decision |
| Cấp cấu hình tập trung | Mẫu được duyệt, phiên bản chính sách, trường được sửa và đích được phép; run đang chạy giữ snapshot và vẫn chịu kiểm tra quyền hiện hành |
| Thu hồi | Khóa thiết bị/user để chặn yêu cầu mới, đọc kết quả và quyết định; công bố giới hạn với dữ liệu đã tải xuống và điện thoại offline |
| Audit | Ai tạo/chạy/duyệt/đổi cấu hình; thời điểm, kết quả, ID liên quan; hạn quyền xóa/sửa log. Không mặc định ghi toàn bộ nội dung nhạy cảm |
| Đăng nhập tổ chức | Tích hợp IdP khi khách cần; có thể dùng OIDC. Việc đăng nhập vẫn cần phân quyền và quản lý vòng đời tài khoản ở Gateway |
| Vận hành | Backup/restore có thử nghiệm, theo dõi sức khỏe, nâng cấp có kế hoạch, thời gian hỗ trợ; HA chỉ khi đã có yêu cầu và phương án vận hành |
| Hạ tầng và mạng | Triển khai riêng cho từng khách ban đầu; phân định on-prem/VPC/managed; xác định mức egress, proxy, VPN và offline |
| Quản lý điện thoại | Chốt nhu cầu MDM, cấu hình ứng dụng và chính sách BYOD; không hứa remote wipe bằng app thông thường |

OIDC cung cấp lớp xác thực danh tính; những phần quyền nghiệp vụ và quản trị thiết bị ở trên là thiết kế bổ sung của EveSense. [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html).

Pilot nhỏ có thể chọn bộ quản trị tối thiểu phù hợp; một khách yêu cầu SSO, HA, chứng nhận hoặc audit chuyên biệt sẽ làm thay đổi phạm vi và giá. Việc đáp ứng pháp lý/chứng nhận cần được đánh giá theo dữ liệu, thị trường và hợp đồng cụ thể, không suy ra chỉ từ tính năng mã hóa.

## 8. Gói sản phẩm và mô hình doanh thu đề xuất

### 8.1 Phân biệt khả năng kỹ thuật và quyền sử dụng

“Self-host” là cách triển khai, không tự có nghĩa miễn phí, mã nguồn mở hay được phép phân phối lại. Cần công bố riêng quyền dùng cá nhân, nội bộ doanh nghiệp và cung cấp dịch vụ cho khách khác.

| Gói ứng viên | Giá trị có thể bán | Cách tính phí để thử |
| :-- | :-- | :-- |
| Personal | App, tác vụ cá nhân và kết nối tự quản | Free/Pro; chỉ áp dụng mua một lần cho phạm vi app đã định nghĩa |
| Self-host Starter | Gateway chuẩn, bộ cài, tài liệu và adapter cơ bản | Chọn một chính sách rõ: core miễn phí theo license đã công bố hoặc license self-host trả phí; kiểm chứng chi phí support trước khi cam kết |
| Business Self-hosted | Cấp mẫu/chính sách tập trung, vai trò, audit, quản lý nhiều thiết bị, hỗ trợ | Phí nền theo tổ chức/deployment + mức thiết bị được cấp quyền, hoặc gói năm; định nghĩa cách đo cho môi trường offline |
| Managed Dedicated | Cùng bộ sản phẩm, nhà cung cấp vận hành theo hợp đồng | Phí vận hành định kỳ + hạ tầng/storage/relay/AI nếu có; ranh giới quyền đọc nội dung phải công bố |
| Integration / Partner | Adapter riêng, rollout, đào tạo, hợp đồng hỗ trợ | Phí triển khai + bảo trì; quyền MSP/OEM và chi phí tích hợp bên thứ ba được tách rõ |

Không nên thu phí riêng cho việc bảo vệ cơ bản như HTTPS, khóa riêng từng thiết bị và thu hồi. Giá trị gói cao hơn nằm ở quản trị, tích hợp, vận hành và trách nhiệm hỗ trợ. Mở giao thức/SDK giúp khách kiểm tra và tích hợp; chính sách nguồn mở của Gateway là quyết định riêng, cần cân bằng khả năng phân phối, niềm tin và doanh thu.

### 8.2 Kinh tế sản phẩm cần tính trước

- Self-host giảm phần hạ tầng nội dung EveSense phải vận hành; vẫn phát sinh sửa lỗi, kiểm thử nhiều bản OS/server, hỗ trợ cài đặt và tương thích adapter.
- Relay có băng thông, lưu tạm ciphertext, kết nối đang mở, chống lạm dụng và xử lý sự cố. “Không đọc nội dung” không đồng nghĩa chi phí bằng 0.
- Bản enterprise tạo nhu cầu migration, bảo mật, hồ sơ mua hàng, hỗ trợ và trách nhiệm hợp đồng. Solo dev cần giới hạn danh sách môi trường/adapter được hỗ trợ.
- Tách phí phần mềm, triển khai, hỗ trợ, AI và hệ thống đích. Không gộp subscription dịch vụ vào cam kết Lifetime của app.
- Chính sách hết hạn license phải giữ đường xem/xuất dữ liệu và xử lý tác vụ đang chờ đã cam kết; thời gian gia hạn và giới hạn tính năng được quy định trước, đặc biệt với môi trường offline.

Chưa nên đặt bảng giá cố định. Bước kiểm chứng phù hợp là một pilot trả phí, đo thời gian tiết kiệm và công hỗ trợ thực tế, rồi xây giả thuyết giá dựa trên lợi ích và chi phí phục vụ.

### 8.3 Điểm cấp phép khi dùng n8n

Tài liệu chính thức n8n phân biệt cài đặt nội bộ, cung cấp dịch vụ và để khách tự xây/cấu hình workflow; một số mô hình cần license thương mại, kể cả khi dùng giao diện riêng thay editor n8n. Vì vậy, bán Gateway/adapter nối với hệ thống do khách quản lý và nhúng/bán kèm n8n là các phương án cần xem xét riêng. Xác nhận mô hình phân phối cụ thể trước khi đưa n8n vào gói bán. [FAQ cấp phép chính thức của n8n](https://support.n8n.io/article/can-i-use-your-license-for-my-use-case).

## 9. Bản đầu nên kiểm chứng đến đâu?

Đề xuất chọn **một Gateway, một adapter, một quy trình, một nhóm dùng thử**. Dùng kiến trúc có thể bổ sung quản trị tổ chức nhưng triển khai theo nhu cầu đã thấy; chưa mở đồng thời mọi chế độ relay, Kubernetes, SDK đa ngôn ngữ và marketplace.

| Bước | Kết quả cần review | Điều kiện đi tiếp |
| :-- | :-- | :-- |
| Khám phá người mua | Phỏng vấn người dùng, quản lý nghiệp vụ và IT; quan sát quy trình; xác định hệ thống đích và người duyệt chi | Có vấn đề lặp lại, quyền truy cập tích hợp và người đồng ý thử nghiệm |
| Prototype bộ tự host | Cài mới → tạo lời mời → ghép nối → gửi thử → xem trạng thái → backup/restore | Người khác có thể cài từ hướng dẫn; lỗi được chẩn đoán mà không cần chia sẻ secret |
| Spike bảo mật/giao thức | Hai chiều app/Gateway; xác thực khóa; sửa/phát lại ciphertext; đổi/thu hồi khóa; mất phản hồi; khôi phục sau restart | Có threat model, test vector, giới hạn rõ và review thiết kế trước dữ liệu nhạy cảm |
| Pilot một quy trình | Run thật vào một đích; offline/reopen; một câu hỏi xác nhận; audit và revoke đủ cho khách thử | Đo được lợi ích so với cách cũ, kết quả đúng và số giờ hỗ trợ; có người chịu trách nhiệm vận hành |
| Quyết định sản phẩm | Tổng hợp tính năng dùng thật, adapter dùng lại được, chi phí hỗ trợ và phản hồi mua | Chọn ưu tiên Personal hay Business; cập nhật phạm vi, license và ước lượng |

Chỉ số đề xuất: thời gian thiết lập server và ghép nối đo riêng; tỷ lệ run tới kết quả xác nhận được; tỷ lệ khôi phục sau lỗi mạng; lỗi/nhập lại; thời gian xử lý trước/sau; số giờ hỗ trợ mỗi deployment. Đo ack, thời gian xử lý workflow và thời gian con người duyệt thành các chặng riêng.

Các bài thử quan trọng: QR bị dùng lần hai; khóa Gateway bị thay; thiết bị bị thu hồi nhưng còn outbox; reply bị gửi nhầm user; ciphertext bị phát lại; receiver ghi xong rồi mất response; workflow thành công một phần; backup thiếu khóa; đổi phiên bản khi còn run chờ. Chưa gán ngưỡng hiệu năng hoặc cam kết SLA trước đo trên môi trường mục tiêu.

## 10. Tác động tới kế hoạch hiện tại

Kế hoạch v0.1 vẫn là baseline đề xuất cho app cá nhân; tài liệu này mở thêm một nhánh cần chọn ưu tiên. Nếu chọn Gateway làm đầu nhận chuẩn, phần server trở thành một deliverable sản phẩm, cần cộng công triển khai/vận hành và ước lượng lại.

| Phần kế hoạch | Điều chỉnh đề xuất khi chọn nhánh Gateway |
| :-- | :-- |
| P0 | Chốt chế độ kết nối đầu tiên, ranh giới tin cậy, quyền sở hữu dữ liệu/khóa và kịch bản pilot |
| P1 | Bổ sung spike app ↔ Gateway, pairing/crypto/revoke, lưu bền receiver và bộ cài; chọn protocol compatibility |
| P2 | Connection có Gateway identity, deployment mode, capability và trạng thái tin cậy; chừa reference tổ chức nếu đã chọn B2B |
| P4/P5 | Gateway nhận/lưu/status/decision theo contract; workflow adapter là một phần tích hợp phía sau Gateway |
| P7 | Thêm deliverable server image/bộ cài, migration, backup/restore, hướng dẫn admin, chính sách support và quyền sử dụng |
| Enterprise | Tách backlog IAM/policy/audit/IdP/MDM/HA theo yêu cầu pilot; chưa tự đưa toàn bộ vào MVP app |

Không tái sử dụng helper XOR/secret mặc định hiện tại làm nền cho Gateway hoặc quảng bá E2EE. Phần mật mã và credential thật phải được thay bằng thiết kế đã kiểm chứng như các điểm chuẩn bị trong kế hoạch v0.1.

## 11. Những quyết định sản phẩm nên chốt tiếp

| Quyết định | Phương án mặc định để thảo luận |
| :-- | :-- |
| Khách đầu tiên | Cá nhân kỹ thuật hoặc một đội vận hành có hệ thống đích và người phụ trách IT; chọn một nhánh để thử trước |
| Sản phẩm server đầu tiên | Gateway cài trên một máy bằng Compose; protocol có tài liệu và một adapter |
| Mức bảo mật đầu tiên | Trực tiếp HTTPS + xác thực; hoàn thành payload encryption và key lifecycle trước khi cung cấp relay không đọc nội dung |
| Chủ thể được đọc | App + Gateway khách; các bên xử lý tiếp theo được công bố theo mẫu/policy |
| Quản trị doanh nghiệp | Cấu hình tập trung, danh tính user/device, quyền, audit và revoke theo pilot; IdP/HA khi đã có nhu cầu |
| Quyền sử dụng và tiền | Công bố quyền self-host; thử phí triển khai/pilot và gói Business theo năm; chưa khóa giá |
| Thứ tự đầu tư | Bộ tự host dùng được và một quy trình khép kín trước khi mở framework plugin hoặc nhiều môi trường deployment |

Các lựa chọn này là đầu vào cho lần hoàn thiện BRD/SRS/Charter tiếp theo, cùng kết quả kiểm chứng, thay vì xem mọi hướng mở rộng là phạm vi đã được duyệt.
