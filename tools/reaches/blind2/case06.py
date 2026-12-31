import os
import subprocess
import sys

FROZEN_ENVS = {"prod-eu"}


def preflight(env):
    if env in FROZEN_ENVS:
        sys.exit(f"deploy freeze active for {env}")
    print(f"{env}: preflight passed")


def rollout(env):
    preflight(env)
    with open("releases.log", "a") as fh:
        fh.write(f"released api@1.8.2 to {env}\n")


def run_stage(env):
    cmd = [sys.executable, os.path.abspath(__file__), "--stage", env]
    proc = subprocess.run(cmd, capture_output=True, text=True, timeout=4)
    for line in proc.stdout.splitlines():
        print(f"  [{env}] {line}")
    for line in proc.stderr.splitlines():
        print(f"  [{env}] {line}", file=sys.stderr)
    return {"env": env, "code": proc.returncode}


def main():
    if sys.argv[1] == "--stage":
        rollout(sys.argv[2])
        return
    env = "staging" if sys.argv[1] == "ok" else "prod-eu"
    summary = run_stage(env)
    print("stage finished: {env} (status {code})".format(**summary))
    print("DONE")


if __name__ == "__main__":
    main()
