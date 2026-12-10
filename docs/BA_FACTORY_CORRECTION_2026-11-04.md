# Sửa đúng xưởng BA-Exam — 04/11/2026

## Quyết định của chủ repo

BA-Exam mới là xưởng tạo/chỉnh skill đầy đủ. drawio-diagram-skills là sản phẩm; 36 file skill giống nhau không làm hai môi trường tương đương. Chủ repo chọn giữ xưởng local, chỉ đưa sản phẩm skill lên GitHub.

## Đã thực hiện

- Đưa bản BA-Exam đầy đủ ra `workshops/BA-Exam/`, giữ Git/branches/history, nguồn draw.io trong vendor và remote upstream của vendor, tài liệu/chuẩn PDF, bài tập, tests/fixture/bằng chứng và các folder by-gpt/by-claude/by-gemini.
- Giữ backup `.local/ba-archive/BA-Exam/` và ZIP gốc nguyên vẹn. Active factory có cùng HEAD và cùng ba file sửa chưa commit, nội dung các file đó khớp backup; không commit/reset/stash các chỉnh sửa này.
- Factory không có origin/remote. Folder có quyền 700; `.gitignore` và exclude local của Git cha bảo vệ toàn bộ folder. Nó không phải submodule, không có badge S và không được đưa vào GitHub clone.
- Repo sản phẩm vẫn là submodule `workshops/drawio-diagram-skills`, public commit `9cd4464`, không thêm vendor draw.io hoặc private coursework vào sản phẩm.
- `ba:source:check`/`ba:factory:check` chạy đúng trong BA-Exam; package/doctor/export dùng các helper gốc. `ba:export` truyền `--repo` rõ ràng và `--khong-vi-du` để chỉ xuất skill, giữ bộ examples công khai hiện có. `ba:sync` tiếp tục lấy bản sản phẩm sạch/đã commit, không yêu cầu xưởng local có remote.
- File .code-workspace có ba mục: repo tổng, BA-Exam local, sản phẩm public. Folder settings scan các repo và giảm watcher trên vendor/backup. Đã mở README BA-Exam trong cửa sổ VS Code hiện tại; không chuyển workspace hoặc restart app/server.

## Kiểm thử

| Kiểm tra | Kết quả |
| --- | --- |
| Meta-skill sửa lại | Valid |
| Factory source tests | 75/75 pass |
| Runtime/sync/factory adapters | 12/12 pass |
| Workspace launcher/setup | 17/17 pass |
| Factory doctor | Pass: Git/vendor SHA đúng, Chrome/Python có sẵn |
| Snapshot verify | Pass, runtime/lock không đổi |
| App ESLint | 0 errors/warnings |
| App TypeScript | 0 errors |
| App Jest | 21 suites / 203 tests pass |

Đã chạy package từ source BA-Exam vào thư mục tạm: ZIP SHA-256 `48194dfc46d79d11f46b1d429c90506eb25d8bfc69aa5006fb206f73d73dc9d1` trùng gói nguyên gốc trong phat-hanh. Chạy exporter gốc qua adapter trên một clone sản phẩm tạm: chỉ skill/dist được xuất, Git product không có thay đổi source vì nội dung hiện tại đã trùng bản public; examples giữ nguyên hashes. Không có các folder bai-tap/tai-lieu/vendor/ra-soat-bpmn/phat-hanh trong product clone. Product checks 75/75 pass. Source factory vẫn đúng ba sửa dở cũ, không có remote.

Lần sửa này không đổi mã skill/renderer; render smoke của bản skill cùng hashes đã có trong báo cáo trước. Doctor chạy lại trên vendor ở vị trí factory mới. Không tuyên bố toàn bộ bài tập/BPMN đã được xác nhận nghiệp vụ.

## Máy khác

Clone repo tổng nhận adapter/docs/product submodule, **không nhận BA-Exam local**. Cần chuyển full folder/ZIP private riêng, gồm cả vendor bị ignore và trạng thái chưa commit nếu cần, hoặc dùng --factory/BA_FACTORY_ROOT trỏ tới factory có sẵn. Root setup không tải nguồn draw.io hay chuyển dữ liệu xưởng. Xem workshops/README.md.

Đã kiểm tra lại trên bản clone GitHub không có factory: setup --skip-install, snapshot verify và product checks pass; lệnh ba:source:check báo rõ Full local BA-Exam factory not found, không tự dùng nhầm repo sản phẩm hoặc tạo/tải xưởng. Cả root và product Git sạch. Tài liệu nhánh user cũng được sửa để phân biệt đúng xưởng local và sản phẩm.
