# Anchor Development

Anchor Development is an agent-readable development governance spec.
It makes important decisions, changes, reviews, and verification results traceable when the task risk justifies it.

The core idea:

```text
Intent -> Design -> Plan -> Change -> Review -> Gate -> Release Evidence
```

Every high-risk claim should point to a verifiable artifact. The artifact can be a Git commit, pull request, issue, design document, CI run, notebook checksum, benchmark report, release note, or task note.

Anchor Development is not a project management tool or a Git convention. It is a runtime behavior contract for AI coding agents, with a portable traceability model that can be adapted to different development processes.

## Enforcement Model

Anchor Development has two enforcement levels:

| Level | Mechanism | What It Prevents | Limit |
|-------|-----------|------------------|-------|
| Guarded | Local hooks, preflight checks, write wrappers, `anchor_check.py` | Common local bypasses and out-of-scope edits | Unrestricted shell or `--no-verify` can still bypass it |
| Enforced | CI required checks, branch protection, controlled write tools, release gates | Unanchored changes from being merged or released | Requires repository or platform configuration |

Loader files and prompt instructions are the agent behavior contract, but they are not an enforcement level. A project with only loaders or prompt rules is not enforced yet. If an agent can write files, run mutating shell commands, commit, push, or merge without an anchor-aware gate, the agent can skip Anchor Development.

The default installation and update target is `Guarded`. A loader-only setup is incomplete unless the user explicitly accepts `Not enforced` or no supported local guard is available.

For strong enforcement, projects should pair this specification with:

- A machine-readable active anchor manifest.
- A preflight check before editing.
- Diff validation after editing.
- Required CI checks.
- Branch protection or release protection that the agent cannot bypass.

## Agent Execution Contract

When this document applies, the agent must:

1. Classify the task risk before choosing a workflow.
2. Keep Tier 0 and Tier 1 work lightweight.
3. For Tier 2 and Tier 3 work, create or update pre-change anchors one gate at a time: Intent, then Design, then Planned Implementation.
4. For Tier 2 and Tier 3 work, get user confirmation after each pre-change gate before starting the next gate.
5. Never claim a gate passed without evidence.
6. Never claim benchmark, release, security, or production readiness from local-only or cached-only gates.
7. Stop, report the skipped gate, and backfill missing Tier 2 or Tier 3 pre-change anchors before continuing when they were skipped.
8. Ask for explicit approval before live benchmarks, paid API calls, production-impacting operations, external-service writes, or credential access.
9. Use the smallest workflow that gives verifiable evidence.
10. Before finishing, report:
   - Risk tier
   - Anchors used or created
   - Files changed
   - Verification run
   - Skipped gates and reasons
11. After installing or updating Anchor Development, report the current enforcement status and ask whether the user wants to adjust enforcement.
12. If installing or updating Anchor Development does not reach `Guarded` or `Enforced`, report why the default Guarded target was not reached and get explicit user acceptance before treating the setup as complete.

## Goals

- Make high-risk changes auditable.
- Preserve the reasoning behind important decisions.
- Keep implementation, review, and verification linked.
- Separate evidence from claims.
- Support local development without unnecessary ceremony.
- Scale from solo work to multi-agent or multi-team delivery.

## Non-Goals

- Do not require the same workflow for every task.
- Do not require every small change to have a full design document.
- Do not replace issue trackers, CI systems, code review tools, or release processes.
- Do not treat test passes, cached checks, live benchmarks, and production outcomes as equivalent.
- Do not optimize for documentation volume over decision quality.

## Core Principles

### 1. Anchor Important Claims

Any important claim should link to evidence.

Examples:

- "This fixes the bug" should link to a test, reproduction, or verification note.
- "This is safe to release" should link to review and gate results.
- "This improves performance" should link to benchmark data and methodology.
- "This changes an API contract" should link to a design or contract document.

### 2. Match Process to Risk

The workflow should scale with the risk of the change.

Small local edits should stay small. High-risk production changes need stronger anchors.

### 3. Keep Traceability Bidirectional

A reviewer should be able to move forward and backward:

```text
Requirement -> Design -> Commit -> Review -> Gate -> Release
Release -> Gate -> Review -> Commit -> Design -> Requirement
```

### 4. Separate Gates

Do not treat one verification layer as proof for another.

- Local tests do not prove production readiness.
- Cached replay does not prove live benchmark performance.
- CI pass does not prove domain correctness.
- Benchmark pass does not prove user impact.

