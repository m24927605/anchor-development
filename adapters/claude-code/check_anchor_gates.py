#!/usr/bin/env python3
"""Claude Code PreToolUse hook for Anchor Development gates.

The hook blocks non-anchor writes for Tier 2 and Tier 3 tasks until the
project-local gate state confirms Intent, Design, and Planned Implementation.
It intentionally has no external dependencies.
"""

import json
import os
import sys
from pathlib import Path


DEFAULT_STATE_FILE = ".anchor-development/gates.json"
DEFAULT_ANCHOR_DIR = "docs/anchors"
DEFAULT_STATE_DIR = ".anchor-development"


def emit_deny(reason):
    print(
        json.dumps(
            {
                "hookSpecificOutput": {
                    "hookEventName": "PreToolUse",
                    "permissionDecision": "deny",
                    "permissionDecisionReason": reason,
                }
            }
        )
    )


def emit_allow():
    print(json.dumps({"suppressOutput": True}))


def load_hook_input():
    raw = sys.stdin.read()
    if not raw.strip():
        return {}
    try:
        return json.loads(raw)
    except json.JSONDecodeError:
        emit_deny("Anchor Development hook could not parse Claude Code hook input JSON.")
        sys.exit(0)


def project_root(payload):
    return Path(
        os.environ.get("CLAUDE_PROJECT_DIR")
        or payload.get("cwd")
        or os.getcwd()
    ).resolve()


def configured_path(env_name, default):
    return Path(os.environ.get(env_name, default))


def resolve_under(root, path):
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = root / candidate
    return candidate.resolve()


def target_path(payload, root):
    tool_input = payload.get("tool_input") or {}
    file_path = tool_input.get("file_path") or tool_input.get("path")
    if not file_path:
        return None
    return resolve_under(root, file_path)


def is_relative_to(path, parent):
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def read_state(path):
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        emit_deny(f"Anchor Development gate state is invalid JSON: {path}: {exc}")
        sys.exit(0)


def tier_requires_gates(state):
    tier = str(state.get("risk_tier") or state.get("tier") or "").strip().lower()
    return tier in {"2", "3", "tier 2", "tier 3", "tier2", "tier3"}


def gate_confirmed(state, key):
    gate = state.get(key)
    if not isinstance(gate, dict):
        return False
    return bool(gate.get("anchor") and gate.get("confirmed_by") and gate.get("confirmed_at"))


def missing_gates(state):
    return [key for key in ("intent", "design", "plan") if not gate_confirmed(state, key)]


def display_path(path, root):
    try:
        return str(path.relative_to(root))
    except ValueError:
        return str(path)


def main():
    payload = load_hook_input()
    root = project_root(payload)
    state_file = resolve_under(
        root,
        configured_path("ANCHOR_DEVELOPMENT_STATE_FILE", DEFAULT_STATE_FILE),
    )
    anchor_dir = resolve_under(
        root,
        configured_path("ANCHOR_DEVELOPMENT_ANCHOR_DIR", DEFAULT_ANCHOR_DIR),
    )
    state_dir = resolve_under(
        root,
        configured_path("ANCHOR_DEVELOPMENT_STATE_DIR", DEFAULT_STATE_DIR),
    )

    target = target_path(payload, root)
    if target is None:
        emit_allow()
        return

    if is_relative_to(target, anchor_dir) or is_relative_to(target, state_dir):
        emit_allow()
        return

    state = read_state(state_file)
    if state is None or not tier_requires_gates(state):
        emit_allow()
        return

    missing = missing_gates(state)
    if missing:
        emit_deny(
            "Anchor Development gate blocked this non-anchor write. "
            f"Missing confirmed Tier 2/3 gates: {', '.join(missing)}. "
            f"Backfill and confirm them in {display_path(state_file, root)} before continuing."
        )
        return

    emit_allow()


if __name__ == "__main__":
    main()
