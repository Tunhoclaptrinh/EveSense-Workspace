# EveSense — Làm rõ sản phẩm và nghiệp vụ trước khi code

| Mục | Nội dung |
| :-- | :-- |
| Phiên bản | 0.1 — bản phân tích để thảo luận |
| Ngày cập nhật | 20/10/2026 |
| Căn cứ | Phản hồi trực tiếp của Product Owner; `../idea.md`; BRD v1.1; SRS bản nháp; Charter v0.1 |
| Trạng thái | Đã xác nhận định hướng; phạm vi phát hành và các thiết kế bên dưới là đề xuất |
| Cách đọc | **[XN]**: chủ sản phẩm đã xác nhận. **[ĐX]**: đề xuất cần xem xét. **[CX]**: cần kiểm chứng bằng thử nghiệm hoặc nghiên cứu tiếp. |

Tài liệu này làm rõ ý tưởng trước khi sửa đặc tả triển khai. Không coi các đề xuất ở đây là quyết định đã duyệt. BRD/SRS/Charter cũ vẫn chứa các giả định cần đồng bộ, đặc biệt về Flutter, camera là trung tâm, HITL đồng bộ và giới hạn Profile.

> **Hướng phân tích bổ sung 22/10/2026:** [Self-host, bảo mật hai đầu và khả năng bán cho doanh nghiệp](evesense_self_hosted_enterprise_analysis_v0_1.md) làm rõ phương án Gateway/container/SDK, quản lý khóa, vận hành và gói B2B theo ý tưởng mới của Product Owner. Đây là các phương án để kiểm chứng, chưa thay đổi các trạng thái xác nhận trong tài liệu này.

## 1. Định nghĩa sản phẩm sau trao đổi

**[XN] EveSense là một hub tương tác cá nhân theo tư tưởng template-first: người dùng chọn việc muốn làm, cấu hình cách kích hoạt, thu nhận input, kết nối hệ thống xử lý, nhận output và phản hồi lại.**

Người dùng phổ thông bắt đầu bằng mẫu thực dụng; power user có thể thay đổi từng phần và tự đấu nối. Workflow có thể do người dùng tự host hoặc do nhà cung cấp dịch vụ vận hành. EveSense có thể cung cấp dịch vụ sẵn trong tương lai, nhưng đây chưa phải cam kết phải có ngay ở bản đầu.

**[XN] Ranh giới dữ liệu:** ứng dụng tập trung vào tiếp nhận, gửi, tương tác và theo dõi kết quả. Sổ chi tiêu, kho đồ vật, lịch và hệ thống ghi chú chính thức nằm ở các đích đã kết nối. Lịch sử tác vụ và bản nháp trên điện thoại phục vụ vận hành, không tự trở thành một app kế toán hay kho tri thức đầy đủ.

Thông điệp giới thiệu **[ĐX]**:

> Chọn một mẫu, gắn vào cách thao tác quen thuộc, rồi chụp, nói hoặc nhập để đưa thông tin đến đúng nơi và nhận lại kết quả.

Ví dụ: giữ nút “Chi tiêu” để chụp hóa đơn và nói ngữ cảnh; chạm “Ghi nhớ đồ” để lưu ảnh và nơi cất; bấm “Thêm lịch” để nhập hoặc nói nội dung rồi kiểm tra lịch hẹn trước khi lưu.

“Ambient sensing” trong tên tài liệu cũ dễ gợi ý cảm biến luôn chạy. Cần mô tả rõ hoạt động do người dùng kích hoạt; tên thương mại EveSense có thể giữ nguyên.

## 2. Những điều đã xác nhận và điều còn là giả thuyết

| ID | Nội dung | Trạng thái |
| :-- | :-- | :-- |
| PD-01 | Phục vụ từ cơ bản đến nâng cao, ưu tiên khả năng tiếp cận của người dùng phổ thông | [XN] |
| PD-02 | Template là điểm bắt đầu; người dùng có thể tùy biến phím tắt, cử chỉ, hành vi, input, output và phản hồi | [XN] |
| PD-03 | Cho phép tự host và tự cấu hình API/workflow; có thể dùng dịch vụ sẵn khi thực sự có tích hợp | [XN] |
| PD-04 | Dữ liệu nghiệp vụ chính nằm ở hệ thống đích | [XN] |
| PD-05 | Kịch bản cần đa dạng và thực dụng: hóa đơn, ghi nhớ đồ, ghi chú, lịch/nhắc việc | [XN] |
| PD-06 | Nhu cầu tùy biến có đủ thường xuyên để người dùng trả phí | [CX] — chưa có phỏng vấn, thử nghiệm hay số liệu thị trường |
| PD-07 | Template và hướng dẫn đủ giúp người không biết kỹ thuật kết nối dịch vụ bên ngoài | [CX] — phụ thuộc dịch vụ, tài khoản và quyền truy cập thực tế |
| PD-08 | Ba mức tùy biến và bộ hành động giới hạn bên dưới đủ đáp ứng ý tưởng hub | [ĐX] |

Không cần chọn giữa phổ thông và power user ở tầm nhìn dài hạn. Cần chọn một **trải nghiệm mặc định đơn giản**, rồi chỉ mở thêm độ phức tạp khi người dùng cần.

## 3. Giá trị sản phẩm và cách kiểm chứng

Giá trị cần chứng minh gồm: bắt đầu một việc nhanh; gửi đúng đích đã cấu hình; biết việc đã tới đâu; xử lý tiếp được khi cần xác nhận hoặc gặp lỗi; đổi cách tương tác mà không phải viết lại workflow.

Đối tượng dùng và người cấu hình có thể khác nhau. Một người biết kỹ thuật có thể dựng workflow cho gia đình, sau đó từng người tự ghép nối điện thoại. Đây là cách tiếp cận sớm hợp lý **[ĐX]**, nhưng chưa đồng nghĩa cần workspace, phân quyền nhóm hay tài khoản tổ chức ở MVP.

Khi thử nghiệm, phải so với cách người dùng đang làm: camera + chia sẻ, ghi chú, nhập lịch thủ công, form có sẵn hoặc shortcut đang dùng. Chưa có căn cứ để kết luận các sản phẩm khác không thể tích hợp API hay EveSense có lợi thế thị trường đã được chứng minh.

## 4. Mô hình tùy biến: một cấu hình chạy xuyên suốt tác vụ

**[ĐX] Đơn vị người dùng tạo là “Tác vụ nhanh”**, ví dụ “Chi tiêu công ty”, “Cất đồ”, “Thêm lịch”. Một tác vụ nhanh gồm:

