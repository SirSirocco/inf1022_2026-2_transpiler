import pytest
from src.lexer import LexicalError, lexer
from src.lexer.logger import LoggerLexer

logger = LoggerLexer()


def err_token(character: str, line: int, column: int) -> str:
    return f"{logger.err_unable_to_parse_token(character, line, column)}\n"


def err_str(line: int, column: int) -> str:
    return f"{logger.err_unable_to_parse_string(line, column)}\n"


def tokens(source: str) -> list[tuple[str, object]]:
    lexer.lineno = 1
    lexer.input(source)
    return [(token.type, token.value) for token in lexer]


def tokens_until_error(source: str) -> list[tuple[str, object]]:
    lexer.lineno = 1
    lexer.input(source)
    produced = []
    with pytest.raises(LexicalError):
        for token in lexer:
            produced.append((token.type, token.value))
    return produced


def token_lines(source: str) -> list[tuple[str, object, int]]:
    lexer.lineno = 1
    lexer.input(source)
    return [(token.type, token.value, token.lineno) for token in lexer]


def token_value(source: str):
    return tokens(source)[0][1]


def test_COLUMN_is_recorded_on_each_token():
    lexer.lineno = 1
    lexer.input("1\n  +")
    produced = [(token.type, token.value, token.lexcolumn) for token in lexer]
    assert produced == [("NUM", 1, 1), ("PLUS", "+", 3)]


def test_COMMENT_is_ignored_until_end_of_line():
    assert tokens("1 # rest\n2") == [("NUM", 1), ("NUM", 2)]


def test_ERROR_raises_on_an_illegal_character(capsys):
    expected = err_token(".", 1, 3)
    capsys.readouterr()
    assert tokens_until_error("1 . 2") == [("NUM", 1)]
    assert capsys.readouterr().err == expected


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("_Az1_", [("ID", "_Az1_")]),
        ("Az1_", [("ID", "Az1_")]),
        ("az1_", [("ID", "az1_")]),
        ("1Az1_", [("NUM", 1), ("ID", "Az1_")]),
    ],
)
def test_IDENTIFIERS_start_with_a_letter_or_an_underscore(source, expected):
    assert tokens(source) == expected


@pytest.mark.parametrize("separator", [" ", "\t"])
def test_IGNORE_space_and_tab_are_ignored(separator):
    assert tokens(f"4{separator}2") == [("NUM", 4), ("NUM", 2)]


def test_NEWLINE_counts_each_line():
    assert token_lines("1\n2\n\n\n3") == [
        ("NUM", 1, 1),
        ("NUM", 2, 2),
        ("NUM", 3, 5),
    ]


@pytest.mark.parametrize("source", ["4.2", "2.5"])
def test_NUMBERS_decimal_token_value_is_a_float(source):
    assert type(token_value(source)) is float


@pytest.mark.parametrize("source", ["42", "4", "2"])
def test_NUMBERS_integer_token_value_is_an_int(source):
    assert type(token_value(source)) is int


@pytest.mark.parametrize(
    ("source", "expected", "error"),
    [
        ("42", [("NUM", 42)], ""),
        ("4  \n\n 2", [("NUM", 4), ("NUM", 2)], ""),
        ("4.2", [("NUM", 4.2)], ""),
    ],
)
def test_NUMBERS_match_an_integer_or_a_decimal(source, expected, error, capsys):
    assert tokens(source) == expected
    assert capsys.readouterr().err == error  # captures stderr


@pytest.mark.parametrize(
    ("source", "produced", "error"),
    [
        ("4. 2", [("NUM", 4)], err_token(".", 1, 2)),
        ("4 .2", [("NUM", 4)], err_token(".", 1, 3)),
        ("1\n.", [("NUM", 1)], err_token(".", 2, 1)),
    ],
)
def test_NUMBERS_reject_a_lone_dot(source, produced, error, capsys):
    assert tokens_until_error(source) == produced
    assert capsys.readouterr().err == error


@pytest.mark.parametrize(
    "word",
    [
        "imprimir",
        "Inicio",
        "fim",
        "var",
        "Verdadeiro",
        "falso",
        "Servico",
        "se",
        "Entao",
        "senao",
        "repita",
        "vezes",
        "paralelo",
    ],
)
def test_RESERVED_WORDS_are_case_sensitive(word):
    assert tokens(word) == [("ID", word)]


@pytest.mark.parametrize(
    ("word", "token_type"),
    [
        ("IMPRIMIR", "PRINT"),
        ("INICIO", "BEGIN"),
        ("FIM", "END"),
        ("VAR", "VAR"),
        ("VERDADEIRO", "TRUE"),
        ("FALSO", "FALSE"),
        ("SERVICO", "SERVICE"),
        ("SE", "IF"),
        ("ENTAO", "THEN"),
        ("SENAO", "ELSE"),
        ("REPITA", "REPEAT"),
        ("VEZES", "TIMES"),
        ("PARALELO", "PARALLEL"),
    ],
)
def test_RESERVED_WORDS_token_value_equals_word(word, token_type):
    assert tokens(word) == [(token_type, word)]


@pytest.mark.parametrize(
    ("source", "expected", "error"),
    [
        ('"oi"', [("STR", "oi")], ""),
    ],
)
def test_STRINGS_must_be_between_double_quotes(source, expected, error, capsys):
    assert tokens(source) == expected
    assert capsys.readouterr().err == error


@pytest.mark.parametrize(
    ("source", "produced", "error"),
    [
        ("'oi'", [], err_token("'", 1, 1)),
        ('"oi', [], err_str(1, 1)),
        ('oi"', [("ID", "oi")], err_str(1, 3)),
        ("\"oi'", [], err_str(1, 1)),
        ("'oi\"", [], err_token("'", 1, 1)),
        ('1\n"', [("NUM", 1)], err_str(2, 1)),
    ],
)
def test_STRINGS_reject_a_bad_quote(source, produced, error, capsys):
    assert tokens_until_error(source) == produced
    assert capsys.readouterr().err == error


@pytest.mark.parametrize(
    ("source", "value"),
    [
        ('"oi"', "oi"),
        ('"a b"', "a b"),
        ('""', ""),
    ],
)
def test_STRINGS_value_drops_the_quotes(source, value):
    assert tokens(source) == [("STR", value)]


@pytest.mark.parametrize(
    ("source", "expected"),
    [
        ("=", [("ASSIGN", "=")]),
        ("->", [("RETURN", "->")]),
        ("(", [("LPAREN", "(")]),
        (")", [("RPAREN", ")")]),
        ("==", [("EQUAL", "==")]),
        ("!=", [("NOTEQUAL", "!=")]),
        ("<", [("LESS", "<")]),
        ("<=", [("LESSEQUAL", "<=")]),
        (">", [("GREATER", ">")]),
        (">=", [("GREATEREQUAL", ">=")]),
        ("+", [("PLUS", "+")]),
        ("-", [("MINUS", "-")]),
        ("*", [("MULTIPLY", "*")]),
        ("/", [("DIVIDE", "/")]),
        (",", [("COMMA", ",")]),
    ],
)
def test_SYMBOLS_identify_their_pattern(source, expected):
    assert tokens(source) == expected
