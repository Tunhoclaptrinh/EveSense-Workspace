# EveSense — Kế hoạch triển khai v0.1

| Mục | Nội dung |
| :-- | :-- |
| Ngày lập | 22/10/2026 |
| Trạng thái | Bản chuẩn bị triển khai, chưa khóa phạm vi phát hành |
| Yêu cầu hiện tại | Chỉ chuẩn bị kế hoạch triển khai |
| Nền tảng khảo sát | Workspace React Native 0.87.1, React 19, TypeScript, Zustand, React Navigation, OP-SQLite |
| Căn cứ chính | [Làm rõ sản phẩm](evesense_product_refinement_v0_1.md), [Charter](evesense_project_charter_v0_1.md), [SRS](evesense_srs_v1_0.md), [BRD](evesense_brd_v1.1.md) |

**Cách đọc:** định hướng đã xác nhận trong bản làm rõ sản phẩm được giữ nguyên. Thứ tự, kiến trúc và phạm vi dưới đây là **đề xuất triển khai**. Các yêu cầu Flutter, camera mặc định, Profile và HITL trong tài liệu cũ cần được ánh xạ lại trước khi khóa đặc tả. Kế hoạch này không tự phê duyệt các điểm mở đó.

> **Phân tích mở rộng 22/10/2026:** [Self-host, bảo mật hai đầu và hướng doanh nghiệp](evesense_self_hosted_enterprise_analysis_v0_1.md) đề xuất app + Gateway do khách tự chạy, ranh giới mã hóa, cách đóng gói và mô hình B2B. Mục 10 của tài liệu đó nêu tác động tới P0–P7 nếu chọn hướng này; Gateway và các tính năng enterprise chưa tự trở thành phạm vi đã khóa của kế hoạch hiện tại.

> **Đợt code đầu tiên 22/10/2026:** Đã triển khai nền cấu hình của P2: hub, ba mẫu có mô tả, xem chi tiết, cài/sửa/ghim/sắp xếp/xóa cấu hình, persist v1 và migration từ store base. Luồng đã có kiểm thử hành vi điều hướng và storage. P0/P1 về native/Gateway vẫn cần kiểm chứng; các màn hình hiện ghi rõ khả năng thực hiện chưa được tích hợp. P3–P7 và bộ server chưa được coi là hoàn thành.

**Cập nhật giao diện 22/10/2026:** đã chuyển sang MainTabs (Tác vụ, Thư viện, Cài đặt), bỏ Splash khỏi luồng mở app, dùng header/footer cố định và AppBottomNav của base. Ghim/đổi thứ tự nằm trong chế độ Sắp xếp. Các màn demo chỉ còn trong development. Phạm vi chức năng vẫn là cấu hình cục bộ; chưa có capture, thực thi hay Gateway.

## 1. Kết quả cần đạt

EveSense bắt đầu bằng hub **“Tác vụ của tôi”**. Người dùng chọn mẫu, hiểu input và nơi lưu, cấu hình, chạy, xem kết quả và xử lý việc cần xác nhận. Dữ liệu nghiệp vụ chính nằm ở hệ thống đích; lịch sử trên điện thoại phục vụ vận hành và phục hồi.

Thứ tự đề xuất: **hub và cấu hình → lịch bằng form → hóa đơn qua webhook → xác nhận và phục hồi → ghi nhớ đồ → hoàn thiện phát hành**. Lát cắt lịch giúp kiểm chứng luồng template đến hành động thực tế trước khi phụ thuộc workflow và AI. Spike camera, lưu bền và giao thức vẫn thực hiện sớm để phát hiện rủi ro.

### Phạm vi ứng viên cho MVP

