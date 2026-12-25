# EveSense: repo workspace và thiết lập cho team

> Từ 10/12/2026 mỗi repo chỉ còn một nhánh `main` (workspace, app, server). Các đoạn nhắc `feat/ba-user`, `feat/ba-master` hoặc `feat/evesense` là lịch sử; nhánh cũ còn trên tag `archive/*`. BA-Exam vẫn chỉ giữ local, không push.

Cập nhật 04/11/2026. Hai repo đã được chủ tài khoản tạo: [EveSense-Workspace](https://github.com/Tunhoclaptrinh/EveSense-Workspace) và [EveSense-Gateway](https://github.com/Tunhoclaptrinh/EveSense-Gateway). Repo mobile [App-CrossPlatform](https://github.com/Tunhoclaptrinh/App-CrossPlatform/tree/feat/evesense) giữ nguyên lịch sử và nhánh `feat/evesense`. Git remotes dùng SSH; `.gitmodules` trỏ về đúng repo con.

Git push/pull/clone dùng SSH đang hoạt động, **không cần GitHub CLI đăng nhập**. GitHub CLI chỉ cần khi muốn tạo repo hoặc quản lý repo qua API; không chạy lại lệnh tạo hai repo này.

## Remote và nhánh đã thiết lập

| Repo local | Remote `origin` | Nhánh / upstream |
| --- | --- | --- |
| Workspace root | `git@github.com:Tunhoclaptrinh/EveSense-Workspace.git` | `main` → `origin/main` |
| `app/` | `git@github.com:Tunhoclaptrinh/App-CrossPlatform.git` | `main` → `origin/main` |
| `server/` | `git@github.com:Tunhoclaptrinh/EveSense-Gateway.git` | `main` → `origin/main` |

Không cần tạo repo lại. Dùng `git remote -v`, `git -C app remote -v` và `git -C server remote -v` để kiểm tra URL trên máy mình. `.gitmodules` chứa URL dùng khi clone mới; nếu chủ sở hữu đổi URL, cập nhật file này, commit và chạy `git submodule sync --recursive`.

GitHub CLI chỉ cần cho tác vụ quản trị qua API. Git push/pull/clone hoạt động qua SSH key riêng của mỗi người. Kiểm tra bằng `ssh -T git@github.com`: GitHub thông báo xác thực thành công kèm việc không cung cấp shell; exit code 1 có thể xuất hiện dù xác thực thành công. Không gửi token/SSH private key hoặc passphrase cho người khác.

Trong GitHub → từng repo → Settings → Collaborators/Manage access, mời thành viên cho **cả ba repo** (workspace, Gateway, mobile). Có quyền workspace chưa đủ để tải repo con private. Với organization có thể cấp qua team, tùy quyền quản trị hiện có. Quyền riêng tư của repo cha không thay đổi quyền riêng tư repo con.

## Luồng Gateway Node của app

Workspace ghim app chứa màn đăng nhập và quản lý thiết bị. Chạy `pnpm run setup` để lấy app và cài Gateway từ `gateway-node/`. Điền `gateway-node/.env` rồi chạy `pnpm run dev` hoặc `pnpm run dev:server`. Đăng nhập từ dashboard HTTPS của Gateway để dùng đúng URL đang chạy. [Cấu hình và triển khai Gateway Node](../gateway-node/README.md).

Các repo con `server/` (NestJS/Docker) và workshop giữ nguyên cấu trúc của nhóm. Chạy `pnpm run setup -- --with-legacy` nếu cần những phần này và đã có quyền truy cập.

## Mỗi thành viên: chuẩn bị một lần

Hướng dẫn launcher đã kiểm tra trên Ubuntu; macOS cần Android SDK tương ứng. Windows nên dùng môi trường phát triển React Native phù hợp; chưa xác minh launcher native Windows. iOS chỉ build trên macOS với Xcode/CocoaPods theo hướng dẫn trong `app/`.

1. Cài Git, Node >=22.11 và Corepack. Khuyến nghị cùng Node 22.23.4 với máy đã kiểm tra. `pnpm run setup` gọi `corepack pnpm` để lấy đúng phiên bản từ `app/package.json`; không dùng `npm install` trong mobile hoặc sửa lockfile để né lỗi cài đặt. Nếu Node không kèm Corepack, cài Corepack trước.
2. Cấu hình tên/email Git của riêng mình và SSH key GitHub, chấp nhận lời mời truy cập repo. Kiểm tra `ssh -T git@github.com`. SSH key hoặc passphrase không được commit. Lần đầu gặp host mới, đối chiếu fingerprint với tài liệu GitHub chính thức.
3. Cài JDK 17, Android Studio/SDK theo cấu hình `app/android/`; đặt `JAVA_HOME`, `ANDROID_HOME` và đưa `platform-tools`, `emulator` vào PATH. Tạo AVD hoặc nối điện thoại bật USB debugging. Các đường dẫn SDK thuộc máy cá nhân, không commit `android/local.properties`.
4. Clone và bootstrap:

```bash
git clone git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
pnpm run setup
git config --local push.recurseSubmodules check
pnpm run dev:doctor
pnpm run dev
```

`setup` khởi tạo mọi submodule được khai báo đúng commit đã ghim (app/server và repo sản phẩm skill trên nhánh BA master), tạo `.env.local` với quyền riêng tư khi chưa có, chạy `corepack pnpm install --frozen-lockfile` trong app và `npm ci` trong server. Lệnh `git config` bật kiểm tra commit submodule trước mọi lần push repo cha trên máy đó. Cần mạng để tải dependencies. Root không cần `npm install`. Nếu lỗi giữa chừng, sửa môi trường rồi chạy lại; không xóa dữ liệu app. `pnpm run setup --skip-install` chỉ khởi tạo submodule/cấu hình, dùng khi đã có dependencies hoặc kiểm tra clone.

Nếu bất kỳ repo con nào, kể cả repo sản phẩm skill, có thay đổi local hoặc khác commit được ghim, setup dừng trước khi checkout; commit/stash và đọc quy trình đồng bộ bên dưới. Script không tự chuyển nhánh phát triển. Nó không cài Android SDK, Docker hay CocoaPods.

## Cấu hình local và chạy đơn/chạy tất

Chỉnh `.env.local` do setup tạo: `EVESENSE_AVD` để trống sẽ dùng thiết bị đang online hoặc AVD đầu tiên. `EVESENSE_HOST_AUDIO=0` mặc định; chỉ đặt `1` khi muốn AVD nhận tiếng từ micro máy tính. Quyền Microphone trong Android vẫn cần cấp khi ghi âm.

Không chép cấu hình cá nhân của chủ repo sang máy team. Mỗi người đặt credentials Gateway/Make riêng, nhập kết nối trong app; các biến `.env.local` không tự điền webhook vào store của app. Dữ liệu AsyncStorage, font/cỡ nút, tệp đính kèm và dữ liệu máy ảo không có trong Git. Khôi phục cấu hình qua tính năng backup app nếu cần, truyền backup có secret qua kênh riêng.

| Lệnh tại workspace | Thành phần |
| --- | --- |
| `pnpm run dev` | Android + Metro + Gateway Node |
| `pnpm run dev:app` | Android + Metro |
| `pnpm run dev:server` | Gateway Node |
| `pnpm run dev:metro` | Metro |
| `pnpm run dev:docker` | Android + Metro + Gateway Docker + n8n |
| `pnpm run dev:services` | Gateway Docker + n8n |

Docker chỉ cần cho hai chế độ Docker. `dev:doctor` cũng kiểm tra Docker, nên có thể báo thiếu Docker dù bạn chỉ chạy app. Chi tiết ports, localhost và dừng: [LOCAL_DEVELOPMENT.md](LOCAL_DEVELOPMENT.md). Make/Gemini và dịch vụ ngoài cần cấu hình riêng trong `server/deploy/`; khởi động local không tự kích hoạt các workflow đó.

## Bắt đầu sửa code

Submodule clone mặc định ở detached HEAD. Chuyển sang nhánh trước khi sửa/commit:

```bash
git -C app switch main
git -C server switch main
```

Nếu local chưa có nhánh, dùng `git -C app switch main` hoặc `git -C server switch --track origin/main`. Kiểm tra `git status` và `git log` trước khi pull; nhánh có thể mới hơn commit workspace ghim. Phát triển theo nhánh tính năng và PR của team; ví dụ `git -C app switch -c feat/my-task`. Repo mobile `main` chứa cả Base và EveSense; mốc Base trước EveSense là tag `archive/base/pre-evesense`.

## Đồng bộ và chia sẻ thay đổi

Để tái tạo phiên bản workspace được review, khi root và hai repo con sạch, không còn commit cá nhân chưa được lưu trên nhánh:

```bash
git pull --ff-only
git submodule sync --recursive
git submodule update --init --recursive
pnpm run setup
```

`submodule update` có thể đưa repo con về detached HEAD. Giữ commit cá nhân trên nhánh trước khi chạy. Không dùng `--force`, `reset --hard` hoặc `submodule update --remote` như cách đồng bộ thường ngày: workspace phải dùng đúng commit được review. Sau khi sync, chuyển lại nhánh thích hợp nếu tiếp tục phát triển.

Khi thay đổi app/server: chạy kiểm định trong repo con, commit, push nhánh và hoàn tất PR nếu team dùng PR. Sau đó checkout commit đã được chấp thuận trong repo con, cập nhật con trỏ tại workspace:

```bash
git add app server
git commit -m "chore: update EveSense submodule revisions"
git push --recurse-submodules=check origin main
```

Nếu repo con chưa có thay đổi thì không cần commit nó. `git add app` tại root chỉ lưu SHA, không lưu file chưa commit bên trong app. `--recurse-submodules=check` giúp phát hiện commit con chưa có trên remote; mọi người vẫn phải có quyền truy cập đúng repo. Không bỏ qua lỗi này để push workspace không clone được.

## Kiểm định

```bash
pnpm run workspace:test
cd app
pnpm run lint
npx tsc --noEmit
npm test -- --runInBand
```

Server: `npm --prefix server test`, `npm --prefix server run lint`. Khi sửa blueprints: `python3 server/deploy/make/validate_universal_router.py`. Không chạy đồng thời nhiều native builds khi máy đang thiếu RAM.

Sau lần push đầu, kiểm tra từ thư mục mới để phát hiện thiếu quyền truy cập/submodule/lockfile:

```bash
git clone --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git EveSense-team-check
cd EveSense-team-check
pnpm run setup
git submodule status --recursive
```

Dòng submodule không có tiền tố `-`, `+` hoặc `U` nghĩa là đã khởi tạo và khớp commit ghim. Các file `.env*`, `.aws/`, `.codex/`, backups, chat cá nhân và `deploy/` mirror cũ được ignore trong repo cha. Trước khi thêm file mới, dùng `git diff --cached` để review; ignore không bảo vệ secret đã từng được commit trong lịch sử repo con.

## BA Master và xưởng local

BA-Exam là xưởng đầy đủ, không phải repo sản phẩm drawio-diagram-skills. Theo lựa chọn hiện tại nó chỉ nằm local tại workshops/BA-Exam, không có remote; clone GitHub không chuyển xưởng, vendor hay tài liệu/bài tập private. Chuyển folder riêng theo workshops/README.md trên nhánh master. Setup chỉ khởi tạo các submodule được khai báo, không chạm Git hoặc sửa dở trong xưởng local.
