# EveSense Gateway

## Chạy Gateway độc lập

1. Chạy `npm ci --omit=dev` trong thư mục Gateway.
2. Trên hosting, khai báo các biến trong `.env.example` rồi chạy `npm start`.
   Trên PC hoặc VPS, có thể tạo `.env` từ mẫu và chạy `npm run start:local`.
3. Trỏ Cloudflare Tunnel hoặc reverse proxy HTTPS vào cổng Gateway. Nếu giữ URL
   HTTPS cũ, app vẫn dùng URL và callback OAuth hiện có.
4. Đặt `GATEWAY_DATA_DIR` trên ổ lưu trữ bền vững. Chuyển dữ liệu workflow và
   thiết bị bằng kênh riêng trước khi đổi máy chủ, nếu muốn dùng tiếp dữ liệu cũ.


## Nhiều workflow trên một Gateway

1. Mở `GATEWAY_PUBLIC_URL` + `/dashboard` và đăng nhập bằng Gmail chủ Gateway. Chọn **Thêm workflow**, nhập tên và webhook đích HTTPS, rồi lưu. Nếu webhook dùng khóa `x-make-apikey`, điền khóa vào ô tùy chọn. Gateway lưu thông tin này trên máy chủ. Workflow **mặc định** vẫn dùng `DEFAULT_FORWARD_WEBHOOK` và URL `/v1/tasks/dispatch` trước đây.
2. Chọn workflow vừa tạo trong danh sách. Nhập Gmail và bấm **Tạo lời mời** cho từng tài khoản. Giữ **Cấp quyền ngay khi người nhận đăng nhập đúng Gmail** để máy được mời kết nối ngay. Bỏ chọn ô này nếu muốn duyệt thiết bị thủ công. Danh sách tài khoản, chờ duyệt, thu hồi và trục xuất áp dụng cho workflow đang chọn.
3. Người được mời có thể quét QR hoặc mở link trong EveSense. Nếu đã đăng nhập vào Gateway, họ cũng có thể vào **Cài đặt → Tài khoản Gateway → Workflow**, chọn workflow có **Có lời mời** rồi bấm **Kết nối máy này**. Máy cài mới có thể quét QR để lấy đúng địa chỉ Gateway, hoặc nhập địa chỉ HTTPS một lần khi vào màn tài khoản.
4. Người nhận bấm **Kết nối máy này**. Nếu được cấp quyền sẵn, app lưu kết nối ngay. Nếu lời mời dùng chế độ duyệt thủ công, chủ nhóm tải lại đúng workflow trên dashboard và duyệt máy. Người nhận bấm **Kiểm tra phê duyệt** để lưu kết nối. Sau đó chọn kết nối ở mục **Nơi gửi** của tác vụ. Các workflow dùng chung phiên Google, nhưng khóa cấp cho máy ở workflow này chỉ gửi được tới webhook của workflow đó.
5. Để đổi webhook sau này, chọn workflow → **Sửa workflow** → nhập URL đích mới. Bỏ trống ô khóa webhook khi muốn tiếp tục dùng khóa cũ. Địa chỉ `/workflows/<id>/v1/tasks/dispatch` và các máy đã được duyệt giữ nguyên. Thao tác này áp dụng cho các yêu cầu mới.

Danh sách workflow lưu trong `data/workflows.json`. Mỗi workflow có registry riêng trong cùng thư mục dữ liệu. Chủ nhóm xem toàn bộ danh sách. Thành viên chỉ thấy các workflow họ được mời hoặc đã có yêu cầu hay thiết bị được duyệt. Chỉ chủ nhóm được tạo và sửa đích webhook. Gateway giải quyết DNS và chỉ gửi yêu cầu workflow mới đến địa chỉ công cộng qua HTTPS. Mỗi lời mời chưa dùng có hạn, thời gian mặc định là 15 phút.

## Thử mời thiết bị bằng Gmail qua Google

### 1. Chuẩn bị URL HTTPS của Gateway

Dùng một hostname HTTPS mà điện thoại truy cập được, ví dụ `https://gateway.example.com`. Nếu dùng Cloudflare Tunnel, trỏ hostname về `http://127.0.0.1:<PORT>` trên máy chạy Node. Dùng hostname ổn định cho lần lượt các bước dưới. Mỗi khi hostname thay đổi, cập nhật cả callback trong Google và `GATEWAY_PUBLIC_URL`.

