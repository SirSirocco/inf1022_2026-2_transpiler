from src.utils import Logger


class LoggerParser(Logger):
    __TOKEN_NAMES = {
        "NUM": "número",
        "ID": "identificador",
        "STR": "cadeia",
        "ASSIGN": "=",
        "RETURN": "->",
        "LPAREN": "(",
        "RPAREN": ")",
        "EQUAL": "==",
        "NOTEQUAL": "!=",
        "LESS": "<",
        "LESSEQUAL": "<=",
        "GREATER": ">",
        "GREATEREQUAL": ">=",
        "PLUS": "+",
        "MINUS": "-",
        "MULTIPLY": "*",
        "DIVIDE": "/",
        "COMMA": ",",
        "PRINT": "IMPRIMIR",
        "BEGIN": "INICIO",
        "END": "FIM",
        "VAR": "VAR",
        "TRUE": "VERDADEIRO",
        "FALSE": "FALSO",
        "SERVICE": "SERVICO",
        "IF": "SE",
        "THEN": "ENTAO",
        "ELSE": "SENAO",
        "REPEAT": "REPITA",
        "TIMES": "VEZES",
        "PARALLEL": "PARALELO",
    }

    def __readable(self, token_type: str) -> str:
        return self.__TOKEN_NAMES.get(token_type, token_type)

    def err_syntax(
        self, line: int, value: object, type: str, expected: list[str]
    ) -> str:
        readable_type = self.__readable(type)
        expected_names = ", ".join(f'"{self.__readable(token)}"' for token in expected)
        message = f'[Erro sintático] Erro de sintaxe na linha {line}. Token inesperado "{value}" do tipo "{readable_type}". Esperado um destes: {expected_names}.'
        self.print_error(message)
        return message

    def err_unexpected_end_of_file(self, line: int) -> str:
        message = f"[Erro sintático] Fim de arquivo inesperado na linha {line}."
        self.print_error(message)
        return message
