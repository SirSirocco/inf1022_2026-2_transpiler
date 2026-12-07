import sys
from constants import *
from utils import transpile_directory


def transpile_examples() -> int:
    failed = transpile_directory(SOURCES, KIT_GENERATED)
    failed += transpile_directory(SCRIPT_SOURCES, SCRIPTS_GENERATED)

    if failed:
        message = FAILED.format(names=", ".join(failed))
        print(message, file=sys.stderr)
        return FAILURE

    return SUCCESS


if __name__ == "__main__":
    sys.exit(transpile_examples())