### 2. Đăng ký ứng dụng trong Google Cloud

1. Mở Google Cloud Console và chọn hoặc tạo project `EveSense`.
2. Vào **Google Auth Platform**. Nếu thấy **Get started**, bấm vào đó. Điền tên app `EveSense`, chọn email hỗ trợ và nhập email liên hệ. Chọn **External** để thử bằng hai tài khoản Gmail cá nhân, rồi lưu.
3. Vào **Audience**. Nếu project ở trạng thái **Testing**, trong **Test users → Add users**, thêm Gmail chủ nhóm và Gmail người được mời, rồi lưu.
4. Vào **Clients → Create client**. Chọn **Web application** vì Gateway là nơi nhận callback và đổi mã lấy phiên. Đặt tên `EveSense Gateway`.
5. Ở **Authorized redirect URIs → Add URI**, nhập `https://gateway.example.com/v1/auth/google/callback`. Thay hostname ví dụ bằng hostname thật. Nếu Gateway được gắn dưới `/team`, callback là `https://gateway.example.com/team/v1/auth/google/callback`. Giữ đúng giao thức, hostname, cổng công khai và đường dẫn. Để trống **Authorized JavaScript origins** cho luồng này.
6. Bấm **Create**. Sao chép **Client ID** và lưu **Client Secret** ngay khi Google hiển thị. Chỉ đặt secret trong `.env` trên máy chủ Gateway. [Thiết lập OAuth](https://support.google.com/cloud/answer/15544987) · [Tạo Google OAuth client](https://support.google.com/cloud/answer/15549257)

### 3. Cấu hình và khởi động Gateway

Giữ `PORT` và `DEFAULT_FORWARD_WEBHOOK` đang dùng. Thêm các biến Google trong mẫu bên dưới và đặt `GATEWAY_PUBLIC_URL` bằng URL HTTPS gốc, gồm tiền tố nếu có. Có thể xóa `RESEND_API_KEY` và `GATEWAY_EMAIL_FROM` khỏi `.env`.

Trên máy đang chạy Node, dừng đúng tiến trình Gateway cũ bằng **Ctrl+C** để giải phóng cổng, giữ Cloudflare Tunnel đang chạy, rồi khởi động lại theo lệnh bên dưới. Mở `<GATEWAY_PUBLIC_URL>/health` trên điện thoại và kiểm tra phản hồi `{"ok":true}`.

### 4. Đăng nhập và thử mời trên hai máy

1. Trên máy chủ nhóm, mở **Cài đặt → Tài khoản Gateway**. Nhập URL HTTPS của Gateway, URL dashboard hoặc URL `/v1/tasks/dispatch`. Mở **Đăng nhập / Đăng ký → Tiếp tục với Google**, chọn đúng `GATEWAY_OWNER_EMAIL`, rồi bấm **Quay lại EveSense** trong trình duyệt. Bấm **Hoàn tất đăng nhập** nếu app vẫn đang chờ. Kiểm tra màn **Tài khoản Gateway** hiển thị Gmail đó.
2. Trong **Cài đặt → Kết nối**, thêm kết nối Gateway với URL công khai kết thúc bằng `/v1/tasks/dispatch`. Mở **Quản lý thiết bị trên Gateway → Xem thiết bị**. App dùng lại phiên chủ Gateway ở cùng địa chỉ. Nếu cần đăng nhập, bấm **Đăng nhập** và chọn Gmail đã xác minh với mật khẩu EveSense hoặc đăng nhập qua Google. Nhập Gmail của người nhận, bấm **Tạo lời mời**, rồi chia sẻ link hoặc QR.
3. Trên máy người nhận, mở link hoặc vào **Cài đặt → Kết nối → Quét QR**. Nếu đã đăng nhập đúng Gmail vào cùng Gateway, bấm **Yêu cầu phê duyệt** ngay. Nếu chưa, đăng nhập Google trong sheet rồi bấm **Yêu cầu phê duyệt**. Giữ sheet đang mở.
4. Chủ nhóm tải lại danh sách, mở **Yêu cầu chờ duyệt** và bấm **Chấp nhận**. Người nhận bấm **Kiểm tra phê duyệt** để ghép máy. Một lời mời dùng cho một yêu cầu thiết bị. Nếu đóng sheet và mất mã yêu cầu đang giữ trong bộ nhớ, tạo lời mời mới.

Phiên tài khoản sống tối đa 8 giờ và nằm trong bộ nhớ của app hoặc trang web và Gateway. Khi mở lại app, tải lại trang quản trị hoặc khởi động lại Gateway, đăng nhập Google lại. Máy đã có khóa thiết bị hợp lệ tiếp tục gửi theo quyền trong registry. Với lời mời OTP cũ chưa hoàn tất, chủ nhóm tạo lời mời Google mới.

## Đăng ký bằng Gmail và mật khẩu

1. Trong [Firebase Console](https://console.firebase.google.com/), thêm Firebase vào Google Cloud project hoặc tạo project Firebase. Gói Spark hỗ trợ thư xác minh và đặt lại mật khẩu trong hạn mức của Firebase.
2. Mở **Authentication → Get started → Sign-in method → Email/Password** và bật **Email/Password**. App dùng thư xác minh địa chỉ và mật khẩu EveSense.
3. Trong **Project settings → General**, đăng ký một ứng dụng **Web** nếu chưa có. Lấy `apiKey` và `projectId` từ phần SDK setup and configuration, rồi thêm vào `.env`.

   ```dotenv
   FIREBASE_AUTH_API_KEY=AIza...
   FIREBASE_AUTH_PROJECT_ID=your-firebase-project-id
   ```

4. Khởi động lại bằng `npm run start:local`. Giữ `DEFAULT_FORWARD_WEBHOOK` và cấu hình Google OAuth đang dùng. Cài lại app để dùng nút trở về từ trình duyệt Google.
5. Vào **Cài đặt → Tài khoản Gateway**, nhập URL HTTPS của Gateway nếu app chưa có URL. Bấm **Đăng nhập / Đăng ký**, chọn tab **Đăng ký**, tạo mật khẩu EveSense, rồi mở liên kết xác minh từ thư Firebase. Quay lại app và bấm **Đăng nhập**. App hiện **Đăng nhập thành công** rồi về **Tài khoản Gateway** để hiển thị workflow. Với Google, bấm **Quay lại EveSense** trong trình duyệt sau khi xác thực.

Firebase xử lý mật khẩu và thư xác minh. Gateway kiểm tra tài khoản Firebase trước khi cấp phiên và cấp quyền quản trị nếu Gmail đã xác minh trùng `GATEWAY_OWNER_EMAIL`. Một yêu cầu ghép máy đang xử lý cần hoàn tất bằng cùng phương thức đã dùng khi gửi yêu cầu. Cả hai phương thức dùng cùng Gmail để nhận lời mời mới. Tham khảo [Firebase Authentication REST API](https://firebase.google.com/docs/reference/rest/auth) và [hạn mức gửi thư](https://firebase.google.com/docs/auth/limits).

## Đăng nhập một lần cho nhiều Gateway

1. Đặt địa chỉ HTTPS công khai của máy chủ đăng nhập trong `src/screens/Auth/accountGatewayConfig.ts` trước khi đóng gói app. Dùng một tên miền ổn định khi phát hành.
2. Nếu có nhiều máy chủ, đặt `GATEWAY_ACCOUNT_PEERS` trên máy chủ đăng nhập thành danh sách các URL HTTPS của Gateway thành viên, phân cách bằng dấu phẩy. Giữ cả tiền tố URL nếu dùng reverse proxy.
3. Trên từng Gateway thành viên, đặt `GATEWAY_ACCOUNT_ISSUER` bằng URL HTTPS của máy chủ đăng nhập. Chỉ cấu hình máy chủ thuộc hệ thống mà bạn quản lý. Dùng cùng dự án Firebase nếu các thiết bị đã được ghép bằng Firebase Gmail và mật khẩu trên các Gateway đó.
4. Khởi động lại các Gateway sau khi sửa cấu hình. Người dùng mở **Tài khoản Gateway** và đăng nhập. App hiển thị workflow theo quyền và lời mời của Gmail. Workflow đã có quyền vẫn cần ghép riêng trên từng máy để gửi.

Gateway đăng nhập lưu danh sách kết nối theo Gmail đã xác minh trong `account-connections.json`, cạnh `devices.json`. Danh sách chứa tên, loại, ID và địa chỉ gửi Gateway đã ghép. Khóa thiết bị, khóa API và URL webhook đích được giữ trên thiết bị. Sau khi đăng nhập trên máy mới, người dùng ghép lại Gateway hoặc thiết lập kết nối cá nhân để gửi từ máy mới.

Gateway này chạy bằng Node.js 22+. Mỗi workflow có một webhook đích và một registry thiết bị riêng. Mỗi tiến trình có một cấu hình đăng nhập Google và một thư mục dữ liệu.

## Chạy

Xem giao diện trên máy tính bằng `node server/start.cjs --preview` rồi mở `http://127.0.0.1:4000/dashboard`. Với Android Emulator trên cùng máy, mở `http://10.0.2.2:4000/dashboard`. Bản xem trước chỉ tải giao diện và thông báo cấu hình.

Tạo `.env` trên máy chạy Gateway. Ví dụ:

```dotenv
PORT=4000
GATEWAY_NAME=So thu chi
GATEWAY_PUBLIC_URL=https://gateway.example.com
DEFAULT_FORWARD_WEBHOOK=https://hook.example.com/replace
GOOGLE_OAUTH_CLIENT_ID=replace.apps.googleusercontent.com
GOOGLE_OAUTH_CLIENT_SECRET=replace
GATEWAY_OWNER_EMAIL=owner@gmail.com
# Tuỳ chọn nếu Make yêu cầu x-make-apikey
# MAKE_API_KEY=replace
# Tùy chọn để vào dashboard bằng khóa quản trị. Dùng khóa ngẫu nhiên từ 32 đến 128 ký tự ASCII hiển thị.
# GATEWAY_ADMIN_TOKEN=replace-with-a-random-admin-key
# Tuỳ chọn khi Node trực tiếp phục vụ HTTPS
# GATEWAY_TLS_CERT=/path/to/fullchain.pem
# GATEWAY_TLS_KEY=/path/to/privkey.pem
```

Giữ tệp môi trường, URL Make và Google OAuth Client Secret trên máy chủ.

```powershell
npm ci
npm run start:local
node --test server/gateway.test.cjs
```

Nếu dùng chứng chỉ trực tiếp, điện thoại cần tin cậy chứng chỉ và truy cập được cổng của Gateway. Nếu không khai báo hai tệp chứng chỉ, Node chỉ lắng nghe ở `127.0.0.1`. Cấu hình reverse proxy HTTPS trên cùng máy, chuyển tiếp đúng đường dẫn và header. Nếu `GATEWAY_PUBLIC_URL` chứa tiền tố, proxy cần giữ nguyên tiền tố khi chuyển tiếp. Dùng đúng một tiến trình cho mỗi `GATEWAY_DATA_DIR`. Mặc định dữ liệu ghép nối nằm ở `data/devices.json`.

Trang quản trị hoạt động ở `GATEWAY_PUBLIC_URL` + `/dashboard`. Khi bấm **Mở trang quản trị web** trong app, Gateway so Gmail đã xác minh của phiên hiện tại với `GATEWAY_OWNER_EMAIL`. Cả Google và Gmail/mật khẩu đã xác minh đều dùng được. Nếu trùng, app mở thẳng dashboard qua mã dùng một lần, hết hạn sau 60 giây. Khi mở trực tiếp từ trình duyệt, **Đăng nhập** mở màn xác thực EveSense và quay lại dashboard sau khi đăng nhập. **Tiếp tục với Google** xác thực trong trình duyệt. **Thử cách khác** mở form `GATEWAY_ADMIN_TOKEN`, dùng được cả khi tài khoản đang đăng nhập chưa có quyền quản trị. Bấm **Quay lại** để trở về các lựa chọn đăng nhập. Mã hoặc khóa được đổi thành phiên trình duyệt 30 phút dành riêng cho quản trị. Cất khóa trong `.env` và chỉ chia sẻ với người được phép quản trị. Dừng tiến trình xem trước trước khi chạy Gateway thật trên cùng cổng.

## Ghép hai máy và thu hồi

1. Kết nối do chủ nhóm tự thêm dùng để mở quản trị. Để cấp quyền gửi cho máy chủ nhóm, tạo và nhận một lời mời dành cho chính Gmail của chủ nhóm.
2. Sau khi hai máy gửi được, thử **Thu hồi quyền gửi** với một máy. Thử **Trục xuất thành viên** với người có nhiều máy rồi kiểm tra các máy, yêu cầu và lời mời của họ. Người khác vẫn gửi được. Tạo lời mời mới cho cùng Gmail và kiểm tra máy mới chỉ gửi được sau khi được duyệt.
3. Nếu thay kết nối cũ, dán lời mời từ chính thẻ đó để giữ tác vụ đã gán. Bản sao cấu hình cũng yêu cầu ghép lại.

## API

| Method và đường dẫn | Quyền | Kết quả |
| --- | --- | --- |
| `GET /health` | Công khai | Kiểm tra Gateway còn phản hồi |
| `GET /v1/workflows` | Phiên Google hoặc chủ nhóm | Danh sách workflow theo quyền và URL gửi tác vụ |
| `GET /v1/auth/devices` | Phiên Gateway | Cặp mã thiết bị và URL gửi của các thiết bị đã ghép bằng chính tài khoản đang đăng nhập |
| `POST /v1/admin/workflows` | Chủ nhóm | Tạo workflow hoặc cập nhật theo `id`, nhận `name`, `webhookUrl`, `webhookKey` tùy chọn |
| `GET /v1/admin/devices` | Chủ nhóm | `{devices: [{deviceId, deviceName, pairedAt, revokedAt?}]}` |
| `POST /v1/pair/invite` | Chủ nhóm | Nhận `{email, ttlSeconds, preapproved?}`, trả `{inviteCode, pairingUrl, qrDataUrl?, expiresAt}` |
| `POST /v1/admin/devices/revoke` | Chủ nhóm | Nhận `{deviceId}`, trả `{deviceId, revoked}` |
| `POST /v1/admin/devices/decision` | Chủ nhóm | Nhận `{deviceId, action: "approve" \| "deny"}` |
| `POST /v1/admin/members/remove-devices` | Chủ nhóm | Nhận `{email}`, trả `{removed}` |
| `POST /v1/pair/claim` | Phiên Google của người được mời | `google` nhận `inviteCode, deviceName`; `googleJoin` dùng lời mời theo Gmail hoặc quyền thành viên hiện có; `status` nhận `deviceId, requestToken` để nhận khóa sau khi duyệt |
| `POST /v1/tasks/dispatch` | Thiết bị còn quyền | Gửi JSON tới webhook cố định. Gửi thử chỉ kiểm tra Gateway |

API chủ nhóm chỉ chấp nhận bearer của phiên đăng nhập Google thuộc `GATEWAY_OWNER_EMAIL`. Thiết bị vẫn dùng `x-evesense-device-id` và `x-evesense-token` để gửi tác vụ. Thu hồi chặn các lần gửi mới. Một yêu cầu đã chuyển tới Make trước khi thu hồi vẫn có thể hoàn tất. Nhật ký thiết bị giữ tên, mã ghép nối và thời điểm ghép/thu hồi. Tên do người dùng xác nhận, mã do Gateway cấp, và danh sách không đo trạng thái trực tuyến.

Với workflow được tạo trên dashboard, đặt `/workflows/<id>` trước các đường dẫn quản lý thiết bị, gửi tác vụ và lời mời trong bảng trên. API danh sách, API tạo workflow và callback Google luôn dùng địa chỉ gốc của Gateway.

Gateway từ chối khóa ghép từ phiên bản cũ chưa có email đã xác minh. Khi nâng cấp, chủ nhóm tạo lời mời mới cho các máy được phép. Quyền thành viên gắn với email đã xác minh, không dựa vào tên máy. Nếu từng chia sẻ URL Make gốc, đổi URL hoặc khóa của Make trước khi dùng tính năng này.

Gateway đối chiếu Gmail khi nhận lời mời và gắn yêu cầu thiết bị với ID tài khoản Google. Các quyền xem và sửa Google Sheets do Google quản lý riêng. Trục xuất làm mất hiệu lực khóa của các máy và các lời mời dành cho Gmail đó. Chủ nhóm có thể tạo lời mời mới. API cũ `/v1/admin/members/block` vẫn nhận yêu cầu trục xuất từ app cũ. Phiên bản mới bỏ các dấu chặn email cũ khi nâng cấp.

Bản Gateway này hỗ trợ JSON qua HTTPS với khóa riêng từng thiết bị. Các kết nối cũ dùng gói AES-GCM hoặc multipart cần ghép lại với cấu hình JSON. Tính năng lưu hóa đơn và phản hồi còn phụ thuộc workflow Make đã cấu hình. Nếu webhook có ghi dữ liệu, dùng `eventId` để chống trùng khi có lần gửi lại sau timeout.
