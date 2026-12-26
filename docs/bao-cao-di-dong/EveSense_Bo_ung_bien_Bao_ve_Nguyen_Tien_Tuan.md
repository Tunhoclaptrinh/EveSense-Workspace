# EveSense — Bộ ứng biến bảo vệ dành cho Nguyễn Tiến Tuấn

**Môn:** Lập trình ứng dụng di động đa nền tảng — PTIT.  
**GVHD:** ThS. Trần Quang Đại.  
**Sinh viên:** Nguyễn Tiến Tuấn — B23DCCC173 — nhóm trưởng.  
**Ngày lập tài liệu:** 26/12/2026, theo ngày của người dùng tại Asia/Bangkok.  
**Mục đích:** ôn theo báo cáo đã nộp, nói được logic, mở đúng code và trả lời câu hỏi xoáy.

Báo cáo gốc: [PDF bản chính](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf) — 60 trang, gồm bìa và 59 trang nội dung đánh số.

Tài liệu gồm **50 câu hỏi chính**, câu trả lời có thể nói trực tiếp, luồng từng bước, code nguyên văn, giải thích, câu hỏi nối tiếp, giới hạn và thứ tự show. Phần cuối có kịch bản demo, bảng xử lý tình huống, điểm báo cáo khác implementation, thuật ngữ và chỉ mục mã nguồn.

## 1. Cách dùng ngay trước và trong buổi bảo vệ

- Nếu còn 5 phút: đọc 12 câu ưu tiên trong bảng dưới và mục 5.2 “Những câu dễ nói quá và cách diễn đạt có căn cứ”.
- Khi thầy hỏi: nói phần “Câu trả lời nói thẳng” trước; sau đó trình bày đường đi dữ liệu và mở đoạn code đầu tiên.
- Khi thầy bắt chạy theo code: bắt đầu tại thao tác UI, chỉ điều kiện rẽ nhánh, theo lời gọi service và kết thúc ở dữ liệu/UI sau xử lý.
- Nếu câu hỏi đi vào AI/routing hoặc quản trị xác thực: giải thích phần giao tiếp mình nắm được rồi phân định trách nhiệm nhóm theo bảng phân công.
- Số trang dẫn trong tài liệu là **số trang in dưới chân báo cáo**. PDF có một trang bìa nên trang PDF = trang in + 1.
- Các block code được lấy trực tiếp từ file local khi tạo tài liệu. Dòng có thể thay đổi nếu mã được chỉnh sau này; tìm thêm bằng tên hàm.
- Link mã đã chuyển sang GitHub ở commit dùng bảo vệ; link báo cáo dùng PDF cùng thư mục. Bản Markdown gốc được giữ trong kho riêng.
- Tài liệu này chỉ tạo Markdown, không thay mã ứng dụng, không chạy build/lint/tsc/Jest mới. Kết quả kiểm thử là dữ liệu lịch sử được phân loại rõ bên dưới.

### 1.1 Nguồn chính và mức bằng chứng

| Nguồn | Dùng để chứng minh | Không tự chứng minh |
|---|---|---|
| Báo cáo PDF bản chính, 60 trang | Nội dung đã nộp, phân công, phạm vi và kết quả được ghi nhận | Implementation hiện tại hoàn toàn khớp mọi ngoại lệ |
| Mã app/src, app/android, app/ios | Luồng, điều kiện và cấu trúc dữ liệu hiện có | Mọi nhánh đã chạy trên mọi thiết bị |
| Mã server/src | Endpoint/chuyển tiếp của bản Gateway NestJS được mở | Toàn bộ triển khai Gateway/dashboard khác đều giống hệt |
| Chương 5 và hồ sơ kiểm thử 25/12 | Kết quả lịch sử theo môi trường ghi trong hồ sơ | Một lần chạy test mới hoặc UAT dịch vụ thật |
| Figma/BPMN/biểu đồ trong báo cáo | Ý đồ thiết kế và mô hình trách nhiệm | Bằng chứng runtime hoặc nghiệm thu đầy đủ |

**Ưu tiên bản PDF chính:** README thư mục báo cáo có nhiều đoạn lịch sử, gồm cả mô tả bản 37/54 trang và số hình cũ. Khi trả lời về bản đã nộp, dùng PDF chính đã đối chiếu **60 trang**, không chép mọi con số ở các đoạn README cũ.

### 1.2 Thứ tự 12 câu ưu tiên

