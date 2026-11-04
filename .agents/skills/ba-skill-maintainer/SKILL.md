---
name: ba-skill-maintainer
description: Develop, extend, validate and package BA/drawio skills in the independent skill workshop on EveSense Workspace's BA master branch. Use for creating or improving skills and their checks, packaging or runtime synchronization. Ordinary BPMN modeling uses bpmn-drawio instead.
---

# Maintain BA skills

The runtime copy under `.agents/skills/bpmn-drawio/` is hash-locked. Develop source in `workshops/drawio-diagram-skills/`, an independent Git submodule. Read `workshops/README.md`, the source repository's `CONTRIBUTING.md`, and the target skill before edits. For an external workshop, use its own CONTRIBUTING and pass its path explicitly when syncing.

## Establish scope

Identify the actual requested capability and examples. Preserve supported behavior, user edits, licenses and source attribution. Do not invent support for another notation merely by creating an empty skill folder. Resolve routine choices; clarify when missing requirements materially change the skill's behavior.

Inspect Git status and branch in the workshop. A submodule often starts detached: choose a branch before authoring. Contributors may use feature branches; the BA Master/repository owner may use main for reviewed direct publishing when the current task authorizes sharing and GitHub permissions/branch protection allow it. Do not require a PR solely because this is a submodule. Keep unrelated local work. The private `.local/ba-archive/BA-Exam/` is optional research material on the original machine, not a dependency, source of public fixtures or an implicit authorization to publish coursework.

## Create or revise

Use `skills/<lowercase-hyphenated-name>/SKILL.md` as the entrypoint, with a precise `name` and `description` in YAML frontmatter. Keep the entrypoint focused on decisions that matter. Put conditional detail in linked references, reusable deterministic operations in scripts, and output templates in assets only when needed.

For a new distributable skill, follow the repository's CONTRIBUTING contract for VERSION, license/NOTICE, coverage, scripts and tests. Copy no private inputs, copyrighted PDFs, vendor clones, machine paths or old submission identifiers. Keep examples synthetic or already approved for publication. Extend the repository index and CI only for functionality actually implemented.

For a notation/checker change, use the relevant authoritative standard and add both a valid case that passes and an invalid case that fails. Do not change correct business logic merely to satisfy a checker. Separate automatic findings, unsupported cases, manual review and business approval.

## Validate source and candidate

For existing BPMN source, `pnpm run ba:source:check` runs its source tests. For another skill, run that skill's documented checks from the workshop. Test added scripts by observable behavior. Package using the source skill's package helper, smoke-test the extracted ZIP from a neutral folder, and render/inspect affected visual examples when the change concerns rendering or notation. Read the source RELEASING instructions when preparing a release. Report the checks actually run and disclose skipped rendering.

## Update the workspace runtime

Review source changes and commit them within the user's authorized scope before `pnpm run ba:sync` (or `pnpm run ba:sync --skill <name> --source <external-workshop>`). Sync requires a clean committed source, runs its checks/package helper, verifies candidate hashes, refuses runtime edits and rolls back runtime if writing the lock fails. Run `pnpm run ba:verify` and the runtime checks afterward. Review both snapshot and `ba/skill-lock.json` diffs.

If sharing is authorized, push the selected source branch first (main for the BA Master direct-push workflow, or the contributor feature branch), then update the parent's workshop gitlink, snapshot and lock; push the parent with submodule checking. Follow the direct-push sequence in workshops/README.md when using main. Respect existing authorization without repeatedly asking for approval; do not infer publishing authority merely from a role label or successful local sync. For an external source, align the workshop submodule to the same commit before sharing. Tags/GitHub Releases are separate from source pushes and require the requested release scope. Private evidence stays local.

Transfer only reviewed runtime snapshot/lock changes to `feat/ba-user`; keep workshop-only tooling on `feat/ba-master`. Mobile Core protection still applies: skill development does not authorize changing app components, store, native code or dependencies.
