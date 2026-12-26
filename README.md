> Từ 10/12/2026 mỗi repo chỉ còn một nhánh `main` (workspace, app, server). Các đoạn nhắc `feat/ba-user`, `feat/ba-master` hoặc `feat/evesense` là lịch sử; nhánh cũ còn trên tag `archive/*`. BA-Exam vẫn chỉ giữ local, không push.

# EveSense Workspace

AI trên thiết bị: Settings mới đo RAM/disk và cảnh báo/đề xuất model theo ngôn
ngữ. Chưa tải weights/tích hợp native LLM; máy hiện1,44GiB RAM giữ parser.
[Kiểm chứng và proposal runtime](app/docs/eveSense/ho-so-du-an/bao-cao/on-device-ai-2026-11-05/README.md).
App **26 suites / 280 tests**, lint/tsc sạch; workspace **17/17**.

[Kho hội thoại/minh chứng Local + Drive và 4 mẫu mới](app/docs/eveSense/ho-so-du-an/tai-lieu/kho-minh-chung-2026-11-05/IMPLEMENTATION_STATUS.md):
mobile có lưu bền private files, gallery ảnh/TXT/hội thoại và metadata index v2;
archive mặc định OFF. Lint/tsc sạch, **24 suites / 255 tests**, workspace **17/17**.
[Blueprint 06](server/deploy/make/06_EVIDENCE_SETUP.md) có opt-in messages + ảnh/Sheets,
8 tests offline; [guide policy khác](server/deploy/make/07_ARCHIVE_POLICY_GUIDE.md).
Chưa import/chạy Google thật, chưa tự đồng bộ lại hoặc hỗ trợ video.

Mobile 05/11: Chat hỏi trước khi bỏ bản nháp, giữ chữ/ảnh/tệp khi tiếp tục sửa;
Home có frame ảnh vuông, sửa/xóa lời nhắn và xem ảnh lớn với Chụp lại/Đổi ảnh.
[Hướng dẫn và kiểm chứng mới](app/docs/eveSense/ho-so-du-an/bao-cao/ui-bao-ve-ban-nhap-2026-11-05/README.md):
22 suites / 221 tests pass, lint/TypeScript sạch. Thay đổi nằm trong repo app;
không cần cập nhật native hoặc dependencies.

