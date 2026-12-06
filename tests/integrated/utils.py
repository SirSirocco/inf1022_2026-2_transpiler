import os
import subprocess
import sys
from pathlib import Path
from constants import *


def assert_output(generated: Path, expected_path: Path) -> None:
    expected = read_expected(expected_path)
    environment = os.environ.copy()
    environment["PYTHONPATH"] = str(KIT)

    completed = subprocess.run(
        [sys.executable, str(generated)],
        cwd=ROOT,
        env=environment,
        capture_output=True,
        text=True,
    )

    assert completed.returncode == SUCCESS, completed.stderr
    assert completed.stdout == expected


def read_expected(path: Path) -> str:
    # Expected files store newlines as the two characters "\" and "n".
    return path.read_bytes().decode("unicode_escape")


def transpile_source(source: Path, output: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TRANSPILE), str(source), "-o", str(output)],
        cwd=ROOT,
    )


def transpile_directory(sources: list[Path], output: Path) -> list[str]:
    output.mkdir(exist_ok=True)
    failed = []

    for source in sources:
        completed = transpile_source(source, output)
        if completed.returncode != SUCCESS:
            failed.append(source.name)

    return failed