### 5. Control Cost and Side Effects

Any action that consumes real resources or changes external systems needs explicit limits.

Examples:

- Paid API calls
- Live benchmarks
- Production migrations
- Customer-facing actions
- External service writes

### 6. Prefer Low Coupling and High Cohesion

Implementation should keep changes low-coupled and high-cohesion.

Low coupling means:

- Avoid unnecessary dependencies between modules, packages, services, or agents.
- Prefer stable interfaces over direct knowledge of neighboring internals.
- Treat cross-boundary changes as higher risk unless the design explains why they are necessary.

High cohesion means:

- Keep each module, change, review unit, or agent task focused on one concern.
- Split unrelated behavior changes from refactors when practical.
- If a change needs multiple unrelated explanations, it probably needs to be split.

Risk guidance:

- A localized cohesive change usually fits Tier 0 or Tier 1.
- A cross-boundary change often fits Tier 2.
- A cross-boundary change affecting production behavior, contracts, or live systems often fits Tier 3.

## Risk Tiers

Use the smallest tier that honestly matches the task.

### Tier 0: Trivial

Use for:

- Typo fixes
- Formatting-only changes
- Comment-only changes
- Obvious single-file fixes
- Small bug fixes with clear root cause and existing test coverage

Required anchors:

- Change anchor: commit, patch, or file diff
- Gate anchor: relevant local check, if applicable

Not required:

- Design document
- Planned commit table
- Review record
- Benchmark record

### Tier 1: Normal Development

Use for:

- Ordinary features
- Small refactors
- Test additions
- Local debugging
- Non-breaking UI or API behavior changes

Required anchors:

- Intent anchor: issue, short note, task description, or commit summary
- Change anchor: commit, PR, patch, or task branch
- Gate anchor: local tests, typecheck, lint, or stated reason for skipping

Recommended anchors:

- Review anchor for shared or user-facing code
- Design note for non-obvious decisions

### Tier 2: High-Risk

Use for:

- Cross-package changes
- Public API or data contract changes
- Authentication, authorization, or security-sensitive code
- Data migrations
- Performance-sensitive paths
- External service integrations
- Cost-bearing behavior
- Multi-agent or multi-team implementation

Required anchors:

- Intent anchor
- Design anchor
- Planned implementation anchor
- Change anchors
- Review anchor
- Gate anchor

Recommended anchors:

- Cost-control record
- Contract document
- Migration plan
- Rollback plan

### Tier 3: Release, Benchmark, or Production-Impacting

Use for:

- Release candidates
- Live benchmarks
- Production rollout logic
- Irreversible migrations
- Production data changes
- Claims about performance, reliability, or security posture
- Changes that consume real external resources

Required anchors:

- Intent anchor
- Design anchor
- Planned implementation anchor
- Change anchors
- Review record
- Gate record
- Release or benchmark record
- Cost-control record when real resources are consumed

Tier 3 sequence:

```text
Intent -> Design -> Plan -> Change -> Review -> Gate -> Release Evidence
```

## Anchor Types

### Intent Anchor

Captures what is being solved and why.

Examples:

- Issue
- Ticket
- User story
- Bug report
- Incident report
- Task brief
- Experiment question

Minimum content:

- Problem
- Motivation
- Scope
- Acceptance criteria or expected outcome

### Design Anchor

Captures the approach before or during implementation.

Examples:

- `docs/<feature>.md`
- Architecture decision record
- Design section in a ticket
- Pull request design note
- Notebook method section

Minimum content for Tier 2 and Tier 3:

- Why
- Scope in and out
- Approach
- Affected components
- Risks and trade-offs
- Acceptance criteria

### Planned Implementation Anchor

Captures how work will be split.

Examples:

- Planned commit table
- Task checklist
- Work breakdown in an issue
- Agent execution plan
- Sprint task list

Recommended format:

| # | Scope | Anchor | Expected Files | Review Focus | Gate |
|---|-------|--------|----------------|--------------|------|
| 1 | `<module>` | `<doc-or-ticket>` | `<path>` | `<focus>` | `<check>` |

Rules:

- One row should represent one logical change.
- Cross-package work should be split by ownership boundary when practical.
- If the plan changes materially, update the plan anchor.

### Machine-Readable Active Anchor

Use a machine-readable active anchor when a project needs local hooks, CI checks, or write wrappers.

Default location:

```text
.anchor/current.json
```

Minimum fields:

