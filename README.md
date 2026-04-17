# Anchor Development

Anchor Development is an agent-readable development governance spec.

Put it in a project, add the right loader for your AI coding tool, and let the agent apply the workflow only when the task risk justifies it.

The core chain:

```text
Intent -> Design -> Plan -> Change -> Review -> Gate -> Release Evidence
```

Small changes stay small. High-risk changes get traceability, review, gate, benchmark, and cost-control evidence.

## Install With An AI Agent

Copy this prompt into your AI coding agent:

```text
Set up Anchor Development for this project.

Source repository:
https://github.com/m24927605/anchor-development

Please do the following:

1. Fetch `ANCHOR_DEVELOPMENT.md` from the source repository and copy it into this project as `docs/ANCHOR_DEVELOPMENT.md`.

2. Add the appropriate AI-agent loader for this project:
   - If this project uses Claude Code, fetch `loaders/CLAUDE.md` from the source repository and copy it to `CLAUDE.md`.
   - If this project uses Codex or OpenAI-style coding agents, fetch `loaders/AGENTS.md` from the source repository and copy it to `AGENTS.md`.
   - If this project uses Cursor, fetch `loaders/cursor-rules.md` from the source repository and copy it to the project's Cursor rules location, such as `.cursorrules` or the configured project rules file.
   - If more than one agent tool is used, add each relevant loader.

3. Install local Guarded enforcement by default where supported:
   - Install the Git hook adapter:
     - Copy `adapters/git/pre-commit` to `.git/hooks/pre-commit`.
     - Copy `adapters/git/commit-msg` to `.git/hooks/commit-msg`.
     - Make both hook files executable.
   - If this project uses Claude Code, install the Claude Code hook adapter.
   - Copy `adapters/claude-code/settings.json` into this project as `.claude/settings.json`, or merge its hook into an existing `.claude/settings.json`.
   - Copy `adapters/claude-code/check_anchor_gates.py` into this project as `scripts/check_anchor_gates.py`.
   - If the project uses another agent tool and no local guard adapter exists, report that the default Guarded target could not be reached and ask whether the user wants Enforced CI setup or explicitly accepts `Not enforced`.

4. If this project needs CI enforcement, install the optional CI adapter:
   - Copy `templates/anchor/current.json` into this project as `.anchor/current.json` and customize it for the active change.
   - Copy `adapters/ci/anchor_check.py` into this project, or keep it in a tool directory used by CI.
   - Copy or adapt `adapters/ci/github-actions.yml` into `.github/workflows/anchor-check.yml`.
   - Configure branch protection so the anchor check is required before merge.

5. After setup, verify that:
   - `docs/ANCHOR_DEVELOPMENT.md` exists.
   - The relevant loader file exists.
   - The loader tells the agent to classify task risk first.
   - The loader only applies the full Anchor Development process for Tier 2 or Tier 3 work.
   - The loader gates Tier 2 and Tier 3 work on sequential Intent, Design, and Planned Implementation confirmations before non-anchor deliverables begin.
   - If the Claude Code hook adapter was installed, `.claude/settings.json` and `scripts/check_anchor_gates.py` exist.
   - If the CI adapter was installed, `.anchor/current.json` and the required CI check exist.
   - Tier 0 and Tier 1 work remains lightweight.

6. Determine the resulting enforcement status:
   - Guarded: local hooks, preflight checks, write wrappers, or `anchor_check.py` are installed.
   - Enforced: CI required checks, branch protection, controlled write tools, or release gates are configured.
   - Not enforced: only loader files or prompt rules are installed. This is not a valid default; report it only when the user explicitly accepts no enforcement or no supported guard is available.

Do not overwrite existing project instruction files blindly. If `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, or equivalent instruction files already exist, merge the Anchor Development loader into them while preserving existing project rules.

Report the files changed, any merge decisions you made, the current enforcement status, and whether any manual platform setup is still needed. Then ask the user whether they want to adjust enforcement.
```

## Update Existing Projects

For projects that already use Anchor Development, copy this prompt into the project's AI coding agent:

```text
Update this project to the latest Anchor Development enforcement model.

Source repository:
https://github.com/m24927605/anchor-development

Please do the following without overwriting unrelated project rules:

1. Update `docs/ANCHOR_DEVELOPMENT.md` from the source repository.

