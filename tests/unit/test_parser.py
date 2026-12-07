import pytest
import re
from src.lexer import lexer
from src.parser import parser
from src.parser.node import *


@pytest.fixture(autouse=True)
def before_each():
    lexer.lineno = 1


def parse_program(commands: str) -> NodeSynProgram:
    tree = parser.parse(f"INICIO\n{commands}\nFIM\n", lexer=lexer)
    assert isinstance(tree, NodeSynProgram)
    return tree


def parse_commands(commands: str) -> tuple[object, ...]:
    return parse_program(commands).children()


def parse_parallel_command(parallel_block: str) -> NodeSynParallel:
    produced = parse_commands(parallel_block)
    assert len(produced) == 1
    parallel = produced[0]
    assert isinstance(parallel, NodeSynParallel)
    return parallel


def parse_printed_expression(expression: str):
    produced = parse_commands(f"IMPRIMIR {expression}")
    assert len(produced) == 1
    printed = produced[0]
    assert isinstance(printed, NodeSynPrint)
    return printed.children()[0]


def parse_service_command(service: str) -> NodeSynService:
    produced = parse_commands(service)
    assert len(produced) == 1
    call = produced[0]
    assert isinstance(call, NodeSynService)
    return call


def test_ARGUMENTS_many_keep_source_order():
    produced = parse_service_command('SERVICO f(1, "oi")')
    assert len(produced.arguments) == 2
    assert isinstance(produced.arguments[0], LeafSynNumber)
    assert produced.arguments[0].value == 1
    assert isinstance(produced.arguments[1], LeafSynString)
    assert produced.arguments[1].value == "oi"


def test_ARGUMENT_from_expression():
    produced = parse_service_command("SERVICO f(1 + 2)")
    argument = produced.arguments[0]
    assert isinstance(argument, NodeSynBinary)
    assert argument.operator == "+"


def test_ARITHMETIC_identifier():
    produced = parse_printed_expression("x + 1")
    left, _ = produced.children()
    assert isinstance(left, LeafSynIdentifier)
    assert left.value == "x"


def test_ARITHMETIC_parentheses_are_not_a_node():
    produced = parse_printed_expression("(1)")
    assert isinstance(produced, LeafSynNumber)
    assert produced.value == 1


def test_ARITHMETIC_unary_minus():
    produced = parse_printed_expression("-1")
    assert isinstance(produced, NodeSynUnary)
    assert produced.operator == "-"
    operand = produced.children()[0]
    assert isinstance(operand, LeafSynNumber)
    assert operand.value == 1


def test_ASSIGN_binds_a_name_to_an_expression():
    produced = parse_commands("VAR x = 1")
    assert len(produced) == 1
    assign = produced[0]
    assert isinstance(assign, NodeSynAssign)
    assert isinstance(assign.identifier, LeafSynIdentifier)
    assert assign.identifier.value == "x"
    expression = assign.children()[1]
    assert isinstance(expression, LeafSynNumber)
    assert expression.value == 1


@pytest.mark.parametrize(
    ("source", "operator"),
    [
        ("1 == 2", "=="),
        ("1 != 2", "!="),
        ("1 < 2", "<"),
        ("1 <= 2", "<="),
        ("1 > 2", ">"),
        ("1 >= 2", ">="),
        ("1 + 2", "+"),
        ("1 - 2", "-"),
        ("1 * 2", "*"),
        ("1 / 2", "/"),
    ],
)
def test_BINARY_operator(source, operator):
    produced = parse_printed_expression(source)
    assert isinstance(produced, NodeSynBinary)
    assert produced.operator == operator
    left, right = produced.children()
    assert isinstance(left, LeafSynNumber)
    assert left.value == 1
    assert isinstance(right, LeafSynNumber)
    assert right.value == 2


def test_COMMANDS_many_keep_source_order():
    produced = parse_commands("VAR x = 1\nIMPRIMIR x")
    assert len(produced) == 2
    assert isinstance(produced[0], NodeSynAssign)
    assert isinstance(produced[1], NodeSynPrint)


def test_COMMANDS_one_is_a_single_command():
    produced = parse_commands("IMPRIMIR 1")
    assert len(produced) == 1
    assert isinstance(produced[0], NodeSynPrint)


