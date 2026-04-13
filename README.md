# Anchor Development

Anchor Development is an agent-readable development governance spec.

Put it in a project, add the right loader for your AI coding tool, and let the agent apply the workflow only when the task risk justifies it.

The core chain:

```text
Intent -> Design -> Change -> Review -> Gate -> Release Evidence
```

Small changes stay small. High-risk changes get traceability, review, gate, benchmark, and cost-control evidence.

## Install With An AI Agent

Copy this prompt into your AI coding agent:

Replace `<ANCHOR_DEVELOPMENT_GITHUB_REPO_URL>` with this repository's GitHub URL, for example `https://github.com/<owner>/anchor-development`.

```text
Set up Anchor Development for this project.

Source repository:
<ANCHOR_DEVELOPMENT_GITHUB_REPO_URL>

Please do the following:

1. Fetch `ANCHOR_DEVELOPMENT.md` from the source repository and copy it into this project as `docs/ANCHOR_DEVELOPMENT.md`.

2. Add the appropriate AI-agent loader for this project:
   - If this project uses Claude Code, fetch `loaders/CLAUDE.md` from the source repository and copy it to `CLAUDE.md`.
   - If this project uses Codex or OpenAI-style coding agents, fetch `loaders/AGENTS.md` from the source repository and copy it to `AGENTS.md`.
   - If this project uses Cursor, fetch `loaders/cursor-rules.md` from the source repository and copy it to the project's Cursor rules location, such as `.cursorrules` or the configured project rules file.
   - If more than one agent tool is used, add each relevant loader.

3. After setup, verify that:
   - `docs/ANCHOR_DEVELOPMENT.md` exists.
   - The relevant loader file exists.
   - The loader tells the agent to classify task risk first.
   - The loader only applies the full Anchor Development process for Tier 2 or Tier 3 work.
   - Tier 0 and Tier 1 work remains lightweight.

Do not overwrite existing project instruction files blindly. If `CLAUDE.md`, `AGENTS.md`, `.cursorrules`, or equivalent instruction files already exist, merge the Anchor Development loader into them while preserving existing project rules.

Report the files changed and any merge decisions you made.
```

## Files

```text
anchor-development/
  README.md
  ANCHOR_DEVELOPMENT.md
  loaders/
    CLAUDE.md
    AGENTS.md
    cursor-rules.md
```

## Runtime Behavior

The loader tells the agent to:

1. Classify the task risk.
2. Keep Tier 0 and Tier 1 work lightweight.
3. Read `docs/ANCHOR_DEVELOPMENT.md` only for Tier 2 or Tier 3 work.
4. Use the smallest workflow that gives verifiable evidence.
5. State what changed and what was verified before finishing.

## Risk Tiers

| Tier | Use For | Agent Behavior |
|------|---------|----------------|
| Tier 0 | Trivial edits | Do not load the full spec. Make the change and verify if relevant. |
| Tier 1 | Normal development | Keep it lightweight. Use intent, change, and local verification anchors. |
| Tier 2 | High-risk changes | Read `docs/ANCHOR_DEVELOPMENT.md` and use design, review, and gate anchors. |
| Tier 3 | Release, benchmark, or production-impacting changes | Use the full anchor chain, including release, benchmark, and cost-control evidence. |
