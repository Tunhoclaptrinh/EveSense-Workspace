# Chạy EveSense local: chạy riêng hoặc chạy tất cả

Cập nhật 03/11/2026. Các lệnh này là tiện ích riêng của **workspace chứa `app/`, `gateway-node/`, `package.json` và `scripts/`**, không cài package toàn cục và không sửa launcher Android của mobile base.

## Một lệnh nên dùng hằng ngày

Mở terminal ở `/đường/dẫn/tới/EveSense-Workspace` rồi chạy:

```bash
pnpm run dev
```

Lệnh này mở **Gateway Node từ `gateway-node/`** (mặc định cổng 4001), chờ kiểm tra sức khỏe, rồi mở Android và Metro. Tạo `gateway-node/.env` theo [mẫu cấu hình Gateway](../gateway-node/README.md) trước khi chạy. Chế độ Docker/NestJS vẫn trỏ tới repo con `server/`.

Nếu terminal đang ở nơi khác, vẫn chỉ cần một lệnh:

```bash
npm --prefix /đường/dẫn/tới/EveSense-Workspace run dev
```

AVD được phát hiện trên máy khi kiểm tra: `Small_Phone_20_9`. Launcher đọc SDK từ `ANDROID_HOME`, `ANDROID_SDK_ROOT` hoặc `app/android/local.properties`; không hardcode đường dẫn tài khoản vào mã nguồn.

## Chọn chạy đơn hoặc chạy tất

| Lệnh tại workspace | Thành phần được mở |
| --- | --- |
| `pnpm run dev` hoặc `pnpm run dev:all` | Android + Metro + Gateway Node, không cần Docker |
| `pnpm run dev:app` | Android + Metro; phù hợp Edge Offline hoặc gọi Make trực tiếp |
| `pnpm run dev:server` | Gateway Node và dashboard quản lý thiết bị |
| `pnpm run dev:metro` | Chỉ Metro; không build app, không mở máy ảo |
| `pnpm run dev:docker` | Android + Metro + Gateway Docker + n8n |
| `pnpm run dev:services` | Chỉ Gateway Docker + n8n |
| `pnpm run dev:doctor` | Kiểm tra Java, dependencies, ADB, AVD, Docker và Compose |
| `pnpm run dev:services:stop` | Dừng stack Docker mang project name `evesense-local`, giữ volumes |
| `pnpm run dev:test` | Kiểm thử launcher workspace |

**“Tất cả” ở chế độ Docker** là stack có trong repo: mobile, Metro, Gateway và n8n. Make.com, Gemini, Google Sheets/Calendar/Drive và Slack là dịch vụ bên ngoài; launcher không tạo tài khoản, tự bật scenario hay gửi dữ liệu đến đó.

## Chuẩn bị một lần

Cần Node >= 22.11, JDK 17, Android SDK phù hợp với project và một AVD hoặc điện thoại bật USB debugging. Không phải cài lại các công cụ này mỗi lần chạy.

Nếu đã có `app/node_modules` và `gateway-node/node_modules`, bỏ qua bước cài dependencies. Nếu clone mới, ưu tiên `pnpm run setup` tại workspace root (xem [onboarding team](TEAM_SETUP.md)). Hoặc cài riêng theo lockfiles:

```bash
cd app && corepack pnpm install --frozen-lockfile
```

```bash
cd gateway-node && npm ci
```

Hai lệnh trên chạy từ workspace trong hai lượt riêng. Có thể thay bằng `corepack pnpm --dir app install --frozen-lockfile` và `npm --prefix gateway-node ci` để terminal luôn ở workspace. Root không cần `npm install` vì launcher chỉ dùng Node built-ins.

Muốn dùng `dev:docker`/`dev:services`, Docker daemon phải chạy và tài khoản hiện tại có quyền sử dụng Docker; lần đầu có thể cần tải image và build Gateway. `dev:app`, `dev:server` và `dev:metro` không cần Docker. `dev:doctor` kiểm tra tất cả nên vẫn báo Docker chưa đạt nếu bạn chỉ phát triển app; không đồng nghĩa app không chạy được.

Trên macOS, các lệnh cũ `pnpm run app:ios` hoặc `cd app && pnpm run ios` vẫn dùng được sau khi chuẩn bị Xcode/CocoaPods. Launcher “chạy tất” hiện dành cho Android, không tự chạy iOS trên Ubuntu.

## Cấu hình riêng của máy

Khi chạy Gateway Node, giữ `PORT` trong `gateway-node/.env` làm mặc định hoặc đặt `GATEWAY_PORT` để ghi đè. Cấu hình Docker cũ mặc định dùng cổng 4000. Khi chuyển sang máy khác, tùy chọn sao chép `.env.local.example` thành `.env.local` ở **workspace root**, chỉ khi chưa có file cấu hình cá nhân. `.env.local` được bỏ qua trong Git; không lưu secret vào file mẫu.

```dotenv
GATEWAY_PORT=4001
N8N_PORT=5678
RCT_METRO_PORT=8081
EVESENSE_AVD=Small_Phone_20_9
```

Biến môi trường đang có ưu tiên hơn `.env.local`; cờ dòng lệnh ưu tiên hơn các giá trị đó. Khi không đặt cổng ở hai nơi này, launcher đọc `PORT` trong `gateway-node/.env` cho Gateway Node hoặc dùng `server/deploy/.env` khi chạy Docker. Credentials có thể đặt trong `.env.local`; launcher không in giá trị các khóa.

Một vài biến thể vẫn là một lệnh:

```bash
pnpm run dev --avd Small_Phone_20_9
pnpm run dev:app --no-emulator
pnpm run dev --gateway-port 4100 --port 8082
pnpm run dev:docker --n8n-port 5680
```

