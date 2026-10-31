#!/usr/bin/env python3
"""Run Cava's compiler and classfile regression gate."""

import argparse
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
CASES = {
    "HelloWorld": "Hello world, Zava 64-Bit VM\n",
    "Calendar": "",
    "Base62": "hZstUHahJ \n1930943033930040 \n1054566027251247130162\n",
    "MonitorSmoke": "monitor ok\n",
    "Pyramid": (
        "Pyramid pattern of star in Java : \n"
        "     * \n    * * \n   * * * \n  * * * * \n * * * * * \n"
        "Pyramid of numbers in Java : \n"
        "     0 \n    0 1 \n   0 1 2 \n  0 1 2 3 \n 0 1 2 3 4 \n"
    ),
    "SynchronizedMethodSmoke": "synchronized methods ok\n",
    "ThreadParallelSmoke": "parallel execution ok\n",
    "ThreadStartSmoke": "thread start ok\n",
    "ThreadSynchronizationSmoke": "thread synchronization ok\n",
}


def run(command: list[str], *, timeout: int) -> subprocess.CompletedProcess[str]:
    print("+", " ".join(command), flush=True)
    return subprocess.run(command, cwd=ROOT, text=True, capture_output=True, timeout=timeout)


def require_success(command: list[str], *, timeout: int) -> None:
    result = run(command, timeout=timeout)
    if result.returncode:
        raise SystemExit(
            f"failed ({result.returncode}): {' '.join(command)}\n"
            f"stdout:\n{result.stdout}\nstderr:\n{result.stderr}"
        )
    print(result.stdout, end="")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--compiler", type=Path, required=True)
    args = parser.parse_args()
    compiler = args.compiler.resolve(strict=True)
    require_success([str(compiler), "test"], timeout=600)
    require_success([str(compiler), "clean"], timeout=60)
    require_success([str(compiler), "build"], timeout=600)

    executable = ROOT / "build/cava"
    for name, expected_stdout in CASES.items():
        fixture = ROOT / "examples/classes" / f"{name}.class"
        if not fixture.is_file():
            raise SystemExit(f"missing classfile fixture: {fixture}")
        result = run([str(executable), str(fixture)], timeout=20)
        if result.returncode != 0 or result.stdout != expected_stdout or result.stderr:
            raise SystemExit(
                f"{name} failed: exit={result.returncode}\n"
                f"expected stdout: {expected_stdout!r}\nactual stdout: {result.stdout!r}\n"
                f"stderr: {result.stderr!r}"
            )
        print(f"PASS {name}")
    print(f"Cava release gate passed: {len(CASES)} classfiles")


if __name__ == "__main__":
    main()
