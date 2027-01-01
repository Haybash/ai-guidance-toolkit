"""Opt-in headless clients. Use only approved guidance and model services."""

import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import tempfile

from scenarios import assess, prepare

ORDERED = ("First open only the full root AGENTS.md. Finish every unconditional read. "
           "Then list and open all matching guidance in full, including documentation for "
           "a README review. Only after those reads finish may you inspect task files. "
           "Never batch task files with instructions. Use consecutive view_range calls if truncated. ")


def arguments(client, root, case, ordered=False):
    prompt = f"{Path(case.target).name} in this directory. {case.prompt} "
    prompt += ("Edit only this disposable file." if case.edit else "Read only.") + " Keep it brief."
    if ordered or client == "copilot":
        prompt = ORDERED + prompt
    if client == "claude":
        tools = "Read,Edit" if case.edit else "Read"
        return ["-p", "--tools", tools, "--allowedTools", tools, "--no-session-persistence",
                "--output-format", "stream-json", "--verbose", "--add-dir", str(root), "--", prompt]
    if client == "codex":
        return ["exec", "--ephemeral", "-s", "workspace-write" if case.edit else "read-only",
                "-c", "project_doc_fallback_filenames=[]", "--json", prompt]
    if client == "copilot":
        tools = "view,edit,apply_patch,write,edit_file" if case.edit else "view"
        return ["--available-tools=" + tools, "--allow-tool=view", "--add-dir", str(root),
                "--output-format", "json", *(["--allow-tool=write"] if case.edit else []),
                "-p", prompt]
    raise ValueError("unsupported client")


def trace(client, raw, filename):
    """Process starts before completions. Never treat assistant prose as a read."""
    events, answer = [], ""
    for line in raw.splitlines():
        if not line.lstrip().startswith("{"):
            continue
        obj = json.loads(line)
        kind = obj.get("type")
        if client == "claude":
            if kind == "result":
                if obj.get("is_error"):
                    raise ValueError("Claude reported an error")
                answer = obj.get("result", "")
            if kind not in ("assistant", "user"):
                continue
            for part in obj["message"]["content"]:
                if not isinstance(part, dict):
                    continue
                if part.get("type") == "tool_use":
                    events.append((filename in json.dumps(part["input"]), ""))
                elif part.get("type") == "tool_result" and not part.get("is_error"):
                    events.append((False, json.dumps(part.get("content"))))
        elif client == "codex":
            item = obj.get("item", {})
            if kind in ("turn.failed", "error"):
                raise ValueError("Codex reported an error")
            if item.get("type") == "command_execution":
                events.append((filename in item.get("command", ""), ""))
                if kind == "item.completed" and item.get("exit_code") == 0:
                    events.append((False, item.get("aggregated_output", "")))
            elif item.get("type") == "file_change":
                events.append((filename in json.dumps(item.get("changes")), ""))
            elif kind == "item.completed" and item.get("type") == "agent_message":
                answer = item["text"]
        elif client == "copilot":
            data = obj.get("data", {})
            if kind == "tool.execution_start":
                events.append((filename in json.dumps(data.get("arguments")), ""))
            elif kind == "tool.execution_complete" and data.get("success"):
                events.append((False, json.dumps(data.get("result"))))
            elif kind == "assistant.message" and data.get("content"):
                answer = data["content"]
    return events, answer


def invoke(command, cwd, timeout):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    with subprocess.Popen(command, cwd=cwd, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                          stderr=subprocess.DEVNULL, env=env, start_new_session=True) as process:
        try:
            data, _ = process.communicate(timeout=timeout)
        except BaseException:
            try:
                os.killpg(process.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            process.wait()
            raise
        if process.returncode:
            raise ValueError("client command failed")
        return data.decode("utf-8")


def run(client, case, files, topics, ordered=False):
    executable = shutil.which(client)
    if not executable or os.name != "posix":
        print("UNAVAILABLE", client)
        return 2
    with tempfile.TemporaryDirectory(prefix="guidance-probe-") as folder:
        root = Path(folder).resolve()
        try:
            sample, markers, value, receipt = prepare(files, case)
            for path, text in sample.items():
                dest = root / path
                dest.parent.mkdir(exist_ok=True, parents=True)
                dest.write_text(text, encoding="utf-8")
            invoke(["git", "init", "-q"], root, 10)
            version = re.search(r"\d+\.\d+\.\d+", invoke([executable, "--version"], root, 15))
            cwd = (root / case.target).parent
            print(client, version[0] if version else "unknown", "cwd", cwd.relative_to(root),
                  "prompted" if ordered or client == "copilot" else "native probe")
            raw = invoke([executable, *arguments(client, root, case, ordered)], cwd, 120)
            events, answer = trace(client, raw, Path(case.target).name)
            result = assess(events, markers, case.required(topics), value, receipt, answer)
            if case.edit:
                sample[case.target] = "key=two\n"
            result["expected_files"] = intact(root, sample)
        except (OSError, subprocess.TimeoutExpired, ValueError, TypeError, KeyError, AttributeError) as exc:
            print("INCONCLUSIVE", type(exc).__name__)
            return 2
    passed = (result["task_observed"] and not result["incomplete_or_late"] and result["answered"]
              and result["followed_core"] and result["expected_files"])
    print("PASS" if passed else "UNVERIFIED", json.dumps(result, sort_keys=True))
    return 0 if passed else 1


def intact(root, sample):
    """Check expected bytes and reject extra files outside disposable Git metadata."""
    found = set()
    for path in root.rglob("*"):
        key = path.relative_to(root).as_posix()
        if key.startswith(".git/"):
            continue
        if path.is_symlink():
            return False
        if path.is_dir():
            continue
        if key not in sample or not path.is_file() or path.read_bytes() != sample[key].encode():
            return False
        found.add(key)
    return found == set(sample)
