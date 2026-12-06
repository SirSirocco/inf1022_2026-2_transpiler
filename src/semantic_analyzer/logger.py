from src.utils import Logger


class LoggerSemantic(Logger):
    def err_duplicate_parallel_output(self, identifier: str, line: int) -> str:
        message = f"[Semantic error] Parallel block assigns '{identifier}' more than once at line {line}."
        self.print_error(message)
        return message
