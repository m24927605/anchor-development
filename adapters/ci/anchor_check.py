#!/usr/bin/env python3
"""Validate Anchor Development scope for CI and local hooks.

This script intentionally avoids third-party dependencies so projects can copy
it into CI without packaging work. It validates a machine-readable anchor
manifest, verifies that changed files are covered by the anchor scope, and can
validate commit messages as navigation indexes.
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
REQUIRED_COMMIT_FIELDS = ("Anchor", "Source", "Plan-Item", "Keywords", "Gate")
AGENT_STATUSES = {"active", "blocked", "complete"}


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


def changed_files_from_staged():
    proc = subprocess.run(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMRT"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if proc.returncode != 0:
        raise ValueError(proc.stderr.strip() or "git diff --cached failed")
    return [line.strip() for line in proc.stdout.splitlines() if line.strip()]


def changed_files_from_file(path):
    return [line.strip() for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def commits_from_git(base, head):
    proc = subprocess.run(
        ["git", "log", "--format=%H%x00%B%x00END%x00", f"{base}..{head}"],
        check=False,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if proc.returncode != 0:
        raise ValueError(proc.stderr.strip() or "git log failed")

    parts = proc.stdout.split("\x00")
    commits = []
    index = 0
    while index + 2 < len(parts):
        commit_hash = parts[index].strip()
        message = parts[index + 1].strip()
        marker = parts[index + 2].strip()
        if commit_hash and marker == "END":
            commits.append((commit_hash, message))
        index += 3
    return commits


def commits_from_file(path):
    raw = path.read_text(encoding="utf-8")
    messages = [item.strip() for item in raw.split("\n---COMMIT---\n") if item.strip()]
    return [(f"file:{index}", message) for index, message in enumerate(messages, start=1)]


def parse_commit_fields(message):
    fields = {}
    for line in message.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if key in REQUIRED_COMMIT_FIELDS and value:
            fields[key] = value
    return fields


def slugify_heading(text):
    slug_chars = []
    previous_dash = False
    for char in text.strip().lower():
        if char.isalnum():
            slug_chars.append(char)
            previous_dash = False
        elif char in {" ", "-", "_"} and not previous_dash:
            slug_chars.append("-")
            previous_dash = True
    return "".join(slug_chars).strip("-")


def source_reference_exists(source):
    if "#" not in source:
        return False, "Source must include a document path and heading fragment"

    path_text, fragment = source.split("#", 1)
    path = Path(path_text)
    fragment = fragment.strip()
    if not path_text.strip() or not fragment:
        return False, "Source must include a document path and heading fragment"
    if not path.exists():
        return False, f"Source file does not exist: {path}"

    text = path.read_text(encoding="utf-8")
    html_id = f'id="{fragment}"'
    if html_id in text or f"id='{fragment}'" in text:
        return True, ""

    for line in text.splitlines():
        stripped = line.strip()
        if not stripped.startswith("#"):
            continue
        heading_text = stripped.lstrip("#").strip()
        if "{#" in heading_text and heading_text.endswith("}"):
            explicit = heading_text.rsplit("{#", 1)[1][:-1].strip()
            heading_text = heading_text.rsplit("{#", 1)[0].strip()
            if explicit == fragment:
                return True, ""
        if slugify_heading(heading_text) == fragment:
            return True, ""

    return False, f"Source heading fragment not found: {source}"


def validate_commit_messages(commits):
    errors = []
    for commit_hash, message in commits:
        fields = parse_commit_fields(message)
        missing = [field for field in REQUIRED_COMMIT_FIELDS if field not in fields]
        if missing:
            errors.append(f"{commit_hash}: missing commit fields: {', '.join(missing)}")
            continue

        keywords = [item.strip() for item in fields["Keywords"].split(",") if item.strip()]
        if len(keywords) < 3 or len(keywords) > 8:
            errors.append(f"{commit_hash}: Keywords must contain 3 to 8 comma-separated terms")

        ok, reason = source_reference_exists(fields["Source"])
        if not ok:
            errors.append(f"{commit_hash}: {reason}")

    return errors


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

    agents = manifest.get("agents", [])
    if agents and not isinstance(agents, list):
        errors.append("agents must be a list when present")
    elif isinstance(agents, list):
        seen_agent_ids = set()
        for index, agent in enumerate(agents, start=1):
            if not isinstance(agent, dict):
                errors.append(f"agents[{index}] must be an object")
                continue

            agent_id = str(agent.get("agent_id", "")).strip()
            if not agent_id:
                errors.append(f"agents[{index}] missing agent_id")
            elif agent_id in seen_agent_ids:
                errors.append(f"duplicate agent_id: {agent_id}")
            else:
                seen_agent_ids.add(agent_id)

            assignment_anchor = str(agent.get("assignment_anchor", "")).strip()
            if not assignment_anchor:
                errors.append(f"agent {agent_id or index}: missing assignment_anchor")

            agent_allowed = agent.get("allowed_files")
            if not isinstance(agent_allowed, list) or not agent_allowed:
                errors.append(f"agent {agent_id or index}: allowed_files must be a non-empty list")
            elif not all(isinstance(item, str) and item.strip() for item in agent_allowed):
                errors.append(f"agent {agent_id or index}: allowed_files entries must be non-empty strings")

            agent_blocked = agent.get("blocked_files", [])
            if agent_blocked and not isinstance(agent_blocked, list):
                errors.append(f"agent {agent_id or index}: blocked_files must be a list when present")

            agent_required_checks = agent.get("required_checks", [])
            if agent_required_checks and not isinstance(agent_required_checks, list):
                errors.append(f"agent {agent_id or index}: required_checks must be a list when present")

            status_value = str(agent.get("status", "")).strip()
            if status_value not in AGENT_STATUSES:
                errors.append(
                    f"agent {agent_id or index}: status must be one of {sorted(AGENT_STATUSES)}, got {status_value!r}"
                )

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


def find_agent(manifest, agent_id):
    agents = manifest.get("agents", [])
    if not isinstance(agents, list):
        return None
    for agent in agents:
        if isinstance(agent, dict) and str(agent.get("agent_id", "")).strip() == agent_id:
            return agent
    return None


def validate_agent_changed_files(agent, changed_files):
    allowed = agent.get("allowed_files") or []
    blocked = agent.get("blocked_files") or []
    agent_id = agent.get("agent_id")
    errors = []

    for path in changed_files:
        normalized = normalize_path(path)
        if matches_any(normalized, blocked):
            errors.append(f"agent {agent_id}: blocked file changed: {normalized}")
        elif not matches_any(normalized, allowed):
            errors.append(f"agent {agent_id}: changed file outside agent scope: {normalized}")

    return errors


def parse_args():
    parser = argparse.ArgumentParser(description="Validate Anchor Development manifest and diff scope.")
    parser.add_argument("--manifest", default=".anchor/current.json", help="Path to the active anchor manifest.")
    parser.add_argument("--base", help="Base git ref for diff validation.")
    parser.add_argument("--head", default="HEAD", help="Head git ref for diff validation.")
    parser.add_argument("--staged", action="store_true", help="Validate staged git paths for pre-commit hooks.")
    parser.add_argument("--changed-files", help="File containing newline-delimited changed paths.")
    parser.add_argument("--agent", help="Validate changed files against a specific manifest agents[].agent_id.")
    parser.add_argument("--commit-messages", help="File containing commit messages separated by ---COMMIT--- lines.")
    parser.add_argument("--validate-commits", action="store_true", help="Validate commit messages in the git range.")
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
            elif args.staged:
                changed_files = changed_files_from_staged()
            elif args.base:
                changed_files = changed_files_from_git(args.base, args.head)
            else:
                return fail("provide --base, --staged, or --changed-files, or use --manifest-only")
        except ValueError as exc:
            return fail(str(exc))
        errors.extend(validate_changed_files(manifest, changed_files))
        if args.agent:
            agent = find_agent(manifest, args.agent)
            if agent is None:
                errors.append(f"agent not found in manifest: {args.agent}")
            else:
                errors.extend(validate_agent_changed_files(agent, changed_files))
    elif args.agent:
        agent = find_agent(manifest, args.agent)
        if agent is None:
            errors.append(f"agent not found in manifest: {args.agent}")

    if args.validate_commits or args.commit_messages:
        try:
            if args.commit_messages:
                commits = commits_from_file(Path(args.commit_messages))
            elif args.base:
                commits = commits_from_git(args.base, args.head)
            else:
                return fail("provide --base or --commit-messages when using --validate-commits")
        except ValueError as exc:
            return fail(str(exc))
        errors.extend(validate_commit_messages(commits))

    if errors:
        for error in errors:
            print(f"ANCHOR_CHECK_ERROR: {error}", file=sys.stderr)
        return 1

    print(f"ANCHOR_CHECK_PASSED: {manifest.get('anchor_id')}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
