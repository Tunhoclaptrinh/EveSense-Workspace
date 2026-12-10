# BA dùng skill trong EveSense

> Từ 10/12/2026 mỗi repo chỉ còn một nhánh `main` (workspace, app, server). Các đoạn nhắc `feat/ba-user`, `feat/ba-master` hoặc `feat/evesense` là lịch sử; nhánh cũ còn trên tag `archive/*`. BA-Exam vẫn chỉ giữ local, không push.

Nhánh `feat/ba-user` chứa bản skill đã phát hành. Nhánh `feat/ba-master` kế thừa bản này và thêm công cụ điều phối xưởng thật `workshops/BA-Exam/` (local) và repo sản phẩm `workshops/drawio-diagram-skills/` (submodule).

Skill đang dùng: [`bpmn-drawio`](../.agents/skills/bpmn-drawio/SKILL.md), phiên bản `1.0.0-rc.2` (pre-release). Bản này phân tích, tạo và rà BPMN; chưa cung cấp toàn bộ hoạt động BA hoặc các skill UML/ERD/C4. Nguồn/commit/hashes được ghim trong [skill-lock.json](skill-lock.json).

## Clone trên máy khác

```bash
git clone --branch main --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
pnpm run setup
pnpm run ba:verify
pnpm run ba:check
```

Cần Python >=3.10 để dùng skill; Node/pnpm/Corepack và quyền GitHub/SSH theo [hướng dẫn team](../docs/TEAM_SETUP.md). App/Android vẫn có yêu cầu SDK/JDK riêng. `pnpm run setup` chuẩn bị app/server, không tự tải draw.io hoặc cài Chrome.

Agent đọc `.agents/skills/bpmn-drawio/SKILL.md`; có thể yêu cầu rõ: “Dùng skill bpmn-drawio trong workspace để phân tích và vẽ quy trình …”. Với agent không tự tìm `.agents/skills`, cung cấp đường dẫn đó hoặc cài bản skill vào vị trí agent hỗ trợ. Không giả định mọi IDE tự nhận cùng một thư mục.

Nguồn đề/yêu cầu riêng đặt ở `ba-work/<ten-tac-vu>/`; ảnh, báo cáo hoặc gói sinh ra đặt ở `ba-output/`. Hai thư mục này được ignore mặc định. Chỉ đưa tài liệu nghiệp vụ đã được phép chia sẻ vào Git bằng thao tác có chủ đích.

## Kiểm tra và xuất hình

```bash
pnpm run ba:verify
pnpm run ba:check
pnpm run ba:doctor --drawio-root /path/to/drawio --output-dir ba-output/doctor
pnpm run ba:render ba-work/example/model.drawio --drawio-root /path/to/drawio --output-dir ba-output/example
pnpm run ba:package --output-dir ba-output/candidate
```

Các lệnh chuyển tiếp tùy chọn tới script của skill. Xem [README skill](../.agents/skills/bpmn-drawio/README.md) cho toàn bộ tham số, Chrome/Chromium và giới hạn renderer. Renderer cần nguồn draw.io phù hợp; nguồn đã kiểm tra là commit `17b367b91dbab91804f852645788d7ffb46dcb79` của `jgraph/drawio`. Tải/cài nguồn trên máy mới là thao tác riêng có chủ đích; đường dẫn máy được truyền bằng cờ, không ghi vào repo.

`ba:verify` so khớp toàn bộ file snapshot với lock trước khi chạy tool. Không sửa trực tiếp snapshot để tránh lệch bản phát hành; chuyển sang nhánh master nếu phát triển skill. Unit tests pass không chứng minh quy trình nghiệp vụ đúng hoặc đạt chứng nhận OMG; cần đọc yêu cầu và xem lại ảnh.

## Chuyển sang xưởng

```bash
git switch main
git submodule update --init --recursive
```

Nếu chưa có nhánh local: `git switch main`. Commit/stash công việc trước khi đổi nhánh. Đọc [hướng dẫn hai vai trò](../docs/BA_WORKSPACE.md). Khi rời nhánh master, thư mục xưởng đã checkout có thể còn trên máy; nhánh user ignore riêng đường dẫn đó để giữ công việc local. Không xóa cưỡng bức hoặc thêm lại xưởng vào nhánh user. Trên master, gitlink vẫn được theo dõi bình thường.

BA-Exam chứa toàn bộ vendor draw.io, tài liệu/đề/bài làm, tests và khu vực agent. Repo sản phẩm không thay thế môi trường này. Xưởng chỉ giữ local theo lựa chọn hiện tại; clone nhánh master không tự tải xưởng. Xem hướng dẫn trên master trước khi chuyển folder sang máy khác.
