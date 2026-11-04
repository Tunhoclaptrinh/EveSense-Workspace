# EveSense: repo workspace và thiết lập cho team

Cập nhật 04/11/2026. Hai repo đã được chủ tài khoản tạo: [EveSense-Workspace](https://github.com/Tunhoclaptrinh/EveSense-Workspace) và [EveSense-Gateway](https://github.com/Tunhoclaptrinh/EveSense-Gateway). Repo mobile [App-CrossPlatform](https://github.com/Tunhoclaptrinh/App-CrossPlatform/tree/feat/evesense) giữ nguyên lịch sử và nhánh `feat/evesense`. Git remotes dùng SSH; `.gitmodules` trỏ về đúng repo con.

Git push/pull/clone dùng SSH đang hoạt động, **không cần GitHub CLI đăng nhập**. GitHub CLI chỉ cần khi muốn tạo repo hoặc quản lý repo qua API; không chạy lại lệnh tạo hai repo này. Phần tạo repo dưới đây được giữ làm tham khảo cho workspace khác.

## Chủ repo: tạo và đẩy lên GitHub lần đầu

Trên máy đang có workspace, cài GitHub CLI nếu chưa có, rồi tự đăng nhập trong terminal. Không gửi token cho người khác hoặc lưu vào repo:

```bash
gh auth login --hostname github.com --web --git-protocol ssh
gh auth status
ssh -T git@github.com
```

GitHub hiện thông báo xác thực thành công qua SSH kèm việc không cung cấp shell; lệnh `ssh -T` có thể trả exit code 1 dù đã xác thực. Kiểm tra đúng tài khoản `Tunhoclaptrinh`. Sau đó, tại workspace root đã được commit:

```bash
git -C app push origin feat/evesense
gh repo create Tunhoclaptrinh/EveSense-Gateway --private --source server --remote origin --push
gh repo create Tunhoclaptrinh/EveSense-Workspace --private --source . --remote origin
git push --recurse-submodules=check -u origin main
```

Các lệnh `gh repo create` chỉ chạy một lần. Nếu repo đã tồn tại, kiểm tra `git remote -v` trong đúng repo; thêm remote còn thiếu và push thay vì tạo lại. Không dùng force push. Nếu chọn tên hoặc chủ sở hữu khác, cập nhật `.gitmodules`, hướng dẫn này và chạy `git submodule sync --recursive` trước khi commit/push.

Trong GitHub → từng repo → Settings → Collaborators/Manage access, mời thành viên cho **cả ba repo** (workspace, Gateway, mobile). Có quyền workspace chưa đủ để tải repo con private. Với organization có thể cấp qua team, tùy quyền quản trị hiện có. Private workspace không làm repo mobile hiện có trở thành private.

## Mỗi thành viên: chuẩn bị một lần

Hướng dẫn launcher đã kiểm tra trên Ubuntu; macOS cần Android SDK tương ứng. Windows nên dùng môi trường phát triển React Native phù hợp; chưa xác minh launcher native Windows. iOS chỉ build trên macOS với Xcode/CocoaPods theo hướng dẫn trong `app/`.

1. Cài Git, Node >=22.11 và Corepack. Khuyến nghị cùng Node 22.23.4 với máy đã kiểm tra. `npm run setup` gọi `corepack pnpm` để lấy đúng phiên bản từ `app/package.json`; không dùng `npm install` trong mobile hoặc sửa lockfile để né lỗi cài đặt. Nếu Node không kèm Corepack, cài Corepack trước.
2. Cấu hình tên/email Git của riêng mình và SSH key GitHub, chấp nhận lời mời truy cập repo. Kiểm tra `ssh -T git@github.com`. SSH key hoặc passphrase không được commit. Lần đầu gặp host mới, đối chiếu fingerprint với tài liệu GitHub chính thức.
3. Cài JDK 17, Android Studio/SDK theo cấu hình `app/android/`; đặt `JAVA_HOME`, `ANDROID_HOME` và đưa `platform-tools`, `emulator` vào PATH. Tạo AVD hoặc nối điện thoại bật USB debugging. Các đường dẫn SDK thuộc máy cá nhân, không commit `android/local.properties`.
4. Clone và bootstrap:

```bash
git clone --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git
cd EveSense-Workspace
npm run setup
git config --local push.recurseSubmodules check
npm run dev:doctor
npm run dev
```

`setup` khởi tạo hai submodule đúng commit đã ghim, tạo `.env.local` với quyền riêng tư khi chưa có, chạy `corepack pnpm install --frozen-lockfile` trong app và `npm ci` trong server. Lệnh `git config` bật kiểm tra commit submodule trước mọi lần push repo cha trên máy đó. Cần mạng để tải dependencies. Root không cần `npm install`. Nếu lỗi giữa chừng, sửa môi trường rồi chạy lại; không xóa dữ liệu app. `npm run setup -- --skip-install` chỉ khởi tạo submodule/cấu hình, dùng khi đã có dependencies hoặc kiểm tra clone.

Nếu repo con có thay đổi local hoặc khác commit được ghim, setup dừng trước khi checkout; commit/stash và đọc quy trình đồng bộ bên dưới. Script không tự chuyển nhánh phát triển. Nó không cài Android SDK, Docker hay CocoaPods.

## Cấu hình local và chạy đơn/chạy tất

Chỉnh `.env.local` do setup tạo: `EVESENSE_AVD` để trống sẽ dùng thiết bị đang online hoặc AVD đầu tiên. `EVESENSE_HOST_AUDIO=0` mặc định; chỉ đặt `1` khi muốn AVD nhận tiếng từ micro máy tính. Quyền Microphone trong Android vẫn cần cấp khi ghi âm.

Không chép cấu hình cá nhân của chủ repo sang máy team. Mỗi người đặt credentials Gateway/Make riêng, nhập kết nối trong app; các biến `.env.local` không tự điền webhook vào store của app. Dữ liệu AsyncStorage, font/cỡ nút, tệp đính kèm và dữ liệu máy ảo không có trong Git. Khôi phục cấu hình qua tính năng backup app nếu cần, truyền backup có secret qua kênh riêng.

| Lệnh tại workspace | Thành phần |
| --- | --- |
| `npm run dev` | Android + Metro + Gateway Node |
| `npm run dev:app` | Android + Metro |
| `npm run dev:server` | Gateway Node |
| `npm run dev:metro` | Metro |
| `npm run dev:docker` | Android + Metro + Gateway Docker + n8n |
| `npm run dev:services` | Gateway Docker + n8n |

Docker chỉ cần cho hai chế độ Docker. `dev:doctor` cũng kiểm tra Docker, nên có thể báo thiếu Docker dù bạn chỉ chạy app. Chi tiết ports, localhost và dừng: [LOCAL_DEVELOPMENT.md](LOCAL_DEVELOPMENT.md). Make/Gemini và dịch vụ ngoài cần cấu hình riêng trong `server/deploy/`; khởi động local không tự kích hoạt các workflow đó.

## Bắt đầu sửa code

Submodule clone mặc định ở detached HEAD. Chuyển sang nhánh trước khi sửa/commit:

```bash
git -C app switch feat/evesense
git -C server switch main
```

Nếu local chưa có nhánh, dùng `git -C app switch --track origin/feat/evesense` hoặc `git -C server switch --track origin/main`. Kiểm tra `git status` và `git log` trước khi pull; nhánh có thể mới hơn commit workspace ghim. Phát triển theo nhánh tính năng và PR của team; ví dụ `git -C app switch -c feat/my-task`. Repo mobile `main` là Base dùng chung, không đưa thay đổi EveSense trực tiếp vào đó.

## Đồng bộ và chia sẻ thay đổi

Để tái tạo phiên bản workspace được review, khi root và hai repo con sạch, không còn commit cá nhân chưa được lưu trên nhánh:

```bash
git pull --ff-only
git submodule sync --recursive
git submodule update --init --recursive
npm run setup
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
npm run workspace:test
cd app
npm run lint
npx tsc --noEmit
npm test -- --runInBand
```

Server: `npm --prefix server test`, `npm --prefix server run lint`. Khi sửa blueprints: `python3 server/deploy/make/validate_universal_router.py`. Không chạy đồng thời nhiều native builds khi máy đang thiếu RAM.

Sau lần push đầu, kiểm tra từ thư mục mới để phát hiện thiếu quyền truy cập/submodule/lockfile:

```bash
git clone --recurse-submodules git@github.com:Tunhoclaptrinh/EveSense-Workspace.git EveSense-team-check
cd EveSense-team-check
npm run setup
git submodule status --recursive
```

Dòng submodule không có tiền tố `-`, `+` hoặc `U` nghĩa là đã khởi tạo và khớp commit ghim. Các file `.env*`, `.aws/`, `.codex/`, backups, chat cá nhân và `deploy/` mirror cũ được ignore trong repo cha. Trước khi thêm file mới, dùng `git diff --cached` để review; ignore không bảo vệ secret đã từng được commit trong lịch sử repo con.