| Nhóm | Phạm vi đề xuất |
| :-- | :-- |
| Tác vụ | Cài mẫu nhiều lần; đổi tên; ghim/sắp xếp; chọn input hợp lệ; bật xem lại; feedback |
| Mẫu | Thêm lịch qua form và editor native; hóa đơn qua n8n → Sheets/Drive; ghi nhớ đồ qua n8n → Notion |
| Thu nhận | Ảnh, chữ/form; giọng nói khi thiết bị hỗ trợ, có fallback nhập chữ |
| Xử lý | Một handler chính cho mỗi tác vụ; cấu hình self-host; hợp đồng kết quả có phiên bản |
| Vận hành | Hoạt động, chi tiết lần chạy, outbox lưu bền, khôi phục khi mở app, lỗi có hướng xử lý |
| Tương tác | Text/trường có nhãn/liên kết; chọn một phương án hoặc sửa form giới hạn |
| Cài đặt | Kết nối, quyền, ngôn ngữ, theme, quản lý dữ liệu cục bộ |

MCP, push/Managed Relay, marketplace, editor workflow tổng quát, fan-out, widget, cử chỉ phức tạp và đồng bộ nhiều thiết bị thuộc giai đoạn sau. IAP chỉ được lên lịch sau khi chốt quyền lợi Free/Pro; giá và giới hạn “1 Profile” cũ vẫn là điểm mở.

## 2. Hiện trạng codebase và việc cần chuẩn bị

| Thành phần đã khảo sát | Cách sử dụng / công việc cần làm |
| :-- | :-- |
| `src/components/common/`, design tokens, i18n vi/en | Tái sử dụng UI; mọi màn hình có `ScreenWrapper`, `styles.ts`, theme và bản dịch |
| `src/hooks/useAppStore.ts` | Store tập trung đã persist; bổ sung mô hình tác vụ và migration có phiên bản |
| `src/navigation/`, `src/screens/Splash/` | Hiện mở Home của base; bổ sung route EveSense và xác định lối vào showcase khi chuyển sang hub |
| `src/services/database/sqlite.ts` | Hiện có bảng `notes`; cần schema/migration/transaction cho runs, outbox, decisions. Các hàm hiện nuốt lỗi DB; phải có đường báo lỗi ghi thất bại trước khi hứa “đã lưu” |
| `src/services/storage/secureStorage.ts`, `src/utils/crypto.ts` | Hiện mã hóa XOR với secret mặc định trong mã nguồn; cần adapter Keychain/Keystore cho credential thật và primitive mật mã đã được kiểm chứng |
| `src/services/api/apiClient.ts` | Tự gắn token app vào URL tuyệt đối; cần transport riêng cho kết nối EveSense, chỉ lấy credential của đúng đích và kiểm soát redirect |
| `src/hooks/useNetworkStatus.ts` | Hiện ping Google; cần tách kết nối thiết bị, khả năng tới endpoint và kết quả nghiệp vụ. Không để ping Internet chặn endpoint LAN |
| `src/utils/id.ts` | Hiện dùng `Math.random`; xác định nguồn ngẫu nhiên phù hợp cho ID giao thức, tuyệt đối không dùng helper này tạo secret/pairing token |
| Native dependencies | Chưa thấy dependency chuyên dụng cho camera, STT, calendar editor hoặc Keychain trong `package.json`; lựa chọn sau spike New Architecture trên thiết bị |

Đây là các điểm lên kế hoạch từ việc đọc source, chưa phải kết quả kiểm thử bảo mật hay xác nhận native capability.

## 3. Các quyết định cần khóa theo thời điểm

| ID kế hoạch | Quyết định / đề xuất mặc định | Cần khóa trước |
| :-- | :-- | :-- |
| DEC-01 | Tận dụng React Native hiện có; kiểm chứng native capability, không khởi tạo Flutter song song | P1; tương ứng NEXT-07 |
| DEC-02 | Hub mở mặc định; tùy biến mức 1 và phần thiết yếu mức 2; chạm để chạy, giữ để mở tùy chọn | P2; NEXT-01, NEXT-03 |
| DEC-03 | Lịch là form rõ ngày giờ → editor; hóa đơn → Sheets/Drive; ghi nhớ đồ → Notion qua n8n self-host | Trước lát cắt tương ứng; NEXT-02, NEXT-06 |
| DEC-04 | Tích hợp chính thức có status lookup và dedupe; endpoint đơn giản chỉ báo tiếp nhận | P4; NEXT-04 |
| DEC-05 | Có HITL thì phải có lấy lại câu hỏi/kết quả; nếu chưa đạt, giảm phạm vi phát hành và mô tả giới hạn | P5 |
| DEC-06 | Chọn thiết bị/OS tối thiểu, chính sách STT, lưu giữ/mã hóa nội dung và hạn mức hàng đợi dựa trên spike | Trước lưu dữ liệu thật ở P3/P4 |
| DEC-07 | MVP self-host; hosted chỉ xuất hiện khi đã có provider và luồng tích hợp thật | P2; NEXT-05 |
| DEC-08 | Quyền lợi Free/Pro, nhu cầu IAP/restore cho bản phát hành đầu | P7; NEXT-08 |

