from src.utils import Logger


class LoggerSemantic(Logger):
    def err_duplicate_parallel_output(self, identifier: str, line: int) -> str:
        message = f"[Erro semântico] O bloco paralelo atribui '{identifier}' mais de uma vez na linha {line}."
        self.print_error(message)
        return message
