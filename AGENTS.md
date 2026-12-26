# AGENTS.md — Workspace Guidelines & Rules for AI Agents

Welcome AI Agent. This repository is a production-ready **Universal React Native Base Application** (`app/`, TypeScript + React Native 0.87+ New Architecture).

## ⚠️ Mandatory Rules for Any Refactoring or Code Updates (App Specific)

0. **Strict Prohibition on Arbitrary Core/Base Code Modification (Phải xin phép trước khi sửa Core/Base)**:
   - **TUYỆT ĐỐI KHÔNG ĐƯỢC TỰ Ý SỬA ĐỔI** mã nguồn Base, kiến trúc nền tảng, hoặc các component core dùng chung (`src/components/common/`, `AppHeader`, `AppButton`, `ScreenWrapper`, `AppCard`, `AppText`, `AppInput`, `AppBottomNav`, `AppSearchBar`, store protocols...) khi chưa có sự cho phép rõ ràng từ người dùng.
   - Khi người dùng yêu cầu chỉnh sửa giao diện ở một tính năng/màn hình cụ thể, Agent **bắt buộc phải xử lý cục bộ** trên phạm vi màn hình đó (`src/screens/<ScreenName>/...`).
   - Nếu phát hiện vấn đề cần cải tiến hoặc tối ưu ở tầng Core/Base, AI Agent **BẮT BUỘC PHẢI HỎI Ý KIẾN VÀ ĐƯỢC NGƯỜI DÙNG PHÊ DUYỆT RÕ RÀNG TRƯỚC** khi chạm vào mã nguồn Core.
   - **Không tự ý bỏ tính năng, bỏ nút:** Không xóa bỏ bất kỳ nút bấm, icon, prop hay logic đang hoạt động chỉ vì Agent tự suy diễn "trông gọn hơn".
   - Chi tiết xem tại `.agents/rules/codebase-protection.md`.
1. **Synchronize Documentation & Skills**:
   - Whenever you add, modify, or refactor any code (components, hooks, state, services, routes):
     - MUST update `.agents/skills/react-native-base/SKILL.md`
     - MUST update `docs/CONVENTIONS.md`
     - MUST update `README.md`
2. **Unified Global State (`src/hooks/useAppStore.ts`)**:
   - All global state (Theme, Language, User, Tokens) must be managed centrally in `useAppStore` with Zustand + AsyncStorage persistence.
   - Do not create fragmented storage listeners or rogue state managers.
3. **Strictly No Inline Styles**:
   - Always place styles in a companion `styles.ts` file using `StyleSheet.create()`.
   - Always use design tokens from `@/constants` (`Colors`, `Spacing`, `BorderRadius`, `Typography`, `Shadows`).
4. **Always Wrap Screens with `ScreenWrapper`**:
   - Ensure SafeArea, keyboard handling, and Dark Mode responsiveness.
5. **Quality Verification Gates (Pre-flight Checklist)**:
   - Before completing any task, you must execute and verify:
     1. `npm run lint` -> **Must pass with 0 errors, 0 warnings**
     2. `npx tsc --noEmit` -> **Must pass with 0 errors**
     3. `npm test` -> **Must pass 100%**

Detailed specifications are available in `.agents/rules/codebase-protection.md`, `.agents/rules/maintenance.md`, `docs/CONVENTIONS.md`, and `.agents/skills/react-native-base/SKILL.md`.


## Parent workspace Git (04/11/2026)

Root is the orchestration repository; `app/` and `server/` are submodules with independent histories. Read `docs/TEAM_SETUP.md` before changing Git state. Commit/push child repositories first, then update parent gitlinks. Never force-push, reset a child, or run submodule update over uncommitted work. Canonical deployment assets are `server/deploy/`; root `deploy/` is an ignored legacy local mirror. Keep personal credentials, backups and chat history ignored. Run `npm run workspace:test` for workspace tooling, plus app quality gates for mobile changes.


## BA branches

Read docs/BA_WORKSPACE.md. Use pnpm for root commands. The hash-locked bpmn-drawio skill is for BPMN tasks; load its SKILL.md when applicable. Do not edit the published snapshot for feature development; work in the workshop and sync explicitly after review. Keep private .local archives and BA inputs/results ignored. These workflows do not grant permission to change mobile Core/Base.


## Full BA factory versus published product

BA-Exam at workshops/BA-Exam is the actual full local factory; read its AGENTS.md before work. It is ignored, has no remote, and must not be pushed. workshops/drawio-diagram-skills is the published-product submodule. Use ba:source:check / ba:factory:package in the factory, ba:export to export only allowed products, and ba:sync from committed published output. GitHub clones do not include the private local factory.


## Branches and publishing (since 2026-12-10)

Each repository (workspace, app, server) keeps a single `main` branch; this supersedes the earlier two-BA-branch and push-only-`feat/ba-user` policy. Work on short-lived feature branches and merge back into `main`. Earlier branches are kept as `archive/*` tags. BA-Exam and its eval kit stay local and are never pushed; the eval kit is stage-0 planning only: no model/network execution, production actions, fake scores or signoff. Keep original private changes out of commits.


## Approved base extraction — 26/12/2026

The owner explicitly approved Plan B: app/main retains full EveSense and app/base is a reusable starter. Workspace/server keep main. Base shares current common components and separates original pre-EveSense default and EveSense appearance presets; keep a single store. This is the authorized exception to the earlier one-branch app policy. Preserve private BA factories/credentials and publish child commits before parent gitlinks. Local cleanup ends with LUU_LAI only, after remote and recovery verification.
