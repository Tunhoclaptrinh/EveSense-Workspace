# Round 7 — Hoàn thiện UI và kiểm thử trước bàn giao

Ngày lập: 20/12/2026. Gói giao việc cho hai thành viên còn lại trong team.
Đây là kế hoạch thực hiện; chưa phải kết quả nghiệm thu giao diện trên thiết bị.

## Phân công

| Thành viên | Trách nhiệm | Đầu vào giao việc | Đầu ra |
| --- | --- | --- | --- |
| Người 1 — UI | Rà và sửa chi tiết giao diện, tương tác cục bộ trên các màn hình EveSense; xử lý lỗi UI do người 2 tái hiện | [AGENT_1_UI.md](AGENT_1_UI.md) | Thay đổi UI nhỏ theo luồng, ảnh trước/sau, `UI_REPORT.md`, tài liệu đồng bộ |
| Người 2 — QA | Lập bằng chứng kiểm thử, tìm lỗi, bổ sung test hành vi còn thiếu, kiểm thử lại bản sửa | [AGENT_2_QA.md](AGENT_2_QA.md) | Test hồi quy, ma trận có kết quả, `QA_REPORT.md`, danh sách lỗi và phần chưa kiểm |

Đọc chung [TEST_MATRIX.md](TEST_MATRIX.md), `AGENTS.md`, `app/AGENTS.md`,
`.agents/skills/react-native-base/SKILL.md`, `docs/TEAM_SETUP.md` và quy tắc bảo vệ
code trước khi làm. Đường dẫn trong bộ này tính từ gốc workspace, trừ khi ghi khác.

## Cách phối hợp

1. Người 1 kiểm kê giao diện thực tế; người 2 kiểm tra baseline và độ phủ hành vi
   hiện có. Đối chiếu hai danh sách rồi thống nhất thứ tự lỗi cần sửa.
2. Ưu tiên P0 (crash, mất dữ liệu, gửi sai/gửi lặp), sau đó P1 (kẹt luồng, nút bị
   che, không dừng được ghi âm), rồi P2 (bố cục, chữ, phản hồi chạm, chuyển cảnh).
   Đây là tiêu chí phân loại, không khẳng định app hiện có các lỗi này.
3. Người 1 bàn giao từng luồng nhỏ; người 2 chạy lại ca liên quan và kiểm tra luồng
   liền kề. Không chờ sửa xong toàn bộ app mới bắt đầu kiểm thử lại.
4. Cuối đợt, người 1 tổng hợp ghi chú từ người 2 và cập nhật ba tài liệu bắt buộc
   trong app: `.agents/skills/react-native-base/SKILL.md`, `docs/CONVENTIONS.md`,
   `README.md`; cập nhật bản workspace tương ứng nếu ghi nhận đó được mirror.
5. Người 2 chạy bộ kiểm định cuối trên cùng phiên bản đã tích hợp. Báo cáo phải ghi
   commit SHA hoặc trạng thái working tree, thiết bị, cấu hình và thời điểm chạy.

## Quyền sở hữu file và Git

- Người 1 sửa `app/src/screens/` trong danh sách của prompt UI, khóa vi/en liên
  quan và tài liệu đồng bộ. Người 2 sở hữu `app/__tests__/`, kết quả ma trận và
  `QA_REPORT.md`. Không cùng sửa một file. Người 1 ghi yêu cầu test để người 2 làm.
- Lỗi cần sửa Core/Base, navigation, store, services, native, design tokens,
  dependencies hoặc `EveSenseShared` phải ghi riêng: bước tái hiện, tác động, file
  liên quan và đề xuất. Chỉ triển khai phần đó sau khi chủ dự án duyệt rõ phạm vi.
  Tiếp tục các hạng mục độc lập còn lại.
- Không bỏ nút/icon/tính năng; không xóa assertion hoặc vô hiệu hóa test/lint để
  đạt kết quả xanh. Không thêm state manager hoặc storage listener riêng.
- Hai người dùng hai checkout riêng có dependencies và nhánh tính năng ngắn từ
  `main`. Cách này theo chính sách hiện hành trong `AGENTS.md` và `TEAM_SETUP.md`;
  hướng dẫn cùng thư mục/cùng nhánh của round 3 không áp dụng cho checkout riêng.
  Không tạo checkout bằng `submodule update` đè lên công việc chưa commit.
- Nếu thực tế đang dùng chung một thư mục: giữ nhánh hiện có, chia file như trên,
  không tự switch/stash/reset/commit/push. Chủ dự án tích hợp sau khi review.
