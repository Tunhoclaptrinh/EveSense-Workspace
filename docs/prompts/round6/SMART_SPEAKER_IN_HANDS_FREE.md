# Tính năng: nâng màn "Rảnh tay" thành chế độ "loa thông minh" (ra lệnh bằng giọng)

Đọc `AGENTS.md`, `docs/prompts/round3/RUNBOOK_2_AGENTS.md` (lệnh nặng qua `flock`, không bật emulator/Metro, không commit/push). Không sửa `src/components/common/` hay component core; không inline style, dùng token; i18n vi+en (Edit nhỏ, đọc lại file ngay trước khi sửa); cập nhật `app/.agents/skills/react-native-base/SKILL.md`, `app/docs/CONVENTIONS.md`, `app/README.md`. **Hạn đóng băng code 17/12**: làm bản tối thiểu ở "Làm"; "Mở rộng" chỉ khi còn thời gian và không phá test. Không tạo màn mới, không sửa file điều hướng.

## Mục tiêu
Người dùng nói như với một chiếc loa thông minh ("Hey Eve, ghi chi tiêu 45 nghìn ăn trưa"): app nghe, hiểu, **đọc lại để xác nhận bằng giọng**, rồi mới làm. Đây là **giả lập trong app đang mở**, không nghe nền.

## Tận dụng cái đã có (đừng viết lại)
- Màn **Rảnh tay**: `app/src/screens/EveSenseHome/components/HandsFree/` (`HandsFreeSheet.tsx`, `useHandsFree.ts` nghe và nhận lệnh `onCommand(command, text)`, `useFollowUpListening.ts` nghe tiếp, `styles.ts`). Mở từ trang chủ (`EveSenseHomeScreen.tsx`: state `handsFree`, nút "Rảnh tay", ~dòng 126/1016/1036/1086) và từ chat (`MultimodalDialogueSheet`, hành động `handsFree`). Hiện đã có: nghe liên tục, chữ "Bạn nói", "Phản hồi vừa rồi", nói "gửi" để xem lại và "bỏ" để thoát, im lặng 30 giây tự tắt mic, `onReview(transcript)` chuyển sang chat.
- Cài đặt: `wakeWordEnabled`, `wakeWord: 'Hey Eve'`, `continuousConversation`, giọng đọc, tự đọc phản hồi (`src/types/evesense.ts` ~161–202; màn `GestureVoiceSettings`).
- Hiểu lệnh và hành động: `services/evesense/intentRouter.ts`, `captureText.ts`, `captureDrafts.ts`, gửi `dispatcher.ts`, nhắc `quickReminder.ts`, xác nhận `hitl.ts`; đọc thành tiếng `speakReply` (`MultimodalDialogueSheet.tsx` ~803) và `services/device/eveSenseDevice.ts`.

## Làm (MVP), trong phạm vi `HandsFree/` và chỗ gọi nó
1. **Giao diện "loa":** trong `HandsFreeSheet` đổi phần giữa thành một vòng tròn lớn với 4 trạng thái chữ rõ: Chờ, Đang nghe, Đang hiểu, Đang đọc (tái dùng hoạt ảnh pulse sẵn có; tôn trọng `Giảm chuyển động`). Giữ nguyên các nút/liên kết đang có (Dừng nghe, Nghe tiếp, Thoát, Xem lại và gửi); không bỏ tính năng nào. Hành động phụ là liên kết chữ.
2. **Đánh thức giả lập:** ở trạng thái Chờ, chạm vòng tròn = nói "Hey Eve"; nếu `wakeWordEnabled` bật và nhận dạng đang chạy trong màn, nghe thấy từ khóa (không phân biệt hoa thường và dấu) cũng đánh thức. Chỉ nghe khi màn mở.
3. **Vòng xác nhận bằng giọng (phần mới chính):** sau khi hiểu một lệnh, **đọc lại tóm tắt** ("Chi tiêu 45.000 đồng, ăn trưa. Gửi không?") rồi nghe "gửi/đồng ý", "hủy/thôi", hoặc "sửa số tiền thành…". Chỉ khi nghe "gửi" mới chuyển `onReview`/gửi qua luồng sẵn có; **không bao giờ tự gửi khi chưa xác nhận**. Không nghe rõ thì hỏi lại tối đa 2 lần rồi về Chờ. Nếu `continuousConversation` bật, sau mỗi lượt tự nghe tiếp 8 giây rồi về Chờ.
4. **Lệnh tối thiểu:** ghi chi tiêu (số tiền + ghi chú), ghi nợ/cho vay, đặt nhắc ("nhắc tôi 8 giờ tối chia tiền", qua `quickReminder`), ghi nhanh vào nhật ký, "đọc lại bản nháp", "hủy bản nháp", "xem hoạt động hôm nay". Lệnh khác: đọc "Mình chưa làm được việc này" kèm hai lệnh mẫu. Dùng bộ hiểu có sẵn (`intentRouter`/`captureText`), không viết bộ hiểu mới.
5. **Riêng tư:** nhận dạng theo chế độ định tuyến hiện tại; không lưu âm thanh; dừng mic khi màn đóng hoặc app xuống nền; luôn thấy nút Dừng nghe và biểu tượng đang nghe.
6. **Gợi ý lối vào:** thêm liên kết chữ "Xem lệnh mẫu" trong `HandsFreeSheet` (đọc danh sách lệnh hỗ trợ). Nếu muốn đổi nhãn nút "Rảnh tay" thành "Loa" ở trang chủ thì **hỏi người dùng trước** (`EveSenseHomeScreen.tsx` đang do agent khác có thể sửa).
7. **Test:** `useHandsFree`/hook mới với nhận dạng giọng và đọc giả: đánh thức, hiểu lệnh chi tiêu, đọc xác nhận, "gửi" mới gọi luồng gửi, "hủy" thì không, hỏi lại tối đa 2 lần rồi về Chờ, lệnh lạ trả gợi ý, tắt khi đóng màn, `Giảm chuyển động`. Test `HandsFreeSheet`: 4 trạng thái, nút Dừng, vi/en. Các test Rảnh tay hiện có phải vẫn qua.

