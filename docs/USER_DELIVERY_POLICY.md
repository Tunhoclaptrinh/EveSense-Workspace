# Phân phối chỉ bản user — 04/11/2026

> Từ 10/12/2026 mỗi repo chỉ còn một nhánh `main` (workspace, app, server). Các đoạn nhắc `feat/ba-user`, `feat/ba-master` hoặc `feat/evesense` là lịch sử; nhánh cũ còn trên tag `archive/*`. BA-Exam vẫn chỉ giữ local, không push.

Theo chỉ dẫn mới, chỉ push `feat/ba-user`. Master mới, BA-Exam và bộ BA eval giữ local. Trên remote đã có một nhánh master cũ từ các lượt trước; tác vụ này không xóa nhánh đó hoặc push nội dung mới lên nó.

## Bản user được kiểm tra

Commit `763b140` có 80 file ở repo cha, chỉ hai submodule app/server; runtime bpmn-drawio đúng 36 file/hashes trong lock. Không có workshops, factory, ba-skill-maintainer hoặc helper master. Đã pull bản clone GitHub và chạy setup --skip-install, ba:verify, 75 skill tests, 4 wrapper tests, 16 workspace tests; tree sạch. Đây là kiểm tra cấu trúc/sản phẩm hiện hành, không audit toàn bộ lịch sử các repo con hay giải quyết mọi cảnh báo dependency có sẵn.

## Push an toàn từ workspace này

```bash
git push --recurse-submodules=check origin feat/ba-user
```

Chọn ref rõ ràng; không merge toàn bộ master vào user. Hook local `.git/hooks/pre-push` chỉ cho local ref/remote ref feat/ba-user và kiểm known master/private paths trong commit. Test offline 6 trường hợp gồm master push, alias master→user, mixed refs và master content lẫn vào user đều đã chặn.

Hook không đổi permissions/branch protection trên GitHub, không tự có trên máy clone khác và có thể bị bypass nếu chủ repo vô hiệu hóa nó. Chỉ sửa chính sách khi có chỉ dẫn rõ ràng mới. Không thay Git global hoặc hook của repo sản phẩm. Không cần thử push master để test; tests gọi hook offline, không có ref update remote.

Sản phẩm mới từ kit eval chưa tồn tại: không đưa design scaffold, tài liệu PDF hay case private vào bản user. Chỉ phát hành sau khi các milestone trong IMPLEMENTATION_PLAN có evidence/packaging thật. Runtime BPMN đang dùng giữ nguyên phiên bản/commit đã ghim.