```json
{
  "anchor_id": "AM-example-001",
  "status": "preflight_passed",
  "risk_tier": "Tier 2",
  "intent_anchor": "docs/anchors/01-intent.md",
  "design_anchor": "docs/anchors/02-design.md",
  "plan_anchor": "docs/anchors/03-plan.md",
  "confirmed_gates": {
    "intent": true,
    "design": true,
    "plan": true
  },
  "allowed_files": ["src/**", "tests/**"],
  "blocked_files": ["infra/**"],
  "required_checks": ["pytest"],
  "validation_evidence": []
}
```

Rules:

- `allowed_files` defines the maximum diff scope for the active anchor.
- `blocked_files` overrides `allowed_files`.
- `agents` may define per-agent assignments for parallel work.
- When `agents` is present, each worker agent should have an `agent_id`, `assignment_anchor`, `plan_items`, `allowed_files`, `blocked_files`, `required_checks`, and `status`.
- Agent-level `allowed_files` narrows the global scope; it does not expand it.
- Shared files should be listed only when the planned implementation anchor explains the shared ownership.
- Tier 2 and Tier 3 work should not enter Change until `confirmed_gates.intent`, `confirmed_gates.design`, and `confirmed_gates.plan` are all true.
- Required checks need evidence or an explicit waiver before completion.
- The manifest is not sufficient by itself; it must be checked by a hook, CI job, write wrapper, or release gate.

### Change Anchor

Captures the actual implementation.

Examples:

- Git commit
- Pull request
- Merge request
- Patch file
- Notebook version
- Migration script checksum
- Agent task result

For Tier 2 and Tier 3, each Git commit message should act as a navigation index into the relevant anchors and source documentation. Do not copy long design content into the commit message; point to the stable place where that content lives.

Required Git commit format for Tier 2 and Tier 3:

```text
<type>(<scope>): <imperative one-line summary>

Why:
<one or two lines explaining why this logical change exists>

Anchor: <intent-design-plan-ticket-or-pr-anchor>
Source: <document-path>#<stable-heading-id-or-heading-slug>
Plan-Item: <number-or-scope>
Keywords: <keyword-1>, <keyword-2>, <keyword-3>
Gate: <test-command-ci-run-or-waiver>
```

Rules:

- `Anchor` points to the intent, design, plan, ticket, or PR anchor for the change.
- `Source` points to the source document section that justifies the implementation.
- `Plan-Item` maps the commit to a planned implementation row or scope.
- `Keywords` should use stable terms from headings, schema fields, command names, adapter names, or domain terms.
- `Gate` records the validation command, CI run, or accepted waiver for this logical change.
- Use 3 to 8 keywords. Avoid generic terms such as `fix`, `update`, `change`, or `misc`.

Example:

```text
feat(ci): validate anchor-scoped diffs

Why:
Block unanchored file changes at the repository boundary.

Anchor: docs/anchors/2026-04-15-enforced-anchor-management-design.md
Source: ANCHOR_DEVELOPMENT.md#machine-readable-active-anchor
Plan-Item: 3
Keywords: active anchor, allowed_files, blocked_files, anchor_check.py
Gate: python3 adapters/ci/anchor_check.py --manifest templates/anchor/current.json --manifest-only
```

Types:

- `docs`
- `feat`
- `fix`
- `test`
- `refactor`
- `bench`
- `chore`

### Review Anchor

Captures independent scrutiny.

Examples:

- PR review
- Review comment thread
- Security review checklist
- Design review notes
- Agent review report
- Peer review record

Suggested review record:

```markdown
## Review: <feature-or-change>

- Intent anchor: <issue-or-ticket>
- Design anchor: <doc-or-section>
- Change anchor: <commit-pr-or-patch>
- Review round: <N>

| # | Area | Finding | Severity | Decision |
|---|------|---------|----------|----------|
| 1 | Correctness | <finding> | Blocking / Warning / Info | Fix / Accept / Defer |

Status: open / closed / accepted-risk / no-go
Follow-up anchor: <commit-pr-or-ticket>
```

Severity rules:

- Blocking: must be fixed or explicitly accepted by the accountable owner.
- Warning: should be recorded; does not automatically block progress.
- Info: suggestion or alternative; developer decides.

### Gate Anchor

Captures verification.

Examples:

- Local test output
- CI run
- Typecheck result
- Lint result
- Contract test run
- Golden test replay
- Security scan
- Benchmark run
- Manual QA record

Gate layers:

