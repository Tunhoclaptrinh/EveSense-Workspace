---
name: ba-skill-maintainer
description: Develop, validate, package and export BA/drawio skills from the full local BA-Exam factory, then update the separate published skill repository and EveSense runtime snapshot. Use for skill authoring and release-workflow tasks. Ordinary BPMN modeling uses bpmn-drawio.
---

# Develop skills in the actual BA-Exam factory

Locate the **full local factory** at `workshops/BA-Exam/`, or the user's external `--factory PATH` / `BA_FACTORY_ROOT`. Read its `AGENTS.md`, README and `phat-hanh/README.md` first. It contains its own Git history, `vendor/drawio/`, reference PDFs/docs, assignments, `by-gpt/by-claude/by-gemini` answer areas, tests/fixtures and release tooling. These are part of the authoring environment, not merely optional archives.

`workshops/drawio-diagram-skills/` is the **published-product repository** and Git submodule. It is not a substitute for BA-Exam. `.agents/skills/bpmn-drawio/` is the hash-locked runtime copy of that product. Keep these three roles distinct.

The user currently keeps BA-Exam local with no remote. Preserve its Git and unfinished work; never push its history, assignments, PDFs or vendor into the parent/public repository. The original ZIP and `.local/ba-archive/BA-Exam/` are backups. On a new device the GitHub clone lacks BA-Exam; ask for or use the user's separately transferred full factory rather than claiming the product clone contains it. Preserve vendor Git/upstream and the pinned draw.io source; no silent fetch or upgrade.

## Author in the factory

Identify the requested capability and actual use cases. Preserve supported behavior, licenses and user changes. Develop `BA-Exam/skills/<name>/`, not the runtime snapshot. Follow the factory's assignment/agent-output conventions and preserve independent evidence. Use focused SKILL.md frontmatter/name/description, references for conditional detail, scripts for reusable deterministic work and synthetic fixtures for public tests.

Adding a skill requires working behavior and appropriate checks; an empty folder does not establish UML/ERD support. For notation/checker changes use authoritative standards and valid/invalid cases. Do not alter correct business logic to satisfy a checker. Distinguish automated findings, unsupported cases, manual review and business approval.

Inspect Git status before edits/commits. Unrelated private assignment changes may remain in BA-Exam and must not be swept into a commit. The local factory does not need an origin remote to run its tools.

## Validate and export products

From workspace root, `pnpm run ba:source:check` (or `ba:factory:check`) runs factory source tests. `pnpm run ba:factory:doctor` uses its vendor checkout; `ba:factory:package` writes the original `phat-hanh/<skill>/<version>/` candidate. Run the source smoke helper from the extracted ZIP and render/inspect affected visuals with the factory's draw.io source when relevant. Report checks actually run and skipped rendering.

`pnpm run ba:export` calls the factory's original `dong_bo_repo_cong_khai.py` with the actual product path and `--khong-vi-du`. The source exporter checks current tests, the archived candidate against a new package, and the explicit allowlist before copying only skill output/dist. It does not copy the factory or rewrite existing published examples. Private/example export is not implied by skill export; review requested example changes separately using the original exporter options.

Review diffs in the published repo. Commit/push only the reviewed product within the user's sharing authorization. BA Master/owner may push tested product directly to its main when GitHub permissions/branch protection allow it; contributors may use feature branches. Do not require a PR solely because the product repo is a submodule. Follow RELEASING.md for versions; tags/GitHub Releases are separate requested actions, not side effects of local checks/export.

## Update EveSense's pinned product

After the published product is clean and committed, run `pnpm run ba:sync`, `pnpm run ba:verify` and runtime checks. Sync reads the published repo and records its public commit/hashes; it refuses runtime edits and rolls back on lock-write failure. It must not require the private factory to acquire a remote or upload private evidence.

Push reviewed product commits first, then commit/push the parent's product gitlink, snapshot and lock with submodule checking. Transfer only reviewed runtime changes to feat/ba-user. Keep factory-only commands on feat/ba-master. Mobile Core protection remains in force.

## Current delivery policy and BA eval design kit

Latest owner instruction: push only feat/ba-user; keep all new master/factory/eval work local. Earlier remote master exists; do not delete it without an explicit request. Existing parent push instructions are subordinate to this restriction. No new public release is authorized by stage-0 initialization.

The full factory now contains bo-ba-agent-eval: read its README/AGENTS and IMPLEMENTATION_PLAN for preparing a multi-model BA protocol with EveSense as the first project. Use validate/plan/render-docs only. Model profiles stay disabled and all metrics remain unknown; do not run agents/API providers or turn proposed thresholds into measured results. Official sources and local research references are indexed there; keep raw documents/evidence private. Only create a distributable new evaluation skill after later milestones establish working behavior and package evidence.

The separate local candidate skills/ba-diagram-design focuses on Use Case/ERD;
bpmn-drawio supplies BPMN. Read its SKILL.md for actual supported types and helpers.
The EveSense case under bai-tap/evesense-ba-diagrams has editable variants and real
renders; forms/registers support the diagrams. It is a single-author draft, not an
eval run or approved baseline. Test and smoke the candidate locally; do not run the
generic public exporter for it without checking exporter compatibility and an
explicit product-sharing request. The existing published snapshot remains unchanged.
