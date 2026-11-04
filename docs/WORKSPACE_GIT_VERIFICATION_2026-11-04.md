# Kiểm định workspace Git — 04/11/2026

Repo cha đã được khởi tạo trên nhánh `main`, giữ riêng lịch sử của hai Git submodule. Lần kiểm định đầu ở commit `7500e81` ghim mobile `eecf437` và server `c70f88b9`. Sau khi chủ tài khoản tạo hai repo mới, đã hoàn tất liên kết và push qua SSH như phần cập nhật bên dưới.

## Kết quả kiểm tra

- `npm run workspace:test`: **16/16 pass**, gồm launcher, clone/bootstrap, giữ nguyên `.env.local`, từ chối thay đổi local và commit con lệch pin. Kiểm thử Git trong môi trường agent cần quyền chạy subprocess bên ngoài sandbox hạn chế.
- Mobile: `npm run lint -- --max-warnings=0`, `npx tsc --noEmit`: pass; Jest **21 suites, 203 tests pass**.
- Server: `npm run lint` và `npm test`: pass.
- Clone repo cha và cả hai repo con thật sang thư mục mới ở `/tmp`, dùng URL local thay cho GitHub để kiểm tra khi hai remote mới chưa được tạo: pass. Hai SHA khớp con trỏ workspace.
- Chạy **đầy đủ `npm run setup` trên bản clone mới**: pass. Corepack dùng pnpm **12.11.2** theo `app/package.json`, mobile cài 876 packages theo frozen lockfile; server `npm ci` cài 394 packages. Việc cài mobile dùng pnpm cache có sẵn, nên chưa mô phỏng máy không có cache; vẫn cần mạng/registry phù hợp trên máy team.
- `.env.local` mới chỉ chứa template, không chứa cấu hình của chủ máy; chat riêng/backups không xuất hiện trong clone. Rà staged paths và một số mẫu webhook/API/private key: pass. Đây không phải cuộc audit toàn bộ secret trong lịch sử các repo con.
- `app/`, `server/` được lưu bằng Git mode **160000**; mã nguồn không bị chép lồng vào Git cha. Root `deploy/` là mirror local bị ignore, source chính ở `server/deploy/`.

## Hoàn tất liên kết và kiểm định qua GitHub

- Workspace: [Tunhoclaptrinh/EveSense-Workspace](https://github.com/Tunhoclaptrinh/EveSense-Workspace), `main` theo dõi `origin/main`. Commit `980a19d` xuất bản liên kết, hướng dẫn team và gitlinks mới; báo cáo này được cập nhật ở commit tài liệu tiếp theo.
- Mobile: [Tunhoclaptrinh/App-CrossPlatform](https://github.com/Tunhoclaptrinh/App-CrossPlatform/tree/feat/evesense), đã push `e883c98924f94e546a32e203dd256df85d31b2d9` lên `feat/evesense`.
- Gateway: [Tunhoclaptrinh/EveSense-Gateway](https://github.com/Tunhoclaptrinh/EveSense-Gateway), đã push `2acd897f2e69f253f5f1bb55c030cb66a45db048` lên `main`, upstream `origin/main`. Thêm README và ignore `.env` ngay trong server để bảo vệ khi clone độc lập.
- `.gitmodules` và cấu hình submodule đã sync đúng SSH URL. Repo cha local bật `push.recurseSubmodules=check`; đã push cha bằng `--recurse-submodules=check` sau khi hai commit con có trên GitHub.
- Đã **clone trực tiếp qua GitHub** bằng `git clone --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git` sang thư mục mới, không dùng URL local thay thế. Chạy **đầy đủ `npm run setup`** trên clone đó: pass. Hai SHA khớp gitlink; cả ba working tree sạch sau cài đặt; lockfiles không đổi.
- Clone mới chỉ nhận `.env.local` từ template, không nhận webhook riêng, backups, chat cá nhân, `.aws/` hoặc `.codex/` của máy gốc.
- Quality gates chạy lại: workspace **16/16**, mobile **21 suites / 203 tests**, lint **0 warnings/errors**, TypeScript **0 errors**; server lint và test pass.
- Rà mẫu webhook thật/API key/private key trong lịch sử repo cha và Gateway trước push: không thấy khớp. Kiểm tra này không thay thế audit secret toàn diện.

GitHub CLI vẫn chưa đăng nhập, nhưng **không cản Git qua SSH**; bước push/clone đã hoàn thành. Quyền truy cập đã kiểm tra bằng SSH key của tài khoản trên máy này; chưa kiểm thử tài khoản đồng đội hoặc xác minh visibility qua API. Chủ repo cấp quyền cho team ở cả ba repo theo [TEAM_SETUP.md](TEAM_SETUP.md).

## Phát hiện từ dependencies hiện có

`npm ci` của server báo 26 vulnerabilities (4 low, 13 moderate, 9 high) và cảnh báo dependency `glob` cũ. Không thay dependencies hoặc chạy `npm audit fix --force` trong tác vụ thiết lập Git này. Cần audit riêng trước khi triển khai production; kiểm thử pass không chứng minh dependency an toàn.

Không thay đổi cấu hình Make, font/cỡ nút hoặc dữ liệu app trên máy đang dùng. Không reinstall/wipe AVD trong tác vụ này. Cách clone, setup, chuyển nhánh và push submodule: [TEAM_SETUP.md](TEAM_SETUP.md).