2. Merge the latest relevant loader into the existing project instructions:
   - Codex or OpenAI-style agents: merge `loaders/AGENTS.md` into `AGENTS.md`.
   - Claude Code: merge `loaders/CLAUDE.md` into `CLAUDE.md`.
   - Cursor: merge `loaders/cursor-rules.md` into `.cursorrules` or the configured project rules file.

3. Verify the loader now uses sequential hard gates:
   - Intent must be created and confirmed before Design.
   - Design must be created and confirmed before Planned Implementation.
   - Planned Implementation must be created and confirmed before Change.
   - No non-anchor deliverables may be created before the required gate confirmation.

4. Preserve or restore Guarded mode by default:
   - Install or update the Git hook adapter:
     - Copy `adapters/git/pre-commit` to `.git/hooks/pre-commit`.
     - Copy `adapters/git/commit-msg` to `.git/hooks/commit-msg`.
     - Make both hook files executable.
   - For Claude Code, merge `adapters/claude-code/settings.json` into `.claude/settings.json`.
   - Copy `adapters/claude-code/check_anchor_gates.py` to `scripts/check_anchor_gates.py`.
   - If the project uses another agent tool and no local guard adapter exists, report that the default Guarded target could not be reached and ask whether the user wants Enforced CI setup or explicitly accepts `Not enforced`.

5. To upgrade to Enforced mode, install CI enforcement:
   - Copy `templates/anchor/current.json` to `.anchor/current.json` and customize it.
   - Copy `templates/git/commit-message.txt` into the project, or merge its fields into the project's existing commit template.
   - Copy `adapters/ci/anchor_check.py` into the project.
   - Copy or adapt `adapters/ci/github-actions.yml` to `.github/workflows/anchor-check.yml`.
   - Ensure the CI command uses `--validate-commits` when Tier 2 and Tier 3 commit navigation metadata should be enforced.
   - Configure branch protection so the anchor check is required before merge.

6. Verify:
   - `python3 adapters/ci/anchor_check.py --manifest .anchor/current.json --manifest-only` passes, adjusting the path if the script is copied elsewhere.
   - CI runs the anchor check against pull request diffs with `--validate-commits` when commit metadata is required.
   - Tier 2 and Tier 3 commits include `Anchor`, `Source`, `Plan-Item`, `Keywords`, and `Gate`.
   - The project can state whether it is Not enforced, Guarded, or Enforced.

7. Determine the resulting enforcement status:
   - Guarded: local hooks, preflight checks, write wrappers, or `anchor_check.py` are installed.
   - Enforced: CI required checks, branch protection, controlled write tools, or release gates are configured.
   - Not enforced: only loader files or prompt rules are installed. This is not a valid default; report it only when the user explicitly accepts no enforcement or no supported guard is available.

8. Report:
   - Files changed.
   - Existing project rules preserved.
   - Enforcement status after the update.
   - Any manual branch protection or CI setup still needed.

Then ask the user whether they want to adjust enforcement.
```

Minimal upgrade path:

1. Update `docs/ANCHOR_DEVELOPMENT.md` and the relevant loader so the project has the agent behavior contract.
2. Add local Guarded enforcement where supported.
3. Add `.anchor/current.json` and `anchor_check.py` for machine-readable validation.
4. Add `templates/git/commit-message.txt` or equivalent commit metadata rules.
5. Add the CI workflow with `--validate-commits` and branch protection for Enforced mode.

## Remove From Existing Projects

For projects that need to remove Anchor Development, copy this prompt into the project's AI coding agent:

```text
Remove Anchor Development from this project.

Please do the following carefully and do not remove unrelated project rules:

1. Remove the core Anchor Development spec if it exists:
   - Delete `docs/ANCHOR_DEVELOPMENT.md`.

2. Remove Anchor Development loader sections from project instruction files:
   - `AGENTS.md`
   - `CLAUDE.md`
   - `.cursorrules`
   - Any configured Cursor project rules file
   - Any other project instruction file that copied the Anchor Development loader

   Preserve unrelated project-specific instructions in those files.

3. Remove local Guarded mode files if they were installed:
   - Remove the Anchor Development hook from `.claude/settings.json`.
   - Delete `scripts/check_anchor_gates.py` if it is only used for Anchor Development.
   - Delete `.anchor-development/gates.json` or `.anchor-development/` if it is only used for Anchor Development.

