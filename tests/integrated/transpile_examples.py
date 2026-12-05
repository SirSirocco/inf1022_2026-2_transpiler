import subprocess
import sys
from pathlib import Path
from constants import *


def transpile_example(source: Path) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(TRANSPILE), str(source), "-o", str(GENERATED)],
        cwd=ROOT,
    )


def transpile_examples() -> int:
    GENERATED.mkdir(exist_ok=True)
    failed = []

    for source in SOURCES:
        completed = transpile_example(source)
        if completed.returncode != SUCCESS:
            failed.append(source.name)

    if failed:
        message = FAILED.format(names=", ".join(failed))
        print(message, file=sys.stderr)
        return FAILURE

    return SUCCESS


if __name__ == "__main__":
    sys.exit(transpile_examples())
