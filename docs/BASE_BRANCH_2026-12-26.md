# App base và bản EveSense cuối

Theo lựa chọn chủ dự án ngày 26/12/2026, workspace và Gateway dùng main; App-CrossPlatform có main cho sản phẩm và base cho nền tái sử dụng. Đây là cập nhật mới nhất, thay các đoạn lịch sử main-as-base hoặc chỉ một nhánh app.

- main: giữ đầy đủ tính năng, báo cáo, workflow và bộ kiểm thử EveSense.
- base: shell React Native nguyên vẹn, component/common hiện tại, Storybook, UI/demo nền và các port thiết bị dùng lại.
- Theme default giữ giá trị mặc định trước EveSense từ archive/base/pre-evesense (089f2b7): light/apple-glass/aurora/standard.
- Theme evesense giữ diện mạo dark/liquid/minimal/smooth; preset chỉ có dữ liệu appearance.
- src/themes/core dùng chung token và resolver; useAppStore là store duy nhất, có khóa persist tách khỏi sản phẩm.
- Bộ test nghiệp vụ giữ trên main; base chỉ giữ các suite độc lập với domain, giữ assertion và bổ sung regression cho preset/hydration/boundary.

Clone starter: git clone --branch base --single-branch git@github.com:Tunhoclaptrinh/App-CrossPlatform.git MyNewApp. Sau đó cài bằng corepack pnpm install --frozen-lockfile và làm theo README nhánh base.

Các file riêng/credentials và xưởng BA-Exam không nằm trong repo public. Bộ LUU_LAI local ghi commit, kết quả kiểm tra, phần riêng và cách khôi phục. Remote chỉ dọn nhánh đã được đối chiếu nằm trong main; nhánh chưa merge/bảo vệ được giữ.