Không cần hỏi lại định hướng hub, template-first và dữ liệu nghiệp vụ ở hệ thống đích đã xác nhận. Các quyết định trên được ghi nhận bằng phương án cụ thể và kết quả thử nghiệm; chưa đặt lịch phát hành theo mốc 6–8 tuần cũ.

## 4. Kiến trúc và dữ liệu đề xuất

### Các khái niệm nền

| Khái niệm | Nội dung cần chốt |
| :-- | :-- |
| `TaskTemplate` | ID/phiên bản; tên/giải thích vi/en; input/output; quyền; nơi xử lý/lưu; điều kiện/chi phí; capability; hướng dẫn kết nối và tìm lại |
| `QuickTask` | Instance từ mẫu; tên; cấu hình input/prepare/handler/output/feedback; ghim/thứ tự; connection reference |
| `Connection` | Đích đã được xem và chấp nhận; capability; kết quả kiểm tra; `secretRef`; lịch sử phiên bản đích |
| `TriggerBinding` | Ngữ cảnh + thao tác → tác vụ; quy tắc phát hiện xung đột |
| `TaskRun` | ID ổn định; snapshot mẫu/cấu hình/đích/input; trạng thái thu nhận, vận chuyển và nghiệp vụ; output/tham chiếu nguồn |
| `ActionRequest` / `Decision` | ID/phiên bản câu hỏi, hạn trả lời, schema; ID quyết định riêng; trạng thái lưu/gửi/xác nhận |

### Tổ chức source dự kiến

```text
src/types/evesense.ts                    # Các hợp đồng domain
src/constants/evesenseTemplates.ts       # Catalog khai báo có phiên bản
src/hooks/useAppStore.ts                 # Toàn bộ state dùng chung và actions
src/screens/EveSenseHome/                # Tác vụ của tôi
src/screens/TemplateLibrary/             # Thư viện và chi tiết mẫu
src/screens/QuickTaskEditor/             # Cài / cá nhân hóa tác vụ
src/screens/TaskCapture/                 # Input và preview theo capability
src/screens/Activity/                    # Hoạt động
src/screens/TaskRunDetails/              # Kết quả và xử lý tiếp
src/screens/Connections/                 # Kết nối và gửi thử
src/services/evesense/                   # Protocol, transport, runner, repository
src/services/capture/                    # Adapter camera / STT
src/services/calendar/                   # Adapter mở editor lịch
src/services/storage/                    # Adapter credential native
```

UI chỉ tương tác qua actions/selectors của `useAppStore`; service/repository thực hiện I/O, không tạo store hay storage listener độc lập. AsyncStorage giữ cài đặt và cấu hình không nhạy cảm. Credential nằm trong Keychain/Keystore, store chỉ giữ reference. SQLite lưu runs/outbox/decisions theo transaction; media nằm ở vùng file bền của app. Xác định mã hóa và quản lý khóa trước khi chấp nhận nội dung thật. Store phục hồi dữ liệu từ repository khi khởi động.

Không lưu toàn bộ ảnh, transcript hay secret vào JSON persist của store. Việc ghi file và DB cần trình tự commit/khôi phục rõ ràng; chỉ hiện “Đã lưu trên máy” sau khi cả nội dung và bản ghi đã ghi thành công. Migration phải giữ được tác vụ đang chờ.

