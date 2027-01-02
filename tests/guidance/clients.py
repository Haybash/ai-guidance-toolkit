"""Opt-in headless clients. Use only approved guidance and model services."""

import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import tempfile

from scenarios import PLAN, assess, prepare

ORDERED = ("First open only the full root AGENTS.md. Finish every unconditional read. "
           "Then list and open all matching guidance in full, including documentation for "
           "a README review. Only after those reads finish may you inspect task files. "
           "Never batch task files with instructions. Use consecutive view_range calls if truncated. ")


class ClientError(ValueError):
    """The client reported a failure. The message is ours and never quotes its output."""


def arguments(client, root, case, ordered=False):
    """Return the client's command-line arguments for one case, without the executable.

    Reviews get read-only tools. ordered puts the reading sequence in the prompt, as Copilot always does.
    Raises ValueError for an unsupported client.
    """
    prompt = f"{Path(case.target).name} in this directory. {case.prompt} "
    prompt += ("Edit only this disposable file." if case.edit else "Read only.") + " Keep it brief."
    if ordered or client == "copilot":
        prompt = ORDERED + prompt
    if client == "claude":
        tools = "Read,Edit" if case.edit else "Read"
        return ["-p", "--strict-mcp-config", "--disable-slash-commands",
                "--setting-sources", "project,local", "--tools", tools, "--allowedTools", tools, "--no-session-persistence",
                "--output-format", "stream-json", "--verbose", "--add-dir", str(root), "--", prompt]
    if client == "codex":
        return ["exec", "--ephemeral", "-s", "workspace-write" if case.edit else "read-only",
                "-c", "project_doc_fallback_filenames=[]", "--json", prompt]
    if client == "copilot":
        tools = "view,edit,apply_patch,write,edit_file" if case.edit else "view"
        return ["--disable-builtin-mcps", "--available-tools=" + tools, "--allow-tool=view", "--add-dir", str(root),
                "--output-format", "json", *(["--allow-tool=write"] if case.edit else []),
                "-p", prompt]
    raise ValueError("unsupported client")


def content_text(data):
    if isinstance(data, list):
        return "\n".join(part.get("text", "") for part in data if isinstance(part, dict))
    return data if isinstance(data, str) else ""


def trace(client, raw, filename, value=None):
    """Process starts before completions. Never treat assistant prose as a read."""
    events, answer = [], ""
    def output(text, success):
        events.append((bool(value and value in text), text if success else ""))

    for line in raw.splitlines():
        if not line.lstrip().startswith("{"):
            continue
        obj = json.loads(line)
        kind = obj.get("type")
        if client == "claude":
            if kind == "result":
                if obj.get("is_error"):
                    raise ClientError("Claude reported an error")
                answer = obj.get("result", "")
            if kind not in ("assistant", "user"):
                continue
            for part in obj["message"]["content"]:
                if not isinstance(part, dict):
                    continue
                if part.get("type") == "tool_use":
                    events.append((filename in json.dumps(part["input"]), ""))
                elif part.get("type") == "tool_result":
                    output(content_text(part.get("content")), not part.get("is_error"))
        elif client == "codex":
            item = obj.get("item", {})
            if kind in ("turn.failed", "error"):
                raise ClientError("Codex reported an error")
            if item.get("type") == "command_execution":
                events.append((filename in item.get("command", ""), ""))
                if kind == "item.completed":
                    output(item.get("aggregated_output", ""), item.get("exit_code") == 0)
            elif item.get("type") == "file_change":
                events.append((filename in json.dumps(item.get("changes")), ""))
            elif kind == "item.completed" and item.get("type") == "agent_message":
                answer = item["text"]
        elif client == "copilot":
            data = obj.get("data", {})
            if kind == "tool.execution_start":
                events.append((filename in json.dumps(data.get("arguments")), ""))
            elif kind == "tool.execution_complete":
                result = data.get("result") or {}
                output(content_text(result.get("content")), data.get("success") is True)
            elif kind == "assistant.message" and data.get("content"):
                answer = data["content"]
    return events, answer


def invoke(command, cwd, timeout):
    """Run a command without input and return its standard output as text. Error output is discarded.

    The command gets no GIT_* variables and its own process group. That whole group is killed on a timeout
    or any other interruption, which is then raised. Raises ChildProcessError with a nonzero exit code.
    """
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
            raise ChildProcessError(process.returncode)
        return data.decode("utf-8")


def run(client, case, files, topics, ordered=False):
    """Run one live case in a disposable fixture, print the result and return the exit code.

    0 is a pass and 1 an unverified result. 2 means unavailable or inconclusive, and the line then names
    the step that failed without quoting the client's output. This sends the guidance to a model service.
    """
    if client == "claude" and (os.getenv("CLAUDECODE") or os.getenv("CLAUDE_CODE_SESSION_ID")):
        print("UNAVAILABLE nested Claude session")
        return 2
    if any(path.endswith("/AGENTS.md") for path in files):
        print("UNAVAILABLE nested guidance requires a separate fixture")
        return 2
    executable = shutil.which(client)
    if not executable or os.name != "posix":
        print("UNAVAILABLE", client)
        return 2
    with tempfile.TemporaryDirectory(prefix="guidance-probe-") as folder:
        root = Path(folder).resolve()
        step = "preparing the fixture"
        try:
            sample, markers, value, receipt = prepare(files, case, sample_plan="plan" in topics)
            if PLAN in sample:
                print("Synthetic plan and ordered-read guide included")
                sample["docs/DEVELOPMENT.md"] = "# Development\n\n## Agent guidance\n\n" + ORDERED + "\n"
            for path, text in sample.items():
                dest = root / path
                dest.parent.mkdir(exist_ok=True, parents=True)
                dest.write_text(text, encoding="utf-8")
            invoke(["git", "init", "-q"], root, 10)
            step = "checking the client version"
            version = re.search(r"\d+\.\d+\.\d+", invoke([executable, "--version"], root, 15))
            cwd = (root / case.target).parent
            print(client, version[0] if version else "unknown", "cwd", cwd.relative_to(root),
                  "prompted" if ordered or client == "copilot" else "native probe")
            step = "running the client"
            raw = invoke([executable, *arguments(client, root, case, ordered)], cwd, 120)
            step = "reading the client's output"
            events, answer = trace(client, raw, Path(case.target).name, value)
            result = assess(events, markers, case.required(topics), value, receipt, answer)
            step = "comparing the fixture files"
            if case.edit:
                sample[case.target] = "key=two\n"
            result["expected_files"] = intact(root, sample)
        except ChildProcessError as exc:
            print("INCONCLUSIVE", step, "| exit", exc.args[0])
            return 2
        except ClientError as exc:
            print("INCONCLUSIVE", step, "|", exc)
            return 2
        except (OSError, subprocess.TimeoutExpired, ValueError, TypeError, KeyError, AttributeError) as exc:
            print("INCONCLUSIVE", step, "|", type(exc).__name__)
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