@pytest.mark.parametrize("expression", ["a < b < c", "a >= b <= c"])
def test_COMPARISON_chain_is_a_syntax_error(expression, capsys):
    produced = parser.parse(f"INICIO\nVAR x = {expression}\nFIM\n", lexer=lexer)
    assert produced is None
    assert re.search(r"\[Syntactic error\]", capsys.readouterr().err)


def test_EXPRESSION_arithmetic_is_passed_through():
    produced = parse_printed_expression("1 + 2")
    assert isinstance(produced, NodeSynBinary)
    assert produced.operator == "+"


def test_EXPRESSION_false():
    produced = parse_printed_expression("FALSO")
    assert isinstance(produced, LeafSynBoolean)
    assert produced.value is False


def test_EXPRESSION_identifier():
    produced = parse_printed_expression("x")
    assert isinstance(produced, LeafSynIdentifier)
    assert produced.value == "x"


@pytest.mark.parametrize(
    ("source", "value"),
    [
        ("1", 1),
        ("4.2", 4.2),
    ],
)
def test_EXPRESSION_number(source, value):
    produced = parse_printed_expression(source)
    assert isinstance(produced, LeafSynNumber)
    assert produced.value == value
    assert type(produced.value) is type(value)


def test_EXPRESSION_string():
    produced = parse_printed_expression('"oi"')
    assert isinstance(produced, LeafSynString)
    assert produced.value == "oi"


def test_EXPRESSION_true():
    produced = parse_printed_expression("VERDADEIRO")
    assert isinstance(produced, LeafSynBoolean)
    assert produced.value is True


def test_IF_binds_else_to_the_nearest_open_conditional():
    root = parse_program(
        "SE a ENTAO\nSE b ENTAO\nIMPRIMIR 1\nSENAO\nIMPRIMIR 2\nFIM\nFIM"
    )
    outer = root.children()[0]
    assert isinstance(outer, NodeSynIf)
    assert outer.else_commands == ()
    inner = outer.then_commands[0]
    assert isinstance(inner, NodeSynIf)
    assert isinstance(inner.else_commands[0], NodeSynPrint)
    assert inner.else_commands[0].children()[0].value == 2


def test_IF_keeps_else_on_the_outer_conditional_when_the_inner_one_is_closed():
    root = parse_program(
        "SE a ENTAO\nSE b ENTAO\nIMPRIMIR 1\nFIM\nSENAO\nIMPRIMIR 2\nFIM"
    )
    outer = root.children()[0]
    assert isinstance(outer, NodeSynIf)
    inner = outer.then_commands[0]
    assert isinstance(inner, NodeSynIf)
    assert inner.else_commands == ()
    assert isinstance(outer.else_commands[0], NodeSynPrint)
    assert outer.else_commands[0].children()[0].value == 2


def test_IF_keeps_the_condition_and_the_commands():
    root = parse_program("SE 0 ENTAO\nIMPRIMIR 1\nFIM")
    conditional = root.children()[0]
    assert isinstance(conditional, NodeSynIf)
    assert conditional.lineno == 2
    assert isinstance(conditional.condition, LeafSynNumber)
    assert conditional.condition.value == 0
    printed = conditional.then_commands[0]
    assert isinstance(printed, NodeSynPrint)
    assert conditional.else_commands == ()


def test_LINE_of_a_node_is_the_line_of_its_first_element():
    root = parser.parse("INICIO\nIMPRIMIR\n1\nFIM\n", lexer=lexer)
    printed = root.children()[0]
    number = printed.children()[0]
    assert number.lineno == 3
    assert printed.lineno == 2
    assert root.lineno == 1


def test_PARALLEL_calls_without_arguments():
    produced = parse_parallel_command(
        "PARALELO\nSERVICO f() -> a\nSERVICO g() -> b\nFIM"
    )
    assert len(produced.children()) == 2
    first, second = produced.children()
    assert first.function_identifier.value == "f"
    assert first.arguments == ()
    assert first.target.value == "a"
    assert second.function_identifier.value == "g"
    assert second.arguments == ()
    assert second.target.value == "b"


