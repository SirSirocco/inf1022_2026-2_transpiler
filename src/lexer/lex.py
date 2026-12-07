import ply.lex as lex
from src.lexer.column import find_column, with_lexcolumn
from src.lexer.error import LexicalError
from src.lexer.logger import LoggerLexer

logger_lex = LoggerLexer()

# Reserved words
reserved = {
    "IMPRIMIR": "PRINT",
    "INICIO": "BEGIN",
    "FIM": "END",
    "VAR": "VAR",
    "VERDADEIRO": "TRUE",
    "FALSO": "FALSE",
    "SERVICO": "SERVICE",
    "SE": "IF",
    "ENTAO": "THEN",
    "SENAO": "ELSE",
    "REPITA": "REPEAT",
    "VEZES": "TIMES",
    "PARALELO": "PARALLEL",
}

# List of token names
tokens = [
    "NUM",
    "ID",
    "STR",
    "ASSIGN",
    "RETURN",
    "LPAREN",
    "RPAREN",
    "EQUAL",
    "NOTEQUAL",
    "LESS",
    "LESSEQUAL",
    "GREATER",
    "GREATEREQUAL",
    "PLUS",
    "MINUS",
    "MULTIPLY",
    "DIVIDE",
    "COMMA",
] + list(reserved.values())

# Regular expressions
t_ASSIGN = r"="
t_RETURN = r"->"
t_LPAREN = r"\("
t_RPAREN = r"\)"
t_EQUAL = r"=="
t_NOTEQUAL = r"!="
t_LESS = r"<"
t_LESSEQUAL = r"<="
t_GREATER = r">"
t_GREATEREQUAL = r">="
t_PLUS = r"\+"
t_MINUS = r"-"
t_MULTIPLY = r"\*"
t_DIVIDE = r"/"
t_COMMA = r","


def t_NUM(t):
    r"\d+\.\d+|\d+"
    if "." in t.value:
        t.value = float(t.value)
    else:
        t.value = int(t.value)
    return t


def t_ID(t):
    r"[a-zA-Z_][a-zA-Z_0-9]*"
    t.type = reserved.get(t.value, "ID")  # check for reserved words
    return t


def t_STR(t):
    r'"(.*?)"'
    t.value = t.value[1:-1]  # remove open and closing quotation marks
    return t


def t_newline(t):
    r"\n+"
    t.lexer.lineno += len(t.value)


t_ignore = " \t"  # ignored characters


def t_COMMENT(t):
    r"\#.*"
    pass


def t_error(t):
    line = t.lexer.lineno
    column = find_column(t.lexer.lexdata, t)

    if t.value[0] == '"':
        message = logger_lex.err_unable_to_parse_string(line, column)
    else:
        message = logger_lex.err_unable_to_parse_token(t.value[0], line, column)

    raise LexicalError(message)


lexer = lex.lex()
lexer.token = with_lexcolumn(lexer.token)