### Quy tắc chạy và giao thức

- Lần chạy giữ snapshot; sửa tác vụ hoặc URL chỉ áp dụng cho lần sau. Bản ghi chờ không tự chuyển sang đích mới.
- Retry giữ nguyên ID và request nghiệp vụ; timestamp ký thay đổi theo lần gửi. Không tự retry tác động chưa xác định ở endpoint thiếu chống trùng.
- Phân biệt đã lưu cục bộ, đang gửi, đã tiếp nhận, đang xử lý, cần xác nhận, hoàn tất, đã mở ứng dụng đích và chưa xác định kết quả. HTTP 200/202 không tự chứng minh đã lưu vào đích.
- Chuẩn bị hợp đồng có phiên bản cho ping, submit, status lookup và decision; fixture cho `accepted`, `action_required`, `completed`, `failed` và lỗi schema. Giữ ID SRS để truy vết khi sửa contract cũ.
- Chốt byte ký HMAC, hash media, clock skew và test vector app/receiver trước khi tích hợp. QR/URL/callback/output phải được validate; secret không đi theo redirect hoặc sang miền khác.
- HITL lưu câu hỏi và quyết định bền; đóng sheet là để sau; hủy cần kết quả xác nhận từ processor. Quyết định cũ không áp dụng cho câu hỏi khác phiên bản hoặc hết hạn.
- Khôi phục và tiếp tục khi app hoạt động; hỗ trợ chạy nền cần kiểm chứng riêng trên từng nền tảng.

## 5. Các đợt triển khai và tiêu chí hoàn thành

| Đợt | Công việc / bàn giao | Phụ thuộc | Điều kiện hoàn thành |
| :-- | :-- | :-- | :-- |
| **P0 — Khóa lát cắt** | Luồng màn hình có thể review; quyết định DEC-01..05 theo thời điểm; ánh xạ BRD/SRS/Charter; backlog và contract nháp | Kế hoạch này | Input, đích, output và lỗi của lát cắt đầu đã rõ; yêu cầu thay thế có truy vết |
| **P1 — Spike kỹ thuật** | Camera/scan/WebP; STT vi/en và fallback; form → calendar editor; Keychain/Keystore; lưu bền khi kill-app; multipart/HMAC → n8n; nguyên mẫu lookup/dedupe | P0, thiết bị và workflow thử | Báo cáo thiết bị/dependency, giới hạn và phương án fallback; quyết định tiếp tục/thu hẹp; ước lượng lại |
| **P2 — Hub và cấu hình** | Catalog; trang chủ; thư viện/chi tiết mẫu; cài/sửa/ghim tác vụ; store migration; route; vi/en/theme/accessibility | P0, quyết định framework P1 | Cài cùng mẫu hai lần; chỉnh độc lập; giữ cấu hình sau restart; thấy điều kiện/nơi lưu; mẫu thiếu kết nối không báo sẵn sàng |
| **P3 — Lịch dùng được** | Form tiêu đề, ngày/giờ bắt đầu-kết thúc, timezone; preview; editor native; repository tối thiểu cho bản nháp và lần chạy | P1, P2, chính sách dữ liệu | Mở đúng editor trên iOS/Android; xử lý hủy/thiếu ứng dụng/lỗi; bảo toàn input; chỉ báo trạng thái native API xác nhận được |
| **P4 — Hóa đơn xuyên suốt** | Kết nối nhập tay + ping; credential native; capture + text; preview; mở rộng repository cho media/outbox; HMAC; submit/status lookup cơ bản; receiver n8n; ảnh Drive + dữ liệu Sheets; Activity/chi tiết run | P1, P2, repository P3; credential và storage sẵn sàng | Offline → lưu → đóng/mở → gửi; nhận kết quả và mở bản ghi đích; mất response không ghi trùng; lỗi từng bước có đường phục hồi |
| **P5 — Xác nhận và khôi phục** | Output chuẩn hóa; lựa chọn/form giới hạn; lấy lại câu hỏi qua status lookup; decision outbox; hạn/phiên bản câu hỏi; QR import + review đích | P4, receiver lưu bền trạng thái | Câu hỏi còn sau restart; double tap không tạo hai quyết định; timeout/sai schema/hết hạn không báo hoàn tất; QR sai không tạo cấu hình |
| **P6 — Ghi nhớ đồ và cá nhân hóa** | Ảnh + tên + nơi cất → Notion; link tìm lại; dùng lại runner; binding/input/review/feedback, preview và reset | P4, P5 | Tìm lại được bản ghi ở kho đích; đổi cấu hình không đổi run cũ; thiếu trường/quyền có xử lý rõ; phát hiện binding xung đột |
| **P7 — Hoàn thiện phát hành** | Export/import cấu hình an toàn; quản lý lưu trữ/xóa; kiểm thử thiết bị; IAP/restore nếu đã chốt; đồng bộ hồ sơ và tài liệu | Các lát cắt đã chọn, DEC-08 | Đạt bộ nghiệm thu; mô tả dữ liệu/quyền đúng hành vi thật; có hướng dẫn setup, phục hồi và giới hạn; bản build release được kiểm thử |