| Thành phần | Câu hỏi người dùng cần trả lời | Ví dụ |
| :-- | :-- | :-- |
| Kích hoạt — Trigger | Tôi bắt đầu bằng cách nào? | Chạm ô trên trang chủ; giữ nút; shortcut hệ điều hành |
| Thu nhận — Input | Cần lấy thông tin gì? | Một ảnh, lời nói, đoạn chữ, trường ngày giờ |
| Chuẩn bị — Prepare | Trước khi gửi cần làm gì? | Nén ảnh, chuyển giọng nói thành chữ, xem lại |
| Xử lý — Handler | Ai xử lý và lưu dữ liệu? | Hành động cục bộ, webhook tự host, API dịch vụ |
| Kết quả — Output | Tôi muốn xem gì? | Thẻ thông tin, ảnh, liên kết, trạng thái |
| Tương tác tiếp — Follow-up | Hệ thống có thể hỏi tôi gì? | Chọn danh mục, sửa ngày giờ, xác nhận tạo lịch |
| Phản hồi giao diện — Feedback | App báo tiến độ bằng cách nào? | Rung nhẹ, thông báo trong app, huy hiệu tác vụ |

```mermaid
flowchart LR
    T[Phím tắt hoặc cử chỉ] --> I[Thu nhận input]
    I --> P[Chuẩn bị và xem lại]
    P --> H[Xử lý cục bộ hoặc hệ thống đã kết nối]
    H --> O[Hiển thị output và trạng thái]
    O --> Q{Cần người dùng phản hồi?}
    Q -- Có --> A[Chọn, sửa hoặc xác nhận]
    A --> H
    Q -- Không --> D[Kết thúc theo kết quả đã biết]
```

Đây là khả năng ghép các khối do ứng dụng hỗ trợ. Bản đầu chưa cần trình lập trình trực quan với nhánh tùy ý, vòng lặp hoặc chạy mã tải từ template. Workflow nghiệp vụ phức tạp tiếp tục nằm ở hệ thống xử lý đã kết nối.

### 4.1 Ba mức sử dụng

| Mức | Người dùng làm được gì? | Giao diện đề xuất |
| :-- | :-- | :-- |
| 1 — Dùng mẫu | Chọn template, kết nối đích, thử, ghim tác vụ | Wizard bằng ngôn ngữ thông thường |
| 2 — Cá nhân hóa | Đổi tên, biểu tượng, nút/cử chỉ, input tùy chọn, xem lại, rung/âm báo | Trang “Tùy chỉnh tác vụ” có preview |
| 3 — Nâng cao | Cấu hình endpoint, ánh xạ trường, điều kiện đơn giản, output, callback | Trình cấu hình theo bước, có kiểm tra và chạy thử |

Mức 1 là bộ cấu hình hoàn chỉnh của cùng một tác vụ. Khi chuyển lên mức 2/3, thay đổi kế thừa từ cấu hình đó, không tạo một hệ thống tính năng tách biệt.

### 4.2 Đề xuất phạm vi phím tắt và cử chỉ

| Bề mặt | Mặc định | Khả năng tùy biến | Ranh giới |
| :-- | :-- | :-- | :-- |
| Ô tác vụ ở trang chủ | Chạm để bắt đầu | Đổi tác vụ, thứ tự, biểu tượng | Một thao tác gắn một tác vụ |
| Nút chính ở màn hình thu nhận | Chạm chụp, giữ nói nếu tác vụ hỗ trợ | Chọn input và xem lại trước khi gửi | Chỉ cho tổ hợp hợp lệ với chế độ thu nhận |
| Nhấn giữ ô tác vụ | Mở tùy chọn | Có thể gán tác vụ phụ ở giai đoạn sau | Luôn có cách vào chỉnh sửa bằng nút rõ ràng |
| Vuốt trong vùng nội dung | Điều hướng theo màn hình | Mở rộng theo ngữ cảnh sau khi thử UX | Không chiếm cử chỉ hệ thống, cuộn form hoặc kéo sheet |
| Widget / shortcut OS | Mở một tác vụ đã ghim | Chọn tác vụ và input | Phụ thuộc nền tảng; chưa mặc định có trong MVP |
| Lắc máy, tổ hợp nhiều lần chạm | Tắt | Để giai đoạn sau | Dễ kích hoạt nhầm; phải kiểm chứng lợi ích |

Cần hiện cảnh báo xung đột khi gán hai hành vi vào cùng một cử chỉ và ngữ cảnh. Nếu hỗ trợ chạm đôi trên nút vốn chạm một lần, phải chấp nhận độ trễ phân biệt hoặc đổi thiết kế; không thể đồng thời hứa chạm đơn tức thì và chạm đôi không nhầm.

Trước khi áp dụng cấu hình mới: preview mô tả bằng câu, chạy thử không tạo dữ liệu thật khi có thể, có nút khôi phục mặc định. Tác vụ đang chạy giữ cấu hình tại thời điểm bắt đầu.

### 4.3 Tách các khái niệm để tùy biến không bị rối

| Khái niệm | Ý nghĩa và quan hệ [ĐX] |
| :-- | :-- |
| Template | Bản mẫu có phiên bản; cài cùng một mẫu nhiều lần được |
| Tác vụ nhanh | Một cấu hình cá nhân từ mẫu hoặc tự tạo, ví dụ “Chi tiêu cá nhân” và “Chi tiêu công ty” |
| Kết nối | Đích và credential; có thể dùng lại cho nhiều tác vụ, nhưng quyền gửi và mục đích phải rõ ở từng tác vụ |
| Gán kích hoạt — Binding | Gắn một nút/cử chỉ/shortcut trong một ngữ cảnh vào tác vụ; một tác vụ có thể có nhiều lối vào |
| Lần chạy — Task run | Một lần thực hiện có ID, input, cấu hình cố định, trạng thái và kết quả riêng |
| Yêu cầu phản hồi — Action request | Câu hỏi hoặc hành động cần người dùng thực hiện trong một lần chạy; có phiên bản và hạn trả lời |

“Profile” trong SRS cũ đang gộp chế độ chụp, đích và gói quyền lợi. Cần ánh xạ lại sang các khái niệm này trước khi khóa dữ liệu và giới hạn Free/Pro. Người dùng phổ thông chỉ cần thấy “Mẫu”, “Tác vụ của tôi”, “Kết nối” và “Hoạt động”.

## 5. Template-first phải bao gồm cả đường đi tới kết quả

Template cần là **một gói hướng dẫn và cấu hình cho một việc**, thay vì chỉ là file JSON của workflow.

| Nội dung bắt buộc [ĐX] | Ví dụ |
| :-- | :-- |
| Kết quả người dùng nhận được | “Lưu một khoản chi kèm ảnh vào bảng của bạn” |
| Input và quyền cần dùng | Camera; micro tùy chọn; không cần vị trí |
| Nơi xử lý và nơi lưu | Điện thoại → n8n của bạn → AI nếu bật → Sheets/Drive |
| Điều kiện trước khi dùng | Tài khoản đích, workflow đang hoạt động, credential cần kết nối |
| Chi phí và người thu phí | App, dịch vụ automation và API AI là các khoản riêng nếu có |
| Cách bắt đầu | Dùng tích hợp dịch vụ có sẵn hoặc tự host với hướng dẫn riêng |
| Phản hồi được hỗ trợ | Có theo dõi kết quả không; có hỏi lại/sửa thông tin không |
| Tương thích | Phiên bản template, protocol, khả năng thiết bị và nền tảng |
| Nguồn gốc | Tác giả, phiên bản, mô tả thay đổi; phân biệt mẫu chính thức và bên ngoài |
| Cách sửa lỗi | Kết nối lại, thiếu quyền, hết hạn credential, đích đổi schema |