| Layer | Purpose | Examples |
|-------|---------|----------|
| Local | Fast developer feedback | unit tests, typecheck, lint |
| Cached | Repeatable non-live validation | golden tests, contract tests, replay tests |
| Live | Real external validation | live benchmark, staging run, production canary |

Rules:

- Record which gates were run.
- Record which gates were skipped and why.
- Do not use cached results to make live claims.
- Do not use a passing gate to override known review blockers.

### Release or Benchmark Anchor

Captures the final claim.

Examples:

- Release note
- Deployment record
- Benchmark report
- Experiment report
- Migration completion record
- Rollback decision

Minimum content for benchmark claims:

- What was measured
- Dataset or workload
- Environment
- Baseline
- Result
- Variance or confidence limits where applicable
- Cost
- Interpretation

## Tool Adapters

Anchor Development should adapt to the tools in use. Do not force every tool to mimic Git.

### Git Adapter

Use:

- Commit messages as change anchors
- `pre-commit` hooks as local staged-diff gates
- `commit-msg` hooks as local commit navigation gates
- Branch names as task anchors
- Tags as release anchors
- `git log --grep` keywords for searchability

For Guarded mode, install Git hooks that call `anchor_check.py`:

- `pre-commit` should validate the active manifest and staged paths against `allowed_files` and `blocked_files`.
- `commit-msg` should validate the active manifest and require Tier 2 or Tier 3 commit metadata.

Git hooks are local guardrails. They do not replace CI required checks or branch protection because `--no-verify` and unrestricted shell access can bypass them.

Recommended for Tier 2 and Tier 3:

```text
feat(auth): lock account after repeated login failures

Why:
Prevents credential-stuffing attempts from continuing indefinitely.

Anchor: docs/auth-login-lockout.md
Source: docs/auth-login-lockout.md#design
Plan-Item: login-lockout
Keywords: auth-login-lockout, failed-login-throttle, credential-stuffing
Gate: pytest tests/auth/test_login_lockout.py
```

### Pull Request Adapter

Use:

- PR description as intent and design summary
- Commit list as change anchors
- Review threads as review anchors
- CI checks as gate anchors
- Merge commit or squash commit as release-prep anchor

Minimum PR sections for Tier 2 and Tier 3:

- Problem
- Approach
- Risk
- Verification
- Rollback
- Anchors

### Issue Tracker Adapter

Works with GitHub Issues, GitLab Issues, Jira, Linear, Shortcut, and similar systems.

Use:

- Ticket as intent anchor
- Linked design document as design anchor
- Linked PRs or commits as change anchors
- Ticket comments as decision records
- Done criteria as acceptance anchor

Avoid:

- Storing detailed implementation truth only in a ticket if the code repository needs long-term traceability.

### CI/CD Adapter

Use:

- CI run URL as gate anchor
- `anchor_check.py` or equivalent policy check as required CI gate
- Workflow name and commit SHA as reproducibility anchor
- Deployment ID as release anchor
- Environment name as scope anchor

Required for Tier 3:

- Exact commit or artifact ID
- Environment
- Gate status
- Approver when manual approval is required
- Rollback reference

Recommended for enforced mode:

- Active anchor manifest exists.
- Changed files are covered by `allowed_files`.
- No changed file matches `blocked_files`.
- Required gates are confirmed.
- Required checks have evidence or a waiver.
- Target branch requires the anchor check before merge.

### Notebook and Experiment Adapter

Use:

- Experiment question as intent anchor
- Notebook method section as design anchor
- Dataset checksum as input anchor
- Notebook version or exported script commit as change anchor
- Reproduction run as gate anchor
- Experiment report as release or benchmark anchor

Required for high-risk claims:

- Dataset identity
- Seed or sampling method
- Environment
- Baseline
- Reproduction instructions

### Agent Workflow Adapter

Use with coding agents, subagents, and skill-based workflows.

Use:

- Planning output as design or planned implementation anchor
- Agent task assignment as ownership anchor
- Agent result as change anchor
- Agent review as review anchor
- Verification output as gate anchor

Rules:

- Main agent owns integration and final decision.
- Main agent must assign each parallel worker an `agent_id`, ownership scope, plan item, and expected gate before work begins.
- Each worker agent must validate against its own manifest assignment before committing or reporting completion.
- Worker agents should have disjoint ownership.
- Shared ownership must be explicit in the planned implementation anchor and active manifest.
- Worker agents should not modify the plan unless assigned to planning.
- Worker agents should not execute live benchmarks unless explicitly authorized.
- Agent output is not evidence unless it points to files, tests, logs, or other verifiable artifacts.