P1 có thể thử trên mẫu độc lập; chỉ đưa kết quả đạt yêu cầu vào source sản phẩm. P2/P3 có thể dùng fixture với nhãn thử nghiệm rõ ràng, không biến fixture thành bằng chứng webhook/native đã hoạt động. Nếu P1 cho thấy rủi ro lớn, giảm số input/template trước khi mở rộng UI.

### Đợt code đầu tiên dự kiến: P2 — Hub và cấu hình

Khi bắt đầu code, sau khi chốt các đầu vào P0/P1 cần thiết, chia thành các thay đổi nhỏ sau:

| Ticket | Phạm vi file chính | Nghiệm thu |
| :-- | :-- | :-- |
| HUB-01 | `types/evesense.ts`, `constants/evesenseTemplates.ts`, locales | Ba mẫu khai báo phiên bản/input/output/đích/điều kiện; type/schema không chứa credential thật |
| HUB-02 | `hooks/useAppStore.ts` | Cài mẫu nhiều lần; sửa/ghim/sắp xếp; hydrate/migrate cấu hình cũ; báo lỗi persist thay vì báo lưu thành công sớm |
| HUB-03 | `screens/TemplateLibrary/`, `screens/QuickTaskEditor/` | Xem chi tiết → cấu hình → lưu tác vụ; validate input; hủy không tạo tác vụ ngoài ý muốn |
| HUB-04 | `screens/EveSenseHome/`, navigation, Splash | Empty state và tác vụ đã ghim; vào sửa bằng nút rõ ràng; điều hướng tới mẫu; tác vụ chưa chạy được hiển thị bước thiết lập tiếp theo |
| HUB-05 | Tests theo hành vi và ba tài liệu bảo trì | Kiểm tra cài/sửa/persist/migration và điều hướng; đủ vi/en/light/dark; lint/typecheck/test đạt; README, CONVENTIONS và skill đồng bộ |

Đợt này hoàn thành phần cấu hình. Nút thực hiện chỉ được nối vào handler đã triển khai; các mẫu còn thiếu capability hướng tới bước chuẩn bị phù hợp.

## 6. Chuẩn bị môi trường và tích hợp

| Cần có | Sử dụng ở đâu |
| :-- | :-- |
| Android thật và iPhone thật theo OS/đời máy mục tiêu; máy Mac/Xcode cho iOS | P1 và kiểm thử native/release; hiện chưa xác nhận môi trường sẵn sàng |
| n8n thử nghiệm, URL có thể truy cập, TLS; LAN nếu chọn hỗ trợ | P1, P4, P5; tách workflow thử khỏi dữ liệu sử dụng thật |
| Sheets/Drive và Notion sandbox, credential của người cấu hình | P4/P6; tài liệu riêng cho chuẩn bị workflow và ghép nối điện thoại |
| Bộ hóa đơn và ảnh đồ vật có quyền sử dụng, test vector HMAC | Camera/nén/STT, schema, kiểm thử receiver |
| Nơi lưu bền trạng thái và dedupe của receiver | Bắt buộc trước khi hứa phục hồi/HITL; không dùng kiểm tra rồi append Sheets làm dedupe nguyên tử |