- Bộ giao việc này không yêu cầu tự commit, push, merge hay gửi tin cho người khác.
  Khi được giao phát hành: app trước, sau đó mới cập nhật gitlink workspace.

## Chạy kiểm định

Chạy từ gốc workspace, từng lệnh một; dùng khóa chung khi cùng máy để tránh nhiều
lint/tsc/Jest/native build tranh RAM. Không mở thêm emulator/Metro nếu đã có phiên
chạy. Nếu thiếu môi trường thì ghi blocked cụ thể, không đánh dấu pass.

```bash
flock /tmp/evesense-heavy.lock -c 'cd app && npm run lint -- --max-warnings=0'
flock /tmp/evesense-heavy.lock -c 'cd app && npx tsc --noEmit'
flock /tmp/evesense-heavy.lock -c 'cd app && npm test -- --runInBand'
pnpm run workspace:test
```

Khi đang sửa, chạy test liên quan trước; bộ đầy đủ chạy tại mốc bàn giao. Cài đặt
dependencies theo `TEAM_SETUP.md` bằng pnpm/lockfile có sẵn, không dùng `npm install`
để né lỗi. Không đổi cấu hình Jest hoặc thêm framework E2E trong đợt này.

## Điều kiện hoàn thành

- Các luồng trong ma trận có kết quả `PASS`, `FAIL`, `BLOCKED` hoặc `NOT RUN`, kèm
  cấu hình kiểm thử và bằng chứng. Ô chưa chạy luôn được tính là chưa xác minh.
- Không còn P0/P1 chưa xử lý trong phạm vi được duyệt. P0/P1 ở vùng cần duyệt hoặc
  không tái hiện được phải được nêu rõ là chặn nghiệm thu luồng liên quan.
- Mỗi lỗi đã sửa được QA kiểm lại; lỗi có thể kiểm tự động có test hồi quy phù hợp.
  Thay đổi thuần spacing/màu dùng ảnh đối chiếu, không viết test bám từng style.
- Có ảnh/video thao tác trên thiết bị cho các luồng UI đã sửa. Jest pass không
  thay thế bằng chứng bàn phím, bố cục, native permissions hoặc độ mượt.
- Lint 0 lỗi/0 cảnh báo, TypeScript sạch, toàn bộ Jest và workspace tests pass trên
  bản tích hợp. iOS/chạy thật workflow/FPS chỉ được kết luận khi có bằng chứng riêng.

## Baseline của lần lập gói

Kiểm ngày 20/12/2026, workspace HEAD `b931f97`, app HEAD `b804e5c` với working tree
app sạch; thay đổi trong lần này chỉ là tài liệu giao việc ở workspace.

| Kiểm định | Kết quả thực tế |
| --- | --- |
| `npm run lint -- --max-warnings=0` trong app | PASS, 0 lỗi/0 cảnh báo |
| `npx tsc --noEmit` trong app | PASS |
| `npm test -- --runInBand` trong app | PASS, 86 suites / 743 tests; vẫn có console warning `act(...)` |
| `pnpm run workspace:test` | FAIL, 15/19 pass, 4 ca setup lỗi `ENOENT` |
| UI/native/độ mượt trên thiết bị | NOT RUN trong lần lập gói |

Hai đầu việc đã có bằng chứng để QA kiểm tra trước:

- `app/__tests__/settings-subscreens.test.tsx:48`: đổi ngôn ngữ về vi bên ngoài
  `act(...)` sinh cảnh báo cập nhật React. Bổ sung xử lý lifecycle/cleanup đúng,
  không tắt console hoặc bỏ assertion. Bộ test vẫn pass.
- `scripts/setup-workspace.test.cjs`: cả bốn ca setup lỗi khi copy
  `.env.local.example` từ clone fixture sang `.env.local`. Chạy lại ngoài sandbox
  vẫn gặp lỗi; chưa xác định nguyên nhân vì sao file không có trong clone fixture.
  QA ghi riêng vấn đề tooling và đề xuất phạm vi sửa; không đổi scripts trong
  nhiệm vụ chỉ sở hữu test app. Chưa được coi bộ workspace là pass.

Audit cũ ở `docs/ui-ux/UI_UX_REVIEW.md`, `FLOW_AUDIT.md` và prompts round 2–6 là
đầu vào để kiểm tra lại; không tự xem tất cả nhận xét cũ là lỗi vẫn tồn tại.