### Claude Code Hook Adapter

Use Claude Code hooks when text instructions need runtime enforcement.

Use:

- `PreToolUse` hook for `Write`, `Edit`, and `MultiEdit` to block non-anchor file changes until Tier 2 or Tier 3 pre-change gates are confirmed.
- `.anchor-development/gates.json` as a project-local gate state file.
- `docs/anchors/` or the project-selected anchor directory for Intent, Design, and Planned Implementation anchors.

Gate state example:

```json
{
  "risk_tier": "Tier 2",
  "intent": {
    "anchor": "docs/anchors/01-intent.md",
    "confirmed_by": "user",
    "confirmed_at": "2026-04-14T10:00:00+08:00"
  },
  "design": {
    "anchor": "docs/anchors/02-design.md",
    "confirmed_by": "user",
    "confirmed_at": "2026-04-14T10:05:00+08:00"
  },
  "plan": {
    "anchor": "docs/anchors/03-plan.md",
    "confirmed_by": "user",
    "confirmed_at": "2026-04-14T10:10:00+08:00"
  }
}
```

Rules:

- Hooks are enforcement adapters, not a replacement for the loader or anchor content.
- Allow writes to anchor files and gate state files while gates are being established.
- Block non-anchor writes for Tier 2 and Tier 3 until Intent, Design, and Planned Implementation anchors are confirmed.
- The hook must fail closed when the gate state file says the task is Tier 2 or Tier 3 but required confirmations are missing.
- The hook cannot infer task risk by itself. The agent must record the risk tier when classification is complete.

### Design Tool Adapter

Use with Figma, Miro, diagrams, and architecture tools.

Use:

- Design file or frame URL as design anchor
- Decision note as rationale anchor
- Review comments as review anchors
- Exported spec or screenshot version as implementation input anchor

Avoid:

- Treating a mutable design link as stable evidence without version, timestamp, or snapshot.

## Cost Control

For any action that consumes real resources:

- Define a cost cap before execution.
- Record who approved the action.
- Record what credentials or services were used.
- Check the cap before repeated calls.
- Record usage after execution.
- Stop when the cap is hit.

Cost record template:

```markdown
## Cost Record: <operation>

- Intent anchor: <issue-or-doc>
- Operation: <description>
- Service: <provider-or-system>
- Approval: <person-ticket-or-policy>
- Cap: <amount-or-limit>
- Actual usage: <usage>
- Result: completed / stopped / failed
- Follow-up: <anchor>
```

## Definition of Done

### Tier 0

- Change is complete.
- Relevant local verification passes or skip reason is stated.
- No unrelated files are staged or included.

### Tier 1

- Intent is clear.
- Change is complete.
- Relevant tests or checks pass.
- User-facing behavior is verified when applicable.
- No unrelated files are staged or included.

### Tier 2

- Intent anchor exists.
- Design anchor exists.
- Planned implementation anchor exists.
- Change anchors exist.
- Review anchor exists or accepted-risk is recorded.
- Applicable local and cached gates pass.
- No unrelated files are staged or included.

### Tier 3

- Intent anchor exists.
- Design anchor exists.
- Planned implementation anchor exists.
- Change anchors exist.
- Review record is closed or accepted-risk.
- Applicable gates pass.
- Release or benchmark anchor exists.
- Cost-control record exists when real resources were consumed.
- Rollback or recovery path is documented when applicable.

## Anti-Patterns

- Applying Tier 3 process to trivial local edits.
- Writing high-risk code with no intent or design anchor.
- Treating an agent's statement as evidence without a verifiable artifact.
- Combining unrelated logical changes in one commit or PR.
- Making benchmark claims from cached or non-representative runs.
- Running live benchmarks without approval or cost cap.
- Letting worker agents modify shared plans without ownership.
- Recording gates without enough detail to reproduce or inspect them.
- Hiding important decisions in chat logs only.
- Treating documentation volume as a substitute for review quality.

## Adoption Guide

Start small:

1. Add risk tiers.
2. Require anchors only for Tier 2 and Tier 3 work.
3. Add commit or PR anchor conventions.
4. Add review and gate templates.
5. Add cost-control records for live external operations.
6. Add tool-specific adapters only where the team already works.

Anchor Development should make important work easier to trust. If the process creates more noise than evidence, reduce the tier or simplify the adapter.
