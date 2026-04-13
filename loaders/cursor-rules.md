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

- STOP. Before writing or editing code, read `docs/ANCHOR_DEVELOPMENT.md`.
- Create or update these anchors before starting implementation:
  - Intent anchor with problem, motivation, scope, and acceptance criteria.
  - Design anchor with approach, affected components, risks, and trade-offs.
  - Planned implementation anchor with the logical change sequence, expected files, review focus, and gate for each change.
- Get user confirmation on the planned implementation anchor before entering the Change stage.
- Use the full anchor chain:

  ```text
  Intent -> Design -> Plan -> Change -> Review -> Gate -> Release Evidence
  ```

- Do not enter the Change stage until the required pre-change anchors exist and the plan is confirmed.
- If any required pre-change anchor was skipped, stop and backfill it before continuing. If the missing anchor cannot be created from available context, ask the user before continuing.
- Never claim a gate passed without evidence.
- Never claim benchmark, release, security, or production readiness from local-only or cached-only gates.
- Ask for explicit approval before live benchmarks, paid API calls, production-impacting operations, external-service writes, or credential access.

Before finishing any development task, report:

- Risk tier
- Anchors used or created
- Files changed
- Verification run
- Skipped gates and reasons
