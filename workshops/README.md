# Xưởng BA skill có thể dùng độc lập

`drawio-diagram-skills/` là Git submodule của repo đã publish. Folder này có source `skills/`, tests, công cụ đóng gói, ví dụ công khai và hướng dẫn góp ý/phát hành. Nó không phụ thuộc app/server hay đường dẫn máy hiện tại.

## Mở trong workspace

Mở `EveSense-BA-Master.code-workspace` từ VS Code/Cursor. File chỉ dùng đường dẫn tương đối; folder EveSense và folder xưởng có mục Git riêng. Hoặc mở riêng `workshops/drawio-diagram-skills/` bằng Open Folder.

## Làm việc trong xưởng

Submodule mặc định là detached HEAD. Chọn nhánh trước khi sửa: BA Master/chủ repo có thể làm trực tiếp trên `main` theo luồng bên dưới; người đóng góp có thể tạo nhánh tính năng:

```bash
git -C workshops/drawio-diagram-skills switch -c feat/my-skill-change
pnpm run ba:source:check
```

Chỉnh source tại `workshops/drawio-diagram-skills/skills/<skill>/`, không sửa snapshot `.agents/skills/` trực tiếp. Đọc CONTRIBUTING.md, RELEASING.md và coverage của skill. Thêm skill mới theo cấu trúc `skills/<ten-skill>/` được mô tả trong CONTRIBUTING; cập nhật README/tests/CI/giấy phép thích hợp. Chỉ giữ skill BPMN đã triển khai; không tạo skill rỗng và tuyên bố hỗ trợ UML/ERD.

Kiểm thử và commit thay đổi source, rồi mới sync bản dùng trong app workspace:

```bash
pnpm run ba:source:check
git -C workshops/drawio-diagram-skills add skills
git -C workshops/drawio-diagram-skills commit -m "feat: improve reviewed skill behavior"
pnpm run ba:sync
pnpm run ba:verify
pnpm run ba:check
```

`ba:sync` yêu cầu xưởng sạch, đã commit và có origin SSH/HTTPS không chứa credentials. Script chạy source tests, đóng gói theo allowlist của skill, kiểm tra manifest/hashes rồi cập nhật snapshot và lock. Nó từ chối ghi đè runtime đã sửa tay, rollback runtime nếu ghi lock thất bại, không push/tag/release. Xem diff snapshot/lock trước khi chấp nhận. Với skill khác đã triển khai đầy đủ: `pnpm run ba:sync --skill <ten-skill>`.

Để team clone lại được: push nhánh source trước (`git -C workshops/drawio-diagram-skills push -u origin feat/my-skill-change`), sau đó commit con trỏ `workshops/drawio-diagram-skills`, snapshot và lock tại repo cha; push cha bằng `--recurse-submodules=check`. Nếu repo yêu cầu PR hoặc bảo vệ nhánh, tuân theo cấu hình đó. BA Master/chủ repo có quyền ghi được push source đã kiểm thử và review trực tiếp lên `main`; tên vai trò hoặc nhánh `feat/ba-master` không tự cấp quyền GitHub.

## BA Master: push trực tiếp repo skill đã publish

Bạn là chủ repo/BA Master thì có thể dùng luồng này khi có quyền ghi và branch protection cho phép. Đây là lựa chọn ngoài luồng nhánh tính năng; không bắt buộc tạo PR chỉ vì dùng xưởng trong workspace. Mỗi thành viên dùng SSH key/tài khoản riêng; không chia sẻ private key.

Từ workspace root, khi xưởng sạch và các commit đang làm đã được giữ trên nhánh thích hợp:

```bash
git -C workshops/drawio-diagram-skills status
git -C workshops/drawio-diagram-skills switch main
git -C workshops/drawio-diagram-skills pull --ff-only origin main
```

Nếu clone submodule chưa có nhánh local: `git -C workshops/drawio-diagram-skills switch --track origin/main`. Sau khi chỉnh source trong xưởng, chạy checks và chọn đúng file để commit, ví dụ:

