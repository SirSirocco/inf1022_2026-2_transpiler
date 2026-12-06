import os
import pytest
import subprocess
import sys
from constants import *


def example_names() -> list[str]:
    return [path.stem for path in SOURCES]


def read_expected(path: Path) -> str:
    # Most kit files store newlines as the two characters "\" and "n".
    return path.read_bytes().decode("unicode_escape")


@pytest.mark.parametrize("name", example_names())
def test_example_output(name: str) -> None:
    """Run one generated example and compare its output with the kit.

    ``name`` selects the Python file already written in the generated
    directory and the matching ``.esperado.txt``. Most of those files store
    a newline as the two characters ``\\`` and ``n``, so the expected text
    is decoded before the comparison.

    The program runs with the kit directory on ``PYTHONPATH``, which is how
    ``from runtime.servicos import *`` finds the provided services. The
    process must exit successfully, and its stdout must equal that text.
    """
    generated = GENERATED / f"{name}{PYTHON_SUFFIX}"
    expected_path = EXPECTED / f"{name}{EXPECTED_SUFFIX}"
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
