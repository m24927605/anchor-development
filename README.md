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

3. If this project uses Claude Code and needs runtime enforcement, install the optional Claude Code hook adapter:
   - Copy `adapters/claude-code/settings.json` into this project as `.claude/settings.json`, or merge its hook into an existing `.claude/settings.json`.
   - Copy `adapters/claude-code/check_anchor_gates.py` into this project as `scripts/check_anchor_gates.py`.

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

Do not overwrite existing project instruction files blindly. If `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, or equivalent instruction files already exist, merge the Anchor Development loader into them while preserving existing project rules.

Report the files changed and any merge decisions you made.
```

## Files

```text
anchor-development/
  README.md
  ANCHOR_DEVELOPMENT.md
  adapters/
    claude-code/
      settings.json
      check_anchor_gates.py
    ci/
      anchor_check.py
      github-actions.yml
  templates/
    anchor/
      current.json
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

Anchor Development supports three modes:

| Mode | Mechanism | Use When | Guarantee |
|------|-----------|----------|-----------|
| Advisory | Loader files and completion reports | You want agents to follow the process voluntarily | Does not prevent bypass |
| Guarded | Local hooks, preflight checks, write wrappers | You want local feedback before files are changed | Blocks common mistakes, but unrestricted shell can bypass it |
| Enforced | CI required checks and branch protection | You need unanchored changes blocked before merge or release | Prevents bypass at the repository boundary |

If an AI agent has unrestricted write access, prompt rules alone cannot stop it from skipping Anchor Development. Strong enforcement requires a gate outside the agent, such as CI plus branch protection.

## Risk Tiers

| Tier | Use For | Agent Behavior |
|------|---------|----------------|
| Tier 0 | Trivial edits | Do not load the full spec. Make the change and verify if relevant. |
| Tier 1 | Normal development | Keep it lightweight. Use intent, change, and local verification anchors. |
| Tier 2 | High-risk changes | Stop before non-anchor deliverables, read `docs/ANCHOR_DEVELOPMENT.md`, and get sequential confirmation for Intent, Design, and Planned Implementation before entering Change. |
| Tier 3 | Release, benchmark, or production-impacting changes | Stop before non-anchor deliverables, create the full anchor chain, and include release, benchmark, and cost-control evidence. |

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

Example:

```bash
python3 adapters/ci/anchor_check.py \
  --manifest .anchor/current.json \
  --base origin/main \
  --head HEAD
```

Use `templates/anchor/current.json` as the starting manifest.
