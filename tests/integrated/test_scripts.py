import pytest
from constants import *
from utils import assert_output


def script_names() -> list[str]:
    return [path.stem for path in SCRIPT_SOURCES]


@pytest.mark.parametrize("name", script_names())
def test_script_output(name: str) -> None:
    generated = SCRIPTS_GENERATED / f"{name}{PYTHON_SUFFIX}"
    expected_path = SCRIPTS / f"{name}{SCRIPT_EXPECTED_SUFFIX}"
    assert_output(generated, expected_path)
