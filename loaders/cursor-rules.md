# Anchor Development Loader

Before any development task, classify the task risk.

Do not read `docs/ANCHOR_DEVELOPMENT.md` for Tier 0 or Tier 1 tasks unless the user explicitly asks for Anchor Development.

Read `docs/ANCHOR_DEVELOPMENT.md` before implementing Tier 2 or Tier 3 tasks.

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

- Read `docs/ANCHOR_DEVELOPMENT.md`.
- Use the full anchor chain where applicable:

  ```text
  Intent -> Design -> Change -> Review -> Gate -> Release Evidence
  ```

- Create or update anchors before claiming completion.
- Never claim a gate passed without evidence.
- Never claim benchmark, release, security, or production readiness from local-only or cached-only gates.
- Ask for explicit approval before live benchmarks, paid API calls, production-impacting operations, external-service writes, or credential access.

Before finishing any development task, report:

- Risk tier
- Anchors used or created
- Files changed
- Verification run
- Skipped gates and reasons
