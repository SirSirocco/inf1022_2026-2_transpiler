import sys


class Logger:
    def print_error(self, message: str) -> None:
        print(message, file=sys.stderr)
