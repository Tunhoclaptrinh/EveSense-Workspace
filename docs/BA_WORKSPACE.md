# BA user và BA master: kiến trúc dùng trên nhiều thiết bị

Hai nhánh đều thuộc `EveSense-Workspace`, giữ app/server và lịch sử độc lập hiện có. `main` là nền chưa tích hợp BA; không merge tính năng BA vào đó trong tác vụ này.

| Nhánh | Người dùng | Nội dung |
| --- | --- | --- |
| `feat/ba-user` | BA dùng skill để làm nghiệp vụ | Snapshot `.agents/skills/bpmn-drawio/`, hashes/commit nguồn, lệnh `pnpm run ba:*` |
| `feat/ba-master` | Người phát triển và tạo skill | Mọi thứ của user + submodule `workshops/drawio-diagram-skills/`, kiểm thử/đóng gói/đồng bộ và file mở nhiều folder |

## Nguồn chung, hai mục đích

Runtime snapshot được đưa trực tiếp vào repo tổng để agent dùng đúng phiên bản ngay sau clone. Nó độc lập với xưởng và được kiểm tra bằng `ba/skill-lock.json`. Master dùng repo GitHub `Tunhoclaptrinh/drawio-diagram-skills` làm submodule cho xưởng; repo đó đã có source, tests, scripts đóng gói, CONTRIBUTING và RELEASING. Skill trong xưởng `BA-Exam` ở ZIP đã được đối chiếu: 36 file giống hệt bản công khai đang dùng. Vì vậy không cần nhân đôi source vào một repo mới hoặc đưa toàn bộ bài tập/PDF vào repo team.

`BA-Exam` gốc được giữ nguyên Git và thay đổi chưa commit tại `.local/ba-archive/BA-Exam/` trên máy chủ workspace. Đây là tư liệu local, không phải dependency Git của team; không được tự động push hoặc đồng bộ vào repo công khai. ZIP gốc trong Downloads không bị sửa.

## Máy BA sử dụng

```bash
git clone --branch feat/ba-user --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
pnpm run setup
pnpm run ba:verify
pnpm run ba:check
pnpm run dev
```

Nếu chỉ làm sơ đồ, không cần chạy `setup`/`dev` hay cài SDK Android; clone và Python >=3.10 là đủ cho unit checks. Rendering vẫn cần Chrome/Chromium và nguồn draw.io riêng, xem [ba/README.md](../ba/README.md).

## Máy BA master

```bash
git clone --branch feat/ba-master --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
pnpm run setup
```

Xưởng nằm trong `workshops/drawio-diagram-skills/`. Submodule là một repo Git riêng, nhưng mặc định checkout đúng commit ghim (detached HEAD); chọn nhánh trước khi chỉnh sửa (nhánh tính năng hoặc `main` theo luồng BA Master/chủ repo). Mở `EveSense-BA-Master.code-workspace`; xem [workshops/README.md](../workshops/README.md) cho phát triển, clone xưởng độc lập và sync snapshot. `pnpm run ba:source:check` chạy tests ở xưởng; `pnpm run ba:sync` cập nhật runtime sau khi source đã commit và sạch.

Mỗi máy có `.env.local`, SDK, Chrome, draw.io và credentials riêng. Git chuyển mã nguồn/commit, không chuyển dữ liệu AVD, webhook, token, đề riêng hoặc font/cỡ nút đang lưu trong app.

## Giữ nhánh user gọn

Master có thêm cấu hình xưởng; không merge toàn bộ nhánh master vào user. Sau khi review skill, đồng bộ snapshot trên master, rồi cập nhật riêng thư mục `.agents/skills/<skill>/` và `ba/skill-lock.json` trên user bằng PR/commit. Nhánh user tiếp tục không cần clone xưởng.

Tài liệu và nguồn phát hành skill được giữ giấy phép Apache-2.0/NOTICE. Chỉ publish thay đổi source sau review và quyền push thích hợp; không tạo tag/release tự động trong setup. Cách dùng pnpm và Git submodules của app/server vẫn theo [TEAM_SETUP.md](TEAM_SETUP.md).

## BA Master có thể push source trực tiếp

BA Master/chủ repo có thể push source đã review/kiểm thử trực tiếp lên `main` của `Tunhoclaptrinh/drawio-diagram-skills` khi quyền GitHub và branch protection cho phép. `feat/ba-master` là nhánh của repo EveSense Workspace; `main` được push ở đây là nhánh của repo skill, hai repo khác nhau. Push source trước, sync snapshot/lock và con trỏ xưởng, rồi push workspace. Không tự cập nhật nhánh user hoặc tạo tag/release. Xem [quy trình đầy đủ](../workshops/README.md#ba-master-push-trực-tiếp-repo-skill-đã-publish).
