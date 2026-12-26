# Báo cáo EveSense — Lập trình ứng dụng di động đa nền tảng

Bản ngày 25/12/2026, 60 trang; một bìa ngoài, một mục lục chung với 50 liên kết, sáu chương, tài liệu tham khảo (tài liệu chính thức bên ngoài + 4 liên kết Git/Figma) và phụ lục hình ảnh/sơ đồ/hướng dẫn chạy thử (`A.1`–`A.6`).

- `EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.docx`: bản chỉnh sửa được.
- `EveSense_Bao_cao_Lap_trinh_Di_dong_Da_nen_tang.pdf`: bản đã xuất và kiểm tra trình bày.

Đã lược các bìa và mục lục từng phần, lịch sử phiên bản, phân tích kinh doanh/tài chính, backlog/sprint và chi tiết quản trị/bảo mật chuyên sâu của bộ PTNV. Giữ các use case và đặc tả chức năng phục vụ ứng dụng. Chương 3 trình bày thiết kế, Storybook và các thành phần dùng chung, dựa trên Figma và StorybookShowcase có trong mã nguồn.

Giữ định dạng gốc: Times New Roman, hệ heading, gạch đầu dòng, bảng, ảnh và bìa. Số chương, bảng, hình và tham chiếu nội bộ được sắp xếp lại cho báo cáo thống nhất. Tài liệu nguồn và mã nguồn ứng dụng không bị thay đổi.

Thông tin đã cập nhật: đã điền `Giảng viên hướng dẫn: ThS. Trần Quang Đại` trên trang bìa, cập nhật `Bảng phân công công việc` theo vai trò phát triển ứng dụng môn Di động đa nền tảng (giữ thứ tự thành viên và điểm đóng góp `9,5 / 9,0 / 9,0`, không lặp lại ở các chương sau), mở rộng mục `3.3 Thành phần dùng chung` (đầy đủ 48 thư mục theo Atomic Design + 33 mục `StorybookShowcase` + liên kết trực tiếp tới từng node Figma `6:6`, `7:54`, `36:2`, `174:41–174:48`), và làm gọn `TÀI LIỆU THAM KHẢO` thành **11 tài liệu chính thức bên ngoài** (`React Native`, `React`, `TypeScript`, `React Navigation`, `Zustand`, `AsyncStorage`, `NestJS`, `Atomic Design`, `Jest`, `ESLint`, `OpenAI API`, `OAuth 2.0`, `Firebase Auth`, `BPMN 2.0`, `Make`, `n8n`) cùng bảng **4 liên kết dự án** (3 kho GitHub + Figma; bỏ hết đường dẫn file nội bộ/`.md`/`.docx`). Tổng cộng **33 URI bấm được** trong PDF. Chưa có DOCX chuẩn riêng của môn mới để đối chiếu.

Kiểm tra: DOCX mở/đọc và xuất PDF được; 43 mục lục khớp trang, liên kết nội bộ hợp lệ; hai section tương ứng bìa và nội dung; đã render toàn bộ trang để rà trình bày; không có từ nằm ngoài khổ PDF. Kiểu chữ/styles, numbering và tài nguyên gốc trong package được giữ.

App đã chạy lại lint, TypeScript và Jest: đạt, 191 suites/3.871 tests. npm có thông báo cấu hình pnpm tồn tại sẵn; ESLint không có chẩn đoán lỗi/cảnh báo. Đây là kiểm tra mã hiện có, không chứng minh UAT hoặc dịch vụ thật đã hoàn thành. Log và kiểm tra tài liệu nằm trong `kiem-tra/`.

Tái tạo: chạy `kiem-tra/build_compact_report.py`, xuất PDF bằng trình Office, chạy `kiem-tra/update_compact_toc.py`, xuất lại PDF, rồi `kiem-tra/verify_report.py`. Hai script build_report.py/update_toc.py còn lại là công cụ trung gian của bản trước khi gộp, không phải bản bàn giao riêng.

## Bổ sung hình minh họa theo yêu cầu

Đã bổ sung 25 ảnh/sơ đồ từ tài nguyên hiện có, tổ chức thành 14 cụm minh họa: 6 sơ đồ về QR, gửi bản ghi, trạng thái, ngữ cảnh, khối chức năng và dữ liệu; 19 ảnh khác gồm wireframe, bảng thành phần Storybook và các màn ứng dụng. Báo cáo có tổng cộng 26 chú thích hình, một bìa, một mục lục chung và sáu chương.

Hình được đặt cạnh mục liên quan, giữ nguyên tỉ lệ và nội dung. Các sơ đồ SRS/FRS được ghi là mô hình thiết kế; ảnh giao diện giữ mốc 12/12/2026. Mô hình dữ liệu là mức khái niệm, không khẳng định đang dùng cơ sở dữ liệu quan hệ.

Bản 37 trang trước khi bổ sung được giữ trong `kiem-tra/backup-before-visuals/`. Danh sách nguồn và SHA-256 của 25 ảnh thêm vào nằm trong `kiem-tra/visual-assets.json`. Đã kiểm tra đủ liên kết mục lục, số thứ tự hình, tỉ lệ ảnh, dữ liệu ảnh khớp nguồn và không có chữ vượt ra ngoài khổ PDF.

Để tái tạo bản nhiều hình từ bản nền đã lưu: chạy `kiem-tra/enrich_report.py`, xuất PDF, chạy `kiem-tra/update_compact_toc.py`, xuất lại PDF rồi kiểm tra bằng `kiem-tra/verify_report.py`. Chạy `build_compact_report.py` riêng sẽ tạo bản nền ít hình.

Kiểm tra mã bổ sung: lint và TypeScript đạt (0 lỗi/cảnh báo trong ESLint và `tsc`); lần Jest đầu có một ca `feedback-home-flow.test.tsx` quá ngưỡng 5 giây khi chạy cùng lúc xuất PDF. Chạy lại bằng `jest --runInBand` đạt 191/191 suites, 3.871/3.871 tests trong 134,972 giây (`feedback-home-flow.test.tsx` đạt; Jest in cảnh báo open handle sau khi hoàn tất). Kết quả được ghi ở `kiem-tra/jest-visuals-retry.log` và `kiem-tra/verification.json`. Không sửa mã nguồn hoặc tăng thời gian kiểm thử để xử lý kết quả này.

## Phụ lục hình ảnh, sơ đồ và bảng thiết kế

Đã bổ sung **Phụ lục 9 trang** (trang in 45–53, đã cập nhật vào Mục lục với **48/48 liên kết khớp**) gồm **19 ảnh nguyên bản** (khớp SHA-256 tại `kiem-tra/appendix-assets.json`), tổ chức thành 4 mục `A.1`–`A.4` và 14 chú thích `Hình PL.1`–`Hình PL.14`: 4 sơ đồ BPMN từ báo cáo PTNV cũ, 4 bảng toàn cảnh Figma từ báo cáo PTNV cũ, 6 bảng Storybook/Design System bổ sung từ `docs/ui-ux/figma-export/02-storybook-design-system/` và 5 màn hình Android bổ sung từ báo cáo PTNV cũ. Tổng cộng báo cáo hiện có **54 trang**, **70 ảnh nhúng**, **40 chú thích hình** (26 ở các chương + 14 ở phụ lục) và **21 URI bấm được** trong PDF. Script tái tạo: `kiem-tra/add_appendix_gallery.py`.
