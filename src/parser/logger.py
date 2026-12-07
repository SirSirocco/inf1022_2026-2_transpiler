from src.utils import Logger


class LoggerParser(Logger):
    def err_syntax(
        self, line: int, value: object, type: str, expected: list[str]
    ) -> str:
        message = f"[Erro sintático] Erro de sintaxe na linha {line}. Token inesperado '{value}' do tipo '{type}'. Esperado um destes: {expected}."
        self.print_error(message)
        return message

    def err_unexpected_end_of_file(self, line: int) -> str:
        message = f"[Erro sintático] Fim de arquivo inesperado na linha {line}."
        self.print_error(message)
        return message