| Ưu tiên | Mở câu | Vì sao sát phần Tuấn |
|---|---|---|
| 1 | [Q01 — Phân công](#q01) | Bảng phân công đặt tên Tuấn ở base, UI và prototype |
| 2 | [Q07 — Atomic Design](#q07) | Chương 3 và danh mục thành phần |
| 3 | [Q08 — 48 so với 33](#q08) | Con số dễ bị yêu cầu chỉ trực tiếp |
| 4 | [Q09 — Props và trạng thái nút](#q09) | Một component ngắn, dễ show |
| 5 | [Q12 — Storybook](#q12) | Nội dung nhấn mạnh trong báo cáo/demo |
| 6 | [Q13 — Theme](#q13) | Luồng dễ thao tác và giải thích xuyên tầng |
| 7 | [Q17 — Persistence](#q17) | Giải thích giữ cài đặt sau khi mở lại |
| 8 | [Q19 — Selector và giới hạn render](#q19) | Đoạn IDE đang mở, dễ bị hỏi sâu |
| 9 | [Q27 — Handler gửi](#q27) | Trình bày logic thay vì chỉ đọc JSX |
| 10 | [Q30 — HTTP và hoàn tất](#q30) | Nguyên tắc trạng thái trung thực trong báo cáo |
| 11 | [Q31 — Outbox lỗi](#q31) | Một khác biệt thực giữa báo cáo và code |
| 12 | [Q37 — Widget](#q37) | Chứng minh tích hợp Android native |

### 1.3 Công thức nói khi được yêu cầu show code

> “Thưa thầy, thao tác bắt đầu ở … Dữ liệu đầu vào là … Hàm kiểm tra … Nếu điều kiện A thì …, ngược lại … Sau đó gọi … Kết quả được lưu/cập nhật tại … và người dùng thấy … Đoạn này ở file …”

Không mở đầu bằng tên thư viện rồi kể lan man. Với mỗi đoạn, trả lời năm điểm: **ai gọi; nhận gì; kiểm tra gì; gọi tiếp đâu; kết quả là gì**.

### 1.4 Mở đầu 60–90 giây

> “Thưa thầy, EveSense là đầu vào di động cho workflow tự động hóa: người dùng chụp, nói hoặc viết, xem lại rồi gửi và theo dõi trạng thái. Em phụ trách base React Native, design system, component dùng chung, Storybook, theme và prototype các tính năng chính; em phối hợp xây nền tảng Gateway. Phần AI/routing do Tuấn Anh phụ trách chính, phần xác thực và quản lý truy cập Gateway do Hải An phụ trách chính. Em xin minh họa từ một component dùng chung, cách theme đi qua store, rồi theo một lần ghi nhận tới hàng đợi, request và phản hồi. Phạm vi kết quả hiện tập trung Android; iOS và toàn bộ workflow thật vẫn cần kiểm chứng bổ sung.”

## 2. Map báo cáo tới câu hỏi và code

| Báo cáo | Thầy có thể bám vào | Câu nên mở |
|---|---|---|
| Phân công, tr. 1 | Trách nhiệm cá nhân, phần phối hợp | Q01 |
| Mục 1.1–1.3, tr. 4 | Bài toán, mục tiêu, phạm vi | Q02–Q03 |
| UC-04, tr. 6–9 | Ghi nhận, quyền, payload, gửi và timeout | Q23–Q30, Q47 |
| UC-06, tr. 9–10 | Retry cùng eventId, app hoạt động | Q31–Q34 |
| UC-08, tr. 10–11; FR-20/21, tr. 22–24 | Callback hỏi lại, 15 giây, người dùng chọn | Q36 |
| Mẫu tác vụ, tr. 11–14 | Mẫu khác tác vụ nhanh, lưu cấu hình | Q22 |
| Kết nối, tr. 14–17 | Ping, QR, endpoint, Gateway | Q29, Q42–Q43 |
| Hàng đợi, tr. 19–20 | Outbox, lỗi lưu, lỗi mạng, retry | Q31–Q34 |
| Hoạt động, tr. 20–22 | Journal, metadata, phản hồi, xóa cục bộ | Q35 |
| FR-36–43, tr. 24–26 | Draft, tệp, giọng nói, cách gửi, widget | Q24–Q25, Q33, Q37–Q40 |
| Chương 3, tr. 27–36 | Figma, token, Atomic, Storybook, theme, điều hướng | Q07–Q15, Q21 |
| Mục 4.1–4.2, tr. 37–41 | RN, native, tổ chức app, lưu dữ liệu | Q03–Q06, Q16–Q21 |
| Mục 4.3–4.4, tr. 41–42 | Hai đường gửi, xử lý, giới hạn | Q29–Q36, Q50 |
| Chương 5, tr. 43–44 | Test, lỗi thật, Make chưa hoàn tất | Q48–Q49 |
| Chương 6, tr. 45 | Kết quả và việc cần làm tiếp | Q50 |
| Phụ lục A.6, tr. 59 | Kịch bản demo sáu bước | Mục 6 của tài liệu này |

## 3. Map thư mục và quan hệ

Sơ đồ này tổng hợp trách nhiệm từ mã đang đọc; dùng để giải thích kiến trúc, không thay hình gốc hoặc khẳng định từng thư mục tương ứng tuyệt đối một tầng ở Hình 4.4.

```text
ReactNative/
├── app/
│   ├── src/
│   │   ├── navigation/       AppNavigator, MainTabs, types
│   │   ├── screens/
│   │   │   ├── EveSenseHome/  Handler ghi nhận/gửi, captureSend, widget hook
│   │   │   │   └── components/MultimodalDialogueSheet/  Draft/chat/thu nhận
│   │   │   ├── TemplateLibrary/   Danh mục mẫu, tìm/lọc
│   │   │   ├── TemplateDetails/   Chi tiết mẫu
│   │   │   ├── QuickTaskEditor/   Cấu hình tác vụ người dùng
│   │   │   ├── Activity/          Journal, queue và hồ sơ
│   │   │   ├── EveSenseSettings/  Cài đặt, kết nối, backup
│   │   │   ├── AppearanceSettings/ Chế độ màu và bề mặt
│   │   │   ├── EveSenseShared/    UI/hook dùng chung giữa các màn EveSense
│   │   │   └── Details/components/StorybookShowcase/  Catalog và preview
│   │   ├── components/common/    48 thư mục component dùng chung
│   │   ├── hooks/                useAppStore, useThemeMode và hook tiện ích
│   │   ├── constants/            theme, colors, liquid, appleTheme, mẫu
│   │   ├── services/
│   │   │   ├── evesense/         Dispatch, queue, history, backup, pairing
│   │   │   ├── device/           Adapter JS của khả năng native và share-in
│   │   │   ├── security/         Chính sách endpoint, secret, vault adapter
│   │   │   └── ai/               cloudRouter và onDevice
│   │   ├── types/                Kiểu dữ liệu dùng chung
│   │   ├── i18n/                 Cấu hình và bản dịch
│   │   ├── utils/                Hàm tiện ích và validation
│   │   └── assets/               Ảnh và icon
│   ├── android/app/src/main/
│   │   ├── AndroidManifest.xml
│   │   └── java/com/reactnative/evesense/  Kotlin thiết bị/widget/share/reminder
│   └── ios/ReactNative/          Khung Xcode và khai báo quyền
└── server/src/modules/
    ├── dispatch/                Endpoint nhận tác vụ của NestJS Gateway
    ├── forwarders/              Chuyển tới đích theo cấu hình server
    ├── devices/                 Thiết bị và ghép nối
    └── security/                Thành phần bảo vệ của Gateway
```


### 3.1 Phụ thuộc chính

```mermaid
flowchart LR
    N["navigation"] -->|mở| S["screens"]
    S -->|render| C["components/common"]
    S -->|đọc và cập nhật| H["useAppStore"]
    C -->|lấy theme| T["useThemeMode"]
    T -->|đọc cấu hình| H
    T -->|lấy token| K["constants"]
    H -->|persist| A["AsyncStorage"]
    S -->|gọi| V["services"]
    V -->|thiết bị| D["Native Android"]
    V -->|trực tiếp| W["Webhook / workflow"]
    V -->|qua Gateway| G["server"]
    G -->|chuyển tiếp| W
```


Điều hướng mở màn. Màn ghép UI, đọc state và gọi nghiệp vụ. Theme lấy cấu hình từ store và màu/token từ constants. Service gọi native hoặc gửi tới đích. Store giữ cấu hình dùng chung; dữ liệu miền như queue/history có API lưu trữ riêng. Các mũi tên mô tả đường gọi/đọc chính, không khẳng định đây là toàn bộ import graph.

### 3.2 Luồng một lần gửi qua mạng

```mermaid
sequenceDiagram
    actor U as Người dùng
    participant S as Home / captureSend
    participant J as dispatchTrackedTask
    participant A as dispatchWithArchive
    participant D as dispatcher
    participant Q as offlineQueue
    participant R as Nơi nhận
    U->>S: Xác nhận gửi
    S->>S: Guard, validation, dựng payload/eventId
    S->>J: Gửi theo tác vụ và kết nối
    J->>A: Bao bước minh chứng
    opt Tác vụ bật lưu minh chứng
        A->>A: Lưu theo cấu hình
    end
    A->>D: Gọi callback dispatchTaskEvent
    D->>Q: Thử lưu outbox trước HTTP
    Note over D,Q: Ghi outbox lỗi: mã hiện vẫn có nhánh tiếp tục gửi
    D->>R: POST
    alt Nhận phản hồi HTTP thành công
        R-->>D: Nội dung phản hồi
        D->>D: HITL hoặc phân loại nghiệp vụ theo eventId/status
    else Lỗi mạng hoặc HTTP lỗi
        D->>Q: Cập nhật chờ retry hoặc lỗi cần xử lý khi có outbox
    end
    D-->>A: DispatchResult
    A-->>J: Kết quả và tình trạng minh chứng
    J->>J: Thử ghi journal
    J-->>S: Kết quả, historySaved
    S-->>U: Trạng thái và phản hồi
```


Phần lưu minh chứng là tùy cấu hình. Khi outbox ghi lỗi, dispatcher hiện vẫn có thể thử gửi; khi đọc sơ đồ phải giữ ngoại lệ này. HTTP thành công và nghiệp vụ hoàn tất được phân biệt. Ghi journal lỗi không tự kích hoạt lại cùng request tại catch của dispatchTrackedTask.

### 3.3 Luồng widget

```mermaid
flowchart LR
    W["Chạm widget"] --> P["PendingIntent"]
    P --> A["WidgetActionActivity"]
    A --> M["pending + mở MainActivity"]
    M --> K["consumeWidgetAction đọc rồi xóa"]
    K --> H["useWidgetActions khi ready / active"]
    H --> C["Home chọn voice / camera / write / expense"]
```


Widget có một ô pending trong process, không phải một hàng đợi bền. Bản nháp đang mở được Home ưu tiên. Hành động lối tắt không phải bằng chứng nội dung đã thu nhận hay đã gửi.

### 3.4 Năm đối tượng dễ bị gọi chung là “dữ liệu trên máy”

| Đối tượng | Mục đích | Nguồn chính |
|---|---|---|
| Cấu hình/store | Theme, language, tác vụ và kết nối dùng chung | hooks/useAppStore.ts |
| Draft | Tiếp tục soạn ghi nhận | services/evesense/captureDrafts.ts |
| Outbox | Gửi lần đầu/hẹn gửi/thử lại | services/evesense/offlineQueue.ts, queueSync.ts |
| Journal/lịch sử | Theo dõi kết quả một sự kiện | services/evesense/dispatchHistory.ts |
| Minh chứng/hồ sơ | Giữ hội thoại/tài nguyên theo chính sách tác vụ | services/evesense/archiveDispatch.ts, evidenceArchive.ts |

Các dữ liệu này không thay thế kho nghiệp vụ chính ở hệ thống đích.

## 4. Ngân hàng 50 câu hỏi

Mỗi câu gồm câu nói ngắn, luồng logic, giải thích, code thật, câu hỏi xoáy và giới hạn. Với những phần do thành viên khác phụ trách chính, chỉ trình bày đúng vai trò phối hợp/tích hợp của Tuấn.

### A. Phân công, đề tài và kiến trúc

<a id="q01"></a>

#### Q01. Em phụ trách những gì? Chỉ ra phần em làm trong sản phẩm.

**Báo cáo:** [tr. 1](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=2).

**Câu trả lời nói thẳng:**

> Em phụ trách khởi tạo base React Native, hệ thống thiết kế, component dùng chung, Storybook và theme; phát triển prototype chính gồm mẫu tác vụ, ghi nhận, chat, lịch sử, sao lưu, kết nối và giọng nói. Em phối hợp nền tảng Gateway. Tuấn Anh phụ trách chính AI/routing và hoàn thiện trải nghiệm chat; Hải An phụ trách xác thực, thiết bị và quyền trên Gateway.

**Luồng logic:**

1. Mở bảng phân công trang 1 để xác định phạm vi.
2. Show Storybook và một component dùng chung.
3. Đổi theme trên app rồi chỉ đường cập nhật store.
4. Theo một lần ghi nhận từ màn hình tới service gửi; chỉ phần tích hợp native khi được hỏi.

**Giải thích để hiểu code:** Phân công là trách nhiệm trong nhóm; một file có thể có đóng góp của nhiều người. Mã hiện tại chứng minh cơ chế và sản phẩm, không tự chứng minh một người là tác giả duy nhất. Không nhận toàn bộ AI hoặc xác thực chỉ vì các màn đó được nối vào base app.

**Code để show:**

Mở [app/src/components/common/AppButton/AppButton.tsx:24](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L24). Đoạn trích dòng 24–43:

```tsx
const AppButtonComponent: React.FC<AppButtonProps> = ({
  title,
  variant: requestedVariant = 'primary',
  size: propSize,
  loading = false,
  disabled = false,
  fullWidth = false,
  contrast,
  shadow,
  borderRadius,
  borderWidth,
  borderColor,
  backgroundColor,
  leftIcon,
  rightIcon,
  style,
  textStyle,
  haptic = true,
  onPress,
  ...props
```

Mở [app/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx:26](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx#L26). Đoạn trích dòng 26–38:

```tsx
export const StorybookShowcase: React.FC<StorybookShowcaseProps> = React.memo(({
  themeColors,
  radiusTokens,
  isDark,
  isGlass = false,
  onResetScroll,
  externalSearchQuery,
  onExternalSearchQueryChange,
  onOpenLayoutLabScreen,
}) => {
  const styles = useMemo(
    () => createStorybookStyles(themeColors, radiusTokens, isDark),
    [themeColors, radiusTokens, isDark]
```

**Nếu thầy hỏi xoáy:**

- **“Em tự viết hết ứng dụng à?”** — Không. Em làm nền tảng, UI chung và prototype chính; những mảng AI và xác thực được phân công riêng, sau đó nhóm tích hợp và hoàn thiện cùng nhau.

**Giới hạn cần nói đúng:** Điểm đóng góp 9,5/9,0/9,0 là bảng phân công của báo cáo, không phải phép đo số dòng code hay tỷ lệ phần trăm sở hữu.

**Thứ tự show:** Mở sẵn AppButton, StorybookShowcase, useThemeMode và EveSenseHomeScreen; bắt đầu bằng phần có thể thao tác trực tiếp.

<a id="q02"></a>

#### Q02. EveSense giải quyết việc gì? App khác workflow ở đâu?

**Báo cáo:** [tr. 4](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=5), [tr. 5](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=6), [tr. 41](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=42).

**Câu trả lời nói thẳng:**

> EveSense là đầu vào di động cho quy trình tự động hóa: chụp, nói hoặc viết; xem lại; gửi đúng nơi và theo dõi kết quả. App chịu trách nhiệm thu nhận, trạng thái và việc gửi. Workflow phía sau xử lý và lưu dữ liệu nghiệp vụ theo cấu hình.

**Luồng logic:**

1. Người dùng mở tác vụ hoặc bắt đầu ghi nhận.
2. Soạn bản nháp, bổ sung ảnh/chữ/âm thanh và xem lại.
3. App dựng payload và gửi qua đường đã chọn.
4. Workflow thực hiện nghiệp vụ; app nhận phản hồi để hiển thị và lưu lịch sử.

**Giải thích để hiểu code:** Một payload gửi được chưa chứng minh Sheets/Drive đã có dữ liệu. Trách nhiệm cần chia thành nhận trên điện thoại, vận chuyển HTTP và xác nhận nghiệp vụ. Việc chỉ lưu trên máy có thể kết thúc mà không gọi webhook.

**Code để show:**

Mở [app/src/screens/EveSenseHome/captureSend.ts:55](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/captureSend.ts#L55). Đoạn trích dòng 55–73:

```ts
  const { fields, correction, ...content } = capture;
  const inferred = resolveIntent(routingMode, profile, capture.note);
  return {
    ...content,
    eventId,
    routingMode,
    inferredIntent: inferred.intent,
    confidenceScore: inferred.confidence,
    transcript: capture.note,
    triggerSource,
    sensorContext: { motion: sensorMotion(triggerSource), hapticFeedback },
    data: {
      profileId: profile,
      destination,
      ...(fields ? { fields: captureFieldValues(fields) } : null),
      ...(correction ? { correction: true, ...(correctionOf ? { correctionOf } : null) } : null),
      ...extra,
    },
  };
```

**Nếu thầy hỏi xoáy:**

- **“App có tự chạy toàn bộ nghiệp vụ không?”** — Không. Phần chính là thu nhận và điều phối; nghiệp vụ ở workflow/hệ thống đích. Có nhánh xử lý và lưu trên thiết bị theo cấu hình.

**Giới hạn cần nói đúng:** Không giới thiệu sản phẩm như hệ thống kế toán/CRM hoàn chỉnh hoặc khẳng định mọi nơi nhận đã tích hợp thật.

**Thứ tự show:** Demo một tác vụ dễ hiểu như ghi chú hoặc thu chi; chỉ rõ nội dung trước gửi và trạng thái sau gửi.

<a id="q03"></a>

#### Q03. Tại sao chọn React Native và TypeScript thay vì viết hai app riêng?

**Báo cáo:** [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39).

**Câu trả lời nói thẳng:**

> Nhóm đã có kiến thức React/TypeScript nên chọn React Native để dùng chung phần lớn UI, điều hướng, store và dịch vụ. Chức năng riêng hệ điều hành được tách ra native. TypeScript giúp mô tả dữ liệu và phát hiện lỗi kiểu trước khi chạy.

**Luồng logic:**

1. Dùng component và logic TypeScript cho nhiều màn.
2. Kiểu dữ liệu ràng buộc props và payload trong lúc phát triển.
3. Khi cần API thiết bị, service gọi thư viện hoặc module native.
4. Kiểm thử và nghiệm thu Android/iOS vẫn cần thực hiện riêng.

**Giải thích để hiểu code:** Lý do chọn là sự phù hợp với nhóm và cấu trúc dự án. Kiểu TypeScript không tự xác thực JSON từ mạng, backup hoặc QR ở runtime; dự án còn có parser/schema để kiểm tra các đầu vào đó.

**Code để show:**

Mở [app/src/services/evesense/captureDrafts.ts:20](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L20). Đoạn trích dòng 20–31:

```ts
export interface SavedCapture {
  id: string;
  status: 'draft' | 'sent';
  /** How a finished capture left: kept on the phone or still waiting. Absent means sent. */
  delivery?: 'local' | 'queued';
  intent: InferredIntent;
  note: string;
  fields: CaptureFields;
  image?: { base64: string; mimeType: 'image/jpeg' | 'image/png' };
  pinned: boolean;
  updatedAt: string;
}
```

Mở [app/src/services/evesense/deliveryStatus.ts:1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/deliveryStatus.ts#L1). Đoạn trích dòng 1–11:

```ts
export type ProcessingState = 'accepted' | 'completed' | 'review_required' | 'remote_error' | 'unknown' | 'local' | 'queued';

/** HTTP delivery and a correlated business acknowledgement are separate facts. */
export function classifyCloudResponse(data: unknown, eventId: string): ProcessingState {
  if (!data || typeof data !== 'object') return 'accepted';
  const reply = data as Record<string, unknown>;
  if (reply.eventId !== undefined && reply.eventId !== eventId) return 'unknown';
  if (reply.status === 'REVIEW_REQUIRED') return 'review_required';
  if (reply.status === 'ERROR' || reply.status === 'FAILED') return 'remote_error';
  if (reply.eventId === eventId && (reply.status === 'SUCCESS' || reply.status === 'COMPLETED')) return 'completed';
  return 'accepted';
```

**Nếu thầy hỏi xoáy:**

- **“TypeScript đảm bảo dữ liệu webhook luôn đúng không?”** — Không. Kiểu chỉ hỗ trợ thời điểm biên dịch; phản hồi unknown vẫn phải được kiểm tra trước khi sử dụng.

**Giới hạn cần nói đúng:** Không đưa tỷ lệ dùng chung mã hoặc kết luận nhanh hơn Flutter/native khi chưa có phép đo so sánh.

**Thứ tự show:** Show một interface dữ liệu rồi một hàm nhận unknown để phân biệt kiểm tra kiểu và kiểm tra dữ liệu thực.

<a id="q04"></a>

#### Q04. Kiến trúc app gồm những lớp nào? Vì sao tách màn hình và service?

**Báo cáo:** [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40), [tr. 41](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=42).

**Câu trả lời nói thẳng:**

> Màn hình nhận thao tác và hiển thị; component/common chuẩn hóa UI; hooks giữ state và cấu hình; service xử lý nghiệp vụ, lưu trữ và mạng; lớp native xử lý khả năng hệ điều hành. Tách trách nhiệm giúp lần theo luồng và thay đổi từng phần rõ hơn.

**Luồng logic:**

1. navigation chọn màn hình.
2. Screen ghép component, lấy state và gọi handler.
3. Handler kiểm tra dữ liệu rồi gọi service.
4. Service xử lý lưu trữ/mạng hoặc gọi native.
5. Kết quả trả về để screen cập nhật UI.

**Giải thích để hiểu code:** Đây là cách đọc phụ thuộc từ mã nguồn để giải thích Hình 4.4. Không khẳng định từng tên thư mục tương ứng tuyệt đối một tầng hay repo không có phụ thuộc chéo. useAppStore hiện cũng gọi service; cần mô tả đúng hiện trạng.

**Code để show:**

Mở [app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx:93](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L93). Đoạn trích dòng 93–104:

```tsx
import {
  dispatchHistory,
  dispatchTrackedTask,
} from '@/services/evesense/dispatchHistory';
import { contentFingerprint, findRecentDuplicate } from '@/services/evesense/duplicateGuard';
import { latestCapture, RecentRow } from './components/RecentRow';
import { speak, stopSpeaking, subscribeShake, VOICE_TUNING } from '@/services/device';
import { useSharedContent, type SharedContent } from '@/services/device/shareIn';
import { generateLocalReply } from '@/services/ai/onDevice/localModel';
import { dispatchWithArchive } from '@/services/evesense/archiveDispatch';
import type { DispatchResult, DispatchTaskPayload } from '@/services/evesense/dispatcher';
import type { ProcessingState } from '@/services/evesense/deliveryStatus';
```

Mở [app/src/services/evesense/dispatchHistory.ts:92](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatchHistory.ts#L92). Đoạn trích dòng 92–107:

```ts
  const eventId = payload.eventId ?? generateId();
  const routed = { ...payload, eventId };
  const result = await dispatchWithArchive(connection, task, routed,
    () => dispatchTaskEvent(connection, task, routed, options));
  try {
    await dispatchHistory.record({
      eventId,
      taskName: task.name,
      destination: result.delivery === 'local' ? 'device' : connection?.name ?? 'device',
      timestamp: new Date().toISOString(),
      processingState: result.processingState ?? (
        result.delivery === 'local' ? 'local' : result.delivery === 'queued' ? 'queued' : 'unknown'
      ),
      httpStatus: result.status,
      fingerprint: contentFingerprint(task.id, routed),
      ...workflowReplyOf(result),
```

**Nếu thầy hỏi xoáy:**

- **“Sao không fetch ngay trong màn hình?”** — Dự án đặt xử lý gửi tập trung ở dispatcher để các luồng gửi mới, gửi lại và theo dõi kết quả dùng chung quy tắc.

**Giới hạn cần nói đúng:** Sơ đồ kiến trúc là mô hình trách nhiệm, không phải bằng chứng chạy thành công từ đầu đến cuối.

**Thứ tự show:** Đi từ import của Home tới dispatchTrackedTask rồi dispatcher, không mở ngẫu nhiên toàn bộ cây thư mục.

<a id="q05"></a>

#### Q05. Có dùng SQL không? Cấu hình, hàng đợi và dữ liệu nghiệp vụ nằm ở đâu?

**Báo cáo:** [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40), [tr. 40](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=41).

**Câu trả lời nói thẳng:**

> Hình dữ liệu trong báo cáo là mô hình khái niệm. Cấu hình toàn cục dùng Zustand persist với AsyncStorage; các bản nháp, hàng đợi và lịch sử có lớp lưu trên máy riêng. Dữ liệu nghiệp vụ chính nằm ở hệ thống đích như Sheets/Drive theo workflow.

**Luồng logic:**

1. Đổi cấu hình: screen gọi action của store.
2. persist lưu phần cấu hình được chọn.
3. Ghi nhận/gửi tạo dữ liệu miền như draft, outbox và journal.
4. Workflow ghi dữ liệu nghiệp vụ tại đích; app giữ trạng thái và bản minh chứng theo lựa chọn.

**Giải thích để hiểu code:** Global state thống nhất không đồng nghĩa mọi bản ghi phải nhét vào một object Zustand. Draft/queue/history là dữ liệu miền có API lưu trữ riêng, không phải các store theme/ngôn ngữ cạnh tranh. Xóa lịch sử cục bộ không đồng nghĩa xóa dữ liệu ở đích.

**Code để show:**

Mở [app/src/hooks/useAppStore.ts:700](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L700). Đoạn trích dòng 700–703:

```ts
    {
      name: '@app/unified_store',
      version: 3,
      storage: createJSONStorage(() => AsyncStorage),
```

Mở [app/src/services/evesense/captureDrafts.ts:36](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L36). Đoạn trích dòng 36–44:

```ts
async function read(): Promise<SavedCapture[]> {
  const raw = await AsyncStorage.getItem(KEY);
  if (!raw) return [];
  try {
    const parsed = JSON.parse(raw);
    return Array.isArray(parsed) ? parsed : [];
  } catch {
    return [];
  }
```

Mở [app/src/services/evesense/dispatchHistory.ts:58](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatchHistory.ts#L58). Đoạn trích dòng 58–67:

```ts
export const dispatchHistory = {
  async read(): Promise<DispatchHistoryEntry[]> {
    const raw = await AsyncStorage.getItem(KEY);
    return raw === null ? [] : z.array(entrySchema).max(100).parse(JSON.parse(raw));
  },
  /** Deletes the whole local delivery journal (SRS FR-PRV-04). */
  clear(): Promise<void> {
    const next = writes.then(async () => {
      await AsyncStorage.removeItem(KEY);
      DeviceEventEmitter.emit(HISTORY_CHANGED_EVENT);
```

**Nếu thầy hỏi xoáy:**

- **“ERD có nghĩa em dùng database quan hệ?”** — Không. Báo cáo ghi rõ đây là mô hình khái niệm; cần xem implementation của từng lớp lưu trữ để biết cách lưu thật.

**Giới hạn cần nói đúng:** Không nói mọi dữ liệu app đều nằm trong AsyncStorage: tệp lớn, kho minh chứng và bí mật có xử lý riêng.

**Thứ tự show:** Show Bảng 4.4 trước; mở một ví dụ cấu hình và một ví dụ journal.

<a id="q06"></a>

#### Q06. Báo cáo ghi New Architecture; các module của em đều là TurboModule à?

**Báo cáo:** [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39).

**Câu trả lời nói thẳng:**

> Báo cáo nêu ứng dụng React Native với New Architecture. Khi chỉ vào module EveSenseDevice hiện tại, em trình bày đúng rằng nó là module Kotlin dùng ReactContextBaseJavaModule và ReactMethod. Em không suy ra mọi module đã có TurboModule spec/codegen.

**Luồng logic:**

1. React Native tổ chức UI/logic dùng chung.
2. Service JavaScript truy cập NativeModules.EveSenseDevice trên Android.
3. Kotlin nhận lời gọi qua method được expose.
4. Promise trả kết quả để JavaScript xử lý.

**Giải thích để hiểu code:** Cấu hình kiến trúc của ứng dụng và cách mỗi module native được triển khai là hai vấn đề khác nhau. Cần có spec/codegen và cấu hình tương ứng mới khẳng định một module cụ thể được viết theo kiểu TurboModule.

**Code để show:**

Mở [app/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt:36](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt#L36). Đoạn trích dòng 36–39:

```kotlin
class EveSenseDeviceModule(private val context: ReactApplicationContext) :
  ReactContextBaseJavaModule(context), SensorEventListener, LifecycleEventListener {

  override fun getName() = NAME
```

Mở [app/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt:62](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt#L62). Đoạn trích dòng 62–67:

```kotlin
  @ReactMethod
  fun consumeWidgetAction(promise: Promise) {
    val action = WidgetActionActivity.pending
    WidgetActionActivity.pending = null
    promise.resolve(action)
  }
```

**Nếu thầy hỏi xoáy:**

- **“Em có thể giải thích sâu Fabric/JSI không?”** — Em có thể phân biệt ở mức nền tảng; còn phần em chứng minh trực tiếp trong repo là đường gọi JavaScript tới module Kotlin và giá trị trả về.

**Giới hạn cần nói đúng:** Không khẳng định đã loại bỏ toàn bộ cơ chế tương thích native hoặc tự viết toàn bộ nền tảng React Native.

**Thứ tự show:** Show khai báo class và một ReactMethod cụ thể thay vì chỉ đọc tên New Architecture trong báo cáo.

### B. Design system, Storybook và theme

<a id="q07"></a>

#### Q07. Atomic Design được áp dụng thế nào? Sao AppButton lại là Molecule?

**Báo cáo:** [tr. 29](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=30), [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31).

**Câu trả lời nói thẳng:**

> Nhóm dùng Atomic Design để phân nhóm component theo vai trò: Atoms là phần tử cơ bản; Molecules là điều khiển tương tác; Organisms là cụm UI phức hợp; Templates là khung màn. AppButton kết hợp chữ/icon, style, trạng thái và xử lý nhấn nên dự án xếp vào Molecules.

**Luồng logic:**

1. Token định nghĩa màu, chữ, khoảng cách và bo góc.
2. Component cơ bản được dùng để ghép các điều khiển/cụm UI.
3. Template chuẩn hóa khung màn.
4. Screen ghép các phần đó cho nghiệp vụ cụ thể.

**Giải thích để hiểu code:** Phân loại là quy ước thiết kế của dự án, không phải quy tắc compiler. Báo cáo đếm 10 nhóm Atoms, 14 Molecules, 21 Organisms, 3 Templates theo thư mục; một thư mục có thể export nhiều tên như AppAvatarGroup.

**Code để show:**

Mở [app/src/components/common/index.ts:12](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/index.ts#L12). Đoạn trích dòng 12–23:

```ts
// 1. ATOMS (Nguyên Tử)
// ============================================================================
export * from './AppText';
export * from './AppBadge';
export * from './AppLogo';
export * from './Skeleton';
export * from './CupertinoIconTile';
export * from './AppleMeshBackground';
export * from './AppAvatar';
export * from './AppDivider';
export * from './AppProgressBar';
export * from './PaginationDots';
```

Mở [app/src/components/common/index.ts:51](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/index.ts#L51). Đoạn trích dòng 51–66:

```ts
// 2. MOLECULES (Phân Tử)
// ============================================================================
export * from './AppButton';
export * from './AppInput';
export * from './AppDateTimeInput';
export * from './AppSelect';
export * from './AppSearchBar';
export * from './AppSwitch';
export * from './AppCheckbox';
export * from './AppRadio';
export * from './AppChip';
export * from './AppOtpInput';
export * from './AppRating';
export * from './AppListItem';
export * from './EmptyState';
export * from './AppSegmentedControl';
```

Mở [app/src/components/common/index.ts:169](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/index.ts#L169). Đoạn trích dòng 169–183:

```ts
// 4. TEMPLATES (Bố Cục / Khung Mẫu)
// ============================================================================
export * from './ScreenWrapper';
export * from './AppScreenLayout';
export * from './AppScrollView';

import { ScreenWrapper } from './ScreenWrapper';
import { AppScreenLayout } from './AppScreenLayout';
import { AppScrollView } from './AppScrollView';

export const Templates = {
  ScreenWrapper,
  AppScreenLayout,
  AppScrollView,
} as const;
```

**Nếu thầy hỏi xoáy:**

- **“Đếm Object.keys(Atoms) có ra 10 không?”** — Không bắt buộc. Con số báo cáo đếm nhóm/thư mục; object export có thể chứa nhiều component trong cùng một nhóm.

**Giới hạn cần nói đúng:** Không đồng nhất số export với số thư mục hoặc coi một cách phân loại Atomic là đúng duy nhất.

**Thứ tự show:** Chỉ lần lượt AppText, AppButton, AppCard và ScreenWrapper trong common/index.ts.

<a id="q08"></a>

#### Q08. 48 component nhưng Storybook chỉ có 33: thiếu 15 component à?

**Báo cáo:** [tr. 27](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=28), [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31).

**Câu trả lời nói thẳng:**

> 48 là số thư mục thành phần dùng chung, còn 33 là số mục preview tương tác trong catalog. Hai con số đo hai đối tượng khác nhau. Component có thể được dùng bên trong một preview hoặc trong bố cục khác mà không có một mục catalog riêng.

**Luồng logic:**

1. common/index.ts tổ chức thư viện component.
2. componentsCatalog.ts mô tả các mục xem trước.
3. Storybook lọc catalog theo từ khóa/nhóm.
4. Người dùng chọn mục để vào preview và đổi props.

**Giải thích để hiểu code:** Đã đối chiếu tại thời điểm tạo tài liệu: 48 thư mục con trực tiếp trong components/common và 33 mục id trong catalog. Báo cáo còn mô tả 9/12/12 mục preview theo nhóm; không lấy 33 để khẳng định độ bao phủ test.

**Code để show:**

Mở [app/src/screens/Details/components/StorybookShowcase/data/componentsCatalog.ts:35](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/data/componentsCatalog.ts#L35). Đoạn trích dòng 35–45:

```ts
export const COMPONENTS_CATALOG: ComponentMeta[] = [
  // 1. MOLECULES (Form & Controls)
  {
    id: 'button',
    name: 'AppButton',
    category: 'molecules',
    description: 'Nút tương tác đa biến thể (Primary, Secondary, Outline, Tonal, Glass, Danger) với 3 kích thước chuẩn iOS và hỗ trợ trạng thái Loading/Disabled.',
    tags: ['button', 'nut', 'cta', 'click', 'press', 'touch', 'animation', 'motion', 'spring', 'elastic', 'parity'],
    icon: Sliders,
    hasParity: true,
  },
```

Mở [app/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx:55](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx#L55). Đoạn trích dòng 55–72:

```tsx
  // Filtered components based on search and category
  const filteredComponents = useMemo(() => {
    return COMPONENTS_CATALOG.filter((comp) => {
      // 1. Category check
      if (activeCategory !== 'all' && activeCategory !== 'parity' && activeCategory !== 'motion') {
        if (comp.category !== activeCategory) return false;
      }

      // 2. Search query check
      if (!activeSearchQuery.trim()) return true;
      const q = activeSearchQuery.toLowerCase().trim();
      const matchName = comp.name.toLowerCase().includes(q);
      const matchDesc = comp.description.toLowerCase().includes(q);
      const matchTags = comp.tags.some((tag) => tag.toLowerCase().includes(q));

      return matchName || matchDesc || matchTags;
    });
  }, [activeCategory, activeSearchQuery]);
```

**Nếu thầy hỏi xoáy:**

- **“Preview chính là test tự động à?”** — Không. Preview phục vụ quan sát và thao tác; test tự động là một lớp bằng chứng khác, được tổng hợp ở Chương 5.

**Giới hạn cần nói đúng:** Không suy ra 48 component đều đã được kiểm tra mọi tổ hợp props hoặc mọi nền tảng.

**Thứ tự show:** Mở catalog, tìm AppButton, đổi loading/disabled; giải thích số mục preview trước khi nói về kiểm thử.

<a id="q09"></a>

#### Q09. Component tái sử dụng bằng props ra sao? Loading khác disabled thế nào?

**Báo cáo:** [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 29](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=30), [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31).

**Câu trả lời nói thẳng:**

> Component nhận props để thay nội dung, kích thước, biến thể và trạng thái. Với AppButton, loading thể hiện đang xử lý và cũng khóa tương tác; disabled chỉ thể hiện nút hiện không được phép thao tác.

**Luồng logic:**

1. Screen truyền title, variant, loading, disabled và onPress.
2. AppButton lấy theme và tính style.
3. disabled hoặc loading tạo isInteractiveDisabled.
4. Nút công bố accessibilityState, khóa nhấn và hiển thị spinner khi loading.

**Giải thích để hiểu code:** Khóa nút ở UI giảm thao tác lặp nhưng không thay thế kiểm soát gửi trùng ở handler và eventId. React.memo bọc AppButton cũng không bảo đảm nút không render khi state/context bên trong đổi.

**Code để show:**

Mở [app/src/components/common/AppButton/AppButton.tsx:24](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L24). Đoạn trích dòng 24–42:

```tsx
const AppButtonComponent: React.FC<AppButtonProps> = ({
  title,
  variant: requestedVariant = 'primary',
  size: propSize,
  loading = false,
  disabled = false,
  fullWidth = false,
  contrast,
  shadow,
  borderRadius,
  borderWidth,
  borderColor,
  backgroundColor,
  leftIcon,
  rightIcon,
  style,
  textStyle,
  haptic = true,
  onPress,
```

Mở [app/src/components/common/AppButton/AppButton.tsx:140](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L140). Đoạn trích dòng 140–141:

```tsx
  const isInteractiveDisabled = disabled || loading;
  const isIconOnly = !title && (!!leftIcon || !!rightIcon);
```

Mở [app/src/components/common/AppButton/AppButton.tsx:203](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L203). Đoạn trích dòng 203–207:

```tsx
      <TouchableOpacity
        accessibilityRole="button"
        accessibilityLabel={title}
        accessibilityState={{ disabled: isInteractiveDisabled, busy: loading }}
        activeOpacity={0.80}
```

Mở [app/src/components/common/AppButton/AppButton.tsx:222](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L222). Đoạn trích dòng 222–227:

```tsx
        disabled={isInteractiveDisabled}
        onPress={handlePress}
        {...props}
      >
        {loading ? (
          <ActivityIndicator color={textColor} size="small" />
```

**Nếu thầy hỏi xoáy:**

- **“Sao không chỉ dùng Button mặc định?”** — Nhóm cần đồng bộ theme, size, icon, loading, haptic và trạng thái truy cập trên nhiều màn; component chung tập trung các quy tắc đó.

**Giới hạn cần nói đúng:** Không giới thiệu mọi hành vi ở AppButton là cơ chế chống trùng giao dịch.

**Thứ tự show:** Bắt đầu với props ở đầu file; nhảy tới isInteractiveDisabled rồi TouchableOpacity.

<a id="q10"></a>

#### Q10. Tại sao tách styles.ts và dùng design token?

**Báo cáo:** [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Style được tách để phần render dễ đọc; token giúp các màn dùng chung khoảng cách, màu, chữ và bo góc. Khi thay bộ token hoặc theme, các component dùng chúng có thể cập nhật nhất quán.

**Luồng logic:**

1. constants cung cấp giá trị thiết kế.
2. styles.ts nhận theme và tạo StyleSheet.
3. Component chọn style theo props/trạng thái.
4. Screen tái sử dụng component và chỉ thêm style đặc thù.

**Giải thích để hiểu code:** Quy ước ưu tiên tách style không có nghĩa repo hiện hoàn toàn không có object style tạo động trong JSX. Ví dụ AppText vẫn có style font/color tính theo cấu hình; cần phân biệt nguyên tắc tổ chức với tuyên bố tuyệt đối về toàn bộ mã.

**Code để show:**

Mở [app/src/screens/EveSenseHome/styles.ts:1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/styles.ts#L1). Đoạn trích dòng 1–19:

```ts
import { StyleSheet } from 'react-native';
import { BorderRadius, ControlSize, Spacing, Typography } from '@/constants';
import type { ThemeColors } from '@/constants/colors';
import { readableAccentColor } from '@/utils';
import { mix, readableHue, withAlpha } from '@/screens/EveSenseShared';
import { screenRhythm } from '@/screens/EveSenseShared/screenRhythm';

/**
 * @param bottomClearance space kept free above the floating tab bar so the
 *   one-screen Home ends exactly at the nav (see `useTabBarIndicatorInsets`).
 */
export const createStyles = (theme: ThemeColors, bottomClearance: number, tileRadius: number = BorderRadius.md) => {
  const accent = readableAccentColor(theme);
  return StyleSheet.create({
    contentContainer: {
      ...screenRhythm,
      flexGrow: 1,
      paddingBottom: bottomClearance,
      gap: Spacing.base,
```

Mở [app/src/components/common/AppButton/styles.ts:1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/styles.ts#L1). Đoạn trích dòng 1–24:

```ts
import { readableAccentColor, readableOnColor } from '@/utils/colorContrast';
import { StyleSheet } from 'react-native';
import { Palette } from '@/constants/colors';
import { Spacing, RadiusPresets, RadiusPresetConfig, ControlSize } from '@/constants/theme';
import type { ThemeColors } from '@/constants/colors';
import type { AppButtonVariant, AppButtonSize } from './types';

/**
 * Solid status fills one step darker than the status colours, so the label stays
 * white and readable (the 500 shades only reach AA with black text).
 */
const SOLID_DANGER = Palette.rose[600];
const SOLID_SUCCESS = Palette.emerald[700];

export const createButtonStyles = (
  colors: ThemeColors,
  radius: RadiusPresetConfig = RadiusPresets.standard,
  isDark: boolean = false
) =>
  StyleSheet.create({
    base: {
      flexDirection: 'row',
      alignItems: 'center',
      justifyContent: 'center',
```

**Nếu thầy hỏi xoáy:**

- **“Mọi token đều nằm trong theme.ts à?”** — Không. theme.ts chứa nhiều token bố cục/chữ; bảng màu còn ở colors.ts, bề mặt ở liquid.ts/appleTheme.ts và hook tính theme đang dùng.

**Giới hạn cần nói đúng:** Không nói không có bất kỳ inline style hoặc hardcode nào nếu chưa audit toàn bộ repo.

**Thứ tự show:** Show import Spacing/Typography và StyleSheet.create, rồi chỉ nơi screen dùng createStyles.

<a id="q11"></a>

#### Q11. ScreenWrapper và AppScreenLayout khác nhau thế nào?

**Báo cáo:** [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> ScreenWrapper xử lý nền, SafeArea, cuộn và bàn phím. AppScreenLayout ghép khung đó với AppHeader, nội dung và footer để các màn dùng chung bố cục.

**Luồng logic:**

1. Screen truyền header, children và lựa chọn cuộn cho AppScreenLayout.
2. AppScreenLayout lấy theme và dựng ScreenWrapper.
3. ScreenWrapper áp dụng SafeAreaView và KeyboardAvoidingView.
4. Nội dung được đặt vào nhánh cuộn hoặc View tĩnh.

**Giải thích để hiểu code:** Một màn dùng AppScreenLayout vẫn được bọc ScreenWrapper gián tiếp. edges và header nổi được cấu hình theo từng bố cục; không phải mọi màn luôn nhận cùng bốn cạnh SafeArea.

**Code để show:**

Mở [app/src/components/common/AppScreenLayout/AppScreenLayout.tsx:29](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppScreenLayout/AppScreenLayout.tsx#L29). Đoạn trích dòng 29–44:

```tsx
  const preferFloating = useAppStore(state => state.headerFloating);
  const floatingPill = !isGlassBar && preferFloating;
  return (
    <ScreenWrapper
      {...props}
      floatingHeader={isGlassBar || floatingPill}
      scrollable={scrollable}
      disableMeshBackground={surface === 'solid'}
      backgroundColor={surface === 'solid' ? colors.background : undefined}
      edges={bottomInset ? ['left', 'right', 'bottom'] : ['left', 'right']}
      contentContainerStyle={[styles.content, contentContainerStyle]}
      headerScrim={!isGlassBar}
      header={
        <AppHeader
          titleAlign="left"
          variant={isGlassBar ? 'standard' : 'floating-pill'}
```

Mở [app/src/components/common/ScreenWrapper/ScreenWrapper.tsx:127](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/ScreenWrapper/ScreenWrapper.tsx#L127). Đoạn trích dòng 127–145:

```tsx
  const wrappedWithKeyboard = disableKeyboardDismiss || scrollable ? (
    content
  ) : (
    <TouchableWithoutFeedback onPress={Keyboard.dismiss} accessible={false}>
      {content}
    </TouchableWithoutFeedback>
  );

  return (
    <View style={styles.outerContainer}>
      {shouldRenderMesh && <AppleMeshBackground variant={meshVariant || 'minimal'} />}
      <SafeAreaView
        edges={edges}
        style={[styles.container, createBackgroundStyle(resolvedBgColor).background, style]}
        {...props}
      >
        <KeyboardAvoidingView
          behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
          style={styles.keyboardAvoid}
```

**Nếu thầy hỏi xoáy:**

- **“Sao Settings không thấy tag ScreenWrapper?”** — Settings dùng AppScreenLayout; bên trong AppScreenLayout đã có ScreenWrapper.

**Giới hạn cần nói đúng:** Không khẳng định wrapper tự giải quyết mọi lỗi bàn phím trên mọi máy nếu chưa kiểm tra thực tế.

**Thứ tự show:** Đi từ Settings dòng render AppScreenLayout tới component đó, rồi tới ScreenWrapper.

<a id="q12"></a>

#### Q12. StorybookShowcase tự hoạt động ra sao? Có xuất hiện trong bản người dùng không?

**Báo cáo:** [tr. 27](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=28), [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31), [tr. 32](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=33), [tr. 59](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=60).

**Câu trả lời nói thẳng:**

> StorybookShowcase là catalog và vùng thử component trong app. Nó giữ state tìm kiếm, nhóm lọc và component đang chọn; preview cho đổi props để quan sát. Các route công cụ phát triển được đăng ký dưới điều kiện __DEV__.

**Luồng logic:**

1. Gõ tìm kiếm hoặc chọn nhóm.
2. useMemo lọc COMPONENTS_CATALOG.
3. Chọn component, lưu selectedComponentId.
4. Preview giữ state size/variant và render ví dụ.
5. Các route phát triển chỉ được thêm khi __DEV__ đúng.

**Giải thích để hiểu code:** Tên StorybookShowcase trong repo mô tả công cụ preview đang có; không cần tự khẳng định đã tích hợp đầy đủ nền tảng Storybook bên ngoài. Việc một file được import không đồng nghĩa route đó có mặt trong production.

**Code để show:**

Mở [app/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx:50](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx#L50). Đoạn trích dòng 50–72:

```tsx
  const [activeCategory, setActiveCategory] = useState<StoryCategory>('all');

  // Active Component in Dedicated Preview Stage (null = catalog list view)
  const [selectedComponentId, setSelectedComponentId] = useState<ComponentId | null>(null);

  // Filtered components based on search and category
  const filteredComponents = useMemo(() => {
    return COMPONENTS_CATALOG.filter((comp) => {
      // 1. Category check
      if (activeCategory !== 'all' && activeCategory !== 'parity' && activeCategory !== 'motion') {
        if (comp.category !== activeCategory) return false;
      }

      // 2. Search query check
      if (!activeSearchQuery.trim()) return true;
      const q = activeSearchQuery.toLowerCase().trim();
      const matchName = comp.name.toLowerCase().includes(q);
      const matchDesc = comp.description.toLowerCase().includes(q);
      const matchTags = comp.tags.some((tag) => tag.toLowerCase().includes(q));

      return matchName || matchDesc || matchTags;
    });
  }, [activeCategory, activeSearchQuery]);
```

Mở [app/src/screens/Details/components/StorybookShowcase/components/ComponentPreviewStage/ComponentPreviewStage.tsx:69](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/components/ComponentPreviewStage/ComponentPreviewStage.tsx#L69). Đoạn trích dòng 69–74:

```tsx
  // Interactive Props States
  const [controlSize, setControlSize] = useState<ControlSizeKey>('md');
  const [buttonVariant, setButtonVariant] = useState<
    'primary' | 'secondary' | 'outline' | 'tonal' | 'glass' | 'danger' | 'success'
  >('primary');
  const [cardVariant, setCardVariant] = useState<'elevated' | 'outlined' | 'flat' | 'glass'>('elevated');
```

Mở [app/src/navigation/AppNavigator.tsx:43](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/navigation/AppNavigator.tsx#L43). Đoạn trích dòng 43–51:

```tsx
      <Stack.Screen name="AdvancedSettings" component={AdvancedSettingsScreen} />
      <Stack.Screen name="AppearanceSettings" component={AppearanceSettingsScreen} />
      {__DEV__ && (
        <Stack.Group>
          <Stack.Screen name="Splash" component={SplashScreen} />
          <Stack.Screen name="Home" component={HomeScreen} />
          <Stack.Screen name="Details" component={DetailsScreen} />
          <Stack.Screen name="LayoutLab" component={LayoutLabScreen} />
          <Stack.Screen name="Auth" component={AuthScreen} />
```

**Nếu thầy hỏi xoáy:**

- **“Em đổi variant thì có sửa code của component không?”** — Không. Preview đổi state props và render lại component; bản thân implementation component vẫn dùng chung.

**Giới hạn cần nói đúng:** Không coi preview đẹp là bằng chứng đã qua toàn bộ kiểm thử hoặc UAT.

**Thứ tự show:** Theo phụ lục A.6: mở công cụ trong bản dev, chọn một nút và thay hai trạng thái.

<a id="q13"></a>

#### Q13. Luồng đổi Light/Dark/System cụ thể thế nào?

**Báo cáo:** [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 31](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=32), [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Màn Giao diện gọi setThemeMode. Store cập nhật lựa chọn; useThemeMode kết hợp lựa chọn với màu hệ thống để tính isDark rồi tạo bảng màu. Component đọc hook và render theo theme mới.

**Luồng logic:**

1. Chọn system/light/dark trên AppSegmentedControl.
2. onChange gọi action setThemeMode.
3. Store cập nhật themeMode và persistence lưu cấu hình.
4. Nếu system, hook theo deviceScheme; nếu không, dùng lựa chọn trực tiếp.
5. Hook chọn Colors.dark/light, áp accent và bề mặt.

**Giải thích để hiểu code:** ThemeMode quyết định sáng/tối; ThemeStyle quyết định bề mặt. useMemo ghi nhớ theme theo isDark, accentColor và themeStyle; không phải chỉ thay một biến màu rồi tự sửa toàn bộ app ngoài hệ thống token.

**Code để show:**

Mở [app/src/screens/AppearanceSettings/AppearanceSettingsScreen.tsx:217](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/AppearanceSettings/AppearanceSettingsScreen.tsx#L217). Đoạn trích dòng 217–225:

```tsx
          <AppSegmentedControl<'system' | 'light' | 'dark'>
            value={mode}
            onChange={setThemeMode}
            {...segmentedLook}
            fullWidth
            options={(['system', 'light', 'dark'] as const).map(value => ({
              value,
              label: t(`evesense.appearance.modes.${value}`),
            }))}
```

Mở [app/src/hooks/useAppStore.ts:496](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L496). Đoạn trích dòng 496–501:

```ts
      themeMode: 'dark',
      setThemeMode: (mode: ThemeMode) => set({ themeMode: mode }),
      toggleTheme: () => {
        const current = get().themeMode;
        const next: ThemeMode = current === 'dark' ? 'light' : 'dark';
        set({ themeMode: next });
```

Mở [app/src/hooks/useThemeMode.ts:146](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThemeMode.ts#L146). Đoạn trích dòng 146–158:

```ts
  const isDark = themeMode === 'system' ? deviceScheme === 'dark' : themeMode === 'dark';

  const theme = useMemo<ThemeColors>(() => {
    const baseColors = isDark ? Colors.dark : Colors.light;
    const activeAccent = AccentPalettes[accentColor] || AccentPalettes.blue;
    const accentMode = isDark ? activeAccent.dark : activeAccent.light;

    const colors: ThemeColors = {
      ...baseColors,
      primary: accentMode.primary,
      primaryLight: accentMode.primaryLight,
      primaryDark: accentMode.primaryDark,
    };
```

**Nếu thầy hỏi xoáy:**

- **“Điện thoại đổi dark mode thì app có đổi không?”** — Có theo đường tính của hook khi themeMode là system; nếu người dùng chọn light/dark cố định thì app theo lựa chọn đó.

**Giới hạn cần nói đúng:** Không nói theme mặc định là system: mã hiện tại khởi tạo themeMode dark và themeStyle liquid; dữ liệu đã lưu có thể ghi đè.

**Thứ tự show:** Đổi mode trên app, mở action store rồi tới công thức isDark.

<a id="q14"></a>

#### Q14. Flat, Apple Glass và Liquid khác gì? Lỗi bóng Android sửa ở đâu?

**Báo cáo:** [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 31](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=32), [tr. 44](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=45).

**Câu trả lời nói thẳng:**

> Các kiểu dùng chung hệ thống token nhưng có cách dựng bề mặt khác. Hook nhận biết glass style để đổi nền và thẻ; Liquid có helper tạo viền, bóng và độ nổi. Ở helper Liquid, elevation được đặt bằng 0 và bóng được tạo bằng boxShadow.

**Luồng logic:**

1. Người dùng chọn kiểu bề mặt.
2. Store cập nhật themeStyle.
3. Hook tính bảng màu/bề mặt và cờ isLiquid/isGlassTheme.
4. Component/helper chọn nền, viền và shadow phù hợp.

**Giải thích để hiểu code:** Không coi Apple Glass và Liquid là cùng một enum; cả hai có thể cùng được nhận là glass nhưng vẫn có nhánh riêng. Không phải mọi nơi có hiệu ứng kính đều là blur native thật; cần chỉ đúng component có backdrop/blur nếu thầy hỏi sâu.

**Code để show:**

Mở [app/src/screens/AppearanceSettings/AppearanceSettingsScreen.tsx:230](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/AppearanceSettings/AppearanceSettingsScreen.tsx#L230). Đoạn trích dòng 230–242:

```tsx
          <AppSegmentedControl<'liquid' | 'apple-glass' | 'default'>
            value={themeStyle}
            onChange={setThemeStyle}
            {...segmentedLook}
            fullWidth
            options={[
              { value: 'liquid', label: t('evesense.settings.surfaceLiquid') },
              {
                value: 'apple-glass',
                label: t('evesense.settings.surfaceGlass'),
              },
              { value: 'default', label: t('evesense.settings.surfaceFlat') },
            ]}
```

Mở [app/src/hooks/useThemeMode.ts:160](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThemeMode.ts#L160). Đoạn trích dòng 160–176:

```ts
    if (isGlassStyle(themeStyle)) {
      return {
        ...colors,
        background: 'transparent',
        card: isDark ? 'rgba(24, 27, 38, 0.72)' : 'rgba(255, 255, 255, 0.72)',
        surface: isDark ? 'rgba(30, 35, 48, 0.65)' : 'rgba(255, 255, 255, 0.65)',
        surfaceSubtle: isDark ? 'rgba(255, 255, 255, 0.08)' : 'rgba(255, 255, 255, 0.45)',
        border: isDark ? 'rgba(255, 255, 255, 0.18)' : 'rgba(255, 255, 255, 0.82)',
        borderLight: isDark ? 'rgba(255, 255, 255, 0.12)' : 'rgba(255, 255, 255, 0.90)',
        borderStrong: isDark ? 'rgba(255, 255, 255, 0.28)' : 'rgba(226, 232, 240, 0.90)',
      };
    }

    return colors;
  }, [isDark, accentColor, themeStyle]);

  const isLiquid = themeStyle === 'liquid';
```

Mở [app/src/constants/liquid.ts:23](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/constants/liquid.ts#L23). Đoạn trích dòng 23–31:

```ts
  return {
    borderWidth: 0,
    borderColor: 'transparent',
    shadowColor: 'transparent',
    shadowOpacity: 0,
    elevation: 0,
    boxShadow: [
      { offsetX: 0, offsetY: 1, blurRadius: 0, color: glint, inset: true },
      { offsetX: 0, offsetY: 0, blurRadius: 0, spreadDistance: 1, color: rim, inset: true },
```

**Nếu thầy hỏi xoáy:**

- **“Lỗi elevation trong báo cáo chứng minh bằng đoạn nào?”** — Helper Liquid hiện tắt elevation và dùng boxShadow là điểm để giải thích cách dựng bề mặt; để khẳng định toàn bộ bản vá cần đối chiếu commit và các component liên quan.

**Giới hạn cần nói đúng:** Không nhận mọi dòng hiện tại là toàn bộ bản vá hay tự gán tác giả commit chỉ từ báo cáo.

**Thứ tự show:** Đổi default sang liquid, chỉ themeStyle và helper liquidSurface.

<a id="q15"></a>

#### Q15. Cỡ chữ, accessibility và trạng thái UI được xử lý thế nào?

**Báo cáo:** [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31), [tr. 43](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=44).

**Câu trả lời nói thẳng:**

> AppText dùng Typography và fontScale để tính cỡ chữ/lineHeight. AppButton cung cấp vai trò, nhãn và trạng thái disabled/busy. Các trạng thái cần có chữ hoặc thông báo phù hợp để người dùng hiểu.

**Luồng logic:**

1. Chọn biến thể chữ và cỡ chữ cấu hình.
2. AppText lấy fontSize nền và hệ số scale.
3. Tính lại lineHeight để phù hợp cỡ chữ.
4. Điều khiển công bố accessibilityState theo trạng thái thực.

**Giải thích để hiểu code:** Scale của app là một lớp tùy chỉnh, không tự chứng minh mọi font, mọi ngôn ngữ và mọi cỡ chữ hệ thống đều không cắt. Accessibility props cũng chưa thay thế kiểm tra screen reader và tương phản thực tế.

**Code để show:**

Mở [app/src/components/common/AppText/AppText.tsx:18](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppText/AppText.tsx#L18). Đoạn trích dòng 18–35:

```tsx
  // Every scale (standard included) settles the line height, so text never clips.
  const flattenedStyle = style ? (StyleSheet.flatten(style) as TextStyle | undefined) : undefined;
  const baseVariant = Typography[variant] || Typography.body;
  const baseFontSize = flattenedStyle?.fontSize ?? baseVariant.fontSize ?? 14;

  const scaleMultiplier =
    fontScale === 'small' ? 0.90 : fontScale === 'large' ? 1.15 : 1.0;

  const scaledFontSize =
    scaleMultiplier !== 1.0 ? Math.round(baseFontSize * scaleMultiplier) : baseFontSize;

  let autoLineHeight: number | undefined;
  if (flattenedStyle?.lineHeight) {
    autoLineHeight = Math.round(flattenedStyle.lineHeight * scaleMultiplier);
  } else if (baseVariant.lineHeight) {
    autoLineHeight = Math.round(baseVariant.lineHeight * scaleMultiplier);
  } else {
    autoLineHeight = Math.ceil(scaledFontSize * 1.3);
```

Mở [app/src/components/common/AppButton/AppButton.tsx:203](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L203). Đoạn trích dòng 203–207:

```tsx
      <TouchableOpacity
        accessibilityRole="button"
        accessibilityLabel={title}
        accessibilityState={{ disabled: isInteractiveDisabled, busy: loading }}
        activeOpacity={0.80}
```

**Nếu thầy hỏi xoáy:**

- **“Có thể chỉ dùng màu xanh/đỏ để báo trạng thái không?”** — Theo nguyên tắc trong báo cáo, trạng thái nên đi kèm chữ; màu chỉ là dấu hiệu bổ sung.

**Giới hạn cần nói đúng:** Không nói toàn bộ ứng dụng đạt một chuẩn accessibility chỉ từ một vài props hoặc một bản sửa màu nút.

**Thứ tự show:** Đổi fontScale nếu có sẵn màn cấu hình; cho thấy loading/disabled và nhãn nút trong mã.

### C. State, lưu trữ và điều hướng

<a id="q16"></a>

#### Q16. Khi nào dùng useState, khi nào dùng useAppStore?

**Báo cáo:** [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Dữ liệu dùng chung giữa các màn như theme, ngôn ngữ, tác vụ và kết nối đặt trong useAppStore. Trạng thái tạm của một màn như từ khóa tìm kiếm hay sheet đang mở dùng useState cục bộ.

**Luồng logic:**

1. Màn lấy trường cần dùng từ store.
2. Thao tác thay cấu hình gọi action của store.
3. Mở/đóng sheet hoặc gõ tìm kiếm cập nhật local state.
4. Unmount màn có thể làm mất local state, còn phần persist được khôi phục khi mở app.

**Giải thích để hiểu code:** State phản ánh dữ liệu cần render. useRef phù hợp giá trị cần giữ giữa các render nhưng không cần tự kích hoạt render, như cờ đang gửi hoặc callback mới nhất. Queue/history có service riêng vì đó là dữ liệu miền, không phải store cấu hình bị phân mảnh.

**Code để show:**

Mở [app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx:61](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L61). Đoạn trích dòng 61–72:

```tsx
  const language = useAppStore(state => state.language);
  const routingMode = useAppStore(state => state.routingMode);
  const connections = useAppStore(state => state.connections);
  const accountEmail = useAppStore(state => state.gatewayAccount?.user.email);
  const hydration = useAppStore(state => state.storeHydrationStatus);
  const disabled = hydration !== 'ready';
  const styles = useMemo(() => createStyles(theme), [theme]);

  const [searching, setSearching] = useState(false);
  const [query, setQuery] = useState('');
  const [securityOpen, setSecurityOpen] = useState(false);
  const [backupOpen, setBackupOpen] = useState(false);
```

**Nếu thầy hỏi xoáy:**

- **“Sao không đưa mọi thứ vào global store?”** — State tạm chỉ cần ở một màn thì để cục bộ giúp giảm liên kết giữa màn và tránh lưu những trạng thái UI không cần thiết.

**Giới hạn cần nói đúng:** Không nói state cục bộ luôn được lưu sau khi đóng app. Muốn giữ bản nháp phải qua cơ chế lưu draft.

**Thứ tự show:** Chỉ ngay năm selector và bốn useState của Settings.

<a id="q17"></a>

#### Q17. Zustand persist, partialize và migrate có nhiệm vụ gì?

**Báo cáo:** [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Zustand quản lý state; persist nối với lưu trữ bền; partialize chọn phần cần lưu; migrate/merge xử lý dữ liệu cũ để đưa về cấu trúc hiện tại. Vì vậy không phải toàn bộ state trong bộ nhớ đều được ghi nguyên vẹn.

**Luồng logic:**

1. Action cập nhật store.
2. persist lấy snapshot đã chọn qua partialize.
3. createJSONStorage ghi/đọc JSON qua AsyncStorage.
4. Lần mở sau, dữ liệu lưu được kiểm tra phiên bản và khôi phục.

**Giải thích để hiểu code:** AsyncStorage là lưu trữ key-value, không tự trở thành kho bí mật. Các trường runtime như trạng thái hydration và thông tin phiên có quy tắc riêng. Mã hiện version 3, nên khi hỏi version hãy chỉ cấu hình thực thay vì suy từ tên khóa.

**Code để show:**

Mở [app/src/hooks/useAppStore.ts:700](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L700). Đoạn trích dòng 700–709:

```ts
    {
      name: '@app/unified_store',
      version: 3,
      storage: createJSONStorage(() => AsyncStorage),
      migrate: (persistedState, version) => {
        if (version > 3) throw new QuickTaskError('storageUnavailable');
        const state = persistedState as Partial<AppStoreState>;
        if (!state || typeof state !== 'object' || Array.isArray(state)) return state;
        const connections = parseStoredConnections(state.connections);
        const removed = new Set<string>();
```

Mở [app/src/hooks/useAppStore.ts:756](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L756). Đoạn trích dòng 756–769:

```ts
      partialize: (state) => ({
        routingMode: state.routingMode,
        cloudRouterEnabled: state.cloudRouterEnabled,
        quickTasks: state.quickTasks,
        evidenceArchiveEntries: state.evidenceArchiveEntries,
        connections: [...state.connections, ...state.parkedConnections],
        accountConnectionChanges: state.accountConnectionChanges,
        voiceSettings: state.voiceSettings,
        gestureSettings: state.gestureSettings,
        assistantMessages: state.assistantMessages,
        themeMode: state.themeMode,
        themeStyle: state.themeStyle,
        surfaceRevision: state.surfaceRevision,
        headerFloating: state.headerFloating,
```

**Nếu thầy hỏi xoáy:**

- **“Mọi tài khoản/token đều được persist chứ?”** — Không suy từ việc có store. Cần xem partialize và lớp lưu bí mật/phiên; bản backup cũng có allowlist riêng.

**Giới hạn cần nói đúng:** Không nói persistence không bao giờ thất bại: lỗi đọc/ghi được xử lý và có thể ngăn thao tác cấu hình.

**Thứ tự show:** Mở name/version/storage, sau đó partialize; chỉ hai trường theme và quickTasks làm ví dụ.

<a id="q18"></a>

#### Q18. Hydration là gì? Vì sao phải khóa điều khiển lúc mở app?

**Báo cáo:** [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Hydration là quá trình nạp state đã lưu vào store đang chạy. Màn dùng loading/ready/error để biết dữ liệu đã sẵn sàng chưa. Một số điều khiển bị khóa trước ready; nếu lỗi đọc, giao diện có nút thử nạp lại.

**Luồng logic:**

1. Ứng dụng bắt đầu với storeHydrationStatus loading.
2. persist đọc dữ liệu đã lưu.
3. Callback đặt error hoặc ready.
4. Màn tính disabled và truyền vào những điều khiển liên quan.
5. Nếu lỗi, người dùng gọi persist.rehydrate từ nút thử lại.

**Giải thích để hiểu code:** Khóa ở đây là khóa các điều khiển có nhận disabled, không phải toàn bộ màn. Mục tiêu là tránh thay cấu hình khi dữ liệu cũ chưa nạp xong hoặc việc đọc đang lỗi.

**Code để show:**

Mở [app/src/hooks/useAppStore.ts:798](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L798). Đoạn trích dòng 798–802:

```ts
      onRehydrateStorage: () => {
        if (getStore()) setStore({ storeHydrationStatus: 'loading' });
        return (state, error) => {
          // Ephemeral hydration status must not overwrite storage after a read error.
          setStore({ storeHydrationStatus: error ? 'error' : 'ready' });
```

Mở [app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx:61](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L61). Đoạn trích dòng 61–67:

```tsx
  const language = useAppStore(state => state.language);
  const routingMode = useAppStore(state => state.routingMode);
  const connections = useAppStore(state => state.connections);
  const accountEmail = useAppStore(state => state.gatewayAccount?.user.email);
  const hydration = useAppStore(state => state.storeHydrationStatus);
  const disabled = hydration !== 'ready';
  const styles = useMemo(() => createStyles(theme), [theme]);
```

Mở [app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx:179](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L179). Đoạn trích dòng 179–186:

```tsx
      {hydration === 'error' && (
        <AppCard surface="theme" shadow="none" gap="md">
          <AppText accessibilityRole="alert">{t('evesense.loadError')}</AppText>
          <AppButton
            title={t('evesense.retryLoad')}
            borderRadius={BorderRadius.pill}
            onPress={() => useAppStore.persist.rehydrate()}
          />
```

Mở [app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx:320](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L320). Đoạn trích dòng 320–325:

```tsx
          <AppSegmentedControl<'vi' | 'en'>
            value={language}
            onChange={value => useAppStore.getState().setLanguage(value)}
            {...segmentedLook}
            disabled={disabled}
            fullWidth
```

**Nếu thầy hỏi xoáy:**

- **“Nút thử lại chạy gì?”** — Gọi useAppStore.persist.rehydrate để thực hiện lại đường nạp dữ liệu persist.

**Giới hạn cần nói đúng:** Không nói mọi nút đều bị khóa: navigation và các hàng không nhận disabled có hành vi riêng.

**Thứ tự show:** Dùng Settings vì có cả trạng thái, cách khóa và nút retry trong cùng file.

<a id="q19"></a>

#### Q19. Tại sao có năm selector? Có đảm bảo Settings chỉ render khi năm trường đổi không?

**Báo cáo:** [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Mỗi selector lấy một giá trị quan tâm từ cùng một store và giúp giới hạn cập nhật do subscription đó. Nhưng Settings còn dùng useThemeMode, và hook này hiện đọc toàn store, nên em không khẳng định màn chỉ render khi năm trường này đổi.

**Luồng logic:**

1. Mỗi useAppStore(selector) đăng ký kết quả được chọn.
2. Store cập nhật; subscription so sánh kết quả selector.
3. Kết quả khác có thể kích hoạt render.
4. Props, local state và các hook khác vẫn có thể khiến component render.

**Giải thích để hiểu code:** Trong mã hiện tại, useThemeMode destructure từ useAppStore() không selector. Đây là giới hạn thực của ví dụ tối ưu, cần nói đúng khi thầy mở sâu vào hook. Selector trả object/array còn phụ thuộc reference và cách so sánh.

**Code để show:**

Mở [app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx:61](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L61). Đoạn trích dòng 61–67:

```tsx
  const language = useAppStore(state => state.language);
  const routingMode = useAppStore(state => state.routingMode);
  const connections = useAppStore(state => state.connections);
  const accountEmail = useAppStore(state => state.gatewayAccount?.user.email);
  const hydration = useAppStore(state => state.storeHydrationStatus);
  const disabled = hydration !== 'ready';
  const styles = useMemo(() => createStyles(theme), [theme]);
```

Mở [app/src/hooks/useThemeMode.ts:137](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThemeMode.ts#L137). Đoạn trích dòng 137–146:

```ts
    fontScale,
    setFontScale,
    reduceMotion,
    setReduceMotion,
    hapticsEnabled,
    setHapticsEnabled,
    resetThemeSettings,
  } = useAppStore();

  const isDark = themeMode === 'system' ? deviceScheme === 'dark' : themeMode === 'dark';
```

**Nếu thầy hỏi xoáy:**

- **“Vậy selector ở màn vô ích à?”** — Không. Nó thể hiện phạm vi dữ liệu màn cần và có tác dụng ở subscription tương ứng; chỉ chưa đủ để kết luận render của toàn màn đã được cô lập hoàn toàn.

**Giới hạn cần nói đúng:** Không tự sửa core hook trong buổi ôn; đây là giải thích hiện trạng và hướng có thể cải thiện sau khi được phê duyệt.

**Thứ tự show:** Show selector trước; chủ động chỉ useThemeMode dòng 144 nếu bị hỏi về tính tuyệt đối.

<a id="q20"></a>

#### Q20. Đổi ngôn ngữ chạy qua những bước nào?

**Báo cáo:** [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Màn gọi setLanguage trong store. Action đổi ngôn ngữ i18n và cập nhật trường language; cấu hình này được persist. UI lấy chuỗi bằng khóa dịch qua useTranslation.

**Luồng logic:**

1. Chọn vi hoặc en.
2. onChange gọi useAppStore.getState().setLanguage.
3. Action gọi changeLanguage rồi set language.
4. Các nơi dùng bản dịch cập nhật; language được chọn lưu trong partialize.
5. Khi hydrate xong, ngôn ngữ đã lưu được áp dụng lại.

**Giải thích để hiểu code:** getState dùng để gọi action từ event handler, không tạo subscription render như hook selector. Nút, tiêu đề và thông báo dùng khóa dịch; không suy ra mọi nội dung AI hoặc nội dung người dùng đều được dịch.

**Code để show:**

Mở [app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx:320](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L320). Đoạn trích dòng 320–325:

```tsx
          <AppSegmentedControl<'vi' | 'en'>
            value={language}
            onChange={value => useAppStore.getState().setLanguage(value)}
            {...segmentedLook}
            disabled={disabled}
            fullWidth
```

Mở [app/src/hooks/useAppStore.ts:606](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L606). Đoạn trích dòng 606–610:

```ts
      language: 'vi',
      setLanguage: (lang: Language) => {
        changeLanguage(lang);
        set({ language: lang });
      },
```

Mở [app/src/hooks/useAppStore.ts:810](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L810). Đoạn trích dòng 810–811:

```ts
          if (state?.language) changeLanguage(state.language);
        };
```

**Nếu thầy hỏi xoáy:**

- **“Sao không tự ghi AsyncStorage trong nút đổi ngôn ngữ?”** — Action và persist đã quản lý cấu hình chung; tự ghi thêm ở màn sẽ làm luồng lưu và đồng bộ khó theo dõi.

**Giới hạn cần nói đúng:** Không khẳng định các thao tác đổi i18n và ghi storage là một giao dịch nguyên tử.

**Thứ tự show:** Đổi ngôn ngữ trên Settings; chỉ handler, action và callback hydrate.

<a id="q21"></a>

#### Q21. Bốn tab, stack và bottom sheet khác nhau thế nào trong app?

**Báo cáo:** [tr. 32](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=33), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39), [tr. 59](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=60).

**Câu trả lời nói thẳng:**

> MainTabs có Ghi nhận, Hoạt động, Thư viện mẫu và Cài đặt. AppNavigator mở các màn phụ theo stack. Trò chuyện ghi nhận được mở bằng sheet trong màn để giữ ngữ cảnh tác vụ.

**Luồng logic:**

1. AppNavigator đăng ký MainTabs và các route phụ.
2. MainTabs mặc định mở EveSenseHome.
3. navigate chuyển tới màn phụ như AppearanceSettings hoặc QuickTaskEditor.
4. State của Home điều khiển sheet ghi nhận.
5. Route dev được đăng ký có điều kiện __DEV__.

**Giải thích để hiểu code:** Sheet là cách hiển thị UI, không tự là một Tab.Screen hay Stack.Screen. Route type mô tả tham số navigation; local state mô tả sheet đang mở và dữ liệu tác vụ hiện tại.

**Code để show:**

Mở [app/src/navigation/MainTabs.tsx:78](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/navigation/MainTabs.tsx#L78). Đoạn trích dòng 78–94:

```tsx
export function MainTabs() {
  const { reduceMotion } = useThemeMode();
  return (
    <Tab.Navigator
      initialRouteName="EveSenseHome"
      backBehavior="initialRoute"
      tabBar={renderTabBar}
      screenOptions={{
        headerShown: false,
        animation: reduceMotion ? 'none' : 'fade',
      }}
    >
      <Tab.Screen name="EveSenseHome" component={EveSenseHomeScreen} />
      <Tab.Screen name="Activity" component={ActivityScreen} />
      <Tab.Screen name="TemplateLibrary" component={TemplateLibraryScreen} />
      <Tab.Screen name="EveSenseSettings" component={EveSenseSettingsScreen} />
    </Tab.Navigator>
```

Mở [app/src/navigation/AppNavigator.tsx:33](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/navigation/AppNavigator.tsx#L33). Đoạn trích dòng 33–50:

```tsx
      <Stack.Screen name="MainTabs" component={MainTabs} />
      <Stack.Screen name="GoogleAccount" component={GoogleAccountScreen} />
      <Stack.Screen name="GatewayAuth" component={GatewayAuthScreen} />
      <Stack.Screen name="GatewayDeviceAdmin" component={GatewayDeviceAdminScreen} />
      <Stack.Screen name="TemplateDetails" component={TemplateDetailsScreen} />
      <Stack.Screen name="QuickTaskEditor" component={QuickTaskEditorScreen} />
      <Stack.Screen
        name="GestureVoiceSettings"
        component={GestureVoiceSettingsScreen}
      />
      <Stack.Screen name="AdvancedSettings" component={AdvancedSettingsScreen} />
      <Stack.Screen name="AppearanceSettings" component={AppearanceSettingsScreen} />
      {__DEV__ && (
        <Stack.Group>
          <Stack.Screen name="Splash" component={SplashScreen} />
          <Stack.Screen name="Home" component={HomeScreen} />
          <Stack.Screen name="Details" component={DetailsScreen} />
          <Stack.Screen name="LayoutLab" component={LayoutLabScreen} />
```

**Nếu thầy hỏi xoáy:**

- **“Sao không tạo một tab Chat riêng?”** — Thiết kế báo cáo dùng chat làm giao diện soạn một lần ghi nhận và xem lại trong ngữ cảnh, nên mở sheet từ tác vụ là lựa chọn hiện tại.

**Giới hạn cần nói đúng:** Không nói mọi sheet đều được React Navigation quản lý; phải xem component và state gọi nó.

**Thứ tự show:** Chỉ bốn Tab.Screen, một Stack.Screen và lời gọi MultimodalDialogueSheet trong Home.

<a id="q22"></a>

#### Q22. Mẫu tác vụ khác tác vụ nhanh thế nào? Tạo xong được lưu ở đâu?

**Báo cáo:** [tr. 11](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=12), [tr. 12](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=13), [tr. 13](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=14), [tr. 33](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=34).

**Câu trả lời nói thẳng:**

> Mẫu là cấu hình gợi ý để tạo tác vụ; tác vụ nhanh là bản người dùng đã cài tên, cách thu nhận và nơi gửi. Trình soạn kiểm tra dữ liệu rồi gọi saveQuickTask; store tạo mới hoặc cập nhật theo id.

**Luồng logic:**

1. Chọn mẫu ở TemplateLibrary.
2. Mở màn chi tiết/trình soạn để chỉnh cấu hình.
3. Nếu người dùng dán webhook, có thể tạo kết nối cho tác vụ.
4. saveQuickTask kiểm tra template, dữ liệu và id.
5. Store cập nhật quickTasks, persistence lưu để dùng lần sau.

**Giải thích để hiểu code:** Không dùng id mẫu làm id duy nhất của mọi tác vụ người dùng. Mã tạo id task mới khi chưa có bản cũ và giữ createdAt/templateVersion thích hợp khi chỉnh sửa.

**Code để show:**

Mở [app/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx:168](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx#L168). Đoạn trích dòng 168–176:

```tsx
    try {
      // A pasted webhook becomes this task's own connection, so installing takes one step.
      const connectionId = url
        ? await useAppStore.getState().saveConnection({ name: parsed.data.name, provider: provider ?? 'make', webhookUrl: url })
        : parsed.data.connectionId;
      await useAppStore
        .getState()
        .saveQuickTask({ templateId, taskId, settings: { ...parsed.data, connectionId } });
      setCompleted(true);
```

Mở [app/src/hooks/useAppStore.ts:350](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L350). Đoạn trích dòng 350–370:

```ts
      saveQuickTask: input => mutateTasks(tasks => {
        const template = getEveSenseTemplate(input.templateId);
        const existing = input.taskId ? tasks.find(task => task.id === input.taskId) : undefined;
        if (!template || (input.taskId && (!existing || existing.templateId !== template.id))) {
          throw new QuickTaskError('notFound');
        }
        const now = new Date().toISOString();
        const parsed = quickTaskSchema.safeParse({
          ...input.settings,
          id: existing?.id ?? generateId('task'),
          templateId: template.id,
          templateVersion: existing?.templateVersion ?? template.version,
          createdAt: existing?.createdAt ?? now,
          updatedAt: now,
        });
        if (!parsed.success) throw new QuickTaskError('invalidSettings');
        return {
          tasks: existing
            ? tasks.map(task => task.id === existing.id ? parsed.data : task)
            : [...tasks, parsed.data],
          result: parsed.data.id,
```

**Nếu thầy hỏi xoáy:**

- **“Vì sao cần schema trong khi đã có TypeScript?”** — Form và dữ liệu lưu có thể không hợp lệ ở runtime; safeParse kiểm tra trước khi nhận thành tác vụ.

**Giới hạn cần nói đúng:** Không khẳng định mọi blueprint trong catalog đều đã chạy với dịch vụ thật chỉ vì cài được một mẫu.

**Thứ tự show:** Chọn một mẫu, đổi tên, chỉ saveQuickTask rồi quay về hàng tác vụ trên Home.

### D. Ghi nhận, gửi, offline và phản hồi

<a id="q23"></a>

#### Q23. Chụp ảnh và xin quyền thực hiện ở đâu? Người dùng từ chối thì sao?

**Báo cáo:** [tr. 7](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=8), [tr. 8](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=9), [tr. 17](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=18), [tr. 18](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=19), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39).

**Câu trả lời nói thẳng:**

> UI gọi hook thu nhận; service nativeMedia xin quyền Android rồi gọi image picker. Nếu người dùng từ chối, service báo lỗi để UI hiển thị và giữ luồng bản nháp thay vì coi như đã chụp.

**Luồng logic:**

1. Chọn camera hoặc ảnh.
2. Với camera, kiểm tra và yêu cầu quyền cần thiết.
3. Kiểm tra thao tác còn thuộc bản nháp hiện tại.
4. Gọi launchCamera hoặc launchImageLibrary.
5. Hủy thì kết thúc thao tác; lỗi được trả về cho UI.

**Giải thích để hiểu code:** Ảnh thu nhận dùng includeBase64 và giới hạn kích thước ở picker; trước khi gửi còn có nhánh nén WebP khi thực hiện được. Không đồng nhất ảnh dùng gửi nhanh với tài nguyên gốc đính kèm.

**Code để show:**

Mở [app/src/services/evesense/nativeMedia.ts:12](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/nativeMedia.ts#L12). Đoạn trích dòng 12–22:

```ts
export async function requestCapturePermission(kind: 'camera' | 'microphone') {
  if (Platform.OS !== 'android') return; // iOS native modules request their own permissions.
  const permission =
    kind === 'camera'
      ? PermissionsAndroid.PERMISSIONS.CAMERA
      : PermissionsAndroid.PERMISSIONS.RECORD_AUDIO;
  if (await PermissionsAndroid.check(permission)) return;
  const result = await PermissionsAndroid.request(permission);
  if (result !== PermissionsAndroid.RESULTS.GRANTED)
    throw new Error(`${kind}Denied`);
}
```

Mở [app/src/services/evesense/nativeMedia.ts:39](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/nativeMedia.ts#L39). Đoạn trích dòng 39–59:

```ts
export async function pickNativeImage(
  source: 'camera' | 'photos',
  isCurrent: () => boolean,
) {
  const picker: typeof import('react-native-image-picker') = require('react-native-image-picker');
  if (source === 'camera') await requestCapturePermission('camera');
  if (!isCurrent()) return;
  const options = {
    mediaType: 'photo' as const,
    includeBase64: true,
    maxWidth: 1600,
    maxHeight: 1600,
    quality: 0.7 as const,
    selectionLimit: 1,
    conversionQuality: 0.75,
    assetRepresentationMode: 'compatible' as const,
  };
  const response = await (source === 'camera'
    ? picker.launchCamera({ ...options, saveToPhotos: false })
    : picker.launchImageLibrary(options));
  if (response.didCancel) return;
```

Mở [app/src/services/evesense/dispatcher.ts:425](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L425). Đoạn trích dòng 425–431:

```ts
    // SRS FR-CAP-05: re-encode the photo as WebP (< 300 KB) for upload when possible.
    const webp = image ? await compressImageToWebp(image.base64) : undefined;
    const upload = image
      ? webp
        ? { base64: webp.base64, mimeType: 'image/webp', bytes: webp.bytes, sha256: webp.sha256, oversize: webp.oversize }
        : { base64: image.base64, mimeType: image.mimeType as string }
      : undefined;
```

**Nếu thầy hỏi xoáy:**

- **“Đã có quyền trong Manifest là chụp luôn được à?”** — Không. Khai báo quyền khác với việc người dùng cấp quyền runtime; còn cần kiểm tra khả năng và lỗi của native module.

**Giới hạn cần nói đúng:** Nén WebP có fallback; không cam kết mọi ảnh luôn dưới 300 KB chỉ từ comment yêu cầu.

**Thứ tự show:** Show requestCapturePermission, đường gọi picker, rồi nhánh nén trong dispatcher.

<a id="q24"></a>

#### Q24. Ghi âm có những trạng thái nào? Đóng màn khi đang xin quyền xử lý sao?

**Báo cáo:** [tr. 8](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=9), [tr. 24](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=25), [tr. 25](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=26), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27).

**Câu trả lời nói thẳng:**

> Recording session quản lý idle, starting, recording, stopping và disposed. Nó tuần tự hóa thao tác và kiểm tra disposed sau những bước bất đồng bộ để bản nháp đã đóng không tiếp tục bắt đầu ghi âm ngoài ý muốn.

**Luồng logic:**

1. UI yêu cầu start.
2. Session chặn thao tác xung đột và chuyển starting.
3. Xin quyền; nếu đã dispose thì hủy.
4. Bắt đầu ghi, nhận progress và chuyển recording.
5. Stop đọc tệp để chuyển quyền sở hữu sang draft; dispose dọn tài nguyên.

**Giải thích để hiểu code:** useRef giữ phiên recorder và generation giúp tránh kết quả muộn gắn vào bản nháp mới. Speech-to-text và ghi tệp âm thanh là hai khả năng khác nhau; có quyền micro chưa chứng minh có gói nhận dạng ngoại tuyến.

**Code để show:**

Mở [app/src/services/evesense/recordingSession.ts:3](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/recordingSession.ts#L3). Đoạn trích dòng 3–19:

```ts
export type RecordingPhase =
  | 'idle'
  | 'starting'
  | 'recording'
  | 'stopping'
  | 'disposed';
export interface RecordingProgress {
  durationMs: number;
  metering?: number;
}
export interface RecordingPort {
  requestPermission(): Promise<void>;
  start(onProgress: (value: RecordingProgress) => void): Promise<string>;
  stop(): Promise<string>;
  read(path: string, durationMs: number): Promise<CapturedFile>;
  removeOwned(path: string): Promise<void>;
  release(): Promise<void>;
```

Mở [app/src/services/evesense/recordingSession.ts:48](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/recordingSession.ts#L48). Đoạn trích dòng 48–60:

```ts
    start(): Promise<void> {
      if (disposed) return Promise.reject(new Error('captureCancelled'));
      if (startOperation) return startOperation;
      if (phase === 'recording') return Promise.resolve();
      if (stopOperation) return Promise.reject(new Error('captureBusy'));
      progress = { durationMs: 0 };
      publish('starting');
      startOperation = serialize(async () => {
        try {
          await port.requestPermission();
          if (disposed) throw new Error('captureCancelled');
          activePath = await port.start(value => {
            if (disposed || phase !== 'recording') return;
```

Mở [app/src/services/evesense/recordingSession.ts:87](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/recordingSession.ts#L87). Đoạn trích dòng 87–101:

```ts
        try {
          const stoppedPath = await port.stop();
          // The port must return the same private file it was asked to record.
          if (stoppedPath !== path) throw new Error('invalidRecordingPath');
          if (disposed) throw new Error('captureCancelled');
          const file = await port.read(path, progress.durationMs);
          if (disposed) throw new Error('captureCancelled');
          activePath = undefined; // Ownership transfers to the caller's draft.
          return file;
        } catch (error) {
          await port.removeOwned(path);
          activePath = undefined;
          throw error;
        } finally {
          publish('idle');
```

**Nếu thầy hỏi xoáy:**

- **“Bấm start liên tục có tạo nhiều recorder không?”** — Session trả lại startOperation đang có và chặn các trạng thái xung đột; UI còn quản lý quyền dùng micro.

**Giới hạn cần nói đúng:** Không nói nhận dạng giọng nói luôn offline hoặc hỗ trợ mọi thiết bị/ngôn ngữ.

**Thứ tự show:** Show state union, các guard của start và dispose; giải thích trình tự trước khi nói tới thư viện.

<a id="q25"></a>

#### Q25. Bản nháp có giữ nguyên sau khi đóng không? Nháp khác outbox thế nào?

**Báo cáo:** [tr. 24](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=25), [tr. 25](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=26), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Draft phục vụ tiếp tục soạn; outbox phục vụ theo dõi dữ liệu đã xác nhận gửi hoặc hẹn gửi. Dự án có service lưu draft riêng. Tuy nhiên ảnh quá lớn không được giữ trong draft, nên không cam kết mọi bản nháp luôn nguyên vẹn mọi tài nguyên.

**Luồng logic:**

1. Soạn nội dung trong sheet.
2. Người dùng chọn giữ bản nháp theo giao diện.
3. Service lưu dữ liệu draft theo id và updatedAt.
4. Khi mở lại, đọc dữ liệu để tiếp tục.
5. Sau khi xác nhận gửi, payload đi qua cơ chế outbox riêng.

**Giải thích để hiểu code:** captureDrafts hiện giới hạn 40 mục và chỉ giữ ảnh draft nếu base64 không quá MAX_IMAGE_CHARS. Cấu trúc SavedCapture cũng có phạm vi riêng, không tự chứng minh toàn bộ dữ liệu tệp/recording đều được lưu bằng cùng một service.

**Code để show:**

Mở [app/src/services/evesense/captureDrafts.ts:4](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L4). Đoạn trích dòng 4–7:

```ts
const KEY = '@evesense_capture_drafts_v1';
const MAX_ENTRIES = 40;
/** Larger photos are not kept: Android limits one stored row to about 2 MB. */
const MAX_IMAGE_CHARS = 1_200_000;
```

Mở [app/src/services/evesense/captureDrafts.ts:61](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L61). Đoạn trích dòng 61–72:

```ts
/** Local drafts and the text of recent captures. Not backed up, never sent by itself. */
export const captureDrafts = {
  list: read,
  save(entry: Omit<SavedCapture, 'updatedAt' | 'pinned'> & { pinned?: boolean }) {
    return write(entries => {
      const previous = entries.find(item => item.id === entry.id);
      const image = entry.status === 'draft' && entry.image && entry.image.base64.length <= MAX_IMAGE_CHARS ? entry.image : undefined;
      return [
        { ...entry, image, pinned: entry.pinned ?? previous?.pinned ?? false, updatedAt: new Date().toISOString() },
        ...entries.filter(item => item.id !== entry.id),
      ];
    });
```

**Nếu thầy hỏi xoáy:**

- **“Báo cáo nói giữ nguyên ảnh, vậy có ngoại lệ không?”** — Có. Đặc tả mô tả hành vi mong muốn; implementation lưu draft hiện có giới hạn kích thước ảnh. Cần kiểm tra tài nguyên cụ thể, không nói tuyệt đối.

**Giới hạn cần nói đúng:** Không đồng nhất draft với hàng đợi gửi hoặc coi lưu draft là bằng chứng đã lưu nghiệp vụ ở cloud.

**Thứ tự show:** Mở cấu trúc SavedCapture và điều kiện giữ ảnh trong save.

<a id="q26"></a>

#### Q26. App kiểm tra gì trước khi gửi? Nếu bản ghi rỗng thì sao?

**Báo cáo:** [tr. 7](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=8), [tr. 17](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=18), [tr. 18](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=19), [tr. 24](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=25).

**Câu trả lời nói thẳng:**

> App kiểm tra trường dữ liệu sai trước, rồi đầu vào bắt buộc theo mẫu, cuối cùng kiểm tra bản ghi có nội dung nào để gửi không. Nếu có vấn đề, UI hiển thị thông báo và dừng trước đường gửi.

**Luồng logic:**

1. handleConfirmTransmission kiểm tra tác vụ, cờ đang gửi và hydration.
2. captureProblem kiểm tra các trường có cấu trúc.
3. Kiểm tra đầu vào bắt buộc của mẫu.
4. Nếu không có chữ, ảnh, tệp hay nội dung trường thì báo emptyInput.
5. Hợp lệ mới dựng payload.

**Giải thích để hiểu code:** Validation này bảo vệ thao tác phía client và hướng dẫn người dùng; máy chủ/workflow vẫn cần kiểm tra dữ liệu nhận được. Một ghi nhận không có note vẫn có thể hợp lệ nếu có ảnh/tệp/trường phù hợp.

**Code để show:**

Mở [app/src/screens/EveSenseHome/captureSend.ts:86](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/captureSend.ts#L86). Đoạn trích dòng 86–102:

```ts
export function captureProblem(
  templateId: EveSenseTemplateId | undefined,
  capture: CaptureDraft,
): CaptureProblem | undefined {
  const invalid = capture.fields && captureFieldsError(capture.fields);
  if (invalid) return { key: 'evesense.chat.workflow.fixField', options: { field: invalid } };
  const missing = missingCaptureInput(templateId, capture);
  if (missing) return { key: `evesense.archive.required.${missing}` };
  if (
    !capture.note.trim() &&
    !capture.imageBase64 &&
    !capture.files?.length &&
    !hasCaptureFieldContent(capture.fields)
  ) {
    return { key: 'evesense.router.emptyInput' };
  }
  return undefined;
```

Mở [app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx:389](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L389). Đoạn trích dòng 389–399:

```tsx
  const handleConfirmTransmission = useCallback(
    async (capture: CaptureDraft, archiveOnly = false, keepOnDevice = false) => {
      if (!selectedTask || sendingRef.current || hydration !== 'ready') return;
      const problem = captureProblem(selectedTask.templateId, capture);
      if (problem) {
        setTransmissionFeedback({ type: 'error', message: t(problem.key, problem.options) });
        return;
      }
      sendingRef.current = true;
      setIsTransmitting(true);
      setTransmissionFeedback({ type: 'idle', message: '' });
```

**Nếu thầy hỏi xoáy:**

- **“Tại sao không chỉ kiểm tra note khác rỗng?”** — Vì ứng dụng đa phương thức: nội dung có thể nằm trong ảnh, tệp hoặc các trường dữ liệu.

**Giới hạn cần nói đúng:** Không nói mọi lỗi nghiệp vụ đều bị chặn ở client trước khi gửi.

**Thứ tự show:** Chỉ thứ tự các return trong captureProblem, rồi return ở handler khi problem tồn tại.

<a id="q27"></a>

#### Q27. Bấm Gửi nhiều lần có sao không? Vì sao vừa có state vừa có ref?

**Báo cáo:** [tr. 7](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=8), [tr. 19](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=20), [tr. 25](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=26).

**Câu trả lời nói thẳng:**

> Handler dùng sendingRef để chặn lần gọi đang xử lý; isTransmitting phục vụ render trạng thái. Ref thay đổi ngay mà không cần chờ một lần render, còn state giúp nút và thông báo cập nhật.

**Luồng logic:**

1. Guard chặn khi chưa có tác vụ, đang gửi hoặc store chưa ready.
2. Đặt sendingRef true và bật isTransmitting.
3. Kiểm tra, dựng payload và gửi.
4. finally hạ cờ để cho phép thao tác tiếp.
5. Một số kết quả phản hồi muộn còn được kiểm tra seq và event hiện tại.

**Giải thích để hiểu code:** Đây là chặn đồng thời trong một instance UI. Chống tác vụ trùng sau timeout/retry còn cần eventId và sự hỗ trợ từ nơi nhận. Không coi cờ boolean trong màn là giao dịch phân tán.

**Code để show:**

Mở [app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx:389](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L389). Đoạn trích dòng 389–400:

```tsx
  const handleConfirmTransmission = useCallback(
    async (capture: CaptureDraft, archiveOnly = false, keepOnDevice = false) => {
      if (!selectedTask || sendingRef.current || hydration !== 'ready') return;
      const problem = captureProblem(selectedTask.templateId, capture);
      if (problem) {
        setTransmissionFeedback({ type: 'error', message: t(problem.key, problem.options) });
        return;
      }
      sendingRef.current = true;
      setIsTransmitting(true);
      setTransmissionFeedback({ type: 'idle', message: '' });
      const seq = ++sendSeq.current;
```

Mở [app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx:470](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L470). Đoạn trích dòng 470–480:

```tsx
        sendingRef.current = false;
        setIsTransmitting(false);
      }
      if (!localTurn) return;
      const { note, result } = localTurn;
      // Dropped when the chat closed, another send started or a new capture began.
      const eventAtSend = captureEventId.current;
      const stillCurrent = () =>
        sendSeq.current === seq && sheetOpenRef.current && captureEventId.current === eventAtSend;
      const local = await generateLocalReply(note).catch(() => undefined);
      if (!stillCurrent()) return;
```

**Nếu thầy hỏi xoáy:**

- **“Chỉ setState loading là đủ chưa?”** — State có cập nhật theo vòng render; ref bổ sung guard đồng bộ cho handler. Hai giá trị phục vụ hai mục đích khác nhau.

**Giới hạn cần nói đúng:** Không khẳng định gửi đúng một lần tuyệt đối trong mọi điều kiện mạng từ guard UI.

**Thứ tự show:** Show guard, chỗ bật cờ và chỗ hạ cờ; giải thích thêm eventId nếu thầy hỏi trùng dữ liệu.

<a id="q28"></a>

#### Q28. Payload gửi những gì? Vì sao có eventId và data.fields?

**Báo cáo:** [tr. 7](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=8), [tr. 8](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=9), [tr. 24](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=25), [tr. 41](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=42).

**Câu trả lời nói thẳng:**

> Payload mang nội dung ghi nhận cùng mã sự kiện, chế độ xử lý, ý định và ngữ cảnh thao tác. Các giá trị trường được chuyển thành data.fields; không gửi nguyên object UI của trường.

**Luồng logic:**

1. Lấy CaptureDraft và cấu hình tác vụ.
2. resolveIntent suy ra ý định phù hợp.
3. Gắn eventId và thông tin trigger.
4. Chuyển trường từ dạng chỉnh sửa sang giá trị gửi.
5. Dispatcher chuẩn hóa tiếp nội dung và đóng gói theo kết nối.

**Giải thích để hiểu code:** eventId liên kết yêu cầu, phản hồi, hàng đợi và lịch sử. correctionOf có thể tham chiếu ghi nhận trước để workflow hiểu là sửa nội dung; bản thân app gắn cờ chưa chứng minh đích đã thực hiện cập nhật.

**Code để show:**

Mở [app/src/screens/EveSenseHome/captureSend.ts:55](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/captureSend.ts#L55). Đoạn trích dòng 55–73:

```ts
  const { fields, correction, ...content } = capture;
  const inferred = resolveIntent(routingMode, profile, capture.note);
  return {
    ...content,
    eventId,
    routingMode,
    inferredIntent: inferred.intent,
    confidenceScore: inferred.confidence,
    transcript: capture.note,
    triggerSource,
    sensorContext: { motion: sensorMotion(triggerSource), hapticFeedback },
    data: {
      profileId: profile,
      destination,
      ...(fields ? { fields: captureFieldValues(fields) } : null),
      ...(correction ? { correction: true, ...(correctionOf ? { correctionOf } : null) } : null),
      ...extra,
    },
  };
```

Mở [app/src/services/evesense/dispatcher.ts:252](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L252). Đoạn trích dòng 252–260:

```ts
  const connection = await resolveConnection(storedConnection);
  const routingMode = payload.routingMode ?? 'hybrid_auto';
  const transcript = payload.transcript?.trim() || payload.note?.trim() || '';
  const detection = resolveIntent(
    routingMode,
    payload.inferredIntent ?? 'auto',
    transcript,
  );
  const eventId = payload.eventId ?? generateId();
```

**Nếu thầy hỏi xoáy:**

- **“Tại sao không phát mã mới ở mọi lần retry?”** — Một lần retry vẫn là cùng sự kiện; giữ mã giúp liên kết phản hồi và cho nơi nhận nhận diện yêu cầu đã xử lý.

**Giới hạn cần nói đúng:** Không tự khẳng định mọi nơi nhận đều có chống trùng chỉ vì payload đã chứa eventId.

**Thứ tự show:** Mở buildCapturePayload rồi chỉ cách dispatcher giữ payload.eventId nếu đã có.

<a id="q29"></a>

#### Q29. Hai đường gửi khác Hybrid/Cloud/Trên thiết bị thế nào?

**Báo cáo:** [tr. 41](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=42), [tr. 42](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=43).

**Câu trả lời nói thẳng:**

> Trực tiếp và qua Gateway là hai đường kết nối mạng. Hybrid, Cloud và Trên thiết bị là chế độ định tuyến/xử lý. Vì vậy chọn Cloud không tự có nghĩa mọi bản ghi đều phải đi qua Gateway.

**Luồng logic:**

1. Người dùng/tác vụ xác định nơi nhận và chế độ xử lý.
2. Nhánh chỉ lưu trên máy kết thúc cục bộ theo cấu hình.
3. Nhánh mạng dùng kết nối webhook trực tiếp hoặc Gateway.
4. Gateway nhận tại /v1/tasks/dispatch rồi chuyển tiếp theo cấu hình server.
5. App nhận kết quả theo cùng cơ chế phân loại trạng thái.

**Giải thích để hiểu code:** NestJS Gateway và Auth Gateway nhẹ được báo cáo xem là hai cách triển khai đường Gateway. Khi show server/src, phải nói đang chỉ bản NestJS; không đồng nhất nó với toàn bộ dashboard hoặc mọi deployment.

**Code để show:**

Mở [app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx:424](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L424). Đoạn trích dòng 424–435:

```tsx
        duplicateAck.current = undefined;
        const result = saveLocally
          ? await dispatchWithArchive(undefined, selectedTask, { ...payload, routingMode: 'edge_local' },
              async () => ({ success: true, delivery: 'local', processingState: 'local', message: t('evesense.archive.localSaved') }))
          : await dispatchTrackedTask(keepOnDevice ? undefined : boundConnection, selectedTask, payload);
        const cloudReply = cloudReplyOf(result);
        // A question the workflow asks back is needed to finish the capture, so it always shows.
        const reply = feedbackOn || result.processingState === 'review_required' ? cloudReply : undefined;
        setTransmissionFeedback({
          type: result.success ? 'success' : 'error',
          message: deliveryMessage(result, reply, t('evesense.delivery.notRecorded')),
          processingState: result.processingState,
```

Mở [server/src/modules/dispatch/dispatch.controller.ts:15](https://github.com/Tunhoclaptrinh/EveSense-Gateway/blob/3e5e5a29de93d48c554c059b7d81182993ae1e8f/src/modules/dispatch/dispatch.controller.ts#L15). Đoạn trích dòng 15–29:

```ts
@Controller('v1/tasks')
export class DispatchController {
  constructor(
    private readonly dispatchService: DispatchService,
    private readonly devicesService: DevicesService,
  ) {}

  @Post('dispatch')
  @ApiOperation({ summary: 'Tiếp nhận sự kiện tác vụ đa phương thức và điều phối an toàn' })
  @ApiResponse({ status: 200, description: 'Xử lý và chuyển tiếp thành công' })
  public async dispatch(
    @Body() body: any,
    @Headers('authorization') authHeader?: string,
    @Headers('x-evesense-token') eveToken?: string,
    @Headers('x-evesense-device-id') deviceId?: string,
```

Mở [server/src/modules/forwarders/forwarders.service.ts:12](https://github.com/Tunhoclaptrinh/EveSense-Gateway/blob/3e5e5a29de93d48c554c059b7d81182993ae1e8f/src/modules/forwarders/forwarders.service.ts#L12). Đoạn trích dòng 12–20:

```ts
  public async forward(event: ForwardTaskEvent): Promise<ForwardResult> {
    // The destination comes only from server configuration: a client-chosen URL
    // would let any paired device reach hosts inside the Gateway's network (SSRF).
    const targetUrl =
      process.env.DEFAULT_FORWARD_WEBHOOK ||
      process.env.N8N_WEBHOOK_URL ||
      'http://n8n:5678/webhook/evesense-task';

    const providerType = this.detectProvider(targetUrl, event.provider);
```

**Nếu thầy hỏi xoáy:**

- **“Gateway có tự là AI không?”** — Không. Gateway là lớp tiếp nhận/quản lý/chuyển tiếp; AI có thể ở router trong app hoặc workflow bên ngoài theo cấu hình.

**Giới hạn cần nói đúng:** Không nhận phần xác thực/quyền của Hải An hay router AI của Tuấn Anh thành phần mình viết độc lập.

**Thứ tự show:** Vẽ hai đường bằng lời, sau đó mở handler client và endpoint Gateway.

<a id="q30"></a>

#### Q30. HTTP 200 có phải Hoàn tất? Phản hồi sai eventId thì sao?

**Báo cáo:** [tr. 19](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=20), [tr. 22](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=23), [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 42](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=43), [tr. 44](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=45).

**Câu trả lời nói thẳng:**

> HTTP thành công chứng minh request đã nhận được phản hồi ở tầng mạng. Hoàn tất nghiệp vụ cần phản hồi khớp eventId và có trạng thái SUCCESS hoặc COMPLETED. Thiếu xác nhận thì accepted; sai mã thì unknown.

**Luồng logic:**

1. Nhận HTTP thành công và đọc JSON nếu có.
2. Nếu có yêu cầu HITL hợp lệ, xử lý theo nhánh đó trước.
3. Phản hồi thường được classifyCloudResponse.
4. Sai eventId thành unknown; ERROR/FAILED thành remote_error; REVIEW_REQUIRED cần xem lại.
5. Khớp eventId và SUCCESS/COMPLETED mới thành completed.

**Giải thích để hiểu code:** Hàm classifier kiểm tra eventId trước status. REVIEW_REQUIRED không nhất thiết là yêu cầu confirm có callback; đó là hai hình thức cần phân biệt. Phản hồi không phải object vẫn được coi accepted ở classifier.

**Code để show:**

Mở [app/src/services/evesense/deliveryStatus.ts:1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/deliveryStatus.ts#L1). Đoạn trích dòng 1–12:

```ts
export type ProcessingState = 'accepted' | 'completed' | 'review_required' | 'remote_error' | 'unknown' | 'local' | 'queued';

/** HTTP delivery and a correlated business acknowledgement are separate facts. */
export function classifyCloudResponse(data: unknown, eventId: string): ProcessingState {
  if (!data || typeof data !== 'object') return 'accepted';
  const reply = data as Record<string, unknown>;
  if (reply.eventId !== undefined && reply.eventId !== eventId) return 'unknown';
  if (reply.status === 'REVIEW_REQUIRED') return 'review_required';
  if (reply.status === 'ERROR' || reply.status === 'FAILED') return 'remote_error';
  if (reply.eventId === eventId && (reply.status === 'SUCCESS' || reply.status === 'COMPLETED')) return 'completed';
  return 'accepted';
}
```

Mở [app/src/services/evesense/dispatcher.ts:613](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L613). Đoạn trích dòng 613–621:

```ts
      const processingState = classifyCloudResponse(responseData, eventId);
      if (processingState === 'review_required') {
        return {
          success: false,
          status: response.status,
          delivery: 'remote',
          data: responseData,
          processingState, remoteAttempted,
          message: errorText('reviewRequired'),
```

**Nếu thầy hỏi xoáy:**

- **“Make thật trả status SUCCESS mà sao chưa xong?”** — Theo báo cáo, bản ping thiếu eventId và aiReply. Với classifier hiện tại, thiếu eventId khớp thì chưa đủ điều kiện completed.

**Giới hạn cần nói đúng:** Không nói thiếu aiReply là điều kiện duy nhất cản completed: code hiện kiểm tra eventId và status. aiReply là nội dung phản hồi phục vụ trải nghiệm.

**Thứ tự show:** Đây là file ngắn nên show toàn bộ deliveryStatus.ts và chạy bằng lời ba ví dụ: thiếu mã, sai mã, đúng mã.

<a id="q31"></a>

#### Q31. Có phải luôn ghi outbox thành công rồi mới gửi? Nếu hàng đợi đầy thì sao?

**Báo cáo:** [tr. 19](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=20), [tr. 20](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=21).

**Câu trả lời nói thẳng:**

> Luồng bình thường cố lưu outbox trước request. Tuy nhiên mã hiện tại có ngoại lệ: nếu ghi outbox lỗi, dispatcher đánh dấu outboxWriteFailed rồi vẫn thử gửi. Chỗ này khác câu E2 ở trang 19 của báo cáo.

**Luồng logic:**

1. Chuẩn bị dữ liệu gửi và header.
2. Thử offlineQueue.enqueue với trạng thái syncing.
3. Thành công thì đánh dấu outboxed.
4. Ghi lỗi thì đặt outboxWriteFailed, không throw để dừng tại đây.
5. Nếu các kiểm tra còn lại cho phép, request HTTP vẫn được thực hiện.

**Giải thích để hiểu code:** Đây là khác biệt cụ thể giữa đặc tả và implementation, cần nói thẳng khi thầy mở code. Hàng đợi hiện giới hạn 50 mục; khi đầy, enqueue báo lỗi và không ghi đè bản cũ. Không bảo đảm không mất nội dung nếu storage hỏng hoặc outbox ghi thất bại.

**Code để show:**

Mở [app/src/services/evesense/dispatcher.ts:553](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L553). Đoạn trích dòng 553–561:

```ts
    // SRS FR-TXN-03: persist to the outbox before the request leaves the device.
    if (!keepQueued) {
      try {
        await offlineQueue.enqueue(task, queuedPayload, { ...outboxEntity(), fallbackOffline: true }, { status: 'syncing', connectionId: sentTo });
        outboxed = true;
      } catch {
        // Outbox full or unwritable: still send, but report honestly if this fails too.
        outboxWriteFailed = true;
      }
```

Mở [app/src/services/evesense/dispatcher.ts:569](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L569). Đoạn trích dòng 569–575:

```ts
    remoteAttempted = true;
    const response = await fetch(url, {
      method: 'POST',
      headers,
      body: fetchBody,
      signal: controller.signal,
    });
```

Mở [app/src/services/evesense/offlineQueue.ts:219](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/offlineQueue.ts#L219). Đoạn trích dòng 219–225:

```ts
    return serializeQueueWrite(async () => {
      const all = await readIndex();
      // Same event_id = same record (SRS FR-TXN-06): replace instead of duplicating.
      const existing = payload.eventId ? all.find(entry => entry.id === payload.eventId) : undefined;
      const queue = existing ? all.filter(entry => entry.id !== existing.id) : all;
      if (queue.length >= 50)
        throw new Error('Hàng đợi cục bộ đã đầy. Không ghi đè bản ghi cũ.');
```

**Nếu thầy hỏi xoáy:**

- **“Vậy báo cáo và code chưa khớp?”** — Đúng ở ngoại lệ này. Báo cáo nêu chính sách chặn gửi, còn mã hiện ưu tiên vẫn thử gửi và theo dõi lỗi outbox. Em trình bày theo mã thực, không khẳng định yêu cầu đó đã hoàn tất.

**Giới hạn cần nói đúng:** Không tự sửa code hoặc sửa báo cáo trong buổi ôn để che khác biệt. Không dùng câu luôn lưu chắc chắn trước mọi lần gửi.

**Thứ tự show:** Mở nguyên try/catch quanh enqueue; chỉ fetch ở phía dưới và E2 trang 19 để giải thích đầy đủ.

<a id="q32"></a>

#### Q32. Lỗi nào được retry? Đợi bao lâu và thử tối đa mấy lần?

**Báo cáo:** [tr. 9](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=10), [tr. 10](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=11), [tr. 19](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=20), [tr. 42](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=43).

**Câu trả lời nói thẳng:**

> Lỗi mạng/timeout, 408, 429 và lỗi server thuộc nhóm tạm được xét retry. Lịch chờ là 5 giây, 30 giây, 2 phút, 10 phút và 1 giờ; nếu Retry-After dài hơn thì tôn trọng giá trị đó. Sau tối đa năm lượt tự thử thì chờ người dùng.

**Luồng logic:**

1. Request lỗi được phân loại retryable.
2. Tính nextAttemptAt từ backoff và Retry-After.
3. Khi tới hạn, sender lấy mục trong queue.
4. Gửi lại giữ eventId và tăng autoAttempts.
5. Còn lượt thì hẹn tiếp; hết lượt/lỗi không được retry thì chuyển failed.

**Giải thích để hiểu code:** Năm lượt tự thử là các lượt sau lần gửi ban đầu, không nên gộp thành năm request tổng cộng. Mã resend còn xét remoteAttempted để tránh coi một lỗi chưa thực sự gọi mạng là lỗi mạng cần retry vô điều kiện.

**Code để show:**

Mở [app/src/services/evesense/dispatcher.ts:103](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L103). Đoạn trích dòng 103–116:

```ts
/** SRS FR-TXN-05: automatic retry delays (5 s, 30 s, 2 min, 10 min, 1 h), then manual. */
export const RETRY_BACKOFF_SECONDS = [5, 30, 120, 600, 3600] as const;
export const MAX_AUTO_ATTEMPTS = RETRY_BACKOFF_SECONDS.length;

/** Network errors (no status), 408, 429 and 5xx retry; other 4xx never auto-retry. */
export function isRetryableStatus(status?: number) {
  return status === undefined || status === 408 || status === 429 || status >= 500;
}

/** Next attempt time for the given 0-based attempt, honouring Retry-After. */
export function nextAttemptAt(attempt: number, retryAfterSeconds?: number, now = Date.now()) {
  const base = RETRY_BACKOFF_SECONDS[Math.min(attempt, RETRY_BACKOFF_SECONDS.length - 1)];
  const wait = Math.max(base, Number.isFinite(retryAfterSeconds) ? (retryAfterSeconds as number) : 0);
  return new Date(now + wait * 1000).toISOString();
```

Mở [app/src/services/evesense/queueSync.ts:128](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/queueSync.ts#L128). Đoạn trích dòng 128–145:

```ts
  const attempts = (item.autoAttempts ?? 0) + 1;
  const retryable = Boolean(result.remoteAttempted) && isRetryableStatus(result.status);
  if (mode === 'auto' && retryable && attempts < MAX_AUTO_ATTEMPTS) {
    await offlineQueue.update(item.id, {
      status: 'pending',
      autoAttempts: attempts,
      retryCount: item.retryCount + 1,
      nextAttemptAt: nextAttemptAt(attempts, result.retryAfterSeconds),
      lastHttpStatus: result.status,
    });
    return { status: 'failed', result, rescheduled: true };
  }
  await offlineQueue.update(item.id, {
    status: 'failed',
    autoAttempts: mode === 'auto' ? attempts : item.autoAttempts,
    retryCount: item.retryCount + 1,
    nextAttemptAt: undefined,
    lastHttpStatus: result.status,
```

**Nếu thầy hỏi xoáy:**

- **“401/403 có retry không?”** — Không tự retry theo bộ phân loại này. Cần xử lý tài khoản, thiết bị hoặc cấu hình; lặp request không sửa được việc bị từ chối.

**Giới hạn cần nói đúng:** Retry không tự chứng minh exactly-once tại mọi đích và không đảm bảo chạy khi app đã bị hệ điều hành dừng.

**Thứ tự show:** Show hằng backoff, isRetryableStatus và điều kiện attempts < MAX_AUTO_ATTEMPTS.

<a id="q33"></a>

#### Q33. App đóng rồi vẫn tự gửi đúng giờ/chờ Wi-Fi không?

**Báo cáo:** [tr. 9](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=10), [tr. 19](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=20), [tr. 25](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=26), [tr. 42](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=43).

**Câu trả lời nói thẳng:**

> Cơ chế tự gửi hiện chạy khi app hoạt động ở foreground. Mở lại hoặc trở về foreground sẽ kiểm tra mục đến hạn. Chờ Wi-Fi là điều kiện được xét lúc sender chạy, không phải một bảo đảm chạy nền đúng giờ.

**Luồng logic:**

1. Hydration phải ready.
2. Hook xác định AppState active.
3. runDueDeliveries lấy mục đến hạn theo thứ tự cũ trước.
4. Mục wifiOnly kiểm tra mạng không tính phí theo helper.
5. Lên timer cho hạn tiếp theo; khi app ra nền thì không tiếp tục lên lịch foreground.

**Giải thích để hiểu code:** Mục syncing bị kẹt sau lần app dừng có nhánh đưa về pending nếu đủ điều kiện stale và không có lượt gửi đang được đánh dấu. Điều đó là khôi phục trạng thái, không phải chứng minh không còn request nào đã tới server.

**Code để show:**

Mở [app/src/screens/EveSenseShared/useOutboxAutoSync.ts:11](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseShared/useOutboxAutoSync.ts#L11). Đoạn trích dòng 11–34:

```ts
export function useOutboxAutoSync() {
  const hydration = useAppStore(state => state.storeHydrationStatus);
  useEffect(() => {
    if (hydration !== 'ready') return;
    let timer: ReturnType<typeof setTimeout> | undefined;
    let debounce: ReturnType<typeof setTimeout> | undefined;
    let active = AppState.currentState === 'active';
    let cancelled = false;

    const run = async () => {
      if (timer) clearTimeout(timer);
      timer = undefined;
      if (cancelled || !active) return;
      const { quickTasks, connections } = useAppStore.getState();
      const result = await runDueDeliveries(quickTasks, connections).catch(() => undefined);
      if (cancelled || !active || !result?.nextDueAt) return;
      timer = setTimeout(run, Math.max(1000, result.nextDueAt - Date.now()));
    };

    run();
    const appState = AppState.addEventListener('change', state => {
      active = state === 'active';
      if (active) run();
      else if (timer) clearTimeout(timer);
```

Mở [app/src/services/evesense/queueSync.ts:174](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/queueSync.ts#L174). Đoạn trích dòng 174–195:

```ts
    const queue = await offlineQueue.getQueue();
    // An app killed mid-send leaves "syncing" items behind: put them back in line.
    for (const item of queue) {
      if (item.status === 'syncing' && !offlineQueue.isSending(item.id) && now - Date.parse(item.queuedAt) > STALE_SYNCING_MS) {
        await offlineQueue.update(item.id, { status: 'pending', nextAttemptAt: new Date(now).toISOString() });
        item.status = 'pending';
        item.nextAttemptAt = new Date(now).toISOString();
      }
    }
    const due = queue
      .filter(item => isAutoDeliverable(item) && (!item.nextAttemptAt || Date.parse(item.nextAttemptAt) <= now))
      .reverse(); // queue is newest-first; deliver FIFO
    let sent = 0;
    for (const item of due) {
      if (item.payload.data?.wifiOnly && !(await isUnmeteredNetwork().catch(() => false))) {
        await offlineQueue.update(item.id, { nextAttemptAt: new Date(now + METERED_RETRY_MS).toISOString() });
        continue;
      }
      const outcome = await resendQueuedEvent(item, tasks, connections, 'auto');
      if (outcome.status === 'sent') sent += 1;
      if (outcome.status === 'noConnection') {
        await offlineQueue.update(item.id, { nextAttemptAt: new Date(now + NO_CONNECTION_RETRY_MS).toISOString() });
```

**Nếu thầy hỏi xoáy:**

- **“Hẹn 20 giờ mà app đóng đến 21 giờ thì sao?”** — Theo giới hạn hiện tại, app kiểm tra và xử lý khi hoạt động lại; không hứa request đã gửi đúng lúc 20 giờ ở background.

**Giới hạn cần nói đúng:** Không đồng nhất cơ chế hẹn gửi foreground với AlarmManager của tính năng nhắc việc.

**Thứ tự show:** Chỉ active/cancelled guard và AppState listener trước; sau đó mở nhánh wifiOnly.

<a id="q34"></a>

#### Q34. Chống bấm gửi trùng, retry cùng event và trùng nội dung khác nhau thế nào?

**Báo cáo:** [tr. 10](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=11), [tr. 19](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=20), [tr. 42](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=43), [tr. 43](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=44).

**Câu trả lời nói thẳng:**

> Có ba lớp khác nhau: cờ đang gửi chặn handler chạy đồng thời; eventId nhận diện một lần ghi nhận qua retry; fingerprint cảnh báo một bản ghi mới có nội dung giống bản vừa gửi. Các lớp này không thay thế chống trùng của server/workflow.

**Luồng logic:**

1. Bấm lặp trong khi đang gửi bị sendingRef chặn.
2. Retry cùng sự kiện giữ eventId.
3. Một ghi nhận mới được tính fingerprint từ nội dung chuẩn hóa.
4. Tìm lịch sử gần đây có fingerprint giống nhưng eventId khác.
5. UI hỏi lại; người dùng có thể xác nhận gửi tiếp.

**Giải thích để hiểu code:** Cửa sổ cảnh báo trong code là năm phút. Fingerprint dùng dữ liệu được chuẩn hóa và lấy mẫu ảnh/tệp; mục đích là trợ giúp UX. Không đánh giá hay tuyên bố tính an toàn mật mã của hash trong buổi bảo vệ này.

**Code để show:**

Mở [app/src/services/evesense/duplicateGuard.ts:5](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/duplicateGuard.ts#L5). Đoạn trích dòng 5–17:

```ts
/** A second capture with the same content inside this window asks first. */
export const DUPLICATE_WINDOW_MS = 5 * 60 * 1000;

/** UTF-8 bytes as a binary string: `hashString` reads one byte per character. */
const utf8 = (text: string) =>
  encodeURIComponent(text).replace(/%([0-9A-F]{2})/g, (_, hex: string) => String.fromCharCode(parseInt(hex, 16)));

const normalizeText = (text: string | undefined) =>
  (text ?? '').normalize('NFC').toLowerCase().replace(/\s+/g, ' ').trim();

/** Large base64 data is sampled: its length plus both ends tell two photos apart. */
const sampleBase64 = (value: string | undefined) =>
  value ? `${value.length}:${value.slice(0, 512)}:${value.slice(-512)}` : '';
```

Mở [app/src/services/evesense/duplicateGuard.ts:38](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/duplicateGuard.ts#L38). Đoạn trích dòng 38–50:

```ts
export function findRecentDuplicate(
  history: DispatchHistoryEntry[],
  fingerprint: string | undefined,
  eventId: string | undefined,
  now: Date = new Date(),
  windowMs: number = DUPLICATE_WINDOW_MS,
): DispatchHistoryEntry | undefined {
  if (!fingerprint) return undefined;
  return history.find(entry => {
    if (entry.fingerprint !== fingerprint || entry.eventId === eventId) return false;
    const age = now.getTime() - new Date(entry.timestamp).getTime();
    return age >= 0 && age <= windowMs;
  });
```

Mở [app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx:413](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L413). Đoạn trích dòng 413–424:

```tsx
        if (!saveLocally) {
          // Same content sent moments ago as another capture: ask once, a second tap sends.
          const fingerprint = contentFingerprint(selectedTask.id, payload);
          const earlier = findRecentDuplicate(await dispatchHistory.read().catch(() => []), fingerprint, payload.eventId);
          if (earlier && duplicateAck.current !== fingerprint) {
            duplicateAck.current = fingerprint;
            const time = clockLabel(new Date(earlier.timestamp));
            setTransmissionFeedback({ type: 'error', message: t('evesense.router.duplicateWarning', { time }) });
            return;
          }
        }
        duplicateAck.current = undefined;
```

**Nếu thầy hỏi xoáy:**

- **“Giữ eventId có chắc Sheets không tạo hai hàng?”** — Chưa đủ. Gateway hoặc workflow đích phải thực thi quy tắc chống trùng. Báo cáo chỉ khẳng định kiểm tra trong phạm vi Gateway cô lập.

**Giới hạn cần nói đúng:** Không gọi cảnh báo nội dung là bảo đảm giao dịch chỉ chạy một lần trên mọi hệ thống.

**Thứ tự show:** Mở điều kiện loại cùng eventId khỏi cảnh báo rồi nhánh duplicateWarning trong Home.

<a id="q35"></a>

#### Q35. Lưu lịch sử hoặc minh chứng lỗi có khiến app gửi lại dữ liệu lên cloud không?

**Báo cáo:** [tr. 20](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=21), [tr. 21](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=22), [tr. 22](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=23), [tr. 25](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=26), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> dispatchTrackedTask bao luồng gửi và ghi lịch sử. Kết quả gửi được giữ riêng với việc journal có lưu được hay không; journal lỗi trả historySaved false, không gọi lại HTTP tại catch đó. Lưu minh chứng cũng phụ thuộc cấu hình của tác vụ.

**Luồng logic:**

1. Gán/giữ eventId.
2. dispatchWithArchive chạy bước minh chứng nếu bật.
3. Callback gọi dispatchTaskEvent.
4. Ghi metadata, trạng thái và phản hồi phù hợp vào history.
5. Ghi journal lỗi vẫn trả kết quả gửi kèm historySaved false.

**Giải thích để hiểu code:** Journal hiện tối đa 100 mục và cập nhật theo eventId. Đặc tả trang 22 nói chỉ metadata, nhưng schema hiện có thêm reply và followUps. Vì vậy không mô tả history là tuyệt đối không có nội dung.

**Code để show:**

Mở [app/src/services/evesense/dispatchHistory.ts:92](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatchHistory.ts#L92). Đoạn trích dòng 92–111:

```ts
  const eventId = payload.eventId ?? generateId();
  const routed = { ...payload, eventId };
  const result = await dispatchWithArchive(connection, task, routed,
    () => dispatchTaskEvent(connection, task, routed, options));
  try {
    await dispatchHistory.record({
      eventId,
      taskName: task.name,
      destination: result.delivery === 'local' ? 'device' : connection?.name ?? 'device',
      timestamp: new Date().toISOString(),
      processingState: result.processingState ?? (
        result.delivery === 'local' ? 'local' : result.delivery === 'queued' ? 'queued' : 'unknown'
      ),
      httpStatus: result.status,
      fingerprint: contentFingerprint(task.id, routed),
      ...workflowReplyOf(result),
    });
    return { ...result, historySaved: true };
  } catch {
    return { ...result, historySaved: false };
```

Mở [app/src/services/evesense/dispatchHistory.ts:35](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatchHistory.ts#L35). Đoạn trích dòng 35–47:

```ts
const entrySchema = z.object({
  eventId: z.string().min(1).max(150),
  taskName: z.string().max(200),
  destination: z.string().max(100),
  timestamp: z.string().datetime(),
  processingState: z.enum(['accepted', 'completed', 'review_required', 'remote_error', 'unknown', 'local', 'queued']),
  httpStatus: z.number().int().min(100).max(599).optional(),
  /** Hash of the sent content, for the duplicate warning; never the content itself. */
  fingerprint: z.string().regex(/^[0-9a-f]{64}$/).optional(),
  /** The workflow's own words in its answer, kept so Activity can show them later. */
  reply: z.string().max(REPLY_MAX_LENGTH).optional(),
  /** Short answers the workflow offered with its reply. */
  followUps: z.array(z.string().max(60)).max(4).optional(),
```

Mở [app/src/services/evesense/archiveDispatch.ts:52](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/archiveDispatch.ts#L52). Đoạn trích dòng 52–71:

```ts
export async function dispatchWithArchive(
  connection: AutomationConnection | undefined,
  task: QuickTask,
  payload: DispatchTaskPayload,
  send: () => Promise<DispatchResult>,
): Promise<DispatchResult> {
  if (!task.archive?.enabled) return send();
  const settings = task.archive;
  const remote =
    payload.routingMode !== 'edge_local' &&
    connection &&
    connection.provider !== 'device';
  if (settings.destination === 'drive' && !remote)
    return {
      success: false,
      message: i18n.t('evesense.archive.errors.archiveCloudUnavailable'),
    };
  let entry;
  try {
    entry = await evidenceArchive.save({
```

**Nếu thầy hỏi xoáy:**

- **“Xóa lịch sử có xóa dòng Sheets không?”** — Không. Đây là xóa journal cục bộ; cần một nghiệp vụ riêng nếu muốn xóa dữ liệu ở hệ thống đích.

**Giới hạn cần nói đúng:** Không gọi mọi thao tác lưu cục bộ là thành công nghiệp vụ; minh chứng, outbox, draft và journal có mục đích khác nhau.

**Thứ tự show:** Chỉ một lần gọi send, sau đó khối try/catch ghi lịch sử; mở schema để nói đúng nội dung lưu.

<a id="q36"></a>

#### Q36. Hỏi lại của AI khác bảng HITL thế nào? 15 giây và 30 giây là gì?

**Báo cáo:** [tr. 8](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=9), [tr. 10](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=11), [tr. 11](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=12), [tr. 22](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=23), [tr. 23](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=24), [tr. 42](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=43).

**Câu trả lời nói thẳng:**

> AI hỏi thiếu thông tin là lượt hội thoại để người dùng bổ sung rồi gửi lại. HITL kiểu callback là response action confirm có lựa chọn, app gửi option_id tới callback_url. 15 giây là giới hạn chờ trên bảng HITL; 30 giây là timeout phản hồi của lần gửi ghi nhận.

**Luồng logic:**

1. Phản hồi confirm được parseHitlRequest kiểm tra.
2. Kiểm tra title, summary, 2–5 options và callback cùng host/đường truyền cho phép.
3. Lưu yêu cầu chờ và mở bảng.
4. Người dùng chọn thì POST event_id cùng option_id.
5. 2xx đánh dấu sent; 404/410 là expired; lỗi khác giữ failed để thử lại.

**Giải thích để hiểu code:** Hết thời gian hiển thị không tự làm workflow hết hạn và app không tự chọn thay người dùng. REVIEW_REQUIRED trong classifier không tự đồng nghĩa đã có một HitlRequest hợp lệ; phải xét schema.

**Code để show:**

Mở [app/src/services/evesense/hitl.ts:52](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L52). Đoạn trích dòng 52–65:

```ts
export function parseHitlRequest(data: unknown, webhookUrl: string): HitlRequest | undefined {
  if (!data || typeof data !== 'object') return undefined;
  const raw = data as Record<string, unknown>;
  if (raw.action !== 'confirm') return undefined;
  const title = text(raw.title, 60);
  const callbackUrl = text(raw.callback_url, 2048);
  if (!title || !callbackUrl) return undefined;
  const kind = classifyEndpoint(callbackUrl);
  const allowed = kind === 'https' || (kind === 'lan-http' && classifyEndpoint(webhookUrl) === 'lan-http');
  if (!allowed || !sameHost(callbackUrl, webhookUrl)) return undefined;
  const summaryRaw = raw.summary ?? [];
  const optionsRaw = raw.options;
  if (!Array.isArray(summaryRaw) || summaryRaw.length > 3) return undefined;
  if (!Array.isArray(optionsRaw) || optionsRaw.length < 2 || optionsRaw.length > 5) return undefined;
```

Mở [app/src/services/evesense/hitl.ts:80](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L80). Đoạn trích dòng 80–85:

```ts
  const requested = Number(raw.timeout_seconds);
  const timeoutSeconds =
    Number.isFinite(requested) && requested > 0
      ? Math.min(Math.floor(requested), HITL_MAX_TIMEOUT_SECONDS)
      : HITL_MAX_TIMEOUT_SECONDS;
  return { action: 'confirm', title, summary, options, callbackUrl, timeoutSeconds };
```

Mở [app/src/services/evesense/hitl.ts:133](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L133). Đoạn trích dòng 133–140:

```ts
  if (!record.request.options.some(option => option.id === optionId)) throw new Error('unknownOption');
  await hitlStore.update(record.eventId, { status: 'sending', chosenOptionId: optionId, lastError: undefined });
  const connection = await resolveConnection(connections.find(item => item.id === record.connectionId));
  const body = JSON.stringify({
    event_id: record.eventId,
    event_type: 'choice',
    option_id: optionId,
    chosen_at: new Date().toISOString(),
```

Mở [app/src/services/evesense/hitl.ts:159](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L159). Đoạn trích dòng 159–168:

```ts
    if (response.status >= 200 && response.status < 300) {
      await hitlStore.update(record.eventId, { status: 'sent' });
      return 'sent';
    }
    if (response.status === 404 || response.status === 410) {
      await hitlStore.update(record.eventId, { status: 'expired' });
      return 'expired';
    }
    await hitlStore.update(record.eventId, { status: 'failed', lastError: `HTTP ${response.status}` });
    return 'failed';
```

**Nếu thầy hỏi xoáy:**

- **“Tại sao phải cùng host?”** — Để quyết định của người dùng được gửi về đúng nơi đã cấu hình thay vì một callback tùy ý do response đưa ra. App còn kiểm tra loại endpoint.

**Giới hạn cần nói đúng:** Đây là phần liên quan trải nghiệm chat/AI do Tuấn Anh phụ trách chính; Tuấn trình bày đường tích hợp và state UI trong phạm vi phối hợp.

**Thứ tự show:** Đặt hai luồng cạnh nhau trước khi mở code; chỉ parse và send lựa chọn, không đọc mọi chi tiết AI.

### E. Native Android, dữ liệu và tích hợp

<a id="q37"></a>

#### Q37. Bấm widget đi tới React Native bằng cách nào?

**Báo cáo:** [tr. 25](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=26), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39).

**Câu trả lời nói thẳng:**

> Widget Android dùng RemoteViews và PendingIntent. Activity trung gian lấy action, lưu tạm rồi mở MainActivity. JavaScript đọc action qua module Kotlin khi app sẵn sàng, sau đó Home mở luồng ghi nhận tương ứng.

**Luồng logic:**

1. CaptureWidgetProvider gắn PendingIntent cho từng vùng nhấn.
2. WidgetActionActivity lấy EXTRA_ACTION, gán pending và mở app.
3. consumeWidgetAction đọc pending rồi gán null.
4. useWidgetActions gọi khi ready và khi AppState active.
5. Home ưu tiên bản nháp đang mở, sau đó chọn voice/camera/write/expense.

**Giải thích để hiểu code:** Có năm action trong map: open và bốn lối tắt voice/camera/write/expense. pending là một biến tạm trong process, không phải queue bền vững. Vì vậy không bảo đảm giữ mọi lần bấm qua process death hoặc nhiều thao tác đến liên tiếp.

**Code để show:**

Mở [app/android/app/src/main/java/com/reactnative/evesense/CaptureWidgetProvider.kt:14](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/CaptureWidgetProvider.kt#L14). Đoạn trích dòng 14–25:

```kotlin
    val views = RemoteViews(context.packageName, R.layout.widget_capture)
    TARGETS.entries.forEachIndexed { requestCode, (viewId, action) ->
      val intent = Intent(context, WidgetActionActivity::class.java)
        .putExtra(WidgetActionActivity.EXTRA_ACTION, action)
      views.setOnClickPendingIntent(
        viewId,
        PendingIntent.getActivity(
          context,
          requestCode,
          intent,
          PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
        ),
```

Mở [app/android/app/src/main/java/com/reactnative/evesense/WidgetActionActivity.kt:13](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/WidgetActionActivity.kt#L13). Đoạn trích dòng 13–22:

```kotlin
  override fun onCreate(savedInstanceState: Bundle?) {
    super.onCreate(savedInstanceState)
    pending = intent.getStringExtra(EXTRA_ACTION)
    startActivity(
      Intent(this, MainActivity::class.java)
        .setAction(Intent.ACTION_MAIN)
        .addCategory(Intent.CATEGORY_LAUNCHER)
        .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK),
    )
    finish()
```

Mở [app/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt:62](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt#L62). Đoạn trích dòng 62–67:

```kotlin
  @ReactMethod
  fun consumeWidgetAction(promise: Promise) {
    val action = WidgetActionActivity.pending
    WidgetActionActivity.pending = null
    promise.resolve(action)
  }
```

Mở [app/src/screens/EveSenseHome/useWidgetActions.ts:10](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/useWidgetActions.ts#L10). Đoạn trích dòng 10–21:

```ts
  useEffect(() => {
    if (!ready) return;
    const take = () => {
      consumeWidgetAction()
        .then(action => action && runRef.current(action))
        .catch(() => undefined);
    };
    take();
    const subscription = AppState.addEventListener('change', state => {
      if (state === 'active') take();
    });
    return () => subscription.remove();
```

**Nếu thầy hỏi xoáy:**

- **“Bấm widget có ghi âm ngay khi app chưa hiện không?”** — Thiết kế báo cáo chỉ bắt đầu luồng thu nhận sau khi app hiển thị. Hook nhận khi app sẵn sàng; thu nhận còn qua quyền và trạng thái UI.

**Giới hạn cần nói đúng:** consume nghĩa là đọc rồi xóa, không phải cơ chế chống trùng phân tán hoặc bảo đảm không mất lối tắt.

**Thứ tự show:** Show theo đúng bốn file: Provider → Activity → Module → hook; cuối cùng Home dòng 601.

<a id="q38"></a>

#### Q38. JS gọi Kotlin thế nào? Thiếu module hoặc chạy iOS thì sao?

**Báo cáo:** [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39).

**Câu trả lời nói thẳng:**

> Service device đóng vai trò adapter JavaScript. Trên Android nó lấy NativeModules.EveSenseDevice; các method Kotlin trả Promise. Nếu module không có, những hàm có guard trả không khả dụng hoặc giá trị mặc định phù hợp.

**Luồng logic:**

1. JS kiểm tra Platform và lấy module.
2. Adapter chuẩn hóa action/giá trị trả về.
3. Kotlin thực hiện API hệ điều hành và resolve/reject Promise.
4. UI hiển thị khả năng được hỗ trợ hoặc hướng dẫn thao tác khác.

**Giải thích để hiểu code:** EveSenseDevice chứa nhiều khả năng: widget, cảm biến lắc, TTS, QR và nén WebP. Đây là native module cụ thể, không phải mọi tính năng Android đều viết trong cùng class. Cần kiểm tra fallback từng hàm thay vì nói mọi lỗi đều tự biến mất.

**Code để show:**

Mở [app/src/services/device/eveSenseDevice.ts:38](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/device/eveSenseDevice.ts#L38). Đoạn trích dòng 38–51:

```ts
const native: EveSenseDeviceNative | undefined =
  Platform.OS === 'android' ? NativeModules.EveSenseDevice : undefined;

const WIDGET_ACTIONS = ['open', 'voice', 'camera', 'write', 'expense'] as const;
export type WidgetAction = (typeof WIDGET_ACTIONS)[number];

/** The shortcut tapped on the home screen widget, returned once. */
export async function consumeWidgetAction(): Promise<WidgetAction | undefined> {
  const action = await native?.consumeWidgetAction?.();
  return WIDGET_ACTIONS.find(item => item === action);
}

export async function pinCaptureWidget(): Promise<boolean> {
  return (await native?.pinWidget?.()) ?? false;
```

Mở [app/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt:70](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt#L70). Đoạn trích dòng 70–81:

```kotlin
  @ReactMethod
  fun pinWidget(promise: Promise) {
    if (Build.VERSION.SDK_INT < Build.VERSION_CODES.O) {
      promise.resolve(false)
      return
    }
    val manager = AppWidgetManager.getInstance(context)
    promise.resolve(
      manager.isRequestPinAppWidgetSupported &&
        manager.requestPinAppWidget(ComponentName(context, CaptureWidgetProvider::class.java), null, null),
    )
  }
```

**Nếu thầy hỏi xoáy:**

- **“Tại sao pin widget có thể false?”** — Android dưới 8 hoặc launcher không hỗ trợ yêu cầu ghim có thể trả false; UI có thể hướng dẫn thêm widget thủ công.

**Giới hạn cần nói đúng:** iOS chưa có module tương đương không thể được gọi là đã hỗ trợ đầy đủ các khả năng native.

**Thứ tự show:** Mở JS adapter rồi Ctrl+Click tới method Kotlin; chỉ guard pinWidget trước khi demo.

<a id="q39"></a>

#### Q39. Share từ ứng dụng khác vào EveSense có tự gửi không? content:// xử lý ra sao?

**Báo cáo:** [tr. 8](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=9), [tr. 24](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=25), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39).

**Câu trả lời nói thẳng:**

> Share-in đưa nội dung vào bản nháp để người dùng xem lại, không tự gửi. Native nhận intent và chuyển nội dung vào inbox khi còn quyền đọc; JavaScript lấy hàng chờ sau khi app sẵn sàng.

**Luồng logic:**

1. Ứng dụng khác gửi ACTION_SEND hoặc ACTION_SEND_MULTIPLE.
2. ShareReceiverActivity kiểm tra intent/replay rồi gọi ShareInbox.receive.
3. Native chuyển sang MainActivity.
4. useSharedContent nhận event hoặc consumeShares khi mở/resume.
5. Đẩy nội dung vào bản nháp; người dùng xác nhận nếu muốn gửi.

**Giải thích để hiểu code:** Báo cáo mô tả copy nội dung URI vào vùng app để không lệ thuộc quyền đọc tạm. Phần file attachment hiện giới hạn ba tệp và mỗi tệp 2 × 1024 × 1024 byte, cùng danh sách MIME được hỗ trợ. Tệp bị bỏ không được coi đã gửi.

**Code để show:**

Mở [app/android/app/src/main/java/com/reactnative/evesense/ShareReceiverActivity.kt:18](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/ShareReceiverActivity.kt#L18). Đoạn trích dòng 18–28:

```kotlin
    val shared = intent
    val replay = savedInstanceState != null ||
      shared.flags and Intent.FLAG_ACTIVITY_LAUNCHED_FROM_HISTORY != 0
    if (replay || (shared.action != Intent.ACTION_SEND && shared.action != Intent.ACTION_SEND_MULTIPLE)) {
      finish()
      return
    }
    val app = applicationContext
    thread {
      // Extras come from another app: a malformed one must not crash EveSense.
      val rejected = runCatching { ShareInbox.receive(app, shared) }.getOrDefault(1)
```

Mở [app/src/services/device/shareIn.ts:37](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/device/shareIn.ts#L37). Đoạn trích dòng 37–57:

```ts
  useEffect(() => {
    const module = native();
    if (!ready || !module) return;
    let active = true;
    const deliver = () => {
      while (active && waiting.length) {
        const share = waiting.shift() as SharedContent;
        try {
          handler.current({ text: share.text || undefined, files: share.files });
        } catch {
          // One failing share must not hold back the others.
        }
      }
    };
    const take = () => {
      module
        .consumeShares()
        .then(shares => {
          waiting.push(...shares);
          deliver();
        })
```

Mở [app/src/services/evesense/fileAttachments.ts:1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/fileAttachments.ts#L1). Đoạn trích dòng 1–12:

```ts
/** Files are private draft data; device paths never belong in a webhook payload. */
export const MAX_FILE_BYTES = 2 * 1024 * 1024;
export const MAX_FILE_COUNT = 3;
export const FILE_MIME_TYPES = [
  'application/pdf',
  'audio/mp4',
  'audio/mpeg',
  'audio/wav',
  'audio/aac',
  'text/plain',
  'text/csv',
] as const;
```

**Nếu thầy hỏi xoáy:**

- **“ShareReceiver exported true có giống WidgetActionActivity không?”** — Không. Receiver chia sẻ cần nhận intent từ ứng dụng ngoài; đường widget trung gian riêng được đặt exported false. Mỗi đầu vào có trách nhiệm và kiểm tra khác nhau.

**Giới hạn cần nói đúng:** Không khẳng định mọi URI đều còn đọc được về sau hoặc mọi định dạng tệp đều được nhận.

**Thứ tự show:** Show kiểm tra action, hàng waiting bên JS và giới hạn tệp; demo chỉ đưa vào draft.

<a id="q40"></a>

#### Q40. Nhắc việc native khác hẹn gửi thế nào? Có báo đúng từng giây không?

**Báo cáo:** [tr. 25](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=26), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39).

**Câu trả lời nói thẳng:**

> Nhắc việc tạo alarm/thông báo trên Android; hẹn gửi là công việc của outbox sender trong app. Module reminder kiểm tra giờ và quyền thông báo trước khi lên lịch. Nó dùng alarm không chính xác tuyệt đối nên không hứa đúng từng giây.

**Luồng logic:**

1. JS yêu cầu schedule với id, title, body và thời điểm.
2. Kotlin báo past nếu đã qua giờ, denied nếu không thể thông báo.
3. Hợp lệ thì Reminders.schedule đăng ký alarm.
4. Receiver xử lý khi alarm tới; boot/update receiver có đường rearm.

**Giải thích để hiểu code:** Mã Reminders dùng setAndAllowWhileIdle, không phải setExactAndAllowWhileIdle. Hệ điều hành có thể trì hoãn; cơ chế này cũng không chứng minh request HTTP hẹn gửi sẽ chạy nền.

**Code để show:**

Mở [app/android/app/src/main/java/com/reactnative/evesense/EveSenseReminderModule.kt:19](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseReminderModule.kt#L19). Đoạn trích dòng 19–35:

```kotlin
  @ReactMethod
  fun schedule(id: String, title: String, body: String, at: Double, promise: Promise) {
    try {
      val time = at.toLong()
      promise.resolve(
        when {
          time <= System.currentTimeMillis() -> "past"
          !Reminders.canNotify(context) -> "denied"
          else -> {
            Reminders.schedule(context, Reminder(id, title, body, time))
            "scheduled"
          }
        },
      )
    } catch (error: Exception) {
      promise.reject("reminder_failed", error.message ?: "reminder_failed", error)
    }
```

Mở [app/android/app/src/main/java/com/reactnative/evesense/Reminders.kt:66](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/Reminders.kt#L66). Đoạn trích dòng 66–72:

```kotlin
    PendingIntent.FLAG_UPDATE_CURRENT or PendingIntent.FLAG_IMMUTABLE,
  )

  private fun arm(context: Context, reminder: Reminder) {
    val alarms = context.getSystemService(Context.ALARM_SERVICE) as AlarmManager
    alarms.setAndAllowWhileIdle(AlarmManager.RTC_WAKEUP, reminder.at, alarm(context, reminder.id))
  }
```

Mở [app/android/app/src/main/java/com/reactnative/evesense/ReminderReceivers.kt:15](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/ReminderReceivers.kt#L15). Đoạn trích dòng 15–21:

```kotlin
/** Sets the alarms again after a reboot or an app update. Not exported. */
class ReminderBootReceiver : BroadcastReceiver() {
  override fun onReceive(context: Context, intent: Intent) {
    if (intent.action == Intent.ACTION_BOOT_COMPLETED || intent.action == Intent.ACTION_MY_PACKAGE_REPLACED) {
      Reminders.rearm(context)
    }
  }
```

**Nếu thầy hỏi xoáy:**

- **“Sao không dùng setTimeout để nhắc khi app bị đóng?”** — Timer JavaScript không phải cơ chế thông báo bền vững của hệ điều hành; tính năng nhắc dùng alarm native riêng.

**Giới hạn cần nói đúng:** Không hứa thông báo hoạt động trên mọi máy nếu người dùng từ chối quyền hoặc hệ điều hành hạn chế ứng dụng.

**Thứ tự show:** Chỉ các giá trị past/denied/scheduled rồi lệnh AlarmManager cụ thể.

<a id="q41"></a>

#### Q41. Sao lưu có phải copy toàn bộ AsyncStorage? Khôi phục có cần kiểm tra lại không?

**Báo cáo:** [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 36](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=37), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Đây là sao lưu cấu hình theo danh sách cho phép, không phải toàn bộ dữ liệu app. UI xuất cấu hình qua luồng có mật khẩu; khi nhập thì giải mã nếu cần, parse để xem trước, hỏi xác nhận và action store vẫn parse lại trước khi áp dụng.

**Luồng logic:**

1. Kiểm tra hydration, đồng ý dữ liệu nhạy cảm và mật khẩu.
2. Lấy cấu hình, resolve kết nối cần dùng rồi tạo và mã hóa bản backup.
3. Khi nhập, giải mã và kiểm tra schema để tạo preview.
4. Người dùng xác nhận; store parse lại và cập nhật cấu hình.
5. Luồng khôi phục thực hiện chuyển secret vào vault khi khả dụng.

**Giải thích để hiểu code:** Schema không backup phiên, user token, media và assistant messages. Thiết bị Gateway đã ghép không được sao chép nguyên credentials sang máy khác. Giới hạn MAX_BACKUP_LENGTH được kiểm tra bằng text.length, không nên gọi đó là phép đo byte chính xác.

**Code để show:**

Mở [app/src/services/evesense/configurationBackup.ts:29](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/configurationBackup.ts#L29). Đoạn trích dòng 29–36:

```ts
/** An allowlist: never back up sessions, user tokens, media or assistant messages. */
export const configurationSchema = z.object({
  connections: z.array(connection).max(50),
  quickTasks: z.array(quickTaskSchema).max(200),
  routingMode: z.enum(ROUTING_MODES),
  language: z.enum(['vi', 'en']),
  themeMode: z.enum(['system', 'light', 'dark']),
  themeStyle: z.enum(['default', 'apple-glass', 'liquid']),
```

Mở [app/src/services/evesense/configurationBackup.ts:100](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/configurationBackup.ts#L100). Đoạn trích dòng 100–112:

```ts
export function createConfigurationBackup(state: unknown): string {
  const text = JSON.stringify({
    format: 'evesense.configuration', version: 1,
    exportedAt: new Date().toISOString(), configuration: withoutDeviceCredentials(pickConfiguration(state)),
  }, null, 2);
  if (text.length > MAX_BACKUP_LENGTH) throw new Error('backupTooLarge');
  return text;
}

export function parseConfigurationBackup(text: string): ConfigurationBackup {
  if (text.length > MAX_BACKUP_LENGTH) throw new Error('backupTooLarge');
  const parsed = backupSchema.parse(JSON.parse(text));
  return { ...parsed, configuration: withoutDeviceCredentials(pickConfiguration(parsed.configuration)) };
```

Mở [app/src/screens/EveSenseSettings/components/ConfigurationBackupPanel/ConfigurationBackupPanel.tsx:64](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/components/ConfigurationBackupPanel/ConfigurationBackupPanel.tsx#L64). Đoạn trích dòng 64–68:

```tsx
      // Secrets are read from the Keystore only for this encrypted file.
      const state = useAppStore.getState();
      const connections = await Promise.all(state.connections.map(item => resolveConnection(item)));
      const backup = await encryptBackup(createConfigurationBackup({ ...state, connections }), password);
      const result = await Share.share({ title: t('evesense.backup.title'), message: backup });
```

Mở [app/src/screens/EveSenseSettings/components/ConfigurationBackupPanel/ConfigurationBackupPanel.tsx:82](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/components/ConfigurationBackupPanel/ConfigurationBackupPanel.tsx#L82). Đoạn trích dòng 82–93:

```tsx
  const restoreBackup = async () => {
    if (disabled || !preview || operation.current) return;
    operation.current = true;
    setBusy(true);
    try {
      // Parse again in the store action; preview is never trusted as validation.
      await restore(plainBackup);
      // Restored secrets go straight into the Keystore vault.
      const migrated = await migrateConnectionSecrets(useAppStore.getState().connections);
      if (migrated.changed) useAppStore.setState({ connections: migrated.connections });
      setText(''); setPlainBackup(''); setImportPassword(''); setPreview(undefined); setImportVisible(false); setConfirmVisible(false);
      report('evesense.backup.restored');
```

**Nếu thầy hỏi xoáy:**

- **“Preview đã hợp lệ thì cần parse lại làm gì?”** — Preview là trạng thái UI; action nhận văn bản backup và tự xác thực lại giúp không phụ thuộc việc caller đã kiểm tra đúng hay chưa.

**Giới hạn cần nói đúng:** Không nói backup khôi phục toàn bộ ảnh/lịch sử, hoặc nói không có dữ liệu nhạy cảm: một số cấu hình kết nối có thể nhạy cảm và UI có luồng mã hóa riêng.

**Thứ tự show:** Show allowlist, exportBackup, inspectBackup và restoreConfiguration thay vì đọc toàn bộ file JSON.

<a id="q42"></a>

#### Q42. Quét QR xong có lưu kết nối luôn không? Kiểm tra gì trước?

**Báo cáo:** [tr. 14](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=15), [tr. 15](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=16), [tr. 16](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=17), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27).

**Câu trả lời nói thẳng:**

> QR chỉ là đầu vào. parsePairingLink giải mã và kiểm tra phiên bản, thời hạn theo nhánh, endpoint và thông tin ghép nối; hàm parse không tự lưu. Sau đó mới tới luồng xác nhận hoặc claim thiết bị phù hợp.

**Luồng logic:**

1. Đọc chuỗi evesense://pair có tham số d.
2. Giải mã base64url và parse JSON.
3. Kiểm tra version, exp và các nhánh approval.
4. Phân loại URL, từ chối public HTTP không an toàn.
5. Tạo payload đã kiểm tra để UI xác nhận/claim; việc lưu là bước sau.

**Giải thích để hiểu code:** Invite Gateway và liên kết có secret trực tiếp là hai nhánh khác nhau. Mã hiện có xử lý riêng cho approval email khi xét exp; không giải thích quá giản lược rằng mọi nhánh hết hạn đều dùng đúng một công thức.

**Code để show:**

Mở [app/src/services/evesense/pairing.ts:86](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/pairing.ts#L86). Đoạn trích dòng 86–112:

```ts
export function parsePairingLink(raw: string, now = Date.now()): PairingPayload {
  const text = raw.trim();
  const match = text.match(/^evesense:\/\/pair\?(?:.*&)?d=([^&]+)/i);
  if (!match) throw new PairingLinkError('notPairingLink');
  let data: Record<string, unknown>;
  try {
    data = JSON.parse(decodeBase64Url(decodeURIComponent(match[1])));
  } catch (error) {
    if (error instanceof PairingLinkError) throw error;
    throw new PairingLinkError('invalidPayload');
  }
  if (!data || typeof data !== 'object') throw new PairingLinkError('invalidPayload');
  if (data.v !== 1) throw new PairingLinkError('unsupportedVersion');
  if (data.exp !== undefined) {
    // The server enforces the original expiry for new requests.
    if (typeof data.exp !== 'number' || !Number.isFinite(data.exp) ||
        (data.exp + (data.approval === 'email' ? 604800 : 0)) * 1000 <= now) throw new PairingLinkError('expired');
  }
  const webhookUrl = typeof data.webhook_url === 'string' ? data.webhook_url.trim() : '';
  const kind = classifyEndpoint(webhookUrl);
  if (kind === 'invalid') throw new PairingLinkError('invalidUrl');
  if (kind === 'public-http') throw new PairingLinkError('httpPublic');
  const invite = parseInvite(data, webhookUrl);
  const secret = typeof data.secret === 'string' ? data.secret.trim() : '';
  // ≥ 32 bytes of base64url = at least 43 characters. A Gateway invite carries no secret.
  if (!invite && (secret.length < 43 || /[^A-Za-z0-9_-]/.test(secret))) {
    throw new PairingLinkError('invalidSecret');
```

**Nếu thầy hỏi xoáy:**

- **“QR có phải ảnh được AI đọc không?”** — Trong luồng này QR được native scanner trả chuỗi; parser ứng dụng xử lý liên kết có cấu trúc, không cần suy luận AI.

**Giới hạn cần nói đúng:** Không đưa QR, token, webhook hay secret cá nhân thật lên màn trình chiếu. Phần mời/duyệt/quản lý thiết bị là mảng Hải An phụ trách chính.

**Thứ tự show:** Show parser và loại kết quả trả về; khi cần giải thích Gateway mới chuyển tới claimGatewayInvite.

<a id="q43"></a>

#### Q43. Thông tin bí mật có lưu thẳng vào AsyncStorage không?

**Báo cáo:** [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Trên đường có vault native, secret kết nối được ghi vào vault và store giữ marker. Khi gửi, adapter resolve marker thành giá trị thật trong bộ nhớ. Nhưng mã cũng có fallback khi không có vault, nên em không khẳng định mọi nền tảng đều đạt cùng mức bảo vệ.

**Luồng logic:**

1. Nhận cấu hình kết nối.
2. Nếu vault khả dụng, ghi từng trường bí mật và trả VAULT_MARKER.
3. Store persist giá trị tham chiếu.
4. Khi cần gửi, resolveConnection đọc giá trị từ vault.
5. Nếu không có vault, mã hiện có nhánh giữ giá trị thường; đó là giới hạn cần xem riêng.

**Giải thích để hiểu code:** Bảo vệ secret là đường triển khai của ứng dụng và kho native; không chứng minh chỉ bằng việc tên thư viện có chữ security. Không hiển thị giá trị thực trong report, log hoặc demo. Backup qua UI có quy tắc mã hóa và loại credentials riêng.

**Code để show:**

Mở [app/src/services/security/connectionSecrets.ts:9](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/security/connectionSecrets.ts#L9). Đoạn trích dòng 9–15:

```ts
export const VAULT_MARKER = '__vault__';

export const SECRET_FIELDS = ['authHeaderValue', 'encryptionKey', 'signingSecret'] as const;
export type SecretField = (typeof SECRET_FIELDS)[number];
export type ConnectionSecrets = Partial<Record<SecretField, string>>;

const vaultName = (id: string, field: SecretField) => `conn.${id}.${field}`;
```

Mở [app/src/services/security/connectionSecrets.ts:37](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/security/connectionSecrets.ts#L37). Đoạn trích dòng 37–48:

```ts
    const trimmed = value.trim();
    if (!vault) {
      // No vault on this platform (e.g. iOS build not done): keep the value as is.
      result[field] = trimmed || undefined;
      continue;
    }
    if (trimmed) {
      await vault.vaultSet(vaultName(id, field), trimmed);
      result[field] = VAULT_MARKER;
    } else {
      await vault.vaultDelete(vaultName(id, field));
      result[field] = undefined;
```

Mở [app/src/services/security/connectionSecrets.ts:55](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/security/connectionSecrets.ts#L55). Đoạn trích dòng 55–66:

```ts
export async function resolveConnection<T extends AutomationConnection | undefined>(
  connection: T,
): Promise<T> {
  if (!connection) return connection;
  const vault = getNativeCrypto();
  const resolved: AutomationConnection = { ...connection };
  for (const field of SECRET_FIELDS) {
    if (isVaultRef(resolved[field])) {
      resolved[field] = (vault ? await vault.vaultGet(vaultName(connection.id, field)) : null) ?? undefined;
    }
  }
  return resolved as T;
```

**Nếu thầy hỏi xoáy:**

- **“Vậy bảo mật iOS đã tương đương Android chưa?”** — Chưa có bằng chứng. Báo cáo cũng chưa nghiệm thu iOS và mã native/vault có giới hạn theo nền tảng.

**Giới hạn cần nói đúng:** Không nói AsyncStorage tự mã hóa; không nói secret luôn được đưa vào Keystore bất kể native module có tồn tại.

**Thứ tự show:** Show marker, nhánh if !vault và resolveConnection; chỉ tên trường, không in dữ liệu thật.

### F. Hiệu năng, kiểm thử và bảo vệ kết quả

<a id="q44"></a>

#### Q44. Danh sách dài tối ưu thế nào? Vì sao có nơi tắt removeClippedSubviews?

**Báo cáo:** [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40), [tr. 43](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=44).

**Câu trả lời nói thẳng:**

> OptimizedList bọc FlatList và cấu hình số mục render ban đầu, kích thước cửa sổ và batch. Clipping có thể hữu ích nhưng phải phù hợp bố cục; rail danh mục ở TemplateLibrary hiện tắt removeClippedSubviews.

**Luồng logic:**

1. Dữ liệu và renderItem được truyền vào wrapper.
2. FlatList render theo cơ chế danh sách ảo hóa và các cấu hình.
3. Wrapper thêm empty/loading/footer/refresh.
4. Props riêng có thể ghi đè vì restProps được spread phía sau.
5. Một vùng UI cụ thể tắt clipping khi cần giữ nội dung hiển thị phù hợp.

**Giải thích để hiểu code:** Mặc định hiện là initial 10, batch 10, windowSize 7, clipping true. windowSize không có nghĩa chỉ bảy hàng. Dòng tắt clipping được đọc ở AppScrollView ngang của danh mục, không chứng minh mọi danh sách thẻ trong màn đều tắt clipping.

**Code để show:**

Mở [app/src/components/common/OptimizedList/constants.ts:1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/OptimizedList/constants.ts#L1). Đoạn trích dòng 1–6:

```ts
export const OPTIMIZED_LIST_DEFAULTS = {
  MAX_TO_RENDER_PER_BATCH: 10,
  WINDOW_SIZE: 7,
  INITIAL_NUM_TO_RENDER: 10,
  REMOVE_CLIPPED_SUBVIEWS: true,
} as const;
```

Mở [app/src/components/common/OptimizedList/OptimizedList.tsx:48](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/OptimizedList/OptimizedList.tsx#L48). Đoạn trích dòng 48–56:

```tsx
    <FlatList
      data={data ?? []}
      renderItem={renderItem}
      showsVerticalScrollIndicator={showsVerticalScrollIndicator}
      removeClippedSubviews={OPTIMIZED_LIST_DEFAULTS.REMOVE_CLIPPED_SUBVIEWS}
      maxToRenderPerBatch={OPTIMIZED_LIST_DEFAULTS.MAX_TO_RENDER_PER_BATCH}
      windowSize={OPTIMIZED_LIST_DEFAULTS.WINDOW_SIZE}
      initialNumToRender={OPTIMIZED_LIST_DEFAULTS.INITIAL_NUM_TO_RENDER}
      ListEmptyComponent={renderEmpty}
```

Mở [app/src/screens/TemplateLibrary/TemplateLibraryScreen.tsx:102](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/TemplateLibrary/TemplateLibraryScreen.tsx#L102). Đoạn trích dòng 102–109:

```tsx
      {/* Plain, horizontally scrollable categories match Activity filters. */}
      <AppScrollView
        horizontal
        indicatorVisible={false}
        removeClippedSubviews={false}
        style={styles.categoryRail}
        showsHorizontalScrollIndicator={false}
        contentContainerStyle={styles.categoryChipsScroll}
```

**Nếu thầy hỏi xoáy:**

- **“Có đo FPS/RAM trước sau chưa?”** — Chưa có phép đo trong bộ bằng chứng đang dùng. Em chứng minh cấu hình và chủ đích tối ưu, không bịa mức tăng hiệu năng.

**Giới hạn cần nói đúng:** Không dùng các con số cấu hình làm kết quả benchmark.

**Thứ tự show:** Mở constants trước, FlatList sau; chỉ đúng vị trí override clipping ở rail danh mục.

<a id="q45"></a>

#### Q45. Dự án có lazy loading bằng React.lazy và Suspense không?

**Báo cáo:** [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> Trong phạm vi mã đã đối chiếu, ví dụ lazy thực tế là require thư viện native/nặng bên trong hàm khi cần. Em không giới thiệu ứng dụng đang dùng React.lazy/Suspense để chia màn hình.

**Luồng logic:**

1. Người dùng kích hoạt tính năng thu nhận hoặc xử lý tệp.
2. Hàm mới thực hiện require module cần thiết.
3. Gọi API của thư viện sau khi đã kiểm tra trạng thái/quyền.
4. Lỗi hoặc khả năng không có được xử lý theo service tương ứng.

**Giải thích để hiểu code:** Đây là trì hoãn việc truy cập/khởi tạo module theo đường gọi. Không tự đồng nhất với chia bundle tải qua mạng, giảm dung lượng APK hay một kết quả thời gian mở app đã đo.

**Code để show:**

Mở [app/src/services/evesense/nativeMedia.ts:39](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/nativeMedia.ts#L39). Đoạn trích dòng 39–45:

```ts
export async function pickNativeImage(
  source: 'camera' | 'photos',
  isCurrent: () => boolean,
) {
  const picker: typeof import('react-native-image-picker') = require('react-native-image-picker');
  if (source === 'camera') await requestCapturePermission('camera');
  if (!isCurrent()) return;
```

Mở [app/src/services/evesense/dispatcher.ts:86](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L86). Đoạn trích dòng 86–95:

```ts
async function writeTempMedia(eventId: string, base64: string, extension: string): Promise<string> {
  const { Dirs, FileSystem } = require('react-native-file-access') as typeof import('react-native-file-access');
  const path = `${Dirs.CacheDir}/evesense-${eventId.replace(/[^A-Za-z0-9_-]/g, '')}.${extension}`;
  await FileSystem.writeFile(path, base64, 'base64');
  return `file://${path}`;
}

function removeTempMedia(uri?: string) {
  if (!uri) return;
  const { FileSystem } = require('react-native-file-access') as typeof import('react-native-file-access');
```

**Nếu thầy hỏi xoáy:**

- **“Có phải không import đầu file là APK nhẹ hơn?”** — Chưa thể suy ra. Muốn kết luận dung lượng hoặc thời gian khởi động cần đo bundle/build và runtime, không chỉ nhìn cú pháp require.

**Giới hạn cần nói đúng:** Không suy diễn cơ chế bundler hoặc hứa module chỉ xuất hiện trong bộ nhớ đúng một lần từ đoạn code ngắn.

**Thứ tự show:** Mở require image-picker trong pickNativeImage và giải thích khi nào hàm được gọi.

<a id="q46"></a>

#### Q46. React.memo, useMemo, useCallback, debounce và throttle khác nhau thế nào?

**Báo cáo:** [tr. 28](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=29), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40), [tr. 43](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=44).

**Câu trả lời nói thẳng:**

> React.memo hỗ trợ bỏ qua render do props tương đương; useMemo giữ kết quả tính toán; useCallback giữ tham chiếu hàm theo dependencies. Debounce chờ chuỗi thay đổi lắng xuống, còn throttle giới hạn tần suất cập nhật hoặc gọi hàm.

**Luồng logic:**

1. AppButton được bọc memo; nội bộ vẫn đọc hook theme.
2. useMemo tạo style hoặc danh sách lọc theo dependencies.
3. useCallback giữ callback cho effect/props khi phù hợp.
4. AppSearchBar tạo debouncedText và gọi onDebounceChange nếu caller có truyền.
5. Các luồng khác có thể dùng throttle helper theo nhu cầu.

**Giải thích để hiểu code:** Không phải mọi tìm kiếm của app đều được debounce vì có thể dùng onChange tức thời. Memoization không đồng nghĩa không render, và dependencies sai có thể làm dữ liệu cũ. useThemeMode hiện đọc toàn store là một giới hạn đã chỉ ra.

**Code để show:**

Mở [app/src/components/common/AppButton/AppButton.tsx:58](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L58). Đoạn trích dòng 58–64:

```tsx
  const styles = useMemo(
    () => createButtonStyles(themeColors, radiusTokens, isDark),
    [themeColors, radiusTokens, isDark]
  );
  const textColor = useMemo(
    () => getButtonTextColor(variant, themeColors, backgroundColor),
    [variant, themeColors, backgroundColor]
```

Mở [app/src/hooks/useDebounce.ts:3](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useDebounce.ts#L3). Đoạn trích dòng 3–16:

```ts
export function useDebounce<T>(value: T, delayMs: number = 300): T {
  const [debouncedValue, setDebouncedValue] = useState<T>(value);

  useEffect(() => {
    const handler = setTimeout(() => {
      setDebouncedValue(value);
    }, delayMs);

    return () => {
      clearTimeout(handler);
    };
  }, [value, delayMs]);

  return debouncedValue;
```

Mở [app/src/components/common/AppSearchBar/AppSearchBar.tsx:58](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppSearchBar/AppSearchBar.tsx#L58). Đoạn trích dòng 58–70:

```tsx
  const [text, setText] = useState(controlledValue || '');
  const debouncedText = useDebounce(text, debounceDelay);

  useEffect(() => {
    if (controlledValue !== undefined) {
      setText(controlledValue);
    }
  }, [controlledValue]);

  useEffect(() => {
    if (onDebounceChange) {
      onDebounceChange(debouncedText);
    }
```

Mở [app/src/hooks/useThrottle.ts:44](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThrottle.ts#L44). Đoạn trích dòng 44–53:

```ts
  return useCallback(
    (...args: Parameters<T>) => {
      const now = Date.now();
      if (now - lastRan.current >= limitMs) {
        lastRan.current = now;
        callback(...args);
      }
    },
    [callback, limitMs]
  );
```

**Nếu thầy hỏi xoáy:**

- **“Sao không bọc mọi thứ useMemo?”** — Có chi phí và độ phức tạp; nên dùng ở giá trị/tham chiếu cần ổn định hoặc phép tính đáng giữ, rồi kiểm chứng khi có yêu cầu đo.

**Giới hạn cần nói đúng:** Không nhắc số lần memo/useMemo/useCallback toàn repo như một chỉ số chất lượng nếu chưa đếm lại và đánh giá cách dùng.

**Thứ tự show:** Chọn một ví dụ style và một ví dụ tìm kiếm; tránh giảng tất cả tối ưu không liên quan tới câu hỏi.

<a id="q47"></a>

#### Q47. ErrorBoundary bắt được mọi lỗi không? Timeout có hủy nghiệp vụ trên server không?

**Báo cáo:** [tr. 8](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=9), [tr. 26](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=27), [tr. 30](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=31), [tr. 39](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=40).

**Câu trả lời nói thẳng:**

> ErrorBoundary xử lý lỗi ở cây render con và hiển thị fallback. Lỗi request hoặc handler bất đồng bộ vẫn cần try/catch. AbortController hủy việc chờ request phía client, không tự bảo đảm server đã dừng xử lý.

**Luồng logic:**

1. Lỗi render được boundary chuyển sang fallback.
2. Lỗi mạng được dispatcher bắt và phân loại.
3. Timer gọi controller.abort khi quá hạn.
4. App giữ trạng thái phù hợp và có thể retry theo eventId.
5. Nếu server đã nhận trước timeout, cần xác nhận/chống trùng ở đích.

**Giải thích để hiểu code:** REQUEST_TIMEOUT_MS 10 giây dành cho ping; REPLY_TIMEOUT_MS 30 giây dành cho ghi nhận chờ phản hồi. Đừng dùng 10 giây để mô tả mọi request. ErrorBoundary không tự bắt mọi lỗi event handler, timer hoặc Promise.

**Code để show:**

Mở [app/src/components/common/ErrorBoundary/ErrorBoundary.tsx:21](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/ErrorBoundary/ErrorBoundary.tsx#L21). Đoạn trích dòng 21–31:

```tsx
  static getDerivedStateFromError(error: Error): ErrorBoundaryState {
    return {
      hasError: true,
      error,
    };
  }

  componentDidCatch(error: Error, errorInfo: React.ErrorInfo): void {
    if (this.props.onError) {
      this.props.onError(error, errorInfo);
    }
```

Mở [app/src/components/common/ErrorBoundary/ErrorBoundary.tsx:38](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/ErrorBoundary/ErrorBoundary.tsx#L38). Đoạn trích dòng 38–50:

```tsx
  render() {
    if (this.state.hasError) {
      if (this.props.fallback) {
        return this.props.fallback;
      }

      return (
        <ErrorBoundaryFallback
          error={this.state.error}
          onReset={this.handleReset}
        />
      );
    }
```

Mở [app/src/services/evesense/dispatcher.ts:100](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L100). Đoạn trích dòng 100–105:

```ts
export const REQUEST_TIMEOUT_MS = 10_000;
/** A capture also waits for the reply, and an AI reading a photo needs longer. */
export const REPLY_TIMEOUT_MS = 30_000;
/** SRS FR-TXN-05: automatic retry delays (5 s, 30 s, 2 min, 10 min, 1 h), then manual. */
export const RETRY_BACKOFF_SECONDS = [5, 30, 120, 600, 3600] as const;
export const MAX_AUTO_ATTEMPTS = RETRY_BACKOFF_SECONDS.length;
```

Mở [app/src/services/evesense/dispatcher.ts:406](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L406). Đoạn trích dòng 406–407:

```ts
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), REPLY_TIMEOUT_MS);
```

**Nếu thầy hỏi xoáy:**

- **“Timeout rồi retry có trùng không?”** — Có thể server đã xử lý trước khi client hết giờ. Giữ eventId và thực thi chống trùng ở nơi nhận là lý do quan trọng; client không tự cam kết exactly-once.

**Giới hạn cần nói đúng:** Không nói abort là rollback hay hủy chắc chắn tác vụ đã chạy trên workflow.

**Thứ tự show:** Mở boundary để phân biệt lỗi render; mở controller/timer để giải thích lỗi mạng.

<a id="q48"></a>

#### Q48. 191 bộ/3.871 ca test nói lên điều gì? Có phải nghiệm thu thật chưa?

**Báo cáo:** [tr. 43](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=44), [tr. 44](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=45).

**Câu trả lời nói thẳng:**

> Theo hồ sơ kiểm thử được báo cáo, lint và TypeScript đạt; Jest đạt 191 bộ, 3.871 ca. Gateway HTTP có 14 kiểm tra đạt với workflow đích giả lập local. Đây là bằng chứng theo từng môi trường, chưa thay thế UAT trên máy thật hay xác nhận hệ thống đích thật.

**Luồng logic:**

1. Phân biệt kiểm tra tĩnh: lint và tsc.
2. Phân biệt test tự động app với chạy trên thiết bị.
3. Phân biệt HTTP thật tới Gateway local với workflow thật bên ngoài.
4. Kiểm tra Make ping riêng, chưa suy ra đã ghi Sheets.
5. Đề xuất UAT để kiểm chứng quyền, mạng, draft và dữ liệu đích.

**Giải thích để hiểu code:** Nhóm Jest: UI/store/nav 69; capture/queue/device 49; Gateway/security/storage 29; AI/routing 25; mẫu/blueprint 19. Tổng 191. Hồ sơ lần chạy lại ghi 134,972 giây và có cảnh báo open handle sau khi pass. Không gọi đó là một kết quả đã chạy lại trong lượt tạo MD.

**Code để show:**

Mở [app/src/services/evesense/deliveryStatus.ts:4](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/deliveryStatus.ts#L4). Đoạn trích dòng 4–11:

```ts
export function classifyCloudResponse(data: unknown, eventId: string): ProcessingState {
  if (!data || typeof data !== 'object') return 'accepted';
  const reply = data as Record<string, unknown>;
  if (reply.eventId !== undefined && reply.eventId !== eventId) return 'unknown';
  if (reply.status === 'REVIEW_REQUIRED') return 'review_required';
  if (reply.status === 'ERROR' || reply.status === 'FAILED') return 'remote_error';
  if (reply.eventId === eventId && (reply.status === 'SUCCESS' || reply.status === 'COMPLETED')) return 'completed';
  return 'accepted';
```

**Nếu thầy hỏi xoáy:**

- **“Show một điều kiện có thể kiểm thử?”** — Dùng classifier: thiếu eventId chỉ accepted; sai eventId unknown; đúng eventId và SUCCESS mới completed. Đây là logic chức năng để đối chiếu, không phải đoạn test tự động được trích trong tài liệu này.

**Giới hạn cần nói đúng:** Các con số là kết quả lịch sử trong báo cáo/log, không phải chạy mới. Bộ tài liệu này không thực hiện build/test app.

**Thứ tự show:** Mở Bảng 5.1–5.2 trước, rồi code chức năng cụ thể nếu thầy hỏi tiêu chí; không mở ngẫu nhiên log dài.

<a id="q49"></a>

#### Q49. Nêu một lỗi thật, nguyên nhân và cách sửa. Có code để chỉ không?

**Báo cáo:** [tr. 43](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=44), [tr. 44](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=45).

**Câu trả lời nói thẳng:**

> Một lỗi được báo cáo là bóng thẻ kính Android bị lem. Hướng khắc phục là điều chỉnh cách dựng bề mặt/elevation và các lớp thẻ. Helper Liquid hiện tắt elevation và dùng boxShadow, là điểm code rõ để giải thích lựa chọn dựng bóng.

**Luồng logic:**

1. Mô tả thao tác và biểu hiện nhìn thấy.
2. Chỉ lớp bề mặt/thẻ liên quan.
3. Giải thích sự khác nhau giữa elevation và cách dựng bóng hiện tại.
4. Show đoạn code kiểm soát bề mặt.
5. Nêu cách kiểm tra lại trên Android và giới hạn bằng chứng đang có.

**Giải thích để hiểu code:** Báo cáo còn ghi lỗi nút Gửi PR #32, số tiền mất khỏi draft PR #12, tiêu đề chat PR #13 và header/back. Đó là ghi nhận lịch sử; đoạn code hiện tại không tự chứng minh tác giả hoặc toàn bộ diff của từng PR. Không gán một helper thành toàn bộ bản vá.

**Code để show:**

Mở [app/src/constants/liquid.ts:23](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/constants/liquid.ts#L23). Đoạn trích dòng 23–39:

```ts
  return {
    borderWidth: 0,
    borderColor: 'transparent',
    shadowColor: 'transparent',
    shadowOpacity: 0,
    elevation: 0,
    boxShadow: [
      { offsetX: 0, offsetY: 1, blurRadius: 0, color: glint, inset: true },
      { offsetX: 0, offsetY: 0, blurRadius: 0, spreadDistance: 1, color: rim, inset: true },
      ...(quiet ? [] : [
        {
          offsetX: 0,
          offsetY: floating ? 12 : 8,
          blurRadius: floating ? 30 : 22,
          color: `${shade}${isDark ? '66' : floating ? '2E' : '1C'}`,
        },
        { offsetX: 0, offsetY: 1, blurRadius: 4, color: `${shade}${isDark ? '33' : '12'}` },
```

Mở [app/src/components/common/AppButton/AppButton.tsx:24](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L24). Đoạn trích dòng 24–29:

```tsx
const AppButtonComponent: React.FC<AppButtonProps> = ({
  title,
  variant: requestedVariant = 'primary',
  size: propSize,
  loading = false,
  disabled = false,
```

**Nếu thầy hỏi xoáy:**

- **“Sửa xong đã kiểm tra thế nào?”** — Chỉ nêu điều có hồ sơ. Báo cáo ghi có kiểm thử hồi quy cho nút Gửi; nếu cần tên ca/diff cụ thể thì phải mở đúng bằng chứng thay vì bịa.

**Giới hạn cần nói đúng:** Không tự dựng câu chuyện nguyên nhân đã debug nếu chỉ có báo cáo kết quả. Chọn lỗi mình trực tiếp nắm được khi trả lời vai cá nhân.

**Thứ tự show:** Ưu tiên một lỗi UI có thể nhìn lại và một file ngắn; tránh kể năm lỗi nhưng không theo được code.

<a id="q50"></a>

#### Q50. Điểm chưa hoàn thành là gì? Nếu làm tiếp, em ưu tiên gì?

**Báo cáo:** [tr. 37](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=38), [tr. 38](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=39), [tr. 42](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=43), [tr. 44](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=45), [tr. 45](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=46), [tr. 59](EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf#page=60).

**Câu trả lời nói thẳng:**

> Giới hạn lớn là chưa có build/UAT iOS và chưa chứng minh toàn bộ workflow thật đã ghi dữ liệu nghiệp vụ. Em ưu tiên làm khớp đặc tả với code, UAT Android trên máy thật, đối chiếu eventId với log/dữ liệu đích, rồi hoàn thiện module và kiểm thử iOS.

**Luồng logic:**

1. Xác định một luồng có tiêu chí hoàn thành rõ.
2. Chuẩn bị dữ liệu và kết nối demo được phép sử dụng.
3. Kiểm tra quyền, mạng yếu/mất mạng, retry và draft trên thiết bị.
4. Đối chiếu request/response với log workflow và bản ghi ở đích.
5. Build iOS và bổ sung những module còn thiếu, sau đó kiểm thử riêng.

**Giải thích để hiểu code:** Info.plist có mô tả quyền không đồng nghĩa tính năng native đã được viết và nghiệm thu. Nền React Native tạo khả năng dùng chung mã; kết quả chạy từng nền tảng phải có bằng chứng riêng.

**Code để show:**

Mở [app/ios/ReactNative/Info.plist:46](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/ios/ReactNative/Info.plist#L46). Đoạn trích dòng 46–53:

```xml
	<key>NSCameraUsageDescription</key>
	<string>EveSense sử dụng máy ảnh để quét văn bản, nhận diện tài liệu và chụp ảnh đa phương thức phục vụ tự động hóa.</string>
	<key>NSPhotoLibraryUsageDescription</key>
	<string>EveSense cho phép bạn chọn ảnh để đính kèm tác vụ khi bạn yêu cầu.</string>
	<key>NSSpeechRecognitionUsageDescription</key>
	<string>EveSense chuyển giọng nói thành văn bản khi bạn bật nhập bằng giọng nói.</string>
	<key>NSMicrophoneUsageDescription</key>
	<string>EveSense sử dụng micro để thu âm giọng nói ghi chú nhanh cho các tác vụ.</string>
```

Mở [app/src/services/device/eveSenseDevice.ts:38](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/device/eveSenseDevice.ts#L38). Đoạn trích dòng 38–51:

```ts
const native: EveSenseDeviceNative | undefined =
  Platform.OS === 'android' ? NativeModules.EveSenseDevice : undefined;

const WIDGET_ACTIONS = ['open', 'voice', 'camera', 'write', 'expense'] as const;
export type WidgetAction = (typeof WIDGET_ACTIONS)[number];

/** The shortcut tapped on the home screen widget, returned once. */
export async function consumeWidgetAction(): Promise<WidgetAction | undefined> {
  const action = await native?.consumeWidgetAction?.();
  return WIDGET_ACTIONS.find(item => item === action);
}

export async function pinCaptureWidget(): Promise<boolean> {
  return (await native?.pinWidget?.()) ?? false;
```

**Nếu thầy hỏi xoáy:**

- **“Nếu thầy yêu cầu chạy iOS ngay?”** — Em trình bày đúng phạm vi hiện có: Android là nền tảng đã có ảnh/bản dựng trong hồ sơ, iOS chưa có bằng chứng nghiệm thu; không giả lập kết quả hoặc coi khai báo quyền là chạy thành công.

**Giới hạn cần nói đúng:** Không hứa một mốc hoàn thành hoặc mức độ hỗ trợ thiết bị chưa được nhóm chốt.

**Thứ tự show:** Kết lại bằng một kế hoạch kiểm chứng cụ thể và phần đã chạy được; dùng kịch bản demo trong phụ lục A.6 làm căn cứ.


## 5. Những chỗ báo cáo và mã hiện tại cần phân biệt

Bảng này giúp ứng biến trung thực khi thầy mở đúng ngoại lệ. Đây là kết quả đọc tài liệu/mã, không phải bản vá hoặc biên bản test mới. Một số dòng là khác biệt rõ; một số là giới hạn hoặc cách diễn đạt cần làm chính xác.

| Nội dung trong báo cáo | Điều mã hiện tại cho thấy | Cách nói khi được hỏi |
|---|---|---|
| Tr. 19, E2: không ghi được hàng đợi thì không gửi | dispatcher bắt lỗi enqueue, đặt outboxWriteFailed và vẫn đi tiếp tới fetch nếu các điều kiện còn lại cho phép | “Ngoại lệ này chưa khớp đặc tả; luồng thường cố lưu trước, nhưng mã hiện vẫn thử gửi nếu outbox lỗi.” |
| Tr. 22: lịch sử chỉ metadata, không lưu nội dung | Schema journal còn có reply và followUps; record có workflowReplyOf | “Journal lưu metadata và phần phản hồi/gợi ý được chọn; không nên gọi hoàn toàn không có nội dung.” |
| Tr. 26: giữ bản nháp rồi mở lại còn nguyên ảnh | captureDrafts chỉ giữ ảnh draft trong giới hạn MAX_IMAGE_CHARS và có phạm vi dữ liệu riêng | “Có cơ chế giữ draft, nhưng việc giữ tài nguyên có giới hạn; không khẳng định mọi ảnh lớn đều được giữ.” |
| Tr. 28: diễn đạt token lấy từ theme.ts | Màu có colors.ts, bề mặt có liquid.ts/appleTheme.ts, hook tính theme | “Bộ token ở constants và hook theme, không chỉ duy nhất một file.” |
| Tr. 30: 48 nhóm component, 33 preview | Đếm lại khớp 48 thư mục và 33 id catalog; số export có thể khác | “Hai con số có đơn vị đếm khác nhau; không dùng Object.keys để suy ra số thư mục.” |
| Tr. 39: kho bảo mật cho thông tin xác thực | connectionSecrets có vault marker khi vault tồn tại và fallback giữ giá trị thường khi không có vault | “Khả năng bảo vệ phải nói theo nền tảng/nhánh; iOS chưa có bằng chứng tương đương.” |
| Tr. 6 và tài liệu kế thừa có UC/gói/phân cấp | Báo cáo loại UC-13 gói/kích hoạt khỏi kết quả hoàn thành; một số đặc tả còn tên vai trò/gói gốc | “Phần đặc tả kế thừa không được dùng để tuyên bố tính phí/kích hoạt đã xây dựng đầy đủ.” |
| Báo cáo nêu New Architecture | Module thiết bị đang chỉ dùng ReactContextBaseJavaModule và ReactMethod | “Không suy từ cấu hình kiến trúc sang khẳng định mọi module là TurboModule codegen.” |

### 5.1 Khi thầy chỉ ra chỗ chưa khớp

> “Đúng ở nhánh này, đặc tả trong báo cáo mô tả …, còn implementation hiện tại thực hiện … như điều kiện ở dòng này. Em phân biệt kết quả đã có với yêu cầu cần hoàn thiện. Hướng xử lý tiếp là thống nhất chính sách và bổ sung kiểm tra cho nhánh đó.”

Không tranh luận rằng report tự làm code đúng hoặc code hiện tại tự làm đặc tả mất giá trị. Nêu khác biệt cụ thể và ảnh hưởng; không tự sửa gấp nếu chưa có yêu cầu.

### 5.2 Những câu dễ nói quá và cách diễn đạt có căn cứ

| Tuyên bố dễ sai | Cách nói có bằng chứng |
|---|---|
| “Ứng dụng đã hoàn thiện Android và iOS như nhau.” | “Mã dùng chung; bằng chứng triển khai/ảnh/test hiện tập trung Android. iOS chưa build/UAT trong hồ sơ.” |
| “HTTP 200 là đã lưu nghiệp vụ.” | “HTTP đã phản hồi; completed cần kiểm tra eventId và status theo classifier.” |
| “Giữ eventId là chắc chắn không bao giờ trùng.” | “Giữ mã hỗ trợ chống trùng; đích/Gateway phải thực thi và cần kiểm chứng.” |
| “Đóng app vẫn gửi đúng giờ.” | “Auto sender hiện foreground; mở lại kiểm tra mục đến hạn.” |
| “Mọi state/bí mật đều nằm trong AsyncStorage an toàn.” | “Store chọn trường persist; secret có vault adapter và giới hạn theo nền tảng.” |
| “Dùng selector thì màn không render do state khác.” | “Subscription selector có phạm vi riêng, nhưng useThemeMode hiện đọc toàn store.” |
| “Có lazy loading bằng Suspense.” | “Ví dụ thực có lazy require cho một số thư viện; chưa chứng minh React.lazy/Suspense.” |
| “191 bộ pass là nghiệm thu dịch vụ thật.” | “Đó là test tự động; Gateway HTTP có đích local giả lập và Make ping chưa chứng minh ghi dữ liệu.” |
| “History không có nội dung.” | “Schema hiện có thêm reply/followUps ngoài metadata.” |
| “Ảnh draft lúc nào cũng giữ nguyên.” | “Service draft có giới hạn ảnh và dữ liệu được lưu.” |
| “Có ảnh Figma/BPMN là chức năng đã chạy.” | “Đó là bằng chứng thiết kế; runtime cần bằng chứng riêng.” |
| “Có Info.plist là đã hỗ trợ camera iOS hoàn chỉnh.” | “Đó là khai báo quyền; vẫn cần module, build và UAT.” |

## 6. Kịch bản show code và trình diễn

### 6.1 Thứ tự ghim tab IDE

1. components/common/AppButton/AppButton.tsx — props, trạng thái, accessibility.
2. components/common/AppButton/styles.ts — token và StyleSheet.
3. screens/Details/components/StorybookShowcase/StorybookShowcase.tsx — catalog/filter.
4. screens/AppearanceSettings/AppearanceSettingsScreen.tsx — điểm phát sinh đổi theme.
5. hooks/useThemeMode.ts — tính isDark, bảng màu và bề mặt.
6. hooks/useAppStore.ts — action, persistence, partialize, hydration.
7. screens/EveSenseHome/EveSenseHomeScreen.tsx — handler confirm và widget.
8. screens/EveSenseHome/captureSend.ts — validation/payload.
9. services/evesense/dispatcher.ts — timeout, outbox, HTTP, phản hồi.
10. services/evesense/deliveryStatus.ts — điều kiện hoàn tất ngắn gọn.
11. services/evesense/queueSync.ts — retry và giữ eventId.
12. Android CaptureWidgetProvider / WidgetActionActivity / EveSenseDeviceModule — đường native.

Tên đầy đủ và link bấm có trong chỉ mục mã nguồn cuối tài liệu. Không cần mở tất cả cùng lúc; ghim khoảng 5–7 tab theo phần chuẩn bị trình bày.

### 6.2 Demo 5–7 phút đề xuất

| Mốc tương đối | Thao tác | Nói gì | Code sẵn sàng mở |
|---|---|---|---|
| 0:00–0:40 | Giới thiệu Home và bốn tab | Bài toán, phần Tuấn, luồng người dùng | MainTabs |
| 0:40–1:40 | Storybook: chọn nút, đổi trạng thái | 48 thư mục/33 preview; props và component chung | StorybookShowcase, AppButton |
| 1:40–2:30 | Đổi Light/Dark và bề mặt | Tách theme mode với style; action → store → hook → UI | AppearanceSettings, useThemeMode |
| 2:30–4:10 | Mở tác vụ, nhập/chụp, xem lại | Guard, validation, payload, nơi nhận | Home, captureSend |
| 4:10–5:20 | Gửi tới kết nối demo có sẵn, mở Activity | Outbox, HTTP, trạng thái trung thực và lịch sử | dispatcher, deliveryStatus |
| 5:20–6:20 | Nếu phù hợp, widget hoặc chỉ code native | PendingIntent → Activity → Module → hook | Bốn file widget |
| 6:20–7:00 | Nêu kết quả và giới hạn | Test tự động, Make/Gateway, iOS và việc tiếp theo | Chương 5, Q48–Q50 |

Các mốc là gợi ý ôn, không phải số đo thời gian thao tác đã nghiệm thu. Kết nối/thao tác ngoài hệ thống chỉ thực hiện khi đã chuẩn bị trong buổi demo.

### 6.3 Bám sáu bước trong phụ lục A.6, trang 59

1. Mở Ghi nhận, giới thiệu tab nổi và tác vụ nhanh.
2. Mở mẫu hoặc sheet trò chuyện; nhập/chụp/ghi âm và xem lại bản nháp.
3. Minh họa chọn nơi nhận và hỏi lại khi thiếu thông tin.
4. Gửi, sang Hoạt động xem trạng thái, hồ sơ và dữ liệu trên máy.
5. Mở Cài đặt/Giao diện của tôi; phần tài khoản/quyền Gateway chỉ giới thiệu trong phạm vi phối hợp.
6. Trong bản dev mở StorybookShowcase và đổi biến thể.

Nếu phần do thành viên khác phụ trách chính được demo, nói đúng vai trò tích hợp của mình. Không biến một response giả lập thành bằng chứng đã chạy workflow thật.

### 6.4 Nếu chỉ có 2 phút show code

- 20 giây: AppButton — props và loading/disabled.
- 25 giây: useThemeMode — công thức isDark và token.
- 35 giây: Home — guard, validation và lời gọi dispatchTrackedTask.
- 25 giây: dispatcher — outbox trước HTTP và ngoại lệ ghi lỗi.
- 15 giây: deliveryStatus — HTTP thành công khác completed.

### 6.5 Theo một lần gửi bằng năm câu

> “Người dùng xác nhận bản nháp ở Home. Handler chặn gửi đồng thời, kiểm tra dữ liệu và dựng payload có eventId. Lớp dispatchTrackedTask bao phần minh chứng và ghi journal, còn dispatcher xử lý đường gửi và cố ghi outbox trước HTTP. Lỗi tạm được xếp lịch retry khi app hoạt động; phản hồi thành công được đối chiếu mã sự kiện và trạng thái nghiệp vụ. Cuối cùng UI hiện accepted/completed/review/error phù hợp và Activity đọc lịch sử.”

## 7. Bảng ứng biến khi thầy đổi điều kiện

| Tình huống | Luồng/kết quả cần giải thích | Mở câu |
|---|---|---|
| Người dùng chưa cấp camera | Kiểm tra/xin quyền; từ chối thì báo lỗi và không coi có ảnh mới | Q23 |
| Đóng sheet lúc xin quyền micro | Session kiểm tra disposed; dọn tài nguyên và không tiếp tục ghi cho draft đã đóng | Q24 |
| Không có chữ nhưng có ảnh | Có thể hợp lệ theo mẫu; validation xét đa phương thức | Q26 |
| Bấm gửi liên tiếp | sendingRef chặn lượt đồng thời; state cập nhật loading | Q27 |
| Chọn chỉ lưu trên máy | Nhánh local theo cấu hình; không tự coi là đã gửi cloud | Q29 |
| HTTP 200 không có JSON | Classifier cho accepted khi dữ liệu không phải object; UI cần trạng thái phù hợp | Q30 |
| HTTP 200, SUCCESS nhưng thiếu eventId | Chưa đủ điều kiện completed | Q30 |
| Phản hồi eventId khác | unknown; không gán hoàn tất cho sự kiện hiện tại | Q30 |
| REVIEW_REQUIRED | Cần bổ sung/xem lại; phân biệt với confirm callback | Q30, Q36 |
| Outbox đầy | Enqueue báo lỗi, không ghi đè; dispatcher hiện có nhánh vẫn thử gửi | Q31 |
| HTTP 400 | Không tự retry theo nhóm lỗi tạm | Q32 |
| HTTP 408/429/503 | Xét retry; Retry-After lớn hơn được tôn trọng | Q32 |
| Client timeout nhưng server đã xử lý | Không biết chắc server dừng; retry giữ eventId và cần đích chống trùng | Q34, Q47 |
| Đến giờ hẹn khi app không active | Chờ app hoạt động lại; không hứa gửi nền đúng giờ | Q33 |
| Kết nối cloud đã bị xóa | Resend giữ đích ban đầu; không tùy tiện chuyển sang workflow cá nhân khác | Q33 và queueSync |
| Có draft đang mở rồi bấm widget | Home ưu tiên draft; lối tắt mới có thể bị bỏ qua theo nhánh | Q37 |
| Nhiều lần bấm widget/process chết | Pending là một ô RAM, không phải queue bền | Q37 |
| Thiếu module native/launcher không hỗ trợ | Adapter trả giá trị không khả dụng hoặc false theo hàm | Q38 |
| Share từ ứng dụng khác | Nhận vào draft để xem lại; không tự gửi | Q39 |
| Hết thời gian bảng HITL | Không tự chọn; yêu cầu có thể trả lời sau ở Hoạt động | Q36 |
| Callback 404/410 | Mark expired; không gọi đó là gửi lựa chọn thành công | Q36 |
| Backup sai mật khẩu/schema | Báo lỗi; không áp dụng preview không hợp lệ | Q41 |
| Xóa history | Chỉ journal local; không tự xóa bản ghi hệ thống đích | Q35 |
| Thầy yêu cầu iOS | Trình bày phạm vi chưa build/UAT, không suy từ quyền trong Info.plist | Q50 |

## 8. Kết quả kiểm thử: bảng dùng để nói chính xác

| Mức bằng chứng | Kết quả ghi trong hồ sơ | Cách diễn giải |
|---|---|---|
| ESLint | 0 lỗi, 0 cảnh báo | Đạt quy tắc kiểm tra tĩnh trong lần ghi nhận |
| TypeScript | tsc --noEmit đạt | Đạt kiểm tra kiểu, không thay validation runtime |
| Jest app | 191/191 bộ; 3.871/3.871 ca | Kiểm thử tự động app theo môi trường test |
| Chạy lại Jest trong hồ sơ | --runInBand; 134,972 giây; cảnh báo open handle sau khi pass | Kết quả pass không loại bỏ việc cần điều tra open handle |
| Nhóm UI/store/nav | 69 bộ | Component, layout, điều hướng, theme, i18n và tiện ích |
| Nhóm capture/queue/device | 49 bộ | Thu nhận, gửi lại, HITL, widget, share, reminder |
| Nhóm Gateway/security/storage | 29 bộ | Kết nối, bảo vệ và lưu trữ theo phạm vi kiểm tra |
| Nhóm AI/routing | 25 bộ | Router, rewrite, phân tích và đồ thị |
| Nhóm template/blueprint | 19 bộ | Mẫu, trường dữ liệu và blueprint |
| Gateway HTTP | 14 kiểm tra đạt | HTTP thật tới Gateway local, workflow phía sau giả lập |
| Make ping thật | HTTP 200, khoảng 1,64 giây; thiếu eventId/aiReply | Bằng chứng kết nối, chưa chứng minh hoàn tất nghiệp vụ |
| Android UAT toàn bộ | Cần thực hiện/hoàn thiện theo báo cáo | Không gọi ảnh giao diện là biên bản nghiệm thu toàn bộ |
| iOS build/UAT | Chưa có bằng chứng trong hồ sơ | Giới hạn cần nêu trực tiếp |

Không cộng 14 kiểm tra Gateway vào 3.871 ca Jest rồi trình bày như một lần chạy thống nhất. Không suy ra phần trăm code coverage từ số bộ/ca.

## 9. Thuật ngữ cần nói được bằng lời

| Thuật ngữ | Cách giải thích ngắn | Ví dụ trong repo |
|---|---|---|
| Component | Khối giao diện nhận dữ liệu và trả UI | AppButton |
| Props | Dữ liệu/callback từ nơi dùng truyền vào component | title, loading, onPress |
| State | Dữ liệu thay đổi ảnh hưởng giao diện | searching, query |
| Hook | Hàm tổ chức logic dùng theo quy tắc React | useThemeMode |
| Store | Nơi quản lý state dùng chung | useAppStore |
| Selector | Hàm chọn phần state cần theo dõi | state => state.language |
| Persistence | Giữ dữ liệu qua lần đóng/mở app | persist + AsyncStorage |
| Hydration | Nạp dữ liệu lưu vào state runtime | loading/ready/error |
| Schema runtime | Kiểm tra dữ liệu thật khi chương trình chạy | backupSchema.parse |
| Design token | Giá trị thiết kế dùng chung | Spacing, Typography, Colors |
| Atomic Design | Phân nhóm UI theo vai trò và mức ghép | Atoms/Molecules/Organisms/Templates |
| StorybookShowcase | Catalog/preview component có trong app | Lọc nhóm và đổi props |
| ThemeMode | Chọn sáng/tối/theo hệ thống | system/light/dark |
| ThemeStyle | Chọn cách dựng bề mặt | default/apple-glass/liquid |
| Navigation stack | Chuỗi màn mở/chuyển/quay lại | AppNavigator |
| Tab | Nhóm màn chính đổi qua thanh tab | MainTabs |
| Bottom sheet | Bảng UI trượt giữ ngữ cảnh | MultimodalDialogueSheet |
| Draft | Nội dung còn đang soạn | captureDrafts |
| Payload | Dữ liệu gửi cho service/đích | DispatchTaskPayload |
| Event ID | Mã liên kết một sự kiện qua gửi và phản hồi | eventId |
| Outbox | Hàng dữ liệu được quản lý để gửi/hẹn/retry | offlineQueue |
| Backoff | Khoảng chờ tăng dần khi thử lại | RETRY_BACKOFF_SECONDS |
| Retry-After | Nơi nhận yêu cầu chờ trước lần thử tiếp | nextAttemptAt |
| Idempotency | Cùng một yêu cầu được xử lý lại mà đích tránh lặp hiệu ứng theo thiết kế | Cần thực thi ở Gateway/workflow |
| Fingerprint nội dung | Dấu nhận diện dùng cảnh báo bản mới có nội dung lặp | duplicateGuard |
| Journal/history | Ghi lại kết quả các lần ghi nhận | dispatchHistory |
| Business acknowledgement | Xác nhận nghiệp vụ khớp sự kiện | completed theo classifier |
| HITL | Người dùng tham gia quyết định/xác nhận | confirm callback |
| Native module | Cầu gọi khả năng Kotlin từ JS | EveSenseDeviceModule |
| PendingIntent | Thao tác Android được hệ thống thực hiện khi kích hoạt | Widget tap |
| AppState | Trạng thái foreground/background của app | useOutboxAutoSync |
| Debounce | Đợi sau chuỗi thay đổi liên tiếp rồi cập nhật | useDebounce |
| Throttle | Giới hạn tần suất cập nhật/gọi | useThrottleCallback |
| Memoization | Giữ kết quả/tham chiếu theo điều kiện phụ thuộc | useMemo/useCallback |
| ErrorBoundary | UI dự phòng cho lỗi cây render con | ErrorBoundary |
| AbortController | Tín hiệu hủy phía client cho request | dispatcher |
| UAT | Kiểm tra chấp nhận theo kịch bản trên môi trường sử dụng | Kế hoạch cần chạy bổ sung |
| Mock | Thành phần giả lập phục vụ kiểm thử | Workflow đích local trong kiểm tra Gateway |

## 10. Khi gặp câu chưa biết hoặc chưa có bằng chứng

### 10.1 Chưa nhớ dòng code

> “Em nhớ điểm bắt đầu là handler … và service … Em mở đúng hàm để chỉ điều kiện, tránh nói nhầm theo trí nhớ.”

Dùng tìm kiếm theo tên hàm ở chỉ mục. Không tìm toàn repo bằng từ khóa rất rộng khi đã biết screen/service.

### 10.2 Câu đi vào mảng của thành viên khác

> “Phần này bạn … phụ trách chính. Em phụ trách nền tảng/tích hợp giao diện và biết luồng vào/ra là … Chi tiết nội bộ của module em cần mở đúng implementation để trả lời chính xác.”

Vẫn giải thích giao tiếp nếu nắm được; không nhận công hoặc né toàn bộ phần liên quan.

### 10.3 Cần bằng chứng chạy thật nhưng hiện chỉ có mock

> “Bằng chứng hiện tại là HTTP thật với thành phần đích giả lập. Em chưa có đối chiếu dữ liệu thật ở dịch vụ đích cho kịch bản này, nên chưa kết luận đã nghiệm thu đầy đủ.”

### 10.4 Repo chưa thể hiện điều thầy hỏi

> “Chưa có bằng chứng trong repo/hồ sơ em đang đối chiếu để khẳng định điều đó. Phần đang có thực hiện …; để kết luận thêm cần kiểm tra …”

### 10.5 Đề xuất sửa ngay trong buổi hỏi

> “Em xác định được nhánh cần thay đổi ở … và ảnh hưởng là … Để sửa đúng cần thống nhất hành vi mong muốn và kiểm tra lại nhánh liên quan.”

Bộ ôn này không tự sửa core/base hoặc dựng một bản vá chưa được yêu cầu.

## 11. Chỉ mục 50 câu

- [Q01. Em phụ trách những gì? Chỉ ra phần em làm trong sản phẩm.](#q01)
- [Q02. EveSense giải quyết việc gì? App khác workflow ở đâu?](#q02)
- [Q03. Tại sao chọn React Native và TypeScript thay vì viết hai app riêng?](#q03)
- [Q04. Kiến trúc app gồm những lớp nào? Vì sao tách màn hình và service?](#q04)
- [Q05. Có dùng SQL không? Cấu hình, hàng đợi và dữ liệu nghiệp vụ nằm ở đâu?](#q05)
- [Q06. Báo cáo ghi New Architecture; các module của em đều là TurboModule à?](#q06)
- [Q07. Atomic Design được áp dụng thế nào? Sao AppButton lại là Molecule?](#q07)
- [Q08. 48 component nhưng Storybook chỉ có 33: thiếu 15 component à?](#q08)
- [Q09. Component tái sử dụng bằng props ra sao? Loading khác disabled thế nào?](#q09)
- [Q10. Tại sao tách styles.ts và dùng design token?](#q10)
- [Q11. ScreenWrapper và AppScreenLayout khác nhau thế nào?](#q11)
- [Q12. StorybookShowcase tự hoạt động ra sao? Có xuất hiện trong bản người dùng không?](#q12)
- [Q13. Luồng đổi Light/Dark/System cụ thể thế nào?](#q13)
- [Q14. Flat, Apple Glass và Liquid khác gì? Lỗi bóng Android sửa ở đâu?](#q14)
- [Q15. Cỡ chữ, accessibility và trạng thái UI được xử lý thế nào?](#q15)
- [Q16. Khi nào dùng useState, khi nào dùng useAppStore?](#q16)
- [Q17. Zustand persist, partialize và migrate có nhiệm vụ gì?](#q17)
- [Q18. Hydration là gì? Vì sao phải khóa điều khiển lúc mở app?](#q18)
- [Q19. Tại sao có năm selector? Có đảm bảo Settings chỉ render khi năm trường đổi không?](#q19)
- [Q20. Đổi ngôn ngữ chạy qua những bước nào?](#q20)
- [Q21. Bốn tab, stack và bottom sheet khác nhau thế nào trong app?](#q21)
- [Q22. Mẫu tác vụ khác tác vụ nhanh thế nào? Tạo xong được lưu ở đâu?](#q22)
- [Q23. Chụp ảnh và xin quyền thực hiện ở đâu? Người dùng từ chối thì sao?](#q23)
- [Q24. Ghi âm có những trạng thái nào? Đóng màn khi đang xin quyền xử lý sao?](#q24)
- [Q25. Bản nháp có giữ nguyên sau khi đóng không? Nháp khác outbox thế nào?](#q25)
- [Q26. App kiểm tra gì trước khi gửi? Nếu bản ghi rỗng thì sao?](#q26)
- [Q27. Bấm Gửi nhiều lần có sao không? Vì sao vừa có state vừa có ref?](#q27)
- [Q28. Payload gửi những gì? Vì sao có eventId và data.fields?](#q28)
- [Q29. Hai đường gửi khác Hybrid/Cloud/Trên thiết bị thế nào?](#q29)
- [Q30. HTTP 200 có phải Hoàn tất? Phản hồi sai eventId thì sao?](#q30)
- [Q31. Có phải luôn ghi outbox thành công rồi mới gửi? Nếu hàng đợi đầy thì sao?](#q31)
- [Q32. Lỗi nào được retry? Đợi bao lâu và thử tối đa mấy lần?](#q32)
- [Q33. App đóng rồi vẫn tự gửi đúng giờ/chờ Wi-Fi không?](#q33)
- [Q34. Chống bấm gửi trùng, retry cùng event và trùng nội dung khác nhau thế nào?](#q34)
- [Q35. Lưu lịch sử hoặc minh chứng lỗi có khiến app gửi lại dữ liệu lên cloud không?](#q35)
- [Q36. Hỏi lại của AI khác bảng HITL thế nào? 15 giây và 30 giây là gì?](#q36)
- [Q37. Bấm widget đi tới React Native bằng cách nào?](#q37)
- [Q38. JS gọi Kotlin thế nào? Thiếu module hoặc chạy iOS thì sao?](#q38)
- [Q39. Share từ ứng dụng khác vào EveSense có tự gửi không? content:// xử lý ra sao?](#q39)
- [Q40. Nhắc việc native khác hẹn gửi thế nào? Có báo đúng từng giây không?](#q40)
- [Q41. Sao lưu có phải copy toàn bộ AsyncStorage? Khôi phục có cần kiểm tra lại không?](#q41)
- [Q42. Quét QR xong có lưu kết nối luôn không? Kiểm tra gì trước?](#q42)
- [Q43. Thông tin bí mật có lưu thẳng vào AsyncStorage không?](#q43)
- [Q44. Danh sách dài tối ưu thế nào? Vì sao có nơi tắt removeClippedSubviews?](#q44)
- [Q45. Dự án có lazy loading bằng React.lazy và Suspense không?](#q45)
- [Q46. React.memo, useMemo, useCallback, debounce và throttle khác nhau thế nào?](#q46)
- [Q47. ErrorBoundary bắt được mọi lỗi không? Timeout có hủy nghiệp vụ trên server không?](#q47)
- [Q48. 191 bộ/3.871 ca test nói lên điều gì? Có phải nghiệm thu thật chưa?](#q48)
- [Q49. Nêu một lỗi thật, nguyên nhân và cách sửa. Có code để chỉ không?](#q49)
- [Q50. Điểm chưa hoàn thành là gì? Nếu làm tiếp, em ưu tiên gì?](#q50)

## 12. Chỉ mục mã nguồn để mở nhanh

Mỗi dòng là một file đã có block trích nguyên văn trong tài liệu. Các mốc dòng là vị trí bắt đầu của những đoạn đã chọn, không phải toàn bộ hàm.

| File | Các mốc mở nhanh |
|---|---|
| `app/android/app/src/main/java/com/reactnative/evesense/CaptureWidgetProvider.kt` | [dòng 14](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/CaptureWidgetProvider.kt#L14) |
| `app/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt` | [dòng 36](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt#L36), [dòng 62](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt#L62), [dòng 70](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseDeviceModule.kt#L70) |
| `app/android/app/src/main/java/com/reactnative/evesense/EveSenseReminderModule.kt` | [dòng 19](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/EveSenseReminderModule.kt#L19) |
| `app/android/app/src/main/java/com/reactnative/evesense/ReminderReceivers.kt` | [dòng 15](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/ReminderReceivers.kt#L15) |
| `app/android/app/src/main/java/com/reactnative/evesense/Reminders.kt` | [dòng 66](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/Reminders.kt#L66) |
| `app/android/app/src/main/java/com/reactnative/evesense/ShareReceiverActivity.kt` | [dòng 18](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/ShareReceiverActivity.kt#L18) |
| `app/android/app/src/main/java/com/reactnative/evesense/WidgetActionActivity.kt` | [dòng 13](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/android/app/src/main/java/com/reactnative/evesense/WidgetActionActivity.kt#L13) |
| `app/ios/ReactNative/Info.plist` | [dòng 46](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/ios/ReactNative/Info.plist#L46) |
| `app/src/components/common/AppButton/AppButton.tsx` | [dòng 24](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L24), [dòng 58](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L58), [dòng 140](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L140), [dòng 203](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L203), [dòng 222](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/AppButton.tsx#L222) |
| `app/src/components/common/AppButton/styles.ts` | [dòng 1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppButton/styles.ts#L1) |
| `app/src/components/common/AppScreenLayout/AppScreenLayout.tsx` | [dòng 29](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppScreenLayout/AppScreenLayout.tsx#L29) |
| `app/src/components/common/AppSearchBar/AppSearchBar.tsx` | [dòng 58](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppSearchBar/AppSearchBar.tsx#L58) |
| `app/src/components/common/AppText/AppText.tsx` | [dòng 18](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/AppText/AppText.tsx#L18) |
| `app/src/components/common/ErrorBoundary/ErrorBoundary.tsx` | [dòng 21](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/ErrorBoundary/ErrorBoundary.tsx#L21), [dòng 38](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/ErrorBoundary/ErrorBoundary.tsx#L38) |
| `app/src/components/common/OptimizedList/OptimizedList.tsx` | [dòng 48](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/OptimizedList/OptimizedList.tsx#L48) |
| `app/src/components/common/OptimizedList/constants.ts` | [dòng 1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/OptimizedList/constants.ts#L1) |
| `app/src/components/common/ScreenWrapper/ScreenWrapper.tsx` | [dòng 127](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/ScreenWrapper/ScreenWrapper.tsx#L127) |
| `app/src/components/common/index.ts` | [dòng 12](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/index.ts#L12), [dòng 51](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/index.ts#L51), [dòng 169](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/components/common/index.ts#L169) |
| `app/src/constants/liquid.ts` | [dòng 23](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/constants/liquid.ts#L23) |
| `app/src/hooks/useAppStore.ts` | [dòng 350](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L350), [dòng 496](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L496), [dòng 606](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L606), [dòng 700](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L700), [dòng 756](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L756), [dòng 798](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L798), [dòng 810](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useAppStore.ts#L810) |
| `app/src/hooks/useDebounce.ts` | [dòng 3](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useDebounce.ts#L3) |
| `app/src/hooks/useThemeMode.ts` | [dòng 137](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThemeMode.ts#L137), [dòng 146](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThemeMode.ts#L146), [dòng 160](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThemeMode.ts#L160) |
| `app/src/hooks/useThrottle.ts` | [dòng 44](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/hooks/useThrottle.ts#L44) |
| `app/src/navigation/AppNavigator.tsx` | [dòng 33](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/navigation/AppNavigator.tsx#L33), [dòng 43](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/navigation/AppNavigator.tsx#L43) |
| `app/src/navigation/MainTabs.tsx` | [dòng 78](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/navigation/MainTabs.tsx#L78) |
| `app/src/screens/AppearanceSettings/AppearanceSettingsScreen.tsx` | [dòng 217](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/AppearanceSettings/AppearanceSettingsScreen.tsx#L217), [dòng 230](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/AppearanceSettings/AppearanceSettingsScreen.tsx#L230) |
| `app/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx` | [dòng 26](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx#L26), [dòng 50](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx#L50), [dòng 55](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/StorybookShowcase.tsx#L55) |
| `app/src/screens/Details/components/StorybookShowcase/components/ComponentPreviewStage/ComponentPreviewStage.tsx` | [dòng 69](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/components/ComponentPreviewStage/ComponentPreviewStage.tsx#L69) |
| `app/src/screens/Details/components/StorybookShowcase/data/componentsCatalog.ts` | [dòng 35](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/Details/components/StorybookShowcase/data/componentsCatalog.ts#L35) |
| `app/src/screens/EveSenseHome/EveSenseHomeScreen.tsx` | [dòng 93](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L93), [dòng 389](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L389), [dòng 413](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L413), [dòng 424](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L424), [dòng 470](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/EveSenseHomeScreen.tsx#L470) |
| `app/src/screens/EveSenseHome/captureSend.ts` | [dòng 55](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/captureSend.ts#L55), [dòng 86](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/captureSend.ts#L86) |
| `app/src/screens/EveSenseHome/styles.ts` | [dòng 1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/styles.ts#L1) |
| `app/src/screens/EveSenseHome/useWidgetActions.ts` | [dòng 10](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseHome/useWidgetActions.ts#L10) |
| `app/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx` | [dòng 61](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L61), [dòng 179](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L179), [dòng 320](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/EveSenseSettingsScreen.tsx#L320) |
| `app/src/screens/EveSenseSettings/components/ConfigurationBackupPanel/ConfigurationBackupPanel.tsx` | [dòng 64](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/components/ConfigurationBackupPanel/ConfigurationBackupPanel.tsx#L64), [dòng 82](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseSettings/components/ConfigurationBackupPanel/ConfigurationBackupPanel.tsx#L82) |
| `app/src/screens/EveSenseShared/useOutboxAutoSync.ts` | [dòng 11](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/EveSenseShared/useOutboxAutoSync.ts#L11) |
| `app/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx` | [dòng 168](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/QuickTaskEditor/QuickTaskEditorScreen.tsx#L168) |
| `app/src/screens/TemplateLibrary/TemplateLibraryScreen.tsx` | [dòng 102](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/screens/TemplateLibrary/TemplateLibraryScreen.tsx#L102) |
| `app/src/services/device/eveSenseDevice.ts` | [dòng 38](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/device/eveSenseDevice.ts#L38) |
| `app/src/services/device/shareIn.ts` | [dòng 37](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/device/shareIn.ts#L37) |
| `app/src/services/evesense/archiveDispatch.ts` | [dòng 52](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/archiveDispatch.ts#L52) |
| `app/src/services/evesense/captureDrafts.ts` | [dòng 4](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L4), [dòng 20](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L20), [dòng 36](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L36), [dòng 61](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/captureDrafts.ts#L61) |
| `app/src/services/evesense/configurationBackup.ts` | [dòng 29](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/configurationBackup.ts#L29), [dòng 100](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/configurationBackup.ts#L100) |
| `app/src/services/evesense/deliveryStatus.ts` | [dòng 1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/deliveryStatus.ts#L1), [dòng 4](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/deliveryStatus.ts#L4) |
| `app/src/services/evesense/dispatchHistory.ts` | [dòng 35](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatchHistory.ts#L35), [dòng 58](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatchHistory.ts#L58), [dòng 92](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatchHistory.ts#L92) |
| `app/src/services/evesense/dispatcher.ts` | [dòng 86](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L86), [dòng 100](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L100), [dòng 103](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L103), [dòng 252](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L252), [dòng 406](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L406), [dòng 425](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L425), [dòng 553](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L553), [dòng 569](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L569), [dòng 613](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/dispatcher.ts#L613) |
| `app/src/services/evesense/duplicateGuard.ts` | [dòng 5](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/duplicateGuard.ts#L5), [dòng 38](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/duplicateGuard.ts#L38) |
| `app/src/services/evesense/fileAttachments.ts` | [dòng 1](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/fileAttachments.ts#L1) |
| `app/src/services/evesense/hitl.ts` | [dòng 52](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L52), [dòng 80](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L80), [dòng 133](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L133), [dòng 159](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/hitl.ts#L159) |
| `app/src/services/evesense/nativeMedia.ts` | [dòng 12](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/nativeMedia.ts#L12), [dòng 39](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/nativeMedia.ts#L39) |
| `app/src/services/evesense/offlineQueue.ts` | [dòng 219](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/offlineQueue.ts#L219) |
| `app/src/services/evesense/pairing.ts` | [dòng 86](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/pairing.ts#L86) |
| `app/src/services/evesense/queueSync.ts` | [dòng 128](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/queueSync.ts#L128), [dòng 174](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/queueSync.ts#L174) |
| `app/src/services/evesense/recordingSession.ts` | [dòng 3](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/recordingSession.ts#L3), [dòng 48](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/recordingSession.ts#L48), [dòng 87](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/evesense/recordingSession.ts#L87) |
| `app/src/services/security/connectionSecrets.ts` | [dòng 9](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/security/connectionSecrets.ts#L9), [dòng 37](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/security/connectionSecrets.ts#L37), [dòng 55](https://github.com/Tunhoclaptrinh/App-CrossPlatform/blob/8fa19b86191fcf27993fb2fb7be0ebcd5195a5ca/src/services/security/connectionSecrets.ts#L55) |
| `server/src/modules/dispatch/dispatch.controller.ts` | [dòng 15](https://github.com/Tunhoclaptrinh/EveSense-Gateway/blob/3e5e5a29de93d48c554c059b7d81182993ae1e8f/src/modules/dispatch/dispatch.controller.ts#L15) |
| `server/src/modules/forwarders/forwarders.service.ts` | [dòng 12](https://github.com/Tunhoclaptrinh/EveSense-Gateway/blob/3e5e5a29de93d48c554c059b7d81182993ae1e8f/src/modules/forwarders/forwarders.service.ts#L12) |

## 13. Ghi nhận đối chiếu của tài liệu ôn

- Đã đọc các phần liên quan của PDF chính: phân công, mục lục/phạm vi, UC-04/06/08, FR hàng đợi/lịch sử/HITL/draft, Chương 3–5 và phụ lục A.6.
- Đã đối chiếu trực tiếp 48 thư mục component và 33 mục catalog; PDF chính có 60 trang.
- Code block được lấy từ nguồn local, không tự viết lại giả làm code hiện có.
- Đường dẫn, giới hạn dòng, anchor câu hỏi và cấu trúc code fence được kiểm tra bằng script tài liệu; đó không phải kết quả test ứng dụng.
- Kết quả lint/tsc/Jest/Gateway/Make là dữ liệu lịch sử của hồ sơ 25/12/2026; lượt tạo tài liệu không chạy lại những phép thử này.
- Chỉ tạo file Markdown ôn tập trong .local đang được Git ignore; không thay báo cáo PDF/DOCX, mã app/server hoặc cấu hình Git.
- Khi mã thay đổi sau ngày lập, cần đối chiếu lại câu trả lời và số dòng trước buổi show.
