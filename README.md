# EveSense Workspace

[Repo điều phối cho team](https://github.com/Tunhoclaptrinh/EveSense-Workspace), chứa hai Git submodule với lịch sử riêng:

| Thư mục | Repo | Nhánh phát triển |
| --- | --- | --- |
| `app/` | [App-CrossPlatform](https://github.com/Tunhoclaptrinh/App-CrossPlatform/tree/feat/evesense) | `feat/evesense` |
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

- [Thiết lập repo GitHub và onboarding team](docs/TEAM_SETUP.md)
- [Hướng dẫn mobile](app/README.md), [bàn giao hiện tại](app/HANDOVER_CONTEXT.md)
- [Gateway](server/README.md), [Make blueprints](server/deploy/make/)
- [Quy chuẩn lập trình](app/docs/CONVENTIONS.md), [quy tắc workspace](AGENTS.md)
- [Tham chiếu workspace lịch sử](docs/WORKSPACE_REFERENCE_LEGACY.md)

## BA skill branches

Nhánh `feat/ba-user` kèm skill BPMN đã phát hành; `feat/ba-master` thêm xưởng Git độc lập, dùng để phát triển và tạo skill mới. Dùng `pnpm run ba:verify`, `pnpm run ba:check`; xem [hướng dẫn BA](ba/README.md) và [kiến trúc nhiều thiết bị](docs/BA_WORKSPACE.md). App/server không thay đổi.

Nhánh hiện tại `feat/ba-master`: mở `EveSense-BA-Master.code-workspace` để làm việc với app và [xưởng skill độc lập](workshops/README.md). Dùng `pnpm run ba:source:check` và `pnpm run ba:sync` sau khi commit source đã review. Clone xưởng riêng từ GitHub vẫn dùng được ở dự án khác.

Master còn có [ba-skill-maintainer](.agents/skills/ba-skill-maintainer/SKILL.md), hướng dẫn agent phát triển/đóng gói/đồng bộ skill thay vì sửa bản runtime. Kết quả clone và kiểm thử: [BA_WORKSPACE_VERIFICATION_2026-11-04.md](docs/BA_WORKSPACE_VERIFICATION_2026-11-04.md).

BA Master/chủ repo có thể [push trực tiếp source skill lên main](workshops/README.md#ba-master-push-trực-tiếp-repo-skill-đã-publish) khi quyền GitHub cho phép; sau đó sync và push workspace để cập nhật bản được ghim.