## Phối hợp các cách gọi cho khéo (làm cùng MVP)
Các cách gọi hiện có: lắc máy, chạm đúp, phím mic, widget màn hình chính, nút "Rảnh tay", giữ mic trong chat. Từ khóa "Hey Eve" chỉ là cách thứ bảy. Phải để chúng không giành nhau và không gây bất ngờ:
1. **Một chủ mic:** tạo một chỗ duy nhất giữ trạng thái "ai đang dùng mic" (ghi âm, đọc chính tả, rảnh tay, loa) trong `HandsFree/` hoặc dịch vụ sẵn có (`recordingSession.ts`; đọc code trước, đừng tạo thêm kho trạng thái riêng, trạng thái toàn cục nằm ở `useAppStore`). Cách gọi mới tới khi mic đang bận: **không ngắt âm thầm** việc đang làm. Quy tắc: ghi âm/đọc chính tả đang chạy thì từ khóa bị bỏ qua; đang ở Rảnh tay thì lắc máy/chạm đúp/phím mic **không mở thêm** mà đưa người dùng vào lại màn Rảnh tay đang mở; widget và nút Rảnh tay mở màn Rảnh tay như cũ.
2. **Từ khóa nhường lệnh:** trong lúc nghe lệnh, "gửi/đồng ý/hủy/bỏ/thôi" luôn ưu tiên hơn "Hey Eve". "Hey Eve" chỉ có nghĩa ở trạng thái Chờ; nghe thấy khi đang Đang nghe thì bỏ qua. Cần chống nhận nhầm: yêu cầu cụm từ khóa đứng đầu câu, bỏ qua nếu bản tự đọc của app (TTS) đang phát (tránh app tự đánh thức bằng giọng mình).
3. **Mặc định trung thực:** `wakeWordEnabled` mặc định hiện là bật dù chưa có gì nghe; đổi mặc định thành **tắt** (`src/types/evesense.ts` ~199), cài đặt cũ đã lưu giữ nguyên. Chỉ khi nhận dạng từ khóa chạy được trong màn Rảnh tay mới cho bật, và khi đó **bỏ nhãn "Chưa hỗ trợ"** ở `GestureVoiceSettingsScreen.tsx` ~401 và đổi mô tả thành "Chỉ nghe khi màn Rảnh tay đang mở". Chưa chắc nhận dạng tiếng Việt ổn thì giữ nhãn và dùng "chạm vòng tròn" làm cách đánh thức chính.
4. **Một cửa sổ cho mỗi lần gọi:** sau khi một cách gọi đã mở Rảnh tay, bỏ qua các lần gọi khác trong 2 giây (chống lắc máy + chạm đúp cùng lúc mở hai lần), và có phản hồi rung ngắn một lần (theo cài đặt Phản hồi rung).
5. **Cho người dùng thấy:** ở màn Cử chỉ và phím tắt, mỗi cách gọi giữ nguyên chỗ hiện tại, thêm một dòng chữ nhỏ dưới "Từ khóa" ghi cách này "chỉ nghe trong màn Rảnh tay". Không đổi bố cục màn đó.
6. **Test:** mic bận thì lần gọi thứ hai không mở thêm, hai cách gọi trong 2 giây chỉ mở một lần, từ khóa bị bỏ qua khi đang nghe/đang đọc, "gửi/hủy" thắng "Hey Eve", mặc định `wakeWordEnabled` là tắt, cài đặt cũ không bị ghi đè.

## Mở rộng (chỉ khi còn thời gian)
- Hiện bản nháp đang tạo dưới vòng tròn khi đang nghe/đọc.
- Câu trả lời ngắn có vài biến thể, tốc độ đọc theo cài đặt.
- Ghi lệnh đã nói (chữ, không âm thanh) vào Hoạt động để xem lại.

## File
- Sửa: `app/src/screens/EveSenseHome/components/HandsFree/**`, test mới trong `app/__tests__/`, `vi.json`/`en.json`.
- Sửa nhỏ thêm: `app/src/types/evesense.ts` (mặc định `wakeWordEnabled`), `app/src/screens/GestureVoiceSettings/GestureVoiceSettingsScreen.tsx` (dòng chữ nhỏ, nhãn). Cần sửa nơi xử lý lắc máy/chạm đúp/phím mic/widget thì **dừng và hỏi** (ghi file và dòng).
- **Chỉ đọc, không sửa:** `dispatcher.ts`, `intentRouter.ts`, `captureText.ts`, `hitl.ts`. Cần sửa `EveSenseHomeScreen.tsx`/`MultimodalDialogueSheet.tsx` thì dừng và hỏi.

## Xong khi
`npx tsc --noEmit`, `npm run lint` (0 warning), `npm test -- --maxWorkers=1` qua; báo cáo file đã sửa, test, phần chưa kiểm trên máy thật (mic, giọng đọc tiếng Việt, nhận dạng từ khóa) và những chỗ phải hỏi người dùng.