`--avd` chỉ chọn máy ảo khi chưa có Android online. `--no-emulator` yêu cầu thiết bị đang online, không tự mở AVD. Khi nhiều thiết bị cùng online, dùng `pnpm run dev:app --device <tên-thiết-bị>` theo React Native CLI. Các cờ Android còn lại như `--mode`, `--extra-params`, `--port` được chuyển tiếp cho launcher gốc.

## Địa chỉ local và cấu hình trong app

| Dịch vụ | Địa chỉ mặc định |
| --- | --- |
| Dashboard Gateway Node | `http://localhost:4001/dashboard` |
| Dashboard NestJS/Docker | `http://localhost:4000` |
| Swagger của NestJS | `http://localhost:4000/api/docs` |
| Health check Gateway Node | `http://localhost:4001/health` |
| n8n khi chạy chế độ Docker | `http://localhost:5678` |
| Metro | `http://127.0.0.1:8081/status` |

Với Gateway Node, mở `GATEWAY_PUBLIC_URL/dashboard` trên điện thoại và bấm **Đăng nhập** để đưa đúng URL vào app. Với `dev:docker`, launcher tạo `adb reverse` cho Gateway cũ. Địa chỉ kết nối Docker mặc định:

```text
http://127.0.0.1:4000/v1/tasks/dispatch
```

Android Emulator cũng có thể dùng `http://10.0.2.2:4000/v1/tasks/dispatch`. Điện thoại thật không dùng `10.0.2.2`; dùng địa chỉ qua `adb reverse` khi cắm USB, hoặc địa chỉ LAN của máy tính khi kết nối Wi-Fi. Nếu đổi cổng, sửa URL tương ứng.

Cấu hình kết nối app là thao tác ban đầu riêng; launcher không ghi đè Zustand hoặc tự thay webhook người dùng đã lưu. Edge Local không gọi Gateway; chuyển Hybrid/Cloud khi muốn kiểm tra đường gửi mạng. Kết nối Gateway bật E2EE cần khóa trùng với cấu hình server. Node development giữ cơ chế development hiện có; Docker production giữ quy tắc xác thực của server. Không dùng các cấu hình development làm triển khai production.

n8n lần đầu cần tạo tài khoản, import workflow và bật workflow theo ý bạn. Gateway chạy không đồng nghĩa các workflow downstream đã hoạt động.

## Dừng, mở lại và giữ dữ liệu

- Nhấn **Ctrl+C trong terminal đã chạy lệnh**. Launcher dừng Gateway, emulator, Metro hoặc container do phiên đó mở.
- Android launcher gốc tự dọn Metro/CLI do nó sở hữu. Gateway/Metro/container/emulator đã chạy trước phiên được dùng lại và không bị dừng bởi Ctrl+C của phiên mới.
- Dịch vụ đã có sẵn có thể ghi log tại terminal cũ. Không chiếm hoặc giết tiến trình khác khi cổng bị dùng sai project.
- Chế độ Docker dùng project `evesense-local`. Các container mang tên cố định từ Compose cũ có thể xung đột nếu bạn đang chạy stack ở project khác; kiểm tra `docker ps` và chọn một cách chạy, không dùng hai stack Gateway cùng cổng.
- Ctrl+C không xóa Docker volume, app đã cài hoặc dữ liệu người dùng. Muốn dừng stack local từ terminal khác dùng `pnpm run dev:services:stop`; lệnh này dừng cả stack local đã chọn, không xóa volume.

## Xử lý nhanh

| Hiện tượng | Cách kiểm tra |
| --- | --- |
| `ADB ... Operation not permitted` trong phiên agent | Quyền sandbox; cần phiên công cụ được cấp quyền, hoặc chạy lệnh trực tiếp trong terminal máy bạn |
| Android `unauthorized` | Mở khóa điện thoại và chấp nhận hộp thoại USB debugging |
| Không có AVD | Tạo AVD trong Android Studio, kiểm tra `emulator -list-avds` |
| Metro đúng cổng nhưng khác project | Dùng cổng khác qua `--port 8082`, không dừng server của project khác |
| Docker permission denied | Kiểm tra Docker daemon/quyền truy cập Docker của tài khoản; app/Node Gateway vẫn có thể chạy không dùng Docker |
| Cổng 4000 bị dùng bởi dịch vụ khác | Dùng `--gateway-port 4100` và cập nhật URL trong app |
| App không có JS bundle | Giữ Metro chạy; kiểm tra `/status`, ADB và Fast Refresh trước khi rebuild |
| Dashboard Node bị 404 | Chạy launcher mới; Nest CLI đã được cấu hình copy/watch `src/public` vào `dist/public` |

## Trạng thái kiểm chứng trong phiên Codex

- Kiểm tra cú pháp launcher và 10 test hành vi (cổng/arguments, tái sử dụng dịch vụ, chặn cổng sai, chờ health, thoát lỗi, dọn tiến trình sở hữu, giữ container cũ).
- Hai file Docker Compose parse hợp lệ; sửa build context từ `../server` sai sang `..`, trỏ đúng repo `server`.
- App: lint 0 lỗi/cảnh báo, TypeScript 0 lỗi, Jest 15/15 suites — 134/134 tests PASS. Gateway build và test PASS; đã xác nhận `dist/public/index.html` được copy.
- **Cập nhật lượt rà UI tiếp theo:** `pnpm run dev:app` đã build/cài/mở app thành công trên emulator-5554, tái sử dụng Metro 8081 đúng workspace. Đã rà giao diện bằng ảnh thực tế. Gateway/Docker chưa được xác minh runtime ở lượt này; lỗi sandbox/token trước đó là lịch sử và không còn áp dụng cho lần mở app đã thành công.