Hai đường kết nối **[ĐX]**:

- **Dùng dịch vụ đã tích hợp:** chỉ xuất hiện khi có provider và luồng kết nối đã triển khai, kiểm thử. Không hiển thị lời hứa “cài là dùng” cho một dịch vụ chưa tồn tại.
- **Dùng hệ thống của tôi:** hướng dẫn dựng/import workflow, kết nối tài khoản đích, cấu hình, tạo QR rồi gửi thử. Phần này có thể cần người biết kỹ thuật hỗ trợ.

Không gom thời gian chuẩn bị n8n, AI key, quyền Sheets và xuất QR vào câu “ghép nối trong 3 phút”. Phải đo riêng **chuẩn bị hệ thống** và **kết nối điện thoại khi đích đã sẵn sàng**.

Template bên ngoài chỉ khai báo các khối và quyền app hiểu được. Khi import hoặc nâng cấp mẫu làm đổi đích gửi, thêm dữ liệu/quyền, hay thêm hành động, phải hiện phần thay đổi để người dùng xem lại. Các tác vụ đang chạy không tự đổi phiên bản.

## 6. Bộ template thực dụng đề xuất

Đây là danh sách để ưu tiên và kiểm chứng, chưa phải cam kết phát hành tất cả cùng lúc.

| Template | Input | Output / tương tác | Nơi lưu chính | Giai đoạn đề xuất |
| :-- | :-- | :-- | :-- | :-- |
| Hóa đơn / chi tiêu | Ảnh + ngữ cảnh nói/chữ tùy chọn | Tóm tắt số tiền; chọn danh mục; sửa trường cần thiết; nhận liên kết bản ghi | Sheets/Drive hoặc đích tương đương | MVP |
| Ghi nhớ đồ | Ảnh + tên đồ + nơi cất | Thẻ xác nhận đã lưu; liên kết tới bản ghi và nơi tìm lại | Notion hoặc kho cá nhân | MVP |
| Ghi chú nhanh | Chữ hoặc giọng nói | Preview nội dung; xác nhận lưu; liên kết mở ghi chú | Dịch vụ ghi chú đã kết nối | Mẫu bổ sung gần MVP |
| Thêm lịch hẹn | Form ngắn; lời nói nếu có bộ xử lý hiểu ngày giờ | Kiểm tra tiêu đề, ngày, giờ, múi giờ; mở trình tạo sự kiện | Lịch do người dùng chọn | MVP ở mức form + trình soạn lịch |
| Nhắc việc | Nội dung + thời điểm | Xác nhận lịch nhắc; thông báo hoặc tác vụ ở dịch vụ đích | Dịch vụ tác vụ / hệ thống nhắc việc được hỗ trợ | Sau khi chọn cơ chế rõ ràng |
| Báo sự cố | Ảnh + mô tả; địa điểm tùy yêu cầu | Xem ticket và mức ưu tiên; bổ sung thông tin | Hệ thống ticket | Sau MVP |

**[ĐX] Ba mẫu kiểm chứng đầu tiên:** hóa đơn, ghi nhớ đồ, thêm lịch. Ba mẫu này thử được ảnh, giọng nói/chữ, form ngày giờ, xử lý từ xa, output trong app và hành động trên thiết bị. Ghi chú nhanh có thể dùng lại nhiều khối, nhưng vẫn cần tích hợp đích và kiểm thử riêng.

“Ghi nhớ đồ” phải có đường tìm lại cụ thể. Khi chưa có tìm kiếm trong EveSense, mẫu phải cung cấp liên kết hoặc hướng dẫn mở đúng kho để tìm. Nếu chỉ lưu được mà người dùng không biết truy xuất ở đâu, kịch bản này chưa hoàn chỉnh.

### 6.1 Nghiệp vụ hóa đơn cần rõ đến đâu?

- Tập dữ liệu ban đầu **[ĐX]**: nơi bán, ngày trên hóa đơn, tổng thanh toán, loại tiền, danh mục, ghi chú, ảnh nguồn. Chưa cần bóc toàn bộ dòng hàng hay xác nhận tính hợp lệ chứng từ.
- Ngày trên hóa đơn và thời điểm chụp là hai dữ liệu khác nhau. Loại tiền không suy ra chắc chắn chỉ từ dấu chấm/phẩy trong số tiền.
- Khi thiếu hoặc mâu thuẫn số tiền/ngày/loại tiền, workflow trả yêu cầu kiểm tra; app cho sửa trường đã được template khai báo. Ngưỡng confidence chỉ dùng sau khi đo trên bộ mẫu, không coi con số do mô hình tự báo là độ chính xác đã hiệu chỉnh.
- Ghi vào đích sau bước xác nhận nếu template yêu cầu. Thông tin đã gửi không được sửa âm thầm bằng cách phát lại cùng ID với nội dung khác.
- Chụp lại cùng một hóa đơn tạo sự kiện mới; cần phát hiện nghi trùng ở tầng nghiệp vụ, tách biệt với chống trùng do gửi lại mạng.

### 6.2 Nghiệp vụ ghi nhớ đồ

Tên đồ và nơi cất phải đủ để tìm lại; GPS không thay cho vị trí như “ngăn kéo bên trái, bàn làm việc”. Nếu chuyển đồ sang chỗ khác, template cần xác định là tạo ghi nhận mới hay cập nhật một đồ vật có định danh. MVP **[ĐX]** dùng ghi nhận mới, có thời gian và liên kết nguồn; chưa hứa tự hợp nhất mọi lần chụp của cùng đồ vật.

### 6.3 Nghiệp vụ lịch và nhắc việc

“Mai lúc 3 giờ” phải làm rõ là 03:00 hay 15:00; “mai” phải quy ra ngày theo thời điểm và múi giờ người dùng nói. Preview cần hiện ngày đầy đủ, giờ bắt đầu/kết thúc hoặc thời lượng và nơi lưu. Nếu thiếu dữ liệu, hỏi lại thay vì tự tạo.

**[ĐX] Bản đầu dùng form ngày giờ rõ ràng và mở trình soạn sự kiện để người dùng lưu.** Tính năng hiểu ngôn ngữ tự nhiên là khả năng của bộ xử lý đã kết nối; STT đơn thuần chỉ tạo văn bản. Bước mở trình soạn lịch không tự chứng minh người dùng đã lưu sự kiện.

