# Bộ biểu đồ BA — local candidate 0.1.0-rc.1

Chủ dự án đã làm rõ **chủ yếu làm biểu đồ**. Bộ mới mang tên `ba-diagram-design`,
thay trọng tâm khởi đầu `ba-requirements-analysis`; thư mục tên cũ đã chuyển sang tên
mới. Sổ yêu cầu/form là phụ trợ để vẽ đúng. Không cần chuyển/restart workspace.

## Xem kết quả trên máy hiện tại

- [Gallery ba biểu đồ EveSense](../workshops/BA-Exam/bai-tap/evesense-ba-diagrams/bai-lam/by-codex/final-draft/gallery/index.html)
- [Screenshot gallery thật](../workshops/BA-Exam/bai-tap/evesense-ba-diagrams/bai-lam/by-codex/final-draft/gallery-capture/overview.png)
- [Chỉ mục nguồn / ảnh / PDF / walkthrough](../workshops/BA-Exam/bai-tap/evesense-ba-diagrams/bai-lam/by-codex/final-draft/README.md)
- [Skill](../workshops/BA-Exam/skills/ba-diagram-design/SKILL.md)

Các liên kết trên cần xưởng local; clone user từ GitHub chưa có candidate này.
Không đưa BA-Exam, project dossier, vendor hay PDFs vào runtime snapshot.

Đầu ra riêng của **ứng dụng** đã có bản chọn lọc tại
[app/docs/eveSense/ho-so-du-an/](../app/docs/eveSense/ho-so-du-an/README.md), xem được
độc lập với xưởng: tài liệu, báo cáo, sáu nguồn diagram và ảnh/PDF/gallery. Đây là
hồ sơ sản phẩm mobile, không phải phân phối source skill hoặc dữ liệu BA-Exam.

## Khả năng hiện tại

| Loại | Trạng thái | Kiểm tra / giới hạn |
| --- | --- | --- |
| BPMN process | Skill bpmn-drawio hiện có, tích hợp qua case | Strict notation/layout/palette/equivalence; không thay owner review |
| UML Use Case | Builder mới, đã xuất EveSense | Boundary/actor/case, association/include/extend, geometry, include cycle; không full UML/XMI |
| ERD khái niệm | Builder mới, đã xuất EveSense | Entity/attribute, 1/0..1/1..*/0..*, geometry; cardinality cần người review, không SQL/FK |
| Sequence / Activity / State / DFD / C4 | Chưa triển khai | Có backlog, chưa tuyên bố hỗ trợ từ prompt hay folder rỗng |

Source JSON → hai `.drawio` chỉ khác màu → draw.io/Chrome → PNG/SVG/vector PDF → mở ảnh
rà → report/hash. EveSense có **3 diagram, 6 variants, 18 tệp xuất**, thêm gallery
và báo cáo chụp thật. Palette Use Case/ERD xanh–trung tính; BPMN theo quy ước riêng.
Theme là thiết kế local dựa trên công cụ phổ biến, không nhãn hiệu chứng nhận.

