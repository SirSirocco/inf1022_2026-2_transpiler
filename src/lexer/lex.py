import ply.lex as lex
from src.utils import print_error

reserved = {
    "IMPRIMIR": "PRINT",
    "INICIO": "BEGIN",
    "FIM": "END",
    "VAR": "VAR",
    "VERDADEIRO": "TRUE",
    "FALSO": "FALSE",
}

tokens = [
    "NUM",
    "ID",
    "STR",
    "ASSIGN",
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
] + list(reserved.values())

t_ASSIGN = r"="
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
    print_error(f"Illegal character '{t.value[0]}'.")
    t.lexer.skip(1)


lexer = lex.lex()