Calendar event, Reminder/Task và thông báo cục bộ là ba loại kết quả khác nhau. Không gọi tất cả là “đã tạo nhắc nhở”. Trên iOS có EventKit/Reminders với quyền riêng; Android hỗ trợ intent thêm lịch, còn tích hợp dịch vụ nhắc việc phải xác định riêng. Đề xuất ưu tiên lịch với màn hình xác nhận của hệ điều hành; chưa hứa nhắc việc giống nhau trên hai nền tảng. [Apple EventKit](https://developer.apple.com/documentation/eventkit/accessing-the-event-store?changes=_3&language=objc), [Android Common intents](https://developer.android.com/guide/components/intents-common#Calendar)

## 7. Các chỗ mơ hồ/mâu thuẫn cần sửa trong bộ tài liệu cũ

| ID | Điểm hiện tại và căn cứ | Hệ quả | Hướng làm rõ [ĐX] |
| :-- | :-- | :-- | :-- |
| GAP-01 | BRD/SRS lấy camera và Profile làm trung tâm | Chưa diễn đạt hub, text/form, output và tùy biến theo phản hồi mới | Dùng mô hình tác vụ nhanh ở Mục 4; camera là một input |
| GAP-02 | BRD BO-2 và SRS FR-UXR-03 hứa onboarding ≤ 3 phút | Bỏ qua tài khoản, credential, workflow và tạo QR | Tách thời gian thiết lập đích và ghép nối điện thoại |
| GAP-03 | BRD D3, RL-07; SRS OI-01 dùng 15 giây/giữ kết nối 60 giây | Không khôi phục được câu hỏi sau kill-app hoặc mất response | Cần cơ chế lấy lại trạng thái/kết quả hoặc giới hạn rõ chế độ chỉ gửi |
| GAP-04 | SRS FR-TXN-08 coi 2xx không có HITL là hoàn tất | 200/202 có thể chỉ là đã nhận; ghi đích vẫn có thể thất bại | Tách tiếp nhận và kết quả nghiệp vụ |
| GAP-05 | SRS FR-HTL-02, TC-19 bỏ qua HITL sai schema và coi hoàn tất | Người dùng không biết tác vụ còn cần quyết định | Báo phản hồi không tương thích, giữ khả năng phục hồi |
| GAP-06 | SRS FR-HTL-05 phát âm thành công trước callback | Lựa chọn chưa tới workflow nhưng app đã báo xong | Phản hồi chạm và báo hoàn tất là hai tín hiệu khác nhau |
| GAP-07 | SRS OI-02: Free 1 Profile nhưng 3 mẫu dựng sẵn | Giới hạn gói cản người dùng khám phá template | Tách template, tác vụ đã cài, đích kết nối và binding |
| GAP-08 | BRD P3/Charter hứa kết quả tất định | AI/OCR vẫn có thể sai, API vẫn có thể lỗi | Hứa luồng định tuyến rõ và trạng thái kiểm chứng được; xác nhận dữ liệu khi cần |
| GAP-09 | BRD BR-13 và SRS NFR-REL-02 hứa không mất/không trùng | App một mình không đảm bảo được mọi ghi dữ liệu phía đích | Gửi có thể lặp; receiver chống trùng và khôi phục theo từng bước |
| GAP-10 | BRD BR-11; SRS OI-04 đã nêu timestamp offline | Gửi bù sau 5 phút bị từ chối nếu dùng thời điểm chụp | Giữ thời điểm chụp; ký lại theo thời điểm từng lần gửi |
| GAP-11 | SRS FR-TXN-10 xóa ảnh khi nhận 2xx | Có thể mất nguồn trong khi workflow mới chỉ bắt đầu | Chỉ dọn sau xác nhận receiver đã lưu bền nguồn, hoặc sau kết thúc theo chính sách |
| GAP-12 | BRD BR-12; SRS OI-06 cho secret trong QR có `exp` | Hết hạn QR không vô hiệu hóa secret đã bị sao chép | Phân biệt import credential và pairing dùng một lần thật sự |
| GAP-13 | SRS FR-PRF-04 gửi song song nhiều đích | Thiếu trạng thái từng đích, thành công một phần và ai được hỏi lại | MVP một handler chính/tác vụ; fan-out xử lý trong workflow |
| GAP-14 | SRS FR-CAP-04 bắt buộc GPS nhưng FR-CAP-07 chỉ gửi nếu có quyền | Không rõ có chặn chụp/gửi khi thiếu vị trí | Mỗi template khai báo vị trí bắt buộc hay tùy chọn và cách xử lý thiếu |
| GAP-15 | BRD/SRS bắt buộc scanner gốc + nút giữ chụp/nói tùy biến | Scanner có UI riêng; chưa chứng minh ghép được trải nghiệm đó | Tách input chụp nhanh và quét tài liệu; spike trước khi hứa một nút chung |
| GAP-16 | BRD BR-03 ép < 300 KB; SRS cho `oversize` | Chất lượng chữ nhỏ có thể giảm; tiêu chí nghiệm thu mâu thuẫn | Chọn ngưỡng theo loại input và khả năng endpoint, ưu tiên đọc được |
| GAP-17 | BRD D1/SRS FR-PRV-07 nói khai báo theo gói và mặc định No Data Collected | Không suy ra được nhãn store chỉ từ Free/Pro hay không có server lưu ảnh | Lập bản đồ dữ liệu thực tế toàn app; phân biệt đường self-host/hosted |
| GAP-18 | SRS DR-05 xóa Profile kéo theo xóa cả Outbox | Có thể mất bản ghi chưa gửi chỉ vì đổi cấu hình | Mặc định ngừng dùng/ẩn cấu hình; dữ liệu đang chờ được xử lý rõ trước khi xóa |
| GAP-19 | Cả ba tài liệu còn Flutter; repo là React Native | Đặc tả triển khai lệch codebase đang có | Đề xuất dùng React Native hiện có, xác minh native capability trước khóa SRS |
| GAP-20 | BRD BO-1 ≤ 3 giây và lịch 6–8 tuần | Chưa có đo đạc, phụ thuộc input, thời gian nói và hệ thống bên ngoài | Đo từng chặng; ước lượng lại theo phạm vi hub đã chọn |

## 8. Ranh giới trách nhiệm khi đấu nối

| Thành phần | Chịu trách nhiệm | Không được ngầm hứa |
| :-- | :-- | :-- |
| EveSense App | Cấu hình tác vụ; lấy input theo quyền; lưu bền tác vụ đã chấp nhận; gửi; render output được hỗ trợ; tiếp nhận quyết định | Mọi kết quả AI đều đúng; workflow luôn chạy; khôi phục nội dung đã xóa/gỡ app |
| Template/integration | Schema; mapping; hướng dẫn; capability; lỗi và cách khôi phục của một kịch bản | Chỉ import một file là đã có credential và dịch vụ |
| Workflow/processor | Kiểm tra request; xử lý; hỏi lại; lưu nguồn; chống trùng; công bố kết quả | Trả 200 là đã ghi xong mọi hệ thống đích |
| Hệ thống đích | Lưu và cung cấp bản ghi nghiệp vụ chính | Xóa lịch sử app sẽ xóa cả bản ghi ở đích |
| Dịch vụ hosted nếu có | Xử lý/relay đúng chức năng và chính sách riêng | Mặc nhiên có cùng cách lưu dữ liệu/chi phí với self-host |

Hành động cục bộ, như mở trình soạn lịch, không cần webhook. Đây là cơ hội cho template đầu tiên dùng được trước khi người dùng cấu hình automation. Nếu dùng biểu mẫu lịch rõ ngày giờ, không cần giả định có AI hiểu lời nói.

## 9. Vòng đời tác vụ và cách thông báo đúng

Nên tách ba lớp: **thu nhận**, **vận chuyển**, **kết quả nghiệp vụ**. Một trạng thái mạng không đại diện cho toàn bộ tác vụ.

| Người dùng thấy | Ý nghĩa | Hành động phù hợp |
| :-- | :-- | :-- |
| Bản nháp | Chưa quyết định gửi/thực hiện | Sửa hoặc bỏ |
| Đã lưu trên máy | Input đã được lưu bền nhưng chưa có xác nhận tiếp nhận | Chờ/gửi khi app có thể chạy |
| Đang gửi | Có lần truyền đang diễn ra | Tránh bấm gửi lặp |
| Đã tiếp nhận | Receiver xác nhận nhận; chưa chắc nghiệp vụ xong | Theo dõi nếu endpoint hỗ trợ |
| Đang xử lý | Processor công bố đang xử lý | Xem sau; không chặn tạo tác vụ khác |
| Cần bạn xác nhận | Đã có yêu cầu hợp lệ và chưa hết hạn | Mở, sửa/chọn, gửi phản hồi |
| Đang gửi lựa chọn | Quyết định đã lưu trên máy, chưa được receiver xác nhận | Chờ, thử lại có kiểm soát |
| Đã hoàn tất | Có kết quả hoàn tất theo hợp đồng tích hợp | Xem kết quả/liên kết |
| Đã mở ứng dụng đích | Bàn giao sang trình soạn/ứng dụng khác | Không tự suy ra dữ liệu đã được lưu |
| Chưa xác định kết quả | Mất phản hồi hoặc không có khả năng truy vấn | Kiểm tra trạng thái/đích trước khi tạo tác vụ mới |
| Cần xử lý lỗi | Lỗi đã biết, có hướng xử lý | Sửa kết nối, gửi lại hoặc liên hệ người cấu hình |
| Đã hủy / Hết hạn | Processor xác nhận hủy hoặc yêu cầu đã hết hạn | Không tiếp tục dùng lựa chọn cũ |

**[ĐX] Với tích hợp hỗ trợ theo dõi:** request có ID ổn định; receiver trả một trong `accepted`, `action_required`, `completed`, `failed`; app có thể lấy lại trạng thái bằng ID sau khi mở lại. Kết quả gồm tóm tắt, trạng thái và tham chiếu nguồn nếu có.

**[ĐX] Với webhook/API chỉ nhận dữ liệu:** app có thể báo “Đã gửi/Đã tiếp nhận”, kèm giới hạn rằng đích không cung cấp trạng thái hoàn tất. Không giả lập kết quả nghiệp vụ. Template cần hiển thị capability này trước khi kết nối.

Tài liệu n8n phân biệt phản hồi ngay khi khởi chạy và phản hồi khi node cuối kết thúc. Vì vậy HTTP 200 đơn thuần chưa đủ chứng minh đã ghi vào đích. Đây là cơ sở kỹ thuật cho phân biệt trên. [n8n Webhook](https://docs.n8n.io/integrations/builtin/core-nodes/n8n-nodes-base.webhook/)

### 9.1 Giải quyết khoảng trống HITL

**[ĐX] Đối với template chính thức có hỏi lại, đưa khả năng khôi phục trạng thái tối thiểu vào cùng phát hành với HITL.** Workflow lưu bền câu hỏi/kết quả và cung cấp endpoint lấy lại theo ID; app kiểm tra khi mở lại hoặc người dùng bấm làm mới. Không cần push hay cloud EveSense để làm việc này.

Mốc 15 giây chỉ nên là thời gian UI chờ trực tiếp, không phải hạn chót người dùng phải trả lời. Thời hạn trả lời là `expires_at` riêng, hiển thị theo tác vụ. Giữ kết nối 60 giây chỉ là tối ưu phụ, không giải quyết được kill-app hay mất mạng.

Nếu chưa xây được khôi phục trạng thái, phải thu hẹp phát hành: chỉ hỗ trợ gửi và công bố giới hạn; hoãn lời hứa hỏi lại/xác nhận sau. Đây là thay đổi phạm vi so với BRD D3, cần chủ sản phẩm quyết định khi khóa bản phát hành.

## 10. Quy tắc nghiệp vụ nền đề xuất

| ID | Quy tắc [ĐX] |
| :-- | :-- |
| BIZ-01 | Một tác vụ chạy giữ snapshot phiên bản template, cấu hình, input và đích đã được người dùng chấp nhận. Sửa tác vụ nhanh chỉ áp dụng cho lần chạy sau. |
| BIZ-02 | Khi đã bắt đầu một lần gửi, request nghiệp vụ và ID không đổi trong các lần gửi lại. Sửa nội dung đã gửi cần hành động chỉnh sửa riêng hoặc một tác vụ mới có liên kết bản cũ. |
| BIZ-03 | Mọi lần gửi lại dùng thời điểm ký mới; thời điểm thu nhận không thay đổi. Receiver kiểm tra chữ ký, hash nội dung và chống trùng theo ID. |
| BIZ-04 | Gửi có thể lặp khi mất phản hồi. Template theo dõi chính thức phải có cơ chế nhận ID nguyên tử và khôi phục kết quả từng bước; chỉ kiểm tra rồi append vào Sheets không đủ bảo đảm khi hai request đến đồng thời. |
| BIZ-05 | Tác vụ ghi nhiều đích phải biết bước nào đã xong. Ví dụ Drive thành công, Sheets lỗi: chỉ chạy lại bước cần thiết; giữ tham chiếu ảnh. Không báo toàn bộ đã hoàn tất. |
| BIZ-06 | Đóng sheet = để sau. “Hủy tác vụ” = gửi yêu cầu nghiệp vụ riêng nếu được hỗ trợ. Chỉ hiển thị đã hủy sau xác nhận; không đồng nghĩa hoàn tác việc đã ghi trước đó. |
| BIZ-07 | Quyết định có ID riêng, gắn với ID và phiên bản câu hỏi. Chạm hai lần không tạo hai quyết định; lựa chọn cũ không áp dụng cho câu hỏi mới/hết hạn. |
| BIZ-08 | Phản hồi sai schema/không hỗ trợ phải hiện lỗi tích hợp dễ hiểu, không coi hoàn tất. Giới hạn kích thước text/ảnh/form và số bước tương tác. |
| BIZ-09 | Feedback xác nhận đã chạm/đã lưu khác tín hiệu hoàn tất. Tắt âm/rung không tắt trạng thái và thông báo lỗi cần thiết. |
| BIZ-10 | Input cần quyền bị từ chối thì có fallback cụ thể: nhập chữ thay nói, ảnh thường thay scanner, hoặc báo thiếu trường bắt buộc. Không tự gửi thiếu dữ liệu mà template coi là bắt buộc. |
| BIZ-11 | Xóa trong app chỉ xóa dữ liệu cục bộ và tác vụ chưa thực hiện trong phạm vi app kiểm soát. Dữ liệu đã rời máy cần thao tác xóa riêng ở đích. |
| BIZ-12 | Đổi URL, tài khoản đích hoặc loại dữ liệu gửi cần xem lại kết nối. Bản ghi đang chờ không tự chuyển sang đích mới. Đổi secret cùng đích là thao tác bảo trì riêng. |
| BIZ-13 | Khi mất quyền Pro, tác vụ và dữ liệu đang chờ vẫn xem/xử lý được; giới hạn nên áp dụng vào tạo hoặc kích hoạt cấu hình mới, không chặn phục hồi dữ liệu. |
| BIZ-14 | Ảnh chưa gửi hoặc chưa được receiver xác nhận lưu bền phải ở vùng lưu bền của app, không chỉ ở thư mục cache có thể bị OS dọn. Báo đã lưu chỉ sau khi ghi thành công. |
| BIZ-15 | Hết dung lượng/quá hạn mức hàng đợi: báo rõ trước khi chấp nhận tác vụ mới, cho quản lý dung lượng. Không tự xóa tác vụ lỗi/chưa xong để lấy chỗ. |

Đối với endpoint tùy ý không có chống trùng, retry sau timeout có thể gây tác dụng lặp. Cấu hình cần công bố giới hạn và tránh tự động thử lại các hành động không an toàn khi chưa biết đã thực hiện hay chưa.

## 11. Output, phản hồi và hành động trên điện thoại

### 11.1 Bộ khối đề xuất

| Nhóm | MVP đề xuất | Mở rộng sau |
| :-- | :-- | :-- |
| Input | Một ảnh; ảnh quét một trang nếu khả thi; chữ; giọng nói → chữ khi hỗ trợ; form ngắn | Share-in, chọn ảnh có sẵn, nhiều trang, QR/barcode, tệp |
| Prepare | Nén; OCR tùy chọn; gắn thời gian; sửa ghi chú; xem lại | Điều kiện và mapping nâng cao |
| Handler | Một đích webhook đã cấu hình hoặc một hành động native được hỗ trợ | Adapter API theo provider; MCP; nhiều bước có nhánh |
| Output | Text, trường có nhãn, ảnh kết quả được tải theo chính sách dữ liệu, trạng thái, liên kết | Audio, streaming, hiển thị chuyên biệt |
| Follow-up | Chọn một phương án; sửa text/số/ngày giờ trong form giới hạn | Nhiều vòng; nhiều lựa chọn; form động phức tạp |
| Device action | Mở liên kết, copy, chia sẻ; mở trình soạn sự kiện lịch | Widget/shortcut OS; connector nhắc việc; hành động khác theo capability |

Kết quả ảnh từ hệ thống ngoài phải được coi là một luồng tải dữ liệu thực: nguồn ảnh cần được cho phép và có cách xác thực phù hợp; không gắn credential của endpoint này sang một miền ảnh khác. Tác vụ có thể hoàn tất nhưng ảnh không tải được; app cần giữ được kết quả chữ và trạng thái.

### 11.2 Quyền tùy biến hành vi

Người dùng có thể chọn hành động được hỗ trợ cho từng tác vụ, bật xem lại, chọn feedback và đặt các trường mặc định. Template chỉ được đề xuất trong phạm vi quyền đã cấp và cấu hình đã xem. Request từ xa không tự thêm quyền camera/micro/vị trí, đổi đích gửi hay thực thi mã tùy ý.

Các output có tác dụng ra bên ngoài cần chính sách xác nhận cụ thể. Mặc định **[ĐX]**: tạo/sửa lịch, gửi quyết định hoặc mở đích bên ngoài có bước người dùng thấy rõ nội dung và chủ động thực hiện; có thể cho ghi nhớ lựa chọn ở mức tác vụ với các hành động đủ điều kiện sau khi xác định rủi ro. Không cung cấp một công tắc “tin tưởng template” để bỏ qua mọi bước.

Ứng dụng phải kiểm tra khả năng nền tảng trước khi cho gán một hành động. Khi không có ứng dụng nhận liên kết hoặc người dùng từ chối quyền, giữ input và hướng dẫn hành động thay thế.

### 11.3 Phân biệt người dùng bắt đầu và hệ thống ngoài yêu cầu

- **Người dùng bắt đầu:** bấm nút/cử chỉ → thu input → xử lý → xem output → phản hồi. Đây là luồng MVP đề xuất.
- **Hệ thống ngoài bắt đầu:** workflow hoặc Agent yêu cầu người dùng cung cấp thông tin, chọn phương án hoặc chụp ảnh dù chưa có lần chạy đang mở. App cần một hộp yêu cầu đến, danh tính bên yêu cầu, cơ chế đánh thức/lấy yêu cầu, thời hạn và quyền từ chối. Không nhất thiết phải dùng MCP cho mọi nguồn yêu cầu.

Luồng thứ hai thuộc tầm nhìn hub **[ĐX]**, nên thiết kế để bổ sung được nhưng triển khai sau MVP. Điện thoại không tự trở thành một webhook server luôn truy cập được; push chỉ báo có yêu cầu, còn nội dung và trạng thái lấy từ đích đã xác thực. Mở thông báo đưa người dùng tới màn hình xem yêu cầu; thu ảnh/ghi âm cần thao tác chủ động tại màn hình đó.

## 12. Đề xuất cấu trúc màn hình

| Khu vực | Chức năng |
| :-- | :-- |
| Trang chủ “Tác vụ của tôi” | Các ô đã ghim, tác vụ gần đây, số việc cần xác nhận; lối vào thu nhận nhanh |
| Thư viện mẫu | Duyệt theo việc cần làm; xem input/output, nơi lưu, điều kiện, chi phí; cài và thử |
| Thực hiện tác vụ | Chỉ hiện input phù hợp; camera, nói hoặc form; preview khi cấu hình yêu cầu |
| Hoạt động | Đang chờ, đang xử lý, cần xác nhận, hoàn tất, cần xử lý lỗi; lọc theo tác vụ |
| Chi tiết tác vụ chạy | Input tóm tắt, đích, tiến độ, output, yêu cầu hiện tại, thao tác phục hồi |
| Chỉnh tác vụ nhanh | Trigger, input, đích xử lý, output, feedback; mức nâng cao mở dần |
| Kết nối / Cài đặt | Tài khoản/endpoint, quyền, lưu trữ, ngôn ngữ, xuất cấu hình, mua/khôi phục |

**[ĐX] Trang chủ ưu tiên hub tác vụ**, cho ghim một tác vụ hoặc camera làm màn hình mở mặc định nếu người dùng muốn. Đây là thay đổi cần duyệt so với SRS FR-UXR-01 “luôn mở camera”.

## 13. Phạm vi phát hành nên khóa theo lát cắt sử dụng được

### 13.1 Kiểm chứng ý tưởng trước code

1. Vẽ luồng có thể bấm thử: chọn mẫu → hiểu nơi lưu → kết nối → chạy → nhận output → trả lời → tìm lại kết quả.
2. Cho nhóm nhỏ gồm người phổ thông và người cấu hình kỹ thuật thử; quan sát họ có phân biệt template, kết nối và dữ liệu đã lưu hay không.
3. Thử riêng màn hình tùy biến: yêu cầu đổi nút kích hoạt, đổi input và bật xem lại mà không giải thích hộ.
4. Chốt một đích thật cho mỗi mẫu và đường tìm lại dữ liệu. Chưa có đích chạy được thì chưa coi template là hoàn chỉnh.

### 13.2 Prototype kỹ thuật sau khi chốt ý tưởng

Thử trên thiết bị thật: camera/scan và thao tác nói, STT tiếng Việt offline/online, lưu bền khi kill-app, round-trip n8n có lấy lại trạng thái, form → trình soạn lịch. Đây là việc triển khai giai đoạn sau; chưa thực hiện trong lượt phân tích này.

### 13.3 MVP đề xuất

- Hub tác vụ và thư viện mẫu chính thức nhỏ; cài mẫu, cấu hình đích và gửi thử.
- Ba mẫu ở Mục 6; mức tùy biến 1 và phần thiết yếu của mức 2.
- Input ảnh, chữ/form và giọng nói có fallback; một handler chính cho mỗi tác vụ.
- Output chuẩn hóa, lựa chọn/form giới hạn, theo dõi và khôi phục tác vụ cho tích hợp chính thức.
- Hàng đợi bền, trạng thái trung thực, lỗi có hướng xử lý và chính sách dọn dữ liệu.
- Kết nối self-host; hành động cục bộ không cần server; tích hợp hosted chỉ đưa vào khi đã có provider thật.
- Công cụ cấu hình nâng cao tối thiểu: URL, secret, mapping trường mở rộng và kiểm tra khả năng; chưa làm editor workflow tổng quát.

**Để sau MVP [ĐX]:** MCP/push/Managed Relay; marketplace; template chạy mã tùy ý; đồng bộ cấu hình nhiều thiết bị; workspace/team; fan-out trong app; widget và cử chỉ phức tạp; SDK plugin; nhiều trang; tìm kiếm kho tri thức; dashboard nghiệp vụ; lịch nhắc cục bộ đa nền tảng nếu chưa chốt cơ chế.

MVP này khác đáng kể camera utility trong BRD cũ. Không tiếp tục dùng ước lượng 6–8 tuần như cam kết; phải ước lượng lại sau khi chọn các khối và hoàn thành prototype. Nếu cần thu nhỏ, giảm số template hoặc loại input, giữ tính khép kín và khả năng biết kết quả của các luồng đã chọn.

## 14. Dữ liệu, kết nối và quyền riêng tư cần diễn đạt chính xác

- Đường self-host: app → hệ thống của người dùng. Hệ thống đó có thể tiếp tục gửi AI/storage bên ngoài theo cấu hình; “dữ liệu thuộc người dùng” không đồng nghĩa dữ liệu chỉ xử lý tại điện thoại.
- Đường hosted bên thứ ba: ghi tên provider, dữ liệu gửi và nơi lưu. Dịch vụ không nhất thiết là máy chủ do người dùng sở hữu.
- Nếu EveSense cung cấp dịch vụ xử lý sẵn: cần đặc tả riêng về dữ liệu, lưu giữ, khóa, chi phí và trách nhiệm vận hành. Không áp quy tắc “chỉ relay không lưu” cho một dịch vụ thực sự làm xử lý nghiệp vụ.
- “No Data Collected” chưa phải kết luận của phân tích này. Apple yêu cầu xem dữ liệu thu thập trong app, kể cả khác nhau giữa người dùng miễn phí/trả phí; Google có định nghĩa và ngoại lệ riêng cho dữ liệu rời thiết bị. Không thể tạo nhãn store riêng chỉ bằng việc đặt tên gói Free/Pro/Relay. [Apple App Privacy Details](https://developer.apple.com/app-store/app-privacy-details/), [Google Play Data safety](https://support.google.com/googleplay/android-developer/answer/10787469)
- QR dùng base64url trong SRS chỉ là mã hóa biểu diễn, không bảo mật nội dung. Hạn `exp` của QR không thu hồi secret đã lộ. Pairing một lần thật sự cần trao đổi token một lần với phía đích; bản import credential đơn giản phải ghi đúng giới hạn.
- Phản hồi/callback/URL output là dữ liệu ngoài, cần giới hạn đích và schema. Không chuyển tiếp secret khi redirect sang đích mới; việc cho phép HTTP nội bộ cần kiểm tra riêng, không suy ra chỉ từ tên `*.local`.
- Lưu bản nháp, input chờ gửi và kết quả theo chính sách rõ. Chỉ xóa nguồn sau khi có xác nhận lưu bền phù hợp; kết quả/hình thu nhỏ giữ theo thời hạn cấu hình. Dữ liệu lỗi/chưa xong không tự bị dọn như lịch sử hoàn tất.
- Khi app bị OS dừng, việc gửi lại không được hứa chạy ngay khi có mạng. MVP phải phục hồi và tiếp tục khi mở app; khả năng nền là phụ thuộc hệ điều hành cần thử nghiệm riêng.

## 15. Các kiểm chứng kỹ thuật ảnh hưởng trực tiếp đến lời hứa sản phẩm

| Nội dung đã đối chiếu | Điều biết được | Hệ quả cho ý tưởng |
| :-- | :-- | :-- |
| STT gốc | Apple có kiểm tra `supportsOnDeviceRecognition`; Android có kiểm tra dịch vụ on-device và hỗ trợ request | Không hứa tiếng Việt offline trên mọi máy; cần ma trận thiết bị và fallback nhập chữ. [Apple](https://developer.apple.com/documentation/speech/sfspeechrecognizer/supportsondevicerecognition), [Android](https://developer.android.com/reference/android/speech/SpeechRecognizer) |
| Document scanner Android | ML Kit cung cấp UI riêng; tải thành phần qua Play services; có yêu cầu RAM tối thiểu | Chụp nhanh tùy biến và quét tài liệu là hai trải nghiệm cần thử riêng; thiết bị cũ cần fallback. [ML Kit](https://developers.google.com/ml-kit/vision/doc-scanner/android) |
| Document scanner iOS | VisionKit cung cấp controller giao diện scan và kiểm tra thiết bị hỗ trợ | Không giả định đây là bộ xử lý có thể gắn vào mọi nút/cử chỉ tùy ý. [VisionKit](https://developer.apple.com/documentation/visionkit/vndocumentcameraviewcontroller?changes=_5) |
| Lịch native | Có đường mở editor lịch; quyền và khả năng quan sát kết quả khác nhau theo API/OS | MVP ưu tiên người dùng kiểm tra và lưu; chỉ báo kết quả mà API thực sự xác nhận được. [Apple Calendar](https://developer.apple.com/documentation/eventkit/accessing-calendar-using-eventkit-and-eventkitui?changes=_4), [Android Calendar](https://developer.android.com/guide/components/intents-common#Calendar) |
| MCP | Tài liệu transport hiện hành có stdio và Streamable HTTP | SRS “stdio/SSE” cần chọn lại theo host/SDK mục tiêu; chưa khóa cho giai đoạn sau. [MCP transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports) |
| Framework | `package.json` của workspace đang dùng React Native; tài liệu sản phẩm ghi Flutter | Đề xuất tận dụng codebase React Native; chốt framework sau khi kiểm tra native capability, không tự chuyển dự án |

Nguồn được đối chiếu ngày 20/10/2026. Đây là kiểm chứng tài liệu, chưa phải xác nhận tích hợp chạy trên thiết bị thật.

## 16. Tiêu chí nghiệm thu nghiệp vụ đề xuất

| ID | Tình huống | Kết quả cần thấy |
| :-- | :-- | :-- |
| AC-P01 | Người dùng chọn một template | Hiểu đầu vào, nơi lưu, điều kiện và có bước tiếp theo cụ thể |
| AC-P02 | Chạy tác vụ lịch bằng form | Không cần n8n/AI; ngày giờ rõ; mở đúng editor; xử lý được hủy |
| AC-P03 | Đổi nút/cử chỉ trong tùy chỉnh | Có preview; phát hiện xung đột; đúng hành vi theo ngữ cảnh; reset được |
| AC-P04 | Tắt mạng, thu input, đóng rồi mở app | Bản đã được app xác nhận lưu vẫn còn; tiếp tục được khi app hoạt động |
| AC-P05 | Receiver ghi xong nhưng response mất | Gửi lại cùng ID không tạo bản nghiệp vụ thứ hai với template chính thức |
| AC-P06 | Workflow trả 202 hoặc 200 chỉ tiếp nhận | App không báo “đã lưu vào đích” khi chưa có bằng chứng |
| AC-P07 | Câu hỏi tới muộn hoặc app bị đóng | Lấy lại bằng ID; người dùng trả lời được nếu còn hạn |
| AC-P08 | Câu hỏi sai schema hoặc lựa chọn cũ | Báo không tương thích/hết hiệu lực; không coi hoàn tất hoặc gửi nhầm lựa chọn |
| AC-P09 | Callback mất mạng hoặc người dùng chạm hai lần | Quyết định không mất; không thực hiện hai lần; trạng thái không báo xong sớm |
| AC-P10 | Drive xong nhưng ghi Sheets lỗi | Hiện chưa hoàn tất; phục hồi phần lỗi mà không tạo thêm ảnh/dòng |
| AC-P11 | Thiếu micro/STT/vị trí | Đúng fallback đã khai báo; trường bắt buộc không bị bỏ qua âm thầm |
| AC-P12 | Sửa đích hoặc nâng cấp template khi có tác vụ chờ | Không tự chuyển dữ liệu đang chờ sang nơi mới hoặc thay ngữ nghĩa tác vụ |
| AC-P13 | Xóa lịch sử hoặc mất quyền Pro | Nêu đúng phạm vi xóa; dữ liệu đang chờ có đường xử lý; không hứa xóa từ xa |
| AC-P14 | Người dùng muốn tìm đồ đã ghi | Có đường mở/tìm tại kho đích cụ thể theo template |

KPI **[ĐX]** cần đo theo chặng: chuẩn bị đích, ghép nối, từ thao tác tới lưu bền trên máy, tới tiếp nhận, tới hoàn tất; thêm tỷ lệ tự hoàn thành luồng, tỷ lệ khôi phục được và số lỗi người dùng phải nhờ hỗ trợ. Đo thời gian nói tách biệt với xử lý mạng; dùng p50/p95 trên cùng bộ mẫu và thiết bị khi đánh giá hiệu năng.

Thử nghiệm nhóm nhỏ giúp phát hiện vấn đề, chưa đủ để suy ra tỷ lệ chuyển đổi hoặc độ phổ biến của thị trường. Các mục tiêu doanh thu và độ trễ chính thức giữ mở đến khi có dữ liệu.

## 17. Thương mại hóa và khả năng tự host

**[ĐX] Chưa khóa giá trong giai đoạn làm rõ ý tưởng.** Free phải cho hoàn thành một việc và trải nghiệm khả năng cá nhân hóa. Việc chỉ khóa “Profile thứ hai” có thể làm yếu tư tưởng template-first; cần thử giới hạn theo số tác vụ tùy biến đang kích hoạt hoặc nhóm tính năng nâng cao, đồng thời vẫn cho xem nhiều mẫu và thay mẫu.

Có thể nghiên cứu ba lớp giá trị: tính năng trên app; các connector/tùy biến nâng cao; dịch vụ hosted có chi phí vận hành lặp lại. Khả năng tự host, định dạng xuất cấu hình và dữ liệu người dùng cần được diễn đạt rõ theo gói, tránh mua app rồi mới phát hiện bắt buộc thuê dịch vụ.

Không gộp Lifetime của app thành cam kết cung cấp AI, relay hoặc dịch vụ bên ngoài vô thời hạn. Giá 14,99/19,99 USD và 2,99 USD/tháng trong tài liệu cũ mới là giả định, chưa có kiểm chứng chi phí hay mức sẵn sàng trả.

## 18. Các quyết định còn cần chốt sau khi xem đề xuất

Định hướng hub, template-first, phục vụ phổ thông lẫn power user và dữ liệu ở hệ thống đích đã được xác nhận. Không cần hỏi lại các điểm đó. Các quyết định tiếp theo nên dựa trên những phương án cụ thể:

| ID | Quyết định cần duyệt | Mặc định đề xuất để thảo luận |
| :-- | :-- | :-- |
| NEXT-01 | Mức tùy biến trong lần phát hành đầu | Mức 1 + mức 2; cấu hình nâng cao theo bước ở phạm vi nhỏ, chưa có editor tổng quát |
| NEXT-02 | Ba template đầu và đích tích hợp chính thức | Hóa đơn → Sheets/Drive; ghi nhớ đồ → Notion; thêm lịch → editor native |
| NEXT-03 | Giao diện mở mặc định | Hub “Tác vụ của tôi”, cho ghim một tác vụ/camera làm lối vào nhanh |
| NEXT-04 | Hợp đồng theo dõi kết quả | Template chính thức có phục hồi trạng thái; endpoint đơn giản công bố chỉ xác nhận tiếp nhận |
| NEXT-05 | Hosted ở lần phát hành đầu | Không bắt buộc có cloud EveSense; chỉ đưa provider vào khi có luồng kết nối thật; giữ self-host |
| NEXT-06 | Lịch hay nhắc việc ở MVP | Lịch qua form + editor trước; reminder connector/thông báo cục bộ tách sau |
| NEXT-07 | Framework và lịch phát hành | Đề xuất React Native hiện có; ước lượng lại sau prototype |
| NEXT-08 | Giới hạn Free/Pro | Kiểm chứng mô hình tác vụ/tùy biến; chưa giữ nguyên “Free 1 Profile” như quyết định cuối |

Sau khi chốt: cập nhật BRD về định vị/phạm vi/BO/BR/RL; cập nhật SRS về mô hình tác vụ, template, binding, output và vòng đời; cập nhật Charter về deliverable, nguồn lực và lịch. Giữ các ID cũ để truy vết, ghi rõ yêu cầu bị thay thế. Chỉ bắt đầu triển khai khi một lát cắt sử dụng được đã có input, đích, output, tình huống lỗi và tiêu chí nghiệm thu thống nhất.
