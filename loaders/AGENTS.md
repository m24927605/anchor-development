# Anchor Development Loader

Before any development task, classify the task risk.

Do not read `docs/ANCHOR_DEVELOPMENT.md` for Tier 0 or Tier 1 tasks unless the user explicitly asks for Anchor Development.

For Tier 2 or Tier 3 tasks, `docs/ANCHOR_DEVELOPMENT.md` is a required execution contract, not background reading.

Risk tiers:

- Tier 0: trivial edits, formatting, typo fixes, obvious small fixes.
- Tier 1: normal development, small refactors, tests, local debugging.
- Tier 2: high-risk changes such as cross-package changes, API contracts, migrations, security-sensitive code, performance-sensitive paths, external service integration, or cost-bearing behavior.
- Tier 3: release, benchmark, production-impacting changes, irreversible migrations, live external operations, or claims about performance, security, or reliability.

For Tier 0 and Tier 1:

- Keep the workflow lightweight.
- Make the requested change.
- Run relevant local verification.
- Report what changed and what was verified.

For Tier 2 and Tier 3:

- HARD GATES. Do not skip, merge, or reorder these gates.
- STOP. Before creating any non-anchor deliverable, read `docs/ANCHOR_DEVELOPMENT.md`.
- Gate 1: Risk classification -> Intent anchor.
  - Create or update the Intent anchor with problem, motivation, scope, and acceptance criteria.
  - Show the Intent anchor to the user.
  - Do not start Design, Plan, Change, or non-anchor deliverables until the user confirms the Intent anchor.
- Gate 2: Intent confirmation -> Design anchor.
  - Create or update the Design anchor with approach, affected components, risks, and trade-offs.
  - Show the Design anchor to the user.
  - Do not start Plan, Change, or non-anchor deliverables until the user confirms the Design anchor.
- Gate 3: Design confirmation -> Planned Implementation anchor.
  - Create or update the Planned Implementation anchor with the logical change sequence, expected files, review focus, and gate for each change.
  - Show the Planned Implementation anchor to the user.
  - Do not start Change or non-anchor deliverables until the user confirms the Planned Implementation anchor.
- Use the full anchor chain:

  ```text
  Intent -> Design -> Plan -> Change -> Review -> Gate -> Release Evidence
  ```

- If any required gate was skipped, stop, report the skipped gate, backfill the missing anchor, and ask for user confirmation before continuing.
- Never claim a gate passed without evidence.
- Never claim benchmark, release, security, or production readiness from local-only or cached-only gates.
- Ask for explicit approval before live benchmarks, paid API calls, production-impacting operations, external-service writes, or credential access.

Before finishing any development task, report:

- Risk tier
- Anchors used or created
- Files changed
- Verification run
- Skipped gates and reasons

After installing or updating Anchor Development, also report the current enforcement status and ask whether the user wants to adjust enforcement.

The default installation and update target is `Guarded`. If only loader files or prompt rules are installed, report `Not enforced` as an incomplete setup unless the user explicitly accepts it or no supported local guard is available.
