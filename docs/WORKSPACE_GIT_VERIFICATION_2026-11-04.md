# Kiểm định workspace Git — 04/11/2026

Repo cha đã được khởi tạo trên nhánh `main`, giữ riêng lịch sử của hai Git submodule. Commit đầu `7500e81` ghim mobile `eecf437` (`feat/evesense`) và server `c70f88b9` (`main`). Mobile đã push thành công lên remote hiện có. Hai repo mới dự kiến: `Tunhoclaptrinh/EveSense-Workspace`, `Tunhoclaptrinh/EveSense-Gateway`, private.

## Kết quả kiểm tra

- `npm run workspace:test`: **16/16 pass**, gồm launcher, clone/bootstrap, giữ nguyên `.env.local`, từ chối thay đổi local và commit con lệch pin. Kiểm thử Git trong môi trường agent cần quyền chạy subprocess bên ngoài sandbox hạn chế.
- Mobile: `npm run lint -- --max-warnings=0`, `npx tsc --noEmit`: pass; Jest **21 suites, 203 tests pass**.
- Server: `npm run lint` và `npm test`: pass.
- Clone repo cha và cả hai repo con thật sang thư mục mới ở `/tmp`, dùng URL local thay cho GitHub để kiểm tra khi hai remote mới chưa được tạo: pass. Hai SHA khớp con trỏ workspace.
- Chạy **đầy đủ `npm run setup` trên bản clone mới**: pass. Corepack dùng pnpm **12.11.2** theo `app/package.json`, mobile cài 876 packages theo frozen lockfile; server `npm ci` cài 394 packages. Việc cài mobile dùng pnpm cache có sẵn, nên chưa mô phỏng máy không có cache; vẫn cần mạng/registry phù hợp trên máy team.
- `.env.local` mới chỉ chứa template, không chứa cấu hình của chủ máy; chat riêng/backups không xuất hiện trong clone. Rà staged paths và một số mẫu webhook/API/private key: pass. Đây không phải cuộc audit toàn bộ secret trong lịch sử các repo con.
- `app/`, `server/` được lưu bằng Git mode **160000**; mã nguồn không bị chép lồng vào Git cha. Root `deploy/` là mirror local bị ignore, source chính ở `server/deploy/`.

## Việc chủ tài khoản cần hoàn tất

GitHub CLI trên máy chưa đăng nhập tại lúc kiểm tra, nên **chưa tạo/push hai repo mới**, chưa kiểm tra clone qua GitHub cho chúng. Xác thực bằng `gh auth login`, sau đó dùng các lệnh trong [TEAM_SETUP.md](TEAM_SETUP.md) để tạo/push repo và cấp quyền team cho cả ba repo. Mobile SSH và push repo hiện có đã hoạt động.

## Phát hiện từ dependencies hiện có

`npm ci` của server báo 26 vulnerabilities (4 low, 13 moderate, 9 high) và cảnh báo dependency `glob` cũ. Không thay dependencies hoặc chạy `npm audit fix --force` trong tác vụ thiết lập Git này. Cần audit riêng trước khi triển khai production; kiểm thử pass không chứng minh dependency an toàn.

Không thay đổi cấu hình Make, font/cỡ nút hoặc dữ liệu app trên máy đang dùng. Không reinstall/wipe AVD trong tác vụ này. Cách clone, setup, chuyển nhánh và push submodule: [TEAM_SETUP.md](TEAM_SETUP.md).
