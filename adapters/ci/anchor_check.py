#!/usr/bin/env python3
"""Validate Anchor Development scope for CI and local hooks.

This script intentionally avoids third-party dependencies so projects can copy
it into CI without packaging work. It validates a machine-readable anchor
manifest and verifies that changed files are covered by the anchor scope.
"""

import argparse
import fnmatch
import json
import subprocess
import sys
from pathlib import Path


REQUIRED_FIELDS = (
    "anchor_id",
    "status",
    "risk_tier",
    "intent_anchor",
    "design_anchor",
    "plan_anchor",
    "confirmed_gates",
    "allowed_files",
)

ACTIVE_STATUSES = {"active", "preflight_passed", "editing", "diff_validated", "tests_validated"}
REQUIRED_GATES = ("intent", "design", "plan")


def fail(message):
    print(f"ANCHOR_CHECK_FAILED: {message}", file=sys.stderr)
    return 1


def load_manifest(path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"manifest not found: {path}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"manifest is invalid JSON: {path}: {exc}")


def normalize_path(path):
    normalized = Path(path).as_posix()
    while normalized.startswith("./"):
        normalized = normalized[2:]
    return normalized


def pattern_matches(path, pattern):
    path = normalize_path(path)
    pattern = normalize_path(pattern)
    if pattern.endswith("/**"):
        prefix = pattern[:-3]
        return path == prefix or path.startswith(prefix + "/")
    return fnmatch.fnmatchcase(path, pattern)


def matches_any(path, patterns):
    return any(pattern_matches(path, pattern) for pattern in patterns)


def changed_files_from_git(base, head):
    proc = subprocess.run(
        ["git", "diff", "--name-only", f"{base}...{head}"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if proc.returncode != 0:
        raise ValueError(proc.stderr.strip() or "git diff failed")
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def changed_files_from_file(path):
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def validate_manifest(manifest):
    errors = []

    for field in REQUIRED_FIELDS:
        if field not in manifest:
            errors.append(f"missing required field: {field}")

    status = str(manifest.get("status", "")).strip()
    if status not in ACTIVE_STATUSES:
        errors.append(f"status must be one of {sorted(ACTIVE_STATUSES)}, got {status!r}")

    allowed_files = manifest.get("allowed_files")
    if not isinstance(allowed_files, list) or not allowed_files:
        errors.append("allowed_files must be a non-empty list")
    elif not all(isinstance(item, str) and item.strip() for item in allowed_files):
        errors.append("allowed_files entries must be non-empty strings")

    blocked_files = manifest.get("blocked_files", [])
    if blocked_files and not isinstance(blocked_files, list):
        errors.append("blocked_files must be a list when present")

    confirmed_gates = manifest.get("confirmed_gates", {})
    if not isinstance(confirmed_gates, dict):
        errors.append("confirmed_gates must be an object")
    else:
        missing = [gate for gate in REQUIRED_GATES if confirmed_gates.get(gate) is not True]
        if missing:
            errors.append(f"unconfirmed gates: {', '.join(missing)}")

    required_checks = manifest.get("required_checks", [])
    evidence = manifest.get("validation_evidence", [])
    waivers = manifest.get("waivers", [])
    if required_checks and not isinstance(required_checks, list):
        errors.append("required_checks must be a list when present")
    if evidence and not isinstance(evidence, list):
        errors.append("validation_evidence must be a list when present")
    if waivers and not isinstance(waivers, list):
        errors.append("waivers must be a list when present")

    evidence_names = {
        item.get("check")
        for item in evidence
        if isinstance(item, dict) and item.get("status") in {"passed", "waived"}
    }
    waived_names = {
        item.get("check")
        for item in waivers
        if isinstance(item, dict) and item.get("approved_by") and item.get("reason")
    }
    for check in required_checks if isinstance(required_checks, list) else []:
        if check not in evidence_names and check not in waived_names:
            errors.append(f"required check lacks evidence or waiver: {check}")

    return errors


def validate_changed_files(manifest, changed_files):
    allowed = manifest.get("allowed_files") or []
    blocked = manifest.get("blocked_files") or []
    errors = []

    for path in changed_files:
        normalized = normalize_path(path)
        if matches_any(normalized, blocked):
            errors.append(f"blocked file changed: {normalized}")
        elif not matches_any(normalized, allowed):
            errors.append(f"changed file outside anchor scope: {normalized}")

    return errors


def parse_args():
    parser = argparse.ArgumentParser(description="Validate Anchor Development manifest and diff scope.")
    parser.add_argument("--manifest", default=".anchor/current.json", help="Path to the active anchor manifest.")
    parser.add_argument("--base", help="Base git ref for diff validation.")
    parser.add_argument("--head", default="HEAD", help="Head git ref for diff validation.")
    parser.add_argument("--changed-files", help="File containing newline-delimited changed paths.")
    parser.add_argument("--manifest-only", action="store_true", help="Validate only the manifest.")
    return parser.parse_args()


def main():
    args = parse_args()
    manifest_path = Path(args.manifest)

    try:
        manifest = load_manifest(manifest_path)
    except ValueError as exc:
        return fail(str(exc))

    errors = validate_manifest(manifest)

    if not args.manifest_only:
        try:
            if args.changed_files:
                changed_files = changed_files_from_file(Path(args.changed_files))
            elif args.base:
                changed_files = changed_files_from_git(args.base, args.head)
            else:
                return fail("provide --base or --changed-files, or use --manifest-only")
        except ValueError as exc:
            return fail(str(exc))
        errors.extend(validate_changed_files(manifest, changed_files))

    if errors:
        for error in errors:
            print(f"ANCHOR_CHECK_ERROR: {error}", file=sys.stderr)
        return 1

    print(f"ANCHOR_CHECK_PASSED: {manifest.get('anchor_id')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