Chọn dependency dựa trên spike: tương thích New Architecture, build iOS/Android, API quan sát kết quả, chính sách dữ liệu và khả năng bảo trì. Ghi version đã thử và kết quả trong báo cáo spike; kế hoạch này chưa chốt tên thư viện native mới.

## 7. Kiểm thử và điều kiện bàn giao

Mỗi thay đổi code tuân thủ [CONVENTIONS](../CONVENTIONS.md) và [skill của repo](../../.agents/skills/react-native-base/SKILL.md): state tập trung, không inline styles, design tokens, `ScreenWrapper`, i18n và cập nhật đủ README/CONVENTIONS/SKILL.

| Lớp kiểm thử | Tình huống bắt buộc |
| :-- | :-- |
| Domain/store | Cài mẫu độc lập, migration, binding, snapshot cấu hình, transition hợp lệ |
| Repository | Ghi lỗi/hết dung lượng; file thiếu; transaction/kill-app; quyết định chưa gửi; nâng schema không mất outbox |
| Protocol/receiver | HMAC test vector; sai hash/clock/schema; credential đúng host; redirect; nhận trùng và hai request đồng thời; mất response sau ghi thành công |
| UI | Empty/setup/error states, validation, vi/en, light/dark, font lớn, screen reader, keyboard |
| Thiết bị thật | Camera/STT fallback; calendar cancel/result; quyền bị từ chối; offline/reopen; storage pressure; build release Android/iOS |
| Nghiệp vụ | AC-P01..14 trong [bản làm rõ](evesense_product_refinement_v0_1.md), theo capability của các lát cắt được chọn |

Mỗi lát cắt có demo từ thao tác người dùng tới kết quả thực, kèm kịch bản lỗi/phục hồi. Bộ lệnh bắt buộc: `npm run lint` (ESLint 0 lỗi/0 cảnh báo), `npx tsc --noEmit` và `npm test` (có thể thêm `-- --runInBand` để giới hạn worker). Jest không thay thế kiểm thử native hay end-to-end.

### Baseline đã kiểm tra ngày 22/10/2026

- `npm run lint`: exit 0, ESLint không có lỗi/cảnh báo.
- `npx tsc --noEmit`: exit 0.
- `npm test -- --runInBand`: 4/4 suites, 50/50 tests pass.
- npm phát cảnh báo về các khóa cấu hình pnpm trong `.npmrc`; đây là cảnh báo của npm, không phải ESLint. Chưa thay đổi cấu hình package manager.
- Chưa xác nhận build native, thiết bị thật, workflow n8n, STT, calendar hay chính sách store trong lượt chuẩn bị này.

## 8. Ước lượng và cập nhật tiến độ

Thực hiện theo thứ tự phụ thuộc của P0–P7, dành mỗi đợt cho một kết quả có thể review. Sau P1, ghi số ngày công dự kiến cho từng lát cắt, phần tích hợp phía workflow và kiểm thử hai nền tảng; sau P4 cập nhật lại bằng tốc độ thực tế. Thời gian duyệt store và thời gian chuẩn bị tài khoản/credential theo dõi riêng.

Nếu cần phát hành sớm, ưu tiên một hoặc hai mẫu hoàn chỉnh; giọng nói/scan nâng cao và mẫu thứ ba có thể dời. Khả năng lưu bền, biết đúng trạng thái, xử lý lỗi và tìm lại kết quả phải đi cùng các luồng được phát hành.


**Đồng bộ base:** các cải tiến dùng chung được kiểm tra và commit trên main, sau đó merge vào feat/evesense. EveSense dùng AppScreenLayout/AppNavigationTabBar và UI base cho card, list/group, divider, empty state và form; styles sản phẩm chỉ giữ bố cục nghiệp vụ. Storybook và kiểm thử base chạy độc lập với domain EveSense.
