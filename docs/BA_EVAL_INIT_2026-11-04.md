# BA eval stage 0 và bản phân phối user — 04/11/2026

## Chính sách xuất bản

Chỉ nhánh feat/ba-user được phép push theo chỉ dẫn mới. Đã cài pre-push hook local ở repo cha, không đổi Git global hoặc repo sản phẩm. Sáu tests offline chặn master/alias/mixed refs và master/private content lẫn vào user; gọi trực tiếp hook đã cài bằng commit thật cũng cho user qua và chặn master, không thử push master lên mạng.

Remote master cũ b5f59ca đã có từ các lượt trước; không bị xóa tự động. Tất cả thay đổi mới trong lượt này chỉ commit local. Xưởng không có remote. Guard chỉ trên máy này, không phải GitHub permission/branch protection và không chống chủ repo chủ động bypass.

## Bản user ổn định

Audit commit 763b140: 80 file ở repo cha, app/server là hai submodule duy nhất, không có factory/master/private helpers. Toàn bộ 36 file runtime bpmn-drawio khớp hashes lock. Bản clone GitHub đã pull và chạy setup --skip-install, ba:verify, 75 skill tests, 4 wrapper tests, 16 workspace tests; tree sạch, không có BA master/factory. Không thay runtime hoặc xuất skill mới.

Kiểm tra này không phải audit mọi lịch sử/dependency của repo con hoặc chứng nhận chất lượng nghiệp vụ. Cảnh báo dependency server cũ chưa được xử lý trong tác vụ này.

## Bộ mới đã khởi tạo local

Đường dẫn: workshops/BA-Exam/bo-ba-agent-eval. Commit xưởng local hiện tại: 41c6eaaf82c147f49ae73a87bcbe32eb23f77dc8. README xưởng đã có mục vào bộ kit; ba file sửa dở gốc vẫn ngoài commit.

- Cấu hình suite/7 roles/3 profile OpenAI-Anthropic-Google, model IDs null và disabled; ma trận luân phiên tác giả/critic/judge không trùng.
- Rubric 8 chiều, anchors 0–4, weights/threshold đề xuất chờ calibration; critical override và human adjudication.
- Prompt contracts, project/case/run/assessment/requirement templates và schemas. JSON schemas là hợp đồng chuẩn bị, chưa có full schema validation/scoring engine.
- EveSense là dự án đầu tiên: 9 nguồn app được ghim commit/hash, 12 case planned, BA work plan EBA-01..11; chưa có reference gold hoặc input approval.
- 15 registry entries nguồn chính thức. Tải local các PDF IIBA (58 trang), OMG BPMN (532), NIST (64), lưu SHA/header/readability; ISO catalogue/preview có link, full licensed text chưa có. Không redistribute PDF trong user/product.
- BPMN tái dùng monochrome/bizagi-inspired theo hashes của xưởng; report Fluent-inspired local có token contrast kiểm được, Markdown hướng dẫn + HTML/CSS/PNG preview gắn hashes.
- Kế hoạch M0..M6, nguồn/định nghĩa/giới hạn, protocol mù chống leakage, human approval/data/budget gates và cách đo quality/cost/latency/repair/agreement ở pha sau.

## Lệnh stage 0 thực sự chạy được

```bash
pnpm run ba:eval:validate
pnpm run ba:eval:plan
pnpm run ba:eval:docs
```

Chỉ validate/plan/render tài liệu; không có lệnh run. Dry plan nêu 108 author slots full-suite design, không phải kết quả, chưa gồm critics/judges/human. Executed_runs=0; score/cost/latency unknown/null. Không có API key, provider call, production side effect hoặc báo cáo model thắng. Live_evaluation_ready=false.

## Kiểm định

| Nhóm | Kết quả |
| --- | --- |
| Kit stage 0 | 17/17 tests pass: network/profile guards, hashes/Git commit, private/symlink input, reviewer leakage, distinct rotation, metric giả, preview escaping, no run command |
| Root adapters/runtime | 13/13 pass |
| Workspace launcher/setup | 17/17 pass |
| BPMN factory cũ | 75/75 pass |
| Push policy local | 6/6 pass và kiểm installed hook offline |
| App ESLint | 0 errors/warnings |
| App TypeScript | 0 errors |
| App Jest | 21 suites / 203 tests pass |
| Evidence manifest | Current bytes + Git blob match 9 entries |
| Report theme | Các cặp text chọn lọc đạt ≥4.5:1; không phải toàn bộ WCAG certification |
| Preview | Chrome profile tạm, PNG đã xem; không có fake scores/run |

Không sửa app/server/store/Core/native/dependencies hay repo skill sản phẩm. Không đổi source BPMN, vendor draw.io hoặc bài tập cũ. Đây là init có kiểm chứng; giai đoạn phân tích BA thật, calibration và eval nhiều model chưa thực thi.

Điểm vào: [kit README](../workshops/BA-Exam/bo-ba-agent-eval/README.md), [implementation plan](../workshops/BA-Exam/bo-ba-agent-eval/docs/IMPLEMENTATION_PLAN.md), [EveSense BA plan](../workshops/BA-Exam/bo-ba-agent-eval/projects/evesense/BA_PLAN.md), [preview](../workshops/BA-Exam/bo-ba-agent-eval/docs/preview.html), [user policy](USER_DELIVERY_POLICY.md).
