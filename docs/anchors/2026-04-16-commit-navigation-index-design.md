# Design Anchor: Commit Navigation Index

- Risk tier: Tier 2
- Intent anchor: `docs/anchors/2026-04-16-commit-navigation-index-intent.md`
- User confirmation: 2026-04-16, user said "ok,go".

## Approach

Treat each Tier 2 or Tier 3 commit message as a compact navigation index:

- `Anchor` points to the intent, design, plan, ticket, or PR anchor.
- `Source` points to the source document section that justifies the change.
- `Plan-Item` maps the commit to a planned implementation row or scope.
- `Keywords` provide stable search terms from headings, schema fields, commands, or adapter names.
- `Gate` points to verification evidence or the command used for the change.

The commit message should not copy long design content. It should identify where the design content lives.

## Affected Components

- `ANCHOR_DEVELOPMENT.md`
- `README.md`
- `adapters/ci/anchor_check.py`
- `templates/git/commit-message.txt`
- `docs/anchors/**`

## Risks and Trade-offs

- Strict commit validation can be noisy for trivial work, so the rule applies to Tier 2 and Tier 3.
- Existing projects may have history without this metadata; validation should target new commit ranges.
- Source heading validation needs a simple, portable parser rather than a full Markdown AST.
- Keywords need minimum structure without forcing a centralized taxonomy in this change.

## Acceptance Criteria

- The spec explains commit messages as navigation indexes.
- The template is copyable and terse.
- `anchor_check.py --validate-commits` checks required trailers.
- Source references fail when the file or heading/id cannot be found.
