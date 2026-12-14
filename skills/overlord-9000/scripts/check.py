"""Overlord 9000 checks. Only run trusted commands on disposable inputs."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import time


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def snapshot():
    def git(*args):
        return subprocess.check_output(["git", *args])

    require(not git("rev-parse", "--show-prefix").strip(), "Run at the repository root")
    state = hashlib.sha256(git("ls-files", "--stage", "-z"))
    paths = git("ls-files", "-co", "--exclude-standard", "-z").split(b"\0")
    for raw in sorted(set(paths) - {b""}):
        path = Path(os.fsdecode(raw))
        state.update(raw + b"\0")
        try:
            mode = path.lstat().st_mode
        except FileNotFoundError:
            state.update(b"deleted\0")
            continue
        state.update(str(mode).encode() + b"\0")
        if stat.S_ISLNK(mode):
            state.update(os.readlink(raw) + b"\0")
        elif stat.S_ISREG(mode):
            content = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(1048576), b""):
                    content.update(chunk)
            state.update(content.digest())
        else:
            raise ValueError(f"Unsupported input (directory, submodule or device): {path}")
    return {"head": git("rev-parse", "HEAD").decode().strip(), "inputs": state.hexdigest()}


def plan(data):
    require(isinstance(data, dict) and len(data) >= 2, "Supply at least two workers")
    claims = {}
    for worker, paths in data.items():
        require(worker.strip() and isinstance(paths, list) and paths, "Invalid worker")
        for name in paths:
            require(isinstance(name, str) and name.strip(), "Empty path")
            path = Path(name)
            require(not path.is_absolute() and ".." not in path.parts
                    and not set("*?[]").intersection(name), "Use relative literal paths")
            path = path.resolve().relative_to(Path.cwd())
            path = Path(str(path).casefold())
            for other, owner in claims.items():
                if worker != owner and (path.is_relative_to(other) or other.is_relative_to(path)):
                    raise ValueError(f"Overlap between {owner} and {worker} at {path}")
            claims[path] = worker


def save(path, data):
    with path.open("x") as stream:
        json.dump(data, stream, indent=2)


def run(command, timeout):
    return subprocess.run(command, timeout=timeout, stdout=subprocess.PIPE,
                          stderr=subprocess.STDOUT, text=True, errors="replace")


def stress(args, command):
    require(any("{seed}" in word for word in command), "Missing {seed}")
    if args.replay:
        seeds = json.loads(args.replay.read_text())["failures"]
    else:
        require(1 <= args.count <= 10000, "Choose 1 to 10000 runs")
        seeds = list(range(1, args.count + 1))
    require(isinstance(seeds, list) and 0 < len(seeds) <= 10000
            and all(type(n) is int and 1 <= n <= 10000 for n in seeds), "Invalid or empty seed list")
    failed, timeouts, unstarted = [], [], []
    deadline = time.monotonic() + args.budget if args.budget else None
    for index, seed in enumerate(seeds):
        timeout = args.timeout
        if deadline is not None:
            timeout = min(timeout, deadline - time.monotonic())
            if timeout <= 0:
                unstarted = seeds[index:]
                break
        try:
            result = run([word.replace("{seed}", str(seed)) for word in command], timeout)
            if result.returncode:
                failed.append(seed)
                print(f"Seed {seed} failed ({result.returncode})", result.stdout[-500:])
        except subprocess.TimeoutExpired:
            timeouts.append(seed)
    report = {"runs": len(seeds) - len(unstarted), "failures": failed, "timeouts": timeouts}
    if deadline is not None:
        report["unstarted"] = unstarted
    save(args.file, report)
    require(not (timeouts or failed or unstarted),
            f"{len(failed)} failures, {len(timeouts)} timeouts, {len(unstarted)} unstarted")


def main(argv):
    parser = argparse.ArgumentParser(description="Use [options] -- command arg ...")
    parser.add_argument("mode", choices="plan stress red green record verify".split())
    parser.add_argument("file", type=Path)
    parser.add_argument("--test", type=Path)
    parser.add_argument("--expect")
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--budget", type=int, metavar="SECONDS",
                        help="Total time available for a stress batch, including replay")
    source = parser.add_mutually_exclusive_group()
    source.add_argument("--count", type=int, default=10)
    source.add_argument("--replay", type=Path)
    split = argv.index("--") if "--" in argv else len(argv)
    args = parser.parse_args(argv[:split])
    command = argv[split + 1:]
    mode = args.mode
    if args.budget is not None:
        require(mode == "stress" and args.budget > 0, "--budget needs positive seconds in stress mode")
    if mode in ("plan", "verify"):
        require(not command, "No command expected")
        data = json.loads(args.file.read_text())
        if mode == "plan":
            plan(data)
        else:
            require(data["mode"] == "record" and data["state"] == snapshot(), "Stale receipt")
        return
    require(command and args.timeout > 0, "Supply a command and a positive timeout")
    if mode != "green":
        require(not args.file.exists(), "Choose a fresh output path")
    if mode == "stress":
        stress(args, command)
        return
    require(args.expect and args.expect.strip(), "Specify a meaningful --expect marker")
    if mode == "record":
        before = snapshot()
        require(not args.file.resolve().is_relative_to(Path.cwd()), "Store receipt outside checkout")
    else:
        require(args.test and args.test.is_file(), "Supply --test")
        before = digest(args.test.read_bytes())
    identity = digest(json.dumps(command).encode())
    if mode == "green":
        red = json.loads(args.file.read_text())
        require(red["mode"] == "red" and red["state"] == before and red["command"] == identity,
                "Test or command differs from red run")
    result = run(command, args.timeout)
    print(result.stdout[-2000:])
    require(args.expect in result.stdout, "Expected marker missing")
    if mode == "red":
        require(0 < result.returncode < 126, "Expected a failing assertion")
    else:
        require(result.returncode == 0, "Command failed")
    after = snapshot() if mode == "record" else digest(args.test.read_bytes())
    require(before == after, "Inputs changed during the check")
    if mode != "green":
        save(args.file, {"mode": mode, "command": identity, "state": before})


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except (ValueError, KeyError, TypeError, OSError, subprocess.SubprocessError) as error:
        sys.exit(f"FAIL: {error}")
    print("PASS")
