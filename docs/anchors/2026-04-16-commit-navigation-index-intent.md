# Intent Anchor: Commit Navigation Index

- Risk tier: Tier 2
- Problem: AI agents and human developers need commit history to point directly to the source document sections and keywords behind each implementation.
- Motivation: Reduce broad document scanning by making each Tier 2 or Tier 3 commit a navigation index into Anchor Development records and source documentation.
- Scope:
  - Update the Tier 2 and Tier 3 commit message format.
  - Add a reusable commit message template.
  - Add optional commit message validation to the CI adapter.
  - Document how existing projects use the commit index format.
- Out of scope:
  - Rewriting existing repository history.
  - Requiring the full design record inside commit messages.
  - Applying strict commit metadata to Tier 0 and Tier 1 work.
- Acceptance criteria:
  - Spec defines commit messages as navigation indexes, not design documents.
  - Template includes `Anchor`, `Source`, `Plan-Item`, `Keywords`, and `Gate`.
  - Validator can check commit messages over a git range.
  - Validator confirms `Source` file and heading/id exist when practical.
- User confirmation: 2026-04-16, user said "ok,go".