4. Remove Enforced mode files if they were installed:
   - Delete `.anchor/current.json` or `.anchor/` if it is only used for Anchor Development.
   - Delete `adapters/ci/anchor_check.py` or the copied project path for `anchor_check.py`.
   - Delete `.github/workflows/anchor-check.yml` or remove the Anchor Development job from the workflow that contains it.
   - Delete the copied commit message template or remove Anchor Development fields from the project's commit template.

5. Update repository settings manually if Enforced mode was enabled:
   - Remove the anchor check from required status checks.
   - Keep branch protection rules that are unrelated to Anchor Development.
   - Confirm PRs no longer require the removed anchor check before merge.

6. Clean up anchor artifacts if they are not needed as historical records:
   - `docs/anchors/**`
   - Anchor IDs in PR templates or commit templates
   - Anchor references in issue templates or release templates
   - Commit metadata rules that require `Anchor`, `Source`, `Plan-Item`, `Keywords`, or `Gate`

7. Verify:
   - No project instruction file still tells agents to use Anchor Development.
   - No CI workflow references `anchor_check.py`.
   - No required branch protection check references Anchor Development.
   - No local hook references `check_anchor_gates.py`.
   - No commit template still requires Anchor Development metadata.

8. Report:
   - Files deleted.
   - Instruction files edited.
   - CI or branch protection changes still requiring manual action.
   - Any retained historical anchor files and why they were kept.
```

Minimal removal path:

1. Remove `docs/ANCHOR_DEVELOPMENT.md`.
2. Remove Anchor Development sections from `AGENTS.md`, `CLAUDE.md`, `.cursorrules`, or equivalent instruction files.
3. Remove Claude Code hooks and local gate state if installed.
4. Remove `.anchor/current.json`, `anchor_check.py`, and CI workflow if installed.
5. Remove Anchor Development fields from commit templates if installed.
6. Remove the anchor check from required branch protection checks.

## Files

```text
anchor-development/
  README.md
  ANCHOR_DEVELOPMENT.md
  adapters/
    git/
      pre-commit
      commit-msg
    claude-code/
      settings.json
      check_anchor_gates.py
    ci/
      anchor_check.py
      github-actions.yml
  templates/
    anchor/
      current.json
    git/
      commit-message.txt
  loaders/
    CLAUDE.md
    AGENTS.md
    cursor-rules.md
