from src.utils import Logger


class LoggerParser(Logger):
    def err_syntax(
        self, line: int, value: object, type: str, expected: list[str]
    ) -> str:
        message = f"[Syntactic error] Syntax error at line {line}. Unexpected token '{value}' of type '{type}'. Expected one of: {expected}."
        self.print_error(message)
        return message

    def err_unexpected_end_of_file(self, line: int) -> str:
        message = f"[Syntactic error] Unexpected end of file (EOF) at line {line}."
        self.print_error(message)
        return message