@pytest.mark.parametrize(
    "command",
    [
        "PARALELO\nFIM",
        "PARALELO\nSERVICO f(1)\nFIM",
    ],
)
def test_PARALLEL_requires_a_service_with_a_target(command, capsys):
    produced = parser.parse(f"INICIO\n{command}\nFIM\n", lexer=lexer)
    assert produced is None
    assert re.search(r"\[Syntactic error\]", capsys.readouterr().err)


def test_PARALLEL_requires_at_least_two_calls(capsys):
    produced = parser.parse("INICIO\nPARALELO\nSERVICO f() -> a\nFIM\n", lexer=lexer)
    assert produced is None
    assert re.search(r"\[Syntactic error\]", capsys.readouterr().err)


def test_PARALLEL_services_keep_source_order():
    produced = parse_parallel_command(
        "PARALELO\nSERVICO f(1) -> a\nSERVICO g(2) -> b\nFIM"
    )
    assert len(produced.children()) == 2
    first, second = produced.children()
    assert first.function_identifier.value == "f"
    assert first.target.value == "a"
    assert first.arguments[0].value == 1
    assert second.function_identifier.value == "g"
    assert second.target.value == "b"
    assert second.arguments[0].value == 2


def test_PRINT_prints_an_expression():
    produced = parse_commands("IMPRIMIR 1")
    assert len(produced) == 1
    printed = produced[0]
    assert isinstance(printed, NodeSynPrint)
    value = printed.children()[0]
    assert isinstance(value, LeafSynNumber)
    assert value.value == 1


def test_PROGRAM_is_the_list_of_commands():
    root = parser.parse("INICIO\nIMPRIMIR 1\nFIM\n", lexer=lexer)
    assert isinstance(root, NodeSynProgram)
    assert len(root.children()) == 1
    assert isinstance(root.children()[0], NodeSynPrint)


@pytest.mark.parametrize(
    ("commands", "parallel"),
    [
        ("IMPRIMIR 1", False),
        ("PARALELO\nSERVICO f() -> a\nSERVICO g() -> b\nFIM", True),
    ],
)
def test_PROGRAM_root_records_a_parallel_command(commands, parallel):
    assert parse_program(commands).parallel is parallel


@pytest.mark.parametrize(
    ("source", "error"),
    [
        ("", "[Syntactic error] Unexpected end of file (EOF) at line 1.\n"),
        (
            "INICIO FIM",
            "[Syntactic error] Syntax error at line 1. Unexpected token 'FIM' of type 'END'. Expected one of: ['VAR', 'PRINT', 'REPEAT', 'IF', 'SERVICE', 'PARALLEL'].\n",
        ),
    ],
)
def test_PROGRAM_without_commands_is_an_error(source, error, capsys):
    produced = parser.parse(source, lexer=lexer)
    assert produced is None
    assert capsys.readouterr().err == error


def test_REPEAT_keeps_the_count_and_the_commands():
    root = parse_program("REPITA i + 2 VEZES\nIMPRIMIR i\nVAR i = i + 1\nFIM")
    repeat = root.children()[0]
    assert isinstance(repeat, NodeSynRepeat)
    assert repeat.lineno == 2
    assert isinstance(repeat.count, NodeSynBinary)
    assert repeat.count.operator == "+"
    printed, assigned = repeat.commands
    assert isinstance(printed, NodeSynPrint)
    assert isinstance(assigned, NodeSynAssign)


def test_SERVICE_arguments():
    produced = parse_service_command("SERVICO f(1)")
    assert produced.function_identifier.value == "f"
    assert produced.target is None
    assert len(produced.arguments) == 1


def test_SERVICE_arguments_return():
    produced = parse_service_command("SERVICO f(1) -> r")
    assert produced.function_identifier.value == "f"
    assert isinstance(produced.target, LeafSynIdentifier)
    assert produced.target.value == "r"
    assert len(produced.arguments) == 1
    assert isinstance(produced.arguments[0], LeafSynNumber)
    assert produced.arguments[0].value == 1


def test_SERVICE_return():
    produced = parse_service_command("SERVICO f() -> r")
    assert produced.function_identifier.value == "f"
    assert produced.arguments == ()
    assert isinstance(produced.target, LeafSynIdentifier)
    assert produced.target.value == "r"


def test_SERVICE_without_arguments():
    produced = parse_service_command("SERVICO f()")
    assert produced.function_identifier.value == "f"
    assert produced.arguments == ()
    assert produced.target is None
