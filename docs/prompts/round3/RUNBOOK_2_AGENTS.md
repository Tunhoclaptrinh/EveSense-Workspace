# Quy tắc chung cho 2 agent chạy cùng nhánh (đọc trước khi làm)

Hai agent cùng làm trên **một nhánh, một thư mục**. Máy chỉ còn rất ít RAM (khoảng 15 GB, đang dùng gần hết), nên phải xếp hàng các lệnh nặng.

## Chia việc, không đụng file nhau
- **Agent 1:** `AGENT_1.md` = A Trang chủ, B Thẻ xác nhận, C Hoạt động, D Thư viện mẫu.
- **Agent 2:** `AGENT_2.md` = E Cài đặt, F Chi tiết mẫu, G Thêm tác vụ, H Nâng cao.
- Mỗi agent chỉ sửa file trong prompt của mình. Cần file ngoài danh sách thì dừng, báo, không tự sửa.
- File chung duy nhất: `app/src/i18n/locales/vi.json` và `en.json`. Chỉ dùng Edit nhỏ cho đúng khóa của mình. **Đọc lại file ngay trước mỗi lần sửa** (agent kia có thể vừa sửa). Không sắp xếp lại, không format cả file, không ghi đè cả file.
- Không tạo/đổi nhánh, không commit, không push, không stash, không reset, không `git checkout -- file`. Người dùng sẽ commit sau.

## Xếp hàng lệnh nặng (tránh tràn RAM)
Mọi lệnh nặng phải chạy qua khóa chung, nhờ vậy chỉ một lệnh chạy tại một thời điểm:

```bash
flock /tmp/evesense-heavy.lock -c 'cd app && npx tsc --noEmit'
flock /tmp/evesense-heavy.lock -c 'cd app && npm run lint'
flock /tmp/evesense-heavy.lock -c 'cd app && npm test -- --maxWorkers=1 <đường dẫn test của mình>'
```

- Lệnh nặng gồm: `tsc`, `lint`, `jest`, build, mở emulator, Metro.
- Khi đang làm, chỉ chạy test của file mình sửa. Chạy **toàn bộ** `npm test` một lần ở cuối, dùng `--maxWorkers=1`, vẫn qua khóa.
- **Không** tự bật emulator hay Metro. Máy ảo và Metro do người dùng bật; kiểm bằng mắt do người dùng làm.
- Không chạy watch mode (`--watch`), không mở nhiều terminal chạy song song.
- Trước khi chạy lệnh nặng: `free -m`; nếu `available` dưới 1500 MB thì chờ 60 giây rồi thử lại.

## Khi lỗi nằm ở file của agent kia
tsc/lint/test lỗi ở file không thuộc danh sách của mình thì **báo, đừng sửa**; chạy lại sau vài phút.

## Quy tắc code (giữ nguyên từ AGENTS.md)
Không sửa `src/components/common/` hay component core; không inline style, dùng token; không bỏ nút/icon/tính năng đang chạy; cập nhật `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md` **chỉ ở cuối và chỉ agent 1 làm** (agent 2 gửi ghi chú cần thêm trong báo cáo, để khỏi sửa trùng file).

## Báo cáo cuối
File đã sửa, test đã thêm, kết quả tsc/lint/test, phần chưa kiểm bằng mắt, vấn đề thấy nhưng chưa sửa.
