import pytest
import re
from src.lexer import lexer
from src.parser import parser
from src.semantic_analyzer import semantic_analyzer
from src.semantic_analyzer.error import SemanticError
from src.semantic_analyzer.node import NodeSemParallel, NodeSemService


def parse_program(commands: str):
    lexer.lineno = 1
    tree = parser.parse(f"INICIO\n{commands}\nFIM\n", lexer=lexer)
    return tree


def test_LINE_is_kept_from_the_syntax_tree():
    tree = parse_program("IMPRIMIR\n1")
    analyzed = semantic_analyzer.analyze(tree)
    printed = analyzed.children()[0]
    number = printed.children()[0]
    assert analyzed.lineno == 1
    assert printed.lineno == 2
    assert number.lineno == 3


def test_PARALLEL_duplicate_output_is_an_error(capsys):
    tree = parse_program(
        "PARALELO\nSERVICO f(1) -> resultado\nSERVICO g(2) -> resultado\nFIM"
    )
    with pytest.raises(SemanticError):
        semantic_analyzer.analyze(tree)
    assert re.search(r"\[Erro semântico\]", capsys.readouterr().err)
