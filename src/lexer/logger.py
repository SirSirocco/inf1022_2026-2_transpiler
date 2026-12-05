from src.utils import Logger


class LoggerLexer(Logger):
    def err_illegal_character(self, character: str, line: int, column: int) -> str:
        message = f"[Lexic error] Illegal character '{character}' at line {line}, column {column}."
        self.print_error(message)
        return message

    def err_unable_to_parse_string(self, line: int, column: int) -> str:
        message = (
            f"[Lexic error] Unable to parse string at line {line}, column {column}."
        )
        self.print_error(message)
        return message
