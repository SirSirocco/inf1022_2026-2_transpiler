class Context:
    """Indentation level of the code being generated."""

    def __init__(self):
        self.__level = 0

    def level(self) -> int:
        return self.__level

    def enter(self) -> None:
        self.__level += 1

    def leave(self) -> None:
        self.__level -= 1

    def __indentation(self) -> str:
        return "\t" * self.__level

    def statement(self, code: str) -> str:
        return f"{self.__indentation()}{code}"