Nguồn ký pháp chính: [OMG UML 2.5.1](https://www.omg.org/spec/UML/2.5.1),
[OMG BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2),
[draw.io ERD](https://www.drawio.com/docs/tutorials/crows-foot-notation/).
Danh mục truy cập/giới hạn và IIBA/ISO/Fluent nằm trong references của skill.

## Dùng bằng pnpm ở workspace root

```bash
pnpm run ba:diagram:check
pnpm run ba:diagram:build --help
pnpm run ba:diagram:packet --help
pnpm run ba:diagram:package
```

Ví dụ dựng Use Case tổng hợp có sẵn, output mới tính từ gốc xưởng:

```bash
pnpm run ba:diagram:build skills/ba-diagram-design/tests/usecase.json --output /tmp/ba-usecase-new
pnpm run ba:diagram:packet init --output /tmp/ba-analysis-new --title "Phạm vi mới"
```

Lệnh init tạo form, chưa phải phân tích hoàn tất; validator từ chối packet còn trống.
Khởi tạo output mới để không ghi đè sửa tay. Có thể chuyển xưởng sang đường dẫn khác
bằng `--factory PATH` / `BA_FACTORY_ROOT`. Clone GitHub chỉ có product, không tự có
factory; Python >=3.10 cho builder/tests, Chrome và draw.io source riêng cho ảnh,
pdftotext cho case PDF checks. Không cài dependencies mới hoặc tải vendor ngầm.

Mở `.drawio` trong draw.io để chỉnh tay; hoặc sửa spec JSON và tạo output mới.
Lệnh render, audit, chụp report và tái tạo case nằm trong README bản bàn giao.
Package rc.1 là ZIP tự chứa instructions/helpers/synthetic fixtures, không vendor
hay dữ liệu EveSense. Smoke test giải nén vào cwd độc lập và chạy tests/build/report/
capture; package có SHA-256/manifest. Chưa export sang repo sản phẩm công khai.

Gói trên máy hiện tại đã có; khi đóng lại, chọn output mới thay vì ghi đè:
`pnpm run ba:diagram:package --output-dir /tmp/ba-diagram-new-candidate`.
41 checks source/ZIP, hai BPMN strict audit, 14 adapter tests và 17 workspace tests
pass. App lint 0 errors/warnings, tsc 0 errors, 21 suites/203 tests pass; không thay
app source. Đây là kiểm chứng công cụ, chưa chấm điểm chất lượng nghiệp vụ/agent.

## Form / phần chưa có

Phiếu review diagram gồm scope/nguồn/phần tử/ý nghĩa/notation/visual review và quyết
định owner. Phiếu BA bổ sung interview, quyết định và UAT; CSV dùng để điền ngoài
report, HTML là bản xem. Không có backend biểu mẫu/chữ ký tự động.

| Thiếu / việc tiếp theo | Cần gì | Bằng chứng hoàn thành |
| --- | --- | --- |
| Review nghiệp vụ EveSense | Owner và người dùng thật; điền Q-01…Q-08 | Biên bản/decision có người/ngày/nguồn |
| Chọn diagram tiếp theo | Ví dụ nghiệp vụ cần Sequence/Activity/DFD/State | Scope + notation reference + fixture đúng/sai + ảnh thật |
| Thử dùng skill độc lập bởi người khác | Cùng đề nguồn, không đưa đáp án mẫu | Artifact/ảnh/finding riêng; hiện chưa thực hiện |
| So sánh nhiều model | Frozen cases, budget, quyền provider, critic/judge độc lập | Run logs, cost/time và human adjudication thật; hiện chưa chạy |
| Đóng baseline hoặc publish user | Review candidate, license/privacy/package/diagram evidence | Chuyển chỉ sản phẩm đã review; master vẫn không push |

Stage-0 eval kit giữ profiles disabled; bài Codex hiện tại là một ứng dụng thực hành
của tác giả duy nhất, không biến thành gold/reference hoặc benchmark score.
Không có quyền mới sửa Core mobile hoặc chạy side effect production.

Checkpoint xưởng local: `9b7a6f7` (skill/case/package/docs). Ba sửa dở private có từ
trước trong BA-Exam được giữ ngoài commit. ZIP có 21 entries, SHA-256
`7c68c7928fc4f071cf27a91ad1dd464e3ec5f448e5c32cc6c70e4e3397ef4fc6`.
Không có push/tag/release hoặc thay gitlink app/server/sản phẩm trong lượt này.

## Đợt tiếp theo — nghiệp vụ chi tiết

[5 BPMN view mới](../app/docs/eveSense/ho-so-du-an/bieu-do/2026-11-04-chi-tiet/README.md)
và [gallery/ảnh thật](../app/docs/eveSense/ho-so-du-an/tai-nguyen/preview-2026-11-04-chi-tiet/index.html)
đã được thêm theo yêu cầu thực hiện phần còn thiếu. Tổng hai đợt: 8 view / 16 nguồn
thường-màu. Nguồn lần này khóa app `baf46d6…` và server commit trong sources.json;
không ghi đè baseline cũ. Skill helpers/phiên bản/published snapshot giữ nguyên.

[Findings](../app/docs/eveSense/ho-so-du-an/bao-cao/ba-2026-11-04-chi-tiet/FINDINGS.md)
ghi 34 probe typed-input offline, 30 trường hợp khớp contract và 4 phản ví dụ filter;
chưa test Make runtime/Gemini prompt compliance. Có 18 dòng UAT, 12 nhóm local Jest
evidence có mocks và 6 nhóm chờ UAT đích/thiết bị. App gates 21 suites/203 tests,
BPMN regression 75 và 10 strict audits pass. Chưa owner approval hoặc multi-model
run; packet author/review/run-record giữ planned/null theo các phụ thuộc đã nêu.
