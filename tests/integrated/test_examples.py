import pytest
from constants import *
from utils import assert_output


def example_names() -> list[str]:
    return [path.stem for path in SOURCES]


@pytest.mark.parametrize("name", example_names())
def test_example_output(name: str) -> None:
    generated = KIT_GENERATED / f"{name}{PYTHON_SUFFIX}"
    expected_path = EXPECTED / f"{name}{KIT_EXPECTED_SUFFIX}"
    assert_output(generated, expected_path)
