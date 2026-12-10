# Xưởng BA-Exam và sản phẩm skill

> Từ 10/12/2026 mỗi repo chỉ còn một nhánh `main` (workspace, app, server). Các đoạn nhắc `feat/ba-user`, `feat/ba-master` hoặc `feat/evesense` là lịch sử; nhánh cũ còn trên tag `archive/*`. BA-Exam vẫn chỉ giữ local, không push.

**BA-Exam mới là xưởng đầy đủ.** Repo `drawio-diagram-skills` là sản phẩm phát hành. Trước đây đã gọi nhầm repo sản phẩm là xưởng; cấu trúc hiện hành được sửa như sau:

```text
workshops/
├── BA-Exam/                      # Xưởng local có .git/, chưa có remote
│   ├── skills/                   # Phát triển/chỉnh sửa skill tại đây
│   ├── vendor/drawio/            # Nguồn draw.io và Git upstream riêng
│   ├── tai-lieu/                 # Chuẩn PDF, hướng dẫn, báo cáo tham khảo
│   ├── bai-tap/                  # Đề, bài làm, khu vực từng agent
│   │   └── .../bai-lam/by-gpt|by-claude|by-gemini/
│   ├── ra-soat-bpmn/             # Kiểm thử, fixture, bằng chứng
│   ├── bo-vi-du-bpmn/            # Bộ ví dụ dùng trong xưởng
│   └── phat-hanh/               # Gói ứng viên và bộ xuất sản phẩm
└── drawio-diagram-skills/         # Repo sản phẩm public, submodule chữ S
    ├── skills/                   # Skill đã đóng gói/xuất qua allowlist
    ├── docs/, examples/          # Tài liệu/ví dụ công khai đã duyệt
    └── CONTRIBUTING.md, RELEASING.md
```

`.agents/skills/bpmn-drawio/` là snapshot sản phẩm được dùng trong EveSense, có lock/hashes. Bản nguồn để phát triển là `BA-Exam/skills/bpmn-drawio/`, không phải snapshot runtime. Repo sản phẩm không mang nguồn draw.io, tài liệu riêng, PDF đề hay toàn bộ môi trường agent của xưởng.

## Mở và dùng ngay trong workspace hiện tại

`workshops/BA-Exam/` đã được chép đầy đủ từ bản gốc trong ZIP, giữ nguyên `.git`, vendor và các file sửa chưa commit. Bản sao lưu `.local/ba-archive/BA-Exam/` và ZIP Downloads vẫn còn nguyên. Đọc `BA-Exam/AGENTS.md` trước khi làm việc trong xưởng; quy tắc bài làm và bằng chứng nằm ở đó.

Folder BA-Exam có Git riêng nhưng **không có chữ S**: nó là repo local được ignore, chưa có remote/submodule chia sẻ. Chữ S ở `drawio-diagram-skills` là repo sản phẩm. VS Code được cấu hình scan cả hai repo trong cửa sổ hiện tại; file `EveSense-BA-Master.code-workspace` có mục riêng cho xưởng và sản phẩm nếu muốn mở nhiều folder.

## Luồng phát triển và phát hành

Từ workspace root:

```bash
pnpm run ba:factory:doctor
pnpm run ba:source:check
pnpm run ba:factory:package
```

`ba:source:check` và `ba:factory:check` đều chạy tests trong BA-Exam. Doctor dùng `BA-Exam/vendor/drawio` hiện có; package ghi vào `BA-Exam/phat-hanh/<skill>/<version>/` theo cơ chế của xưởng. Phát triển source, tài liệu và tests trong BA-Exam; giữ đề/bài làm theo các folder agent nguyên gốc.

Khi cần kiểm chứng gói, dùng `BA-Exam/skills/<skill>/scripts/smoke_package.py` với `--drawio-root BA-Exam/vendor/drawio`, `--work-dir` rỗng và `--report` riêng; xem quy trình gốc ở `BA-Exam/phat-hanh/README.md`. Với thay đổi hiển thị/ký pháp, render và xem ảnh. Không dùng kết quả unit checks để tuyên bố nghiệp vụ đã được duyệt.

Sau khi package/smoke đã đạt, xuất **chỉ sản phẩm skill** sang repo công khai:

```bash
pnpm run ba:export
pnpm run ba:published:check
git -C workshops/drawio-diagram-skills diff
```

`ba:export` gọi chính `BA-Exam/phat-hanh/dong_bo_repo_cong_khai.py` với `--repo` chính xác và `--khong-vi-du`: chỉ xuất skill theo allowlist/manifest và gói dist. Nó yêu cầu sản phẩm Git sạch và gói lưu trong phat-hanh trùng source đóng gói hiện tại. Không chép bài tập, tài liệu riêng, vendor; giữ nguyên bộ examples hiện có, không tự xuất lại ví dụ học phần. Khi thực sự muốn thay examples công khai, chạy exporter gốc với tùy chọn thích hợp sau khi review phạm vi.

BA Master/chủ repo có thể review/commit/push trực tiếp sản phẩm lên `main` khi quyền GitHub và branch protection cho phép:

```bash
git -C workshops/drawio-diagram-skills switch main
git -C workshops/drawio-diagram-skills add skills
git -C workshops/drawio-diagram-skills diff --cached
git -C workshops/drawio-diagram-skills commit -m "feat(skill): publish reviewed factory output"
git -C workshops/drawio-diagram-skills push origin main
pnpm run ba:sync
pnpm run ba:verify
pnpm run ba:check
```

Chỉ switch khi đã giữ công việc trên nhánh và kiểm tra trạng thái Git. Cập nhật VERSION/CHANGELOG/docs khi phiên bản/hành vi thay đổi. Tag/Release có ZIP là bước riêng theo RELEASING.md của repo sản phẩm.

`ba:sync` lấy từ repo **sản phẩm đã commit**, ghi đúng public commit vào lock và bảo vệ runtime bằng hashes/rollback. BA-Exam local không cần remote hoặc sạch toàn repo để dùng các công cụ xưởng; các sửa dở ở bài tập được giữ lại. Cuối cùng review rồi commit local gitlink sản phẩm + snapshot + lock ở BA master; chính sách hiện tại chỉ push bản user đã duyệt. Nhánh `feat/ba-user` chỉ nhận riêng snapshot/lock đã duyệt.

## Đem đúng xưởng sang máy/dự án khác

Theo lựa chọn hiện tại, BA-Exam giữ **local**, không push lên GitHub. Vì vậy clone repo tổng hoặc repo skill công khai **không tự tải BA-Exam**. `pnpm run setup` vẫn chuẩn bị app/server và repo sản phẩm; lệnh factory báo rõ nếu xưởng local chưa được nhập.

Để mang đầy đủ vendor, `.git`, tài liệu, bài tập và cả sửa dở, sao chép/đóng gói **toàn bộ folder BA-Exam**, truyền qua kênh riêng. Ví dụ từ workspace root:

```bash
mkdir -p .local/exports
tar -czf .local/exports/BA-Exam-private.tar.gz -C workshops BA-Exam
chmod 600 .local/exports/BA-Exam-private.tar.gz
```

Trên máy đích giải nén vào `workshops/` khi chưa có folder cùng tên, hoặc đặt ở bất kỳ đường dẫn riêng nào. Không ghi đè xưởng đang có công việc. Folder BA-Exam có `.git/` thực, nên có thể mở độc lập như workspace gốc. `git clone` đơn thuần không mang vendor bị ignore hoặc thay đổi chưa commit.

Lệnh cũng hỗ trợ xưởng đặt ngoài repo tổng:

```bash
pnpm run ba:source:check --factory /path/to/BA-Exam
pnpm run ba:factory:package --factory /path/to/BA-Exam
pnpm run ba:export --factory /path/to/BA-Exam
```

Có thể đặt biến môi trường `BA_FACTORY_ROOT`; adapter không tự đọc biến này từ `.env.local`. Repo sản phẩm ngoài workspace có thể truyền `--published /path/to/drawio-diagram-skills` cho ba:export. Không cần sửa remote của BA-Exam hoặc vendor draw.io để dùng ở dự án khác.

Đường dẫn mặc định cũ `../../Personal/...` trong tài liệu gốc được thay bằng `--repo` rõ ràng qua adapter của workspace; source gốc được giữ nguyên. Meta-skill `ba-skill-maintainer` dùng đúng BA-Exam làm xưởng và đọc AGENTS của nó.

## Dùng BA-Exam hoàn toàn độc lập với EveSense

Mở folder BA-Exam riêng rồi dùng các script gốc, không cần Node/pnpm hoặc adapter của repo app để chạy Python tooling:

```bash
python3 -B skills/bpmn-drawio/scripts/run_checks.py
python3 -B skills/bpmn-drawio/scripts/package_skill.py --output-dir phat-hanh/bpmn-drawio/1.0.0-rc.2
python3 -B phat-hanh/dong_bo_repo_cong_khai.py --repo /path/to/drawio-diagram-skills --khong-vi-du
```

Thay phiên bản bằng VERSION hiện tại; trước export chạy smoke/render phù hợp theo phat-hanh/README.md. Tham số --repo (hoặc DRAWIO_SKILLS_REPO) giúp tránh đường dẫn máy cũ trong mặc định. Các tác vụ bài làm/agent vẫn theo AGENTS.md và README nguyên gốc của xưởng.

## Bộ BA eval mới — chỉ khởi tạo local

BA-Exam/bo-ba-agent-eval là bộ thiết kế stage 0 cho phân tích nghiệp vụ nhiều model/agent, có EveSense làm hồ sơ đầu. Chỉ có validate/plan/render-docs; chưa chạy model, chấm điểm hay phát hành skill mới. Các lệnh pnpm ba:eval:* đọc kit local; không export bộ này qua ba:export. Chính sách hiện tại chỉ push nhánh user; các hướng dẫn cũ push parent master được thay bằng commit local. Source sản phẩm public chỉ push khi có yêu cầu chia sẻ sản phẩm cụ thể, không tự tạo release.