```

## Runtime Behavior

The loader tells the agent to:

1. Classify the task risk.
2. Keep Tier 0 and Tier 1 work lightweight.
3. Treat `docs/ANCHOR_DEVELOPMENT.md` as a required execution contract for Tier 2 or Tier 3 work.
4. Stop before Tier 2 or Tier 3 non-anchor deliverables until Intent, Design, and Planned Implementation anchors are each confirmed in sequence.
5. Use the smallest workflow that gives verifiable evidence.
6. State what changed and what was verified before finishing.

## Enforcement Modes

Anchor Development supports two enforcement modes:

| Mode | Mechanism | Use When | Guarantee |
|------|-----------|----------|-----------|
| Guarded | Local hooks, preflight checks, write wrappers | You want local feedback before files are changed | Blocks common mistakes, but unrestricted shell can bypass it |
| Enforced | CI required checks and branch protection | You need unanchored changes blocked before merge or release | Prevents bypass at the repository boundary |

Loader files and prompt rules are useful, but they are not an enforcement mode. If that is all a project has installed, report the project as `Not enforced`. If an AI agent has unrestricted write access, prompt rules alone cannot stop it from skipping Anchor Development. Strong enforcement requires a gate outside the agent, such as CI plus branch protection.

The default installation and update target is `Guarded`. A loader-only setup is incomplete unless the user explicitly accepts `Not enforced` or no supported local guard is available.

After installing or updating Anchor Development, the agent should report the current enforcement status and ask whether the user wants to adjust enforcement.

## Risk Tiers

| Tier | Use For | Agent Behavior |
|------|---------|----------------|
| Tier 0 | Trivial edits | Do not load the full spec. Make the change and verify if relevant. |
| Tier 1 | Normal development | Keep it lightweight. Use intent, change, and local verification anchors. |
| Tier 2 | High-risk changes | Stop before non-anchor deliverables, read `docs/ANCHOR_DEVELOPMENT.md`, and get sequential confirmation for Intent, Design, and Planned Implementation before entering Change. |
| Tier 3 | Release, benchmark, or production-impacting changes | Stop before non-anchor deliverables, create the full anchor chain, and include release, benchmark, and cost-control evidence. |

## Git Hook Guarded Enforcement

For local Guarded enforcement in any Git project, install the Git hook adapter:

```bash
cp adapters/git/pre-commit .git/hooks/pre-commit
cp adapters/git/commit-msg .git/hooks/commit-msg
chmod +x .git/hooks/pre-commit .git/hooks/commit-msg
```

The `pre-commit` hook validates `.anchor/current.json` and checks staged files against `allowed_files` and `blocked_files`.

For multi-agent work, set `ANCHOR_AGENT_ID` for each agent so the hook also validates that agent's assigned scope:

```bash
ANCHOR_AGENT_ID=worker-src .git/hooks/pre-commit
```

The `commit-msg` hook validates the active manifest and, for Tier 2 and Tier 3 work, requires commit navigation metadata:

- `Anchor`
- `Source`
- `Plan-Item`
- `Keywords`
- `Gate`

Git hooks are Guarded enforcement. They block ordinary local commits, but `--no-verify` or unrestricted shell access can still bypass them. Use CI required checks and branch protection for Enforced mode.

## Multi-Agent Parallel Development

For parallel agents, define each agent in `.anchor/current.json` under `agents`. Each agent assignment should include:

- `agent_id`
- `role`
- `assignment_anchor`
- `plan_items`
- `allowed_files`
- `blocked_files`
- `required_checks`
- `status`

Rules:

- The main agent owns integration, conflict resolution, and final evidence.
- Worker agents must use their assigned `agent_id` when running local hooks.
- Worker agents may only change files covered by both the global manifest scope and their own agent scope.
- Shared files should be rare and must be assigned deliberately in the planned implementation anchor.
- Agent output is not evidence unless it points to files, test output, CI runs, review notes, or another verifiable artifact.

Example local guard for one worker:

```bash
ANCHOR_AGENT_ID=worker-tests .git/hooks/pre-commit
```

CI should still run the global anchor check without `--agent`; that is the integration boundary for all agents combined.

Example manifest fragment:

```json
{
  "agents": [
    {
      "agent_id": "worker-src",
      "role": "worker",
      "assignment_anchor": "docs/anchors/03-plan.md#planned-implementation",
      "plan_items": ["1"],
      "allowed_files": ["src/**"],
      "blocked_files": ["infra/**"],
      "required_checks": ["pytest"],
      "status": "active"
    }
  ]
}
```

## Claude Code Runtime Enforcement

For Claude Code projects, the loader can be paired with a `PreToolUse` hook that blocks `Write`, `Edit`, and `MultiEdit` until Tier 2 or Tier 3 pre-change gates are confirmed.

Copy `adapters/claude-code/settings.json` into the project as `.claude/settings.json`, and copy `adapters/claude-code/check_anchor_gates.py` into a project script path such as `scripts/check_anchor_gates.py`.

The adapter expects a project gate state file at `.anchor-development/gates.json` by default. The file records the risk tier and the confirmed Intent, Design, and Planned Implementation anchors. If that file marks the task as Tier 2 or Tier 3 and confirmations are missing, non-anchor writes are blocked.

## CI Enforcement

For repository-level enforcement, copy the CI adapter into a project and make the anchor check required before merge.

The portable validator is:

```text
adapters/ci/anchor_check.py
```

It validates:

- `.anchor/current.json` exists and has required fields.
- Intent, Design, and Planned Implementation gates are confirmed.
- Changed files are covered by `allowed_files`.
- Changed files do not match `blocked_files`.
- Required checks have evidence or a waiver.
- Tier 2 and Tier 3 commit messages include navigation metadata when `--validate-commits` is used.

Example:

```bash
python3 adapters/ci/anchor_check.py \
  --manifest .anchor/current.json \
  --base origin/main \
  --head HEAD \
  --validate-commits
```

Use `templates/anchor/current.json` as the starting manifest.

## Commit Navigation Index

For Tier 2 and Tier 3, commit messages should help AI agents and human developers locate the source of truth without scanning the whole repository.

Use:

```text
templates/git/commit-message.txt
```

Required metadata:

- `Anchor`: intent, design, plan, ticket, or PR anchor.
- `Source`: document path plus stable heading id or heading slug.
- `Plan-Item`: planned implementation row or scope.
- `Keywords`: 3 to 8 stable search terms.
- `Gate`: validation command, CI run, or waiver.

The commit message is a navigation index, not the full design record.
