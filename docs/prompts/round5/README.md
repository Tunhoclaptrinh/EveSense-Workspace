# Round 5: hoàn thiện luồng và test (12/12)

Nguồn: `docs/ui-ux/FLOW_AUDIT.md` (việc 3–7) và `docs/ui-ux/UI_UX_REVIEW.md` (phần còn lại). Việc 1–2 của audit đã làm (round 4). **Chạy song song được**, ba nhóm file không trùng:

| Prompt | Repo | Việc |
|---|---|---|
| C_SERVER_WORKFLOW_TESTS | server | audit 3 + 5 (chỉ thêm test, không sửa code server) |
| D_APP_INTEGRATION_AND_IMPORT | app | audit 4 + 7 (test tích hợp, kiểm tối thiểu mẫu nhập) |
| E_LEFTOVERS | app | dọn các chỗ thừa, lệch còn sót |

**Cần người dùng duyệt, chưa có prompt:** audit 6 (phân biệt lỗi 404 và lỗi AI trong `dispatcher.ts`) và audit 8 (phân luồng Hybrid thật), vì chạm service; và `queueSync.ts` / `ConnectionManager.tsx` còn chọn Make mặc định. Dòng "Bộ UI Base & Storybook" **giữ nguyên** (chỉ hiện ở `__DEV__`). Đóng băng code 17/12. Mọi agent đọc `docs/prompts/round3/RUNBOOK_2_AGENTS.md` (khóa `flock`, không bật emulator/Metro, không commit/push).
