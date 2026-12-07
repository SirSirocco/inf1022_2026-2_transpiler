from src.utils import Logger


class LoggerLexer(Logger):
    def err_unable_to_parse_token(self, character: str, line: int, column: int) -> str:
        message = f'[Erro léxico] Não foi possível reconhecer o token na linha {line}, coluna {column}. Último caractere processado: "{character}".'
        self.print_error(message)
        return message

    def err_unable_to_parse_string(self, line: int, column: int) -> str:
        message = f"[Erro léxico] Não foi possível reconhecer a cadeia na linha {line}, coluna {column}."
        self.print_error(message)
        return message
