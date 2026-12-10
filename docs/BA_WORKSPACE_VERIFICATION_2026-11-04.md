> Báo cáo lịch sử trước khi sửa nhầm lẫn xưởng/sản phẩm. Mô hình hiện hành: BA-Exam là xưởng full local, drawio-diagram-skills là repo sản phẩm. Xem BA_WORKSPACE.md và workshops/README.md; việc 36 file skill giống nhau không chứng minh hai workspace tương đương.

# Kiểm định hai nhánh BA — 04/11/2026

## Tổ chức đã thực hiện

- `feat/ba-user`: snapshot skill BPMN đã publish tại `.agents/skills/bpmn-drawio/`, license/NOTICE đầy đủ, commit/hashes tại `ba/skill-lock.json`. Commit nền `d0017ab`, bổ sung cú pháp pnpm ở `abb8099`, bảo vệ xưởng còn trên đĩa ở `68f2371`.
- `feat/ba-master`: kế thừa user, thêm xưởng Git submodule tại `workshops/drawio-diagram-skills/`, file mở nhiều folder, meta-skill `ba-skill-maintainer`, sync có kiểm tra và rollback. Commit triển khai `fc6c4e5`; tài liệu/meta-skill được bổ sung sau đó.
- Skill source trong hai repo của ZIP giống hệt nhau ở **36 file / 485308 bytes**. Xưởng dùng repo đã publish `Tunhoclaptrinh/drawio-diagram-skills`, ghim `9cd44648c0aa908a79732322f2d6b2c1c71285bc`, không cần tạo remote mới.
- `main` của EveSense Workspace giữ ở `8644639`. App/server giữ gitlinks `e883c98` và `2acd897f`; không sửa Core/Base, store hoặc native/dependencies của mobile. Không push/merge/tag/release mới trong repo skill công khai.
- Kho gốc BA-Exam được sao lưu vào `.local/ba-archive/BA-Exam/`, giữ `.git` và ba file sửa chưa commit. Không reset/stash/commit kho tư liệu này. Archive bị ignore cả ở `.gitignore` của nhánh BA lẫn exclude local để được bảo vệ khi quay lại main; `.local` có quyền 700. ZIP gốc không bị sửa.

## Kết quả

| Kiểm định | Kết quả |
| --- | --- |
| Skill frontmatter `bpmn-drawio` và `ba-skill-maintainer` | Valid |
| Runtime/source BPMN checks | 75/75 pass |
| Wrapper bảo vệ snapshot trên user | 4/4 pass |
| Snapshot + sync trên master | 8/8 pass: source dirty, runtime edit và lỗi ghi lock không làm mất bản cũ |
| Launcher/bootstrap workspace | user 16/16; master 17/17, gồm submodule xưởng bổ sung |
| Mobile lint bằng pnpm | 0 errors/warnings |
| Mobile TypeScript bằng pnpm | 0 errors |
| Mobile Jest bằng pnpm | 21 suites / 203 tests pass |
| Sync thực tế từ xưởng đã commit | Pass; source không đổi thì runtime/lock không tạo diff |
| Đóng gói và smoke test bản ZIP giải nén | 36 file, 75 tests pass; manifest/tool fingerprint khớp |
| Renderer draw.io/Chrome thật | Hai bản demo PNG/SVG/PDF; audit strict-layout/require-supported và so sánh hai bản pass |

Đã xem hai ảnh PNG demo: nhãn, ký hiệu và kết nối hiển thị rõ. Đây là kiểm thử demo công cụ, không xác nhận nghiệp vụ của dự án EveSense hoặc toàn bộ ký pháp BPMN. Skill vẫn ở `1.0.0-rc.2`, pre-release.

## Kiểm tra đường đi cho team

Đã clone **trực tiếp qua GitHub** cả `feat/ba-user` và `feat/ba-master` bằng `--recurse-submodules` sang hai thư mục mới, chạy trọn **`pnpm run setup`**. Sau đó:

- User: verify và 75 runtime checks pass, không có xưởng hay `.local`, `.env.local` chỉ lấy từ template, root/app/server sạch.
- Master: app/server/xưởng khớp SHA ghim, source checks và `ba:sync` pass; cả bốn working tree sạch. Submodule có `.git` là file trỏ về cha theo Git thông thường.
- Clone riêng xưởng bằng `git clone --no-hardlinks` sang folder ngoài, đặt lại origin GitHub: `.git/` là thư mục độc lập, không có objects alternates; chạy 75 tests pass mà không cần workspace app.
- Sau khi cập nhật bản clone master tới commit mới, tạo một file xưởng chưa commit, chuyển sang user rồi quay lại master: file vẫn nguyên, user không báo untracked xưởng, setup master từ chối checkout khi xưởng còn dirty. Xóa riêng file fixture của phép thử sau đó, các repo lại sạch. Git có thể báo không xóa được directory xưởng khi đổi nhánh; đây là việc giữ lại checkout local, không phải mất dữ liệu.

Thử nghiệm trên cùng máy Ubuntu ở các thư mục clone mới, với pnpm cache sẵn có; chưa chứng minh mọi OS/thiết bị hoặc tài khoản team đã được cấp quyền. Máy khác cần Python, Git/SSH và dependencies phù hợp; renderer cần Chrome/nguồn draw.io riêng. Không đưa vendor draw.io hoặc PDF chuẩn vào Git mới. Setup backend vẫn dùng `npm ci` bên trong theo package-lock hiện có; toàn bộ lệnh điều phối cho người dùng là pnpm, chưa migrate backend lockfile.

Bằng chứng render/doctor/smoke nằm trong `ba-output/` bị ignore. Giữ cảnh báo dependency server đã ghi trong báo cáo Git workspace trước đó; tác vụ này không nâng dependencies. Cách dùng: [BA_WORKSPACE.md](BA_WORKSPACE.md), [workshops/README.md](../workshops/README.md), [ba/README.md](../ba/README.md).

## Luồng chủ repo/BA Master push trực tiếp

Đã bổ sung luồng push source đã review/kiểm thử trực tiếp lên main của repo skill khi người dùng cho phép chia sẻ và quyền GitHub/branch protection cho phép. Kiểm tra git push --dry-run origin main từ xưởng trả Everything up-to-date, xác nhận đường SSH push đang hoạt động; dry-run khi không có commit mới không chứng minh khả năng vượt mọi branch protection. Đây là thay đổi hướng dẫn ở workspace, source public skill giữ nguyên commit 9cd4464. Meta-skill hợp lệ, snapshot verify pass; app lint/TypeScript và 21 suites/203 tests pass lại. Không tạo tag/GitHub Release.