```bash
pnpm run ba:source:check
git -C workshops/drawio-diagram-skills add skills docs CHANGELOG.md
git -C workshops/drawio-diagram-skills diff --cached
git -C workshops/drawio-diagram-skills commit -m "feat(skill): update reviewed BA skill"
git -C workshops/drawio-diagram-skills push origin main
```

Chỉ stage các file bạn thực sự đã review; ví dụ trên không bao gồm mọi loại thay đổi. Thay đổi renderer/ký pháp cần thêm render/smoke checks theo CONTRIBUTING. Repo skill chứa nội dung công khai, nên không đưa đề riêng, PDF hoặc archive BA-Exam vào commit.

Sau khi source đã push, cập nhật bản dùng và con trỏ xưởng trong EveSense:

```bash
pnpm run ba:sync
pnpm run ba:verify
pnpm run ba:check
git add workshops/drawio-diagram-skills .agents/skills/bpmn-drawio ba/skill-lock.json
git diff --cached
git commit -m "chore(ba): sync published skill revision"
git push --recurse-submodules=check origin feat/ba-master
```

Dùng đường dẫn skill tương ứng nếu đang cập nhật skill khác. Workspace vẫn ghim commit cụ thể: push repo skill không tự đổi snapshot hoặc nhánh `feat/ba-user`. Muốn BA user nhận bản mới, chuyển riêng snapshot/lock đã review sang nhánh user theo [BA_WORKSPACE.md](../docs/BA_WORKSPACE.md).

**Push source lên GitHub** và **tạo phiên bản release có ZIP/tag** là hai thao tác riêng. Khi muốn phát hành phiên bản, cập nhật VERSION/CHANGELOG, kiểm thử gói và làm theo RELEASING.md trong xưởng. Setup/sync không tự tạo tag hoặc GitHub Release.

## Clone xưởng ra ngoài, dùng cho dự án khác

```bash
git clone git@github.com:Tunhoclaptrinh/drawio-diagram-skills.git BA-Skill-Workshop
cd BA-Skill-Workshop
git switch -c feat/my-skill-change
python3 -B skills/bpmn-drawio/scripts/run_checks.py
```

Folder clone này có `.git/` độc lập. Thêm nó vào bất kỳ file `.code-workspace` hoặc mở như repo thường. Không kéo thả nguyên submodule sang máy khác: bản clone submodule của team thường có `.git` là file trỏ về repo cha, nên di chuyển riêng có thể làm hỏng đường dẫn Git.

Nếu cần đem **commit local chưa push** ra ngoài: commit trên nhánh nguồn trước, rồi `git clone --no-hardlinks /duong/dan/toi/xuong BA-Skill-Workshop`. Đặt origin của clone mới về repo GitHub phù hợp, kiểm tra nhánh/HEAD trước khi sửa hoặc push. Clone không mang theo thay đổi chưa commit.

Đồng bộ snapshot từ xưởng độc lập đã review/commit:

```bash
pnpm run ba:sync --source /path/to/BA-Skill-Workshop
```

Lệnh này không tự đổi con trỏ submodule của workspace. Nếu dùng nguồn ngoài, hãy cập nhật submodule về cùng commit trước khi chia sẻ repo cha; `ba/skill-lock.json` ghi chính xác commit nguồn để đối chiếu.

## Kho gốc trong ZIP

`.local/ba-archive/BA-Exam/` là bản sao local giữ nguyên repo gốc và các chỉnh sửa chưa commit. Có thể mở riêng folder đó khi cần tư liệu cũ. Không có archive trên clone team; không push repo đó công khai hoặc biến nó thành dependency chung. ZIP trong Downloads được giữ nguyên. Những thay đổi nghiệp vụ/skill mới được đưa vào xưởng sạch bằng review từng phần, không chép toàn bộ đề/PDF/bài nộp.

Agent trên nhánh master có thể dùng [ba-skill-maintainer](../.agents/skills/ba-skill-maintainer/SKILL.md) cho công việc phát triển skill. Khi clone xưởng ra ngoài, CONTRIBUTING.md và RELEASING.md trong repo nguồn là tài liệu độc lập để thực hiện cùng quy trình.
