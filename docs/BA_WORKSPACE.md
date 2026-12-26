# BA user và BA master: đúng xưởng, đúng sản phẩm

> Cập nhật 26/12/2026: workspace/Gateway giữ main; repo app thêm nhánh base theo phê duyệt chủ dự án. main giữ EveSense đầy đủ, base là nền tái sử dụng. Xem docs/BASE_BRANCH_2026-12-26.md.


> Từ 10/12/2026 mỗi repo chỉ còn một nhánh `main` (workspace, app, server). Các đoạn nhắc `feat/ba-user`, `feat/ba-master` hoặc `feat/evesense` là lịch sử; nhánh cũ còn trên tag `archive/*`. BA-Exam vẫn chỉ giữ local, không push.

Nhánh `main` của EveSense giữ nền hiện có. Hai nhánh BA dùng app/server cùng gitlinks; không sửa Core mobile.

| Thành phần | Vai trò | Chia sẻ hiện tại |
| --- | --- | --- |
| `workshops/BA-Exam/` | Xưởng gốc đầy đủ, có Git local, vendor draw.io, tài liệu, bài tập, tests và các folder agent | Local, không remote, không push |
| `workshops/drawio-diagram-skills/` | Repo sản phẩm skill công khai đã đóng gói/lọc | Git submodule tới GitHub |
| `.agents/skills/bpmn-drawio/` | Snapshot sản phẩm để dùng trong app workspace | Commit trong repo cha, có lock/hashes |

Trước đây đã gọi nhầm repo sản phẩm là xưởng. BA-Exam mới là nơi phát triển đầy đủ; việc 36 file skill giống nhau không có nghĩa hai workspace tương đương. BA Master còn cần nguồn draw.io, tài liệu tham khảo, các đề/bài làm theo agent, công cụ phat-hanh và bằng chứng kiểm thử trong BA-Exam.

## Nhánh BA user

```bash
git clone --branch main --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
pnpm run setup
pnpm run ba:verify
pnpm run ba:check
```

Nhánh này dùng snapshot, không có xưởng. Nếu chỉ dùng sơ đồ thì clone và Python >=3.10 đủ cho unit checks; renderer cần Chrome/nguồn draw.io riêng. Setup/dev của app vẫn cần Node/Corepack/pnpm và SDK/JDK phù hợp.

## Nhánh BA master

```bash
git clone --branch main --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
pnpm run setup
```

Clone nhận app/server, repo sản phẩm và công cụ điều phối. Theo lựa chọn của chủ repo, **xưởng BA-Exam chỉ giữ local**, nên phải chuyển riêng toàn bộ folder/ZIP private sang máy khác để có đầy đủ tài liệu, vendor và dữ liệu thực hành. Không hứa clone repo tổng là có đủ xưởng private.

Trên máy hiện tại xưởng đã được đưa ra `workshops/BA-Exam/`, giữ nguyên Git và thay đổi chưa commit; bản sao `.local/ba-archive/BA-Exam/` và ZIP gốc được giữ nguyên. `.vscode/settings.json` scan các repo ngay trong workspace đang mở. File `EveSense-BA-Master.code-workspace` là lựa chọn mở riêng các folder xưởng/sản phẩm.

## Luồng source tới sản phẩm

```text
BA-Exam/skills/<skill> + bài/test/tài liệu + vendor draw.io
  → factory checks, package, smoke/render
  → ba:export (allowlist, chỉ sản phẩm)
  → drawio-diagram-skills (review, commit, push public main)
  → ba:sync (snapshot + public commit/hashes)
  → commit vào main của workspace
```

BA Master/chủ repo có thể push sản phẩm đã review/kiểm thử trực tiếp lên main của repo sản phẩm khi quyền GitHub cho phép. Các lệnh cụ thể và cách chuyển đúng xưởng sang máy khác: [hướng dẫn trên nhánh master](https://github.com/Tunhoclaptrinh/EveSense-Workspace/blob/feat/ba-master/workshops/README.md).

Xưởng local không phải submodule nên không có chữ S. Repo sản phẩm có chữ S. Không tự push BA-Exam, đề/PDF, tài liệu riêng hoặc vendor lên repo cha/public. Không tạo tag/release từ setup. Credentials, dữ liệu AVD và tùy chỉnh giao diện app vẫn thuộc từng máy.
