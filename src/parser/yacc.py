import ply.yacc as yacc
from src.lexer import lexer, tokens
from src.parser.logger import LoggerParser
from src.parser.node import *

logger_yacc = LoggerParser()

# Precedence of operators
precedence = (
    ("right", "ASSIGN"),
    ("nonassoc", "EQUAL", "NOTEQUAL", "LESS", "LESSEQUAL", "GREATER", "GREATEREQUAL"),
    ("left", "PLUS", "MINUS"),
    ("left", "MULTIPLY", "DIVIDE"),
    ("right", "UMINUS"),
)

# Dictionary to store variables values
variables = {}


# Basic grammar
def p_program(p):
    "programa : BEGIN comandos END"
    p[0] = NodeSynProgram(p[2], p.lineno(1))


def p_command_list_many(p):
    "comandos : comando comandos"
    p[0] = (p[1],) + p[2]


def p_command_list_one(p):
    "comandos : comando"
    p[0] = (p[1],)


def p_command_assign(p):
    "comando : VAR ID ASSIGN expr"
    name = LeafSynIdentifier(p[2], p.lineno(2))
    p[0] = NodeSynAssign(name, p[4], p.lineno(1))


def p_command_print(p):
    "comando : PRINT expr"
    p[0] = NodeSynPrint(p[2], p.lineno(1))


def p_expression_identifier(p):
    "expr : ID"
    p[0] = LeafSynIdentifier(p[1], p.lineno(1))


def p_expression_number(p):
    "expr : NUM"
    p[0] = LeafSynNumber(p[1], p.lineno(1))


def p_expression_string(p):
    "expr : STR"
    p[0] = LeafSynString(p[1], p.lineno(1))


def p_expression_true(p):
    "expr : TRUE"
    p[0] = LeafSynBoolean(True, p.lineno(1))


def p_expression_false(p):
    "expr : FALSE"
    p[0] = LeafSynBoolean(False, p.lineno(1))


def p_expression_equal(p):
    "expr : expr EQUAL expr"
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_expression_not_equal(p):
    "expr : expr NOTEQUAL expr"
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))

def p_expr_comparison(p):
    'expr : comparison'
    p[0] = p[1]

def p_comparison_less(p):
    'comparison : compared LESS compared'
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_comparison_lessequal(p):
    'comparison : compared LESSEQUAL compared'
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_comparison_greater(p):
    'comparison : compared GREATER compared'
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_expression_greater_equal(p):
    'comparison : compared GREATEREQUAL compared'
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))

def p_compared_id(p):
    'compared : ID'
    p[0] = LeafSynIdentifier(p[1], p.lineno(1))

def p_compared_artimetic(p):
    'compared : LPAREN aritmetica RPAREN'
    p[0] = p[2]

def p_compared_num(p):
    'compared : NUM'
    p[0] = p[1]

# Arithmetic
def p_expression_arithmetic(p):
    "expr : aritmetica"
    p[0] = p[1]


def p_arithmetic_number(p):
    "aritmetica : NUM"
    p[0] = LeafSynNumber(p[1], p.lineno(1))


def p_arithmetic_identifier(p):
    "aritmetica : ID"
    p[0] = LeafSynIdentifier(p[1], p.lineno(1))


def p_arithmetic_parentheses(p):
    "aritmetica : LPAREN aritmetica RPAREN"
    p[0] = p[2]


def p_arithmetic_add(p):
    "aritmetica : aritmetica PLUS aritmetica"
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_arithmetic_subtract(p):
    "aritmetica : aritmetica MINUS aritmetica"
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_arithmetic_multiply(p):
    "aritmetica : aritmetica MULTIPLY aritmetica"
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_arithmetic_divide(p):
    "aritmetica : aritmetica DIVIDE aritmetica"
    p[0] = NodeSynBinary(p[1], p[2], p[3], p.lineno(1))


def p_arithmetic_unary_minus(p):
    "aritmetica : MINUS aritmetica %prec UMINUS"
    p[0] = NodeSynUnary(p[1], p[2], p.lineno(1))


def p_argument_expression(p):
    "argumento : expr"
    p[0] = p[1]


def p_service(p):
    "comando : SERVICE ID LPAREN RPAREN"
    p[0] = NodeSynService(LeafSynIdentifier(p[2], p.lineno(2)), (), None, p.lineno(1))


def p_service_return(p):
    "comando : SERVICE ID LPAREN RPAREN RETURN ID"
    name = LeafSynIdentifier(p[2], p.lineno(2))
    target = LeafSynIdentifier(p[6], p.lineno(6))
    p[0] = NodeSynService(name, (), target, p.lineno(1))


def p_service_arguments(p):
    "comando : SERVICE ID LPAREN argumentos RPAREN"
    name = LeafSynIdentifier(p[2], p.lineno(2))
    p[0] = NodeSynService(name, p[4], None, p.lineno(1))


def p_service_arguments_return(p):
    "comando : SERVICE ID LPAREN argumentos RPAREN RETURN ID"
    name = LeafSynIdentifier(p[2], p.lineno(2))
    target = LeafSynIdentifier(p[7], p.lineno(7))
    p[0] = NodeSynService(name, p[4], target, p.lineno(1))


def p_arguments_many(p):
    "argumentos : argumento COMMA argumentos"
    p[0] = (p[1],) + p[3]


def p_arguments_one(p):
    "argumentos : argumento"
    p[0] = (p[1],)


def p_command_parallel(p):
    "comando : PARALLEL chamadas END"
    p[0] = NodeSynParallel(p[2], p.lineno(1))


def p_parallel_calls_many(p):
    "chamadas : chamada chamadas"
    p[0] = (p[1],) + p[2]


def p_parallel_calls_two(p):
    "chamadas : chamada chamada"
    p[0] = (p[1], p[2])


def p_parallel_call_return(p):
    "chamada : SERVICE ID LPAREN RPAREN RETURN ID"
    name = LeafSynIdentifier(p[2], p.lineno(2))
    target = LeafSynIdentifier(p[6], p.lineno(6))
    p[0] = NodeSynService(name, (), target, p.lineno(1))


def p_parallel_call_arguments_return(p):
    "chamada : SERVICE ID LPAREN argumentos RPAREN RETURN ID"
    name = LeafSynIdentifier(p[2], p.lineno(2))
    target = LeafSynIdentifier(p[7], p.lineno(7))
    p[0] = NodeSynService(name, p[4], target, p.lineno(1))


# Error
def p_error(p):
    if p is None:
        logger_yacc.err_unexpected_end_of_file(lexer.lineno)
        return

    state = parser.state
    expected = list(parser.action[state].keys())
    logger_yacc.err_syntax(p.lineno, p.value, p.type, expected)


# Utilitarians
def unpack_list(old_lst, new_lst):
    """
    Args:
        * old_lst: a list of nested lists
        * new_lst: empty list
    Description:
        Takes a list of nested lists and fills
        an empty list with all of its items.
    Ex:
        [a,[b,c]] --> [a, b, c]
    """
    for item in old_lst:
        if isinstance(item, list):
            unpack_list(item, new_lst)
        else:
            new_lst.append(item)


parser = yacc.yacc()