[Repo điều phối cho team](https://github.com/Tunhoclaptrinh/EveSense-Workspace), chứa hai Git submodule với lịch sử riêng:

| Thư mục | Repo | Nhánh phát triển |
| --- | --- | --- |
| `app/` | [App-CrossPlatform](https://github.com/Tunhoclaptrinh/App-CrossPlatform) | `main` |
| `server/` | [EveSense-Gateway](https://github.com/Tunhoclaptrinh/EveSense-Gateway) | `main` |

Workspace ghim **commit cụ thể** của mỗi repo con. Deploy/Make chính thức nằm ở `server/deploy/`; bản `deploy/` cũ trên máy không được đưa vào Git cha.

## Team clone và chạy

Sau khi được cấp quyền truy cập cả ba repo theo [hướng dẫn thiết lập](docs/TEAM_SETUP.md):

```bash
git clone --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
pnpm run setup
pnpm run dev
```

Cần Git, Node >=22.11, Corepack, JDK 17, Android SDK và AVD/thiết bị Android. `setup` dùng phiên bản pnpm trong `app/package.json`, cài theo hai lockfiles và chỉ tạo `.env.local` khi chưa có. Mỗi thành viên tự xác thực GitHub và tự cấu hình Android SDK; xem chi tiết trong hướng dẫn team.

| Lệnh | Chức năng |
| --- | --- |
| `pnpm run dev` | Android + Metro + Gateway Node |
| `pnpm run dev:app` | Android + Metro |
| `pnpm run dev:server` | Gateway Node |
| `pnpm run dev:docker` | Android + Metro + Gateway Docker + n8n |
| `pnpm run dev:services` | Gateway Docker + n8n |
| `pnpm run dev:doctor` | Kiểm tra môi trường |
| `pnpm run workspace:test` | Kiểm thử launcher và bootstrap |

Chi tiết chạy đơn/chạy tất, ports và Ctrl+C: [LOCAL_DEVELOPMENT.md](docs/LOCAL_DEVELOPMENT.md). Launcher không tự cấu hình Make/Gemini, không phục hồi dữ liệu app từ Git và không tự xóa dữ liệu máy ảo.

## Làm việc với Git

Trước khi sửa repo con, chuyển khỏi detached HEAD sang nhánh của mình theo [TEAM_SETUP.md](docs/TEAM_SETUP.md). Commit và push repo con trước, sau đó commit con trỏ ở workspace và push với `--recurse-submodules=check`. Không dùng `git add .` trong repo cha để thay cho commit mã nguồn ở repo con.

`.env.local`, credentials, `.aws/`, `.codex/`, backups và lịch sử hội thoại cá nhân bị bỏ qua. Chia sẻ secret qua kênh riêng; chỉ commit mẫu cấu hình không có dữ liệu thật.

## Tài liệu

- [Giao việc hai thành viên: hoàn thiện UI và kiểm thử (20/12/2026)](docs/prompts/round7/README.md)
- [Thiết lập repo GitHub và onboarding team](docs/TEAM_SETUP.md)
- [Hướng dẫn mobile](app/README.md), [bàn giao hiện tại](app/HANDOVER_CONTEXT.md)
- [Gateway](server/README.md), [Make blueprints](server/deploy/make/)
- [Quy chuẩn lập trình](app/docs/CONVENTIONS.md), [quy tắc workspace](AGENTS.md)
- [Tham chiếu workspace lịch sử](docs/WORKSPACE_REFERENCE_LEGACY.md)

## BA skill branches

Nhánh `feat/ba-user` kèm skill BPMN đã phát hành; `feat/ba-master` thêm xưởng Git độc lập, dùng để phát triển và tạo skill mới. Dùng `pnpm run ba:verify`, `pnpm run ba:check`; xem [hướng dẫn BA](ba/README.md) và [kiến trúc nhiều thiết bị](docs/BA_WORKSPACE.md). App/server không thay đổi.

BA-Exam mới là xưởng đầy đủ (Git local, vendor draw.io, tài liệu/bài tập, tests và khu vực agent); drawio-diagram-skills là sản phẩm. Theo lựa chọn hiện tại BA-Exam chỉ giữ local, clone GitHub không chuyển xưởng. Xem docs/BA_WORKSPACE.md và hướng dẫn trên nhánh master.

`feat/ba-user` dùng snapshot skill đã publish. `feat/ba-master` điều phối xưởng thật **BA-Exam** và repo sản phẩm riêng:

- `workshops/BA-Exam/`: đầy đủ Git local, vendor draw.io, tài liệu, bài tập, tests và khu vực agent. Giữ local, không remote/push.
- `workshops/drawio-diagram-skills/`: submodule **sản phẩm phát hành**, không thay thế xưởng.
- `.agents/skills/bpmn-drawio/`: bản sản phẩm được ghim cho người dùng; `ba-skill-maintainer` hướng dẫn phát triển trong BA-Exam.

`pnpm run ba:source:check` kiểm tra xưởng; `pnpm run ba:factory:package` đóng gói; `pnpm run ba:export` xuất chỉ skill sang sản phẩm; review/commit/push sản phẩm trước khi `pnpm run ba:sync`. BA Master có quyền có thể push trực tiếp main của repo sản phẩm.

Giữ workspace hiện tại: VS Code scan các repo qua `.vscode/settings.json`. Có thể mở `EveSense-BA-Master.code-workspace` để hiển thị folder riêng. **Clone GitHub không mang theo xưởng local BA-Exam**; chuyển folder private riêng khi dùng máy khác. Xem [kiến trúc hiện hành](docs/BA_WORKSPACE.md) và [hướng dẫn xưởng/sản phẩm](workshops/README.md).

## Khởi tạo BA eval local (stage 0)

Bộ `workshops/BA-Exam/bo-ba-agent-eval/` gồm kế hoạch, cấu hình, nguồn chính thức, rubric, prompt/schema và hồ sơ EveSense đầu tiên. Dùng `pnpm run ba:eval:validate`, `pnpm run ba:eval:plan`, `pnpm run ba:eval:docs`. Chưa chạy model hoặc chấm điểm. Bộ này chỉ local, không đưa vào sản phẩm user hoặc push master. Xem docs/BA_EVAL_INIT_2026-11-04.md.

## Skill BA tập trung biểu đồ — local rc.1

`ba-diagram-design` trong xưởng BA-Exam bổ sung **Use Case và ERD khái niệm**;
BPMN dùng skill hiện có. Mẫu EveSense đã có ba diagram, sáu bản `.drawio`, PNG/SVG/PDF
và gallery chụp thật. Form/truy vết chỉ hỗ trợ biểu đồ, chưa có owner signoff hay
multi-model benchmark. Xem [hướng dẫn và kế hoạch](docs/BA_DIAGRAM_SKILL_2026-11-04.md).

`pnpm run ba:diagram:check` kiểm tra source; `ba:diagram:build` tạo `.drawio` từ spec;
`ba:diagram:packet` xử lý form/report; `ba:diagram:package` đóng gói candidate.
Cần xưởng private được chuyển riêng; các lệnh mới chỉ ở master local, không thay
snapshot/user branch đã phát hành. Không push master hoặc tự export candidate.

Đầu ra riêng của app được tập trung tại [hồ sơ EveSense](app/docs/eveSense/ho-so-du-an/README.md):
tài liệu, báo cáo, biểu đồ và tài nguyên xem độc lập với xưởng. Source skill vẫn ở BA-Exam.

Đợt [nghiệp vụ chi tiết](app/docs/eveSense/ho-so-du-an/bieu-do/2026-11-04-chi-tiet/README.md)
có 5 BPMN view mới, 34 probe offline và báo cáo findings, quyết định/UAT/pilot forms.
Scripts tái tạo ở case local BA-Exam/bai-tap/evesense-business-flows; không đổi source
skill, runtime app hoặc blueprint. Chưa UAT đích và chưa chạy multi-model benchmark.


## Kho workflow mở rộng — 05/11/2026

Thư viện → Workflow nay đọc7 manifest phiên bản từ snapshot offline hoặc Gateway
khi bấm; tìm không dấu/lọc provider, setup, inputs/outputs và OS Share sheet đường
dẫn blueprint/guide. Cloud ghi setup_required; metadata không tự thực thi/cài scenario.
Gateway có catalog/manifest/blueprint SHA256 và plan metadata not_executed. Không gửi
credentials hoặc payload khi đọc danh mục. Runtime LLM native/dependencies **chưa
được người dùng cho phép**, không cài llama.rn hoặc tải weights; parser giữ nguyên.
Logic artifact pin/consent/guard/hash/cancel đã có11 tests mock, chưa nối UI/native.

[Báo cáo và ảnh Android](app/docs/eveSense/ho-so-du-an/bao-cao/workflow-catalog-2026-11-05/README.md),
[hành vi/việc tiếp theo](app/docs/eveSense/ho-so-du-an/tai-lieu/workflow-catalog-2026-11-05/README.md). Android đã thử HTTP local/Share/setup/filter và
lỗi giữ danh mục; xóa QA, dừng server, hash toàn bộ2key/value storage khớp baseline.
Không gọi Make/Gemini/Google thật, không đổi Core/common/store/native/dependencies.

Kiểm định đợt catalog: lint0warnings/tsc0; app29suites/301tests; workspace17tests; Gateway13tests; blueprint06 thêm8tests đều pass. Commit local, không push master.


## Native runtime đã được duyệt — 05/11/2026

Người dùng đã đổi lựa chọn trước và cho phép đúng proposal llama.rn0.13.0-rc.9,
pnpm-lock, autolink/build native. Đã pin package, thêm keep rule ProGuard và probe
JSI thật trong mục AI trên thiết bị; không sửa common/navigation/store/RN/quyền
mic/camera. Runtime linked không đồng nghĩa model đã cài hoặc máy đủ tài nguyên.
Không tự tải weights; chưa bật download UI/inference, canInstall vẫn false.

[Phạm vi, pnpm và việc tiếp](app/docs/eveSense/ho-so-du-an/tai-lieu/native-runtime-2026-11-05/README.md) · [Build/Android và giới hạn](app/docs/eveSense/ho-so-du-an/bao-cao/native-runtime-2026-11-05/README.md).
Các mục deferred ở đợt catalog là lịch sử trước khi người dùng đổi quyết định.

Xác minh sau duyệt: Android x86_64 build/install/JSI thật pass; lint0warnings/tsc0;30suites/309tests;workspace17tests. Hash toàn bộ2key/value giữ nguyên. Chưa tải/chạy model, iOS/release/thiết bị thật chưa xác minh.


## Hoạt động gần đây gọn và đồng bộ —05/11/2026

Panel Home nay gom theo ngày, nơi nhận/giờ chung dòng, tìm kiếm mở từ header và
chạm tên lượt để mở chi tiết. Giữ đủ5filter, xem thêm/thu gọn, HTTP/mã sự kiện và
phân biệt accepted/completed; bỏ lọc đưa All trở lại vùng nhìn thấy. Lỗi refresh
vẫn hiện dữ liệu cũ. Header thích ứng chữ lớn, không sửa Core/store/native/deps.

[Báo cáo, ảnh trước/sau và gallery](app/docs/eveSense/ho-so-du-an/bao-cao/ui-activity-refinement-2026-11-05/README.md). Lint0warnings/tsc0,30suites/313tests;
workspace17tests pass. Android Light/Dark/360dp/font1.3 và keyboard đã rà; trả đúng
Light/VI/small/control sm/header sm/272/0.85, hash toàn bộ2key/value giữ nguyên.
Không gọi Make, không ghi fixture vào thiết bị; commit local, không push master.


## Kho hội thoại & minh chứng dễ dùng hơn — 05/11/2026

Home có tìm kiếm metadata không dấu, xem/đóng hồ sơ, phân trang hội thoại và
preview ảnh/TXT. Dung lượng dễ đọc, lỗi đúng từng thao tác; xóa có xác nhận.
Trạng thái Drive chưa xác nhận được phân biệt rõ; không tự gửi hoặc đồng bộ lại.
Ô tìm kiếm tự cuộn trên bàn phím bằng scroll ref hiện có và đo vị trí viewport.
Không sửa Core/store/native/dependencies. Lint0warnings/tsc0;31suites/324tests;
workspace17tests pass. [Báo cáo và ảnh Android](app/docs/eveSense/ho-so-du-an/bao-cao/ui-archive-refinement-2026-11-05/README.md).


### Trường động trong chat (11/12/2026)
App có form cho 30 mẫu và nhận thêm trường có cấu trúc từ workflow; Gateway chuyển tiếp schema/giá trị đã lọc. Sinh/kiểm tra form bằng `python3 -B scripts/gen_capture_fields.py [--check]`. Xem [hợp đồng và kiểm chứng](app/docs/eveSense/DYNAMIC_CAPTURE_FIELDS_2026-12-11.md).


## Ba workflow cho lắc máy, đàm thoại và loa — 25/12/2026

Đã thêm `shake-memory`, `voice-conversation`, `speaker-expense`: ba blueprint Make và Apps Script dùng chung, phản hồi đúng eventId/aiReply, form hỏi lại và chống ghi trùng trong cùng một dòng Sheets. Kho workflow Gateway/mobile được sinh đồng bộ; trạng thái vẫn setup_required tới khi cấu hình và UAT. Không sửa Core mobile, store, native hoặc dependencies.

[Hướng dẫn cài và gắn tính năng](server/deploy/make/interactions/README.md). Sinh/kiểm tra bằng `python3 -B scripts/gen_make_interactions.py [--check]`, rồi `pnpm run workflows:sync` / `workflows:check`.


## Chốt học phần và nhánh base — 26/12/2026

Chủ dự án chọn giữ bản EveSense đầy đủ trên main và thêm nhánh base của App-CrossPlatform để tái sử dụng. Base lấy component hiện tại, tách domain sản phẩm khỏi shell/store/navigation và chia theme thành core dùng chung cùng hai preset: default (light/Apple Glass/Aurora theo tag archive/base/pre-evesense) và evesense (dark/Liquid/minimal). Hai preset dùng một store và cùng component, không sao chép UI theo theme. Xem hướng dẫn ở nhánh base; sửa shared code thành commit có phạm vi riêng trước khi đưa sang sản phẩm.

Bản chốt đồng bộ 36 workflow, gồm ba interaction workflow setup_required. Nguồn generator form được cập nhật để giữ metadata family/money/routerFields đã có ở app; 30 form nghiệp vụ và hai định nghĩa chỉ phục vụ router. Fixture setup giữ rõ ngoại lệ .env.local.example để không phụ thuộc ignore toàn cục của từng máy. Kiểm thử app bổ sung xác nhận ba workflow mới và vẫn giữ readiness chưa nghiệm thu.

Tài liệu cá nhân, cấu hình, bản sao và xưởng BA local được bảo toàn riêng; không đưa vào commit/push. Dọn local chỉ thực hiện sau khi kiểm tra bản GitHub và bộ khôi phục.
