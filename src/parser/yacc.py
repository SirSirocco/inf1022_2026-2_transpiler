import ply.yacc as yacc
from src.lexer import tokens
from src.utils import print_error

# Precedence of operators
precedence = (
    ("right", "ASSIGN"),
    ("left", "EQUAL", "NOTEQUAL", "LESS", "LESSEQUAL", "GREATER", "GREATEREQUAL"),
    ("left", "PLUS", "MINUS"),
    ("left", "MULTIPLY", "DIVIDE"),
    ("right", "UMINUS"),
)

# Dictionary to store variables values
variables = {}


# Basic grammar
def p_program(p):
    "programa : BEGIN comandos END"
    p[0] = p[2]


def p_command_list_many(p):
    "comandos : comando comandos"
    p[0] = [p[1], p[2]]


def p_command_list_one(p):
    "comandos : comando"
    p[0] = p[1]


def p_command_assign(p):
    "comando : VAR ID ASSIGN expr"
    variables[p[2]] = p[4]
    p[0] = p[4]


def p_command_print(p):
    "comando : PRINT expr"
    print(p[2])


def p_expression_identifier(p):
    "expr : ID"
    if variables.get(p[1]) == None:
        p[0] = 0
    else:
        p[0] = variables[p[1]]


def p_expression_number(p):
    "expr : NUM"
    p[0] = p[1]


def p_expression_string(p):
    "expr : STR"
    p[0] = p[1]


def p_expression_true(p):
    "expr : TRUE"
    p[0] = True


def p_expression_false(p):
    "expr : FALSE"
    p[0] = False


def p_expression_equal(p):
    "expr : expr EQUAL expr"
    p[0] = p[1] == p[3]


def p_expression_not_equal(p):
    "expr : expr NOTEQUAL expr"
    p[0] = p[1] != p[3]


def p_expression_less(p):
    "expr : expr LESS expr"
    p[0] = p[1] < p[3]


def p_expression_less_equal(p):
    "expr : expr LESSEQUAL expr"
    p[0] = p[1] <= p[3]


def p_expression_greater(p):
    "expr : expr GREATER expr"
    p[0] = p[1] > p[3]


def p_expression_greater_equal(p):
    "expr : expr GREATEREQUAL expr"
    p[0] = p[1] >= p[3]


# Arithmetic
def p_expression_arithmetic(p):
    "expr : aritmetica"
    p[0] = p[1]


def p_arithmetic_number(p):
    "aritmetica : NUM"
    p[0] = p[1]


def p_arithmetic_identifier(p):
    "aritmetica : ID"
    if variables.get(p[1]) == None:
        p[0] = 0
    else:
        if isinstance(variables[p[1]], int) or isinstance(variables[p[1]], float):
            p[0] = variables[p[1]]
        else:
            print(f"Syntax error at line {p.lineno(1)}:")
            print(f"Cannot perform aritmetic between tokens of diferent types.")
            raise SyntaxError


def p_arithmetic_parentheses(p):
    "aritmetica : LPAREN aritmetica RPAREN"
    p[0] = p[2]


def p_arithmetic_add(p):
    "aritmetica : aritmetica PLUS aritmetica"
    p[0] = p[1] + p[3]


def p_arithmetic_subtract(p):
    "aritmetica : aritmetica MINUS aritmetica"
    p[0] = p[1] - p[3]


def p_arithmetic_multiply(p):
    "aritmetica : aritmetica MULTIPLY aritmetica"
    p[0] = p[1] * p[3]


def p_arithmetic_divide(p):
    "aritmetica : aritmetica DIVIDE aritmetica"
    p[0] = p[1] / p[3]


def p_arithmetic_unary_minus(p):
    "aritmetica : MINUS aritmetica %prec UMINUS"
    p[0] = (-1) * p[2]


def p_argumento_expr(p):
    "argumento : expr"
    p[0] = p[1]


# External services
def p_servico(p):
    "comando : SERVICO ID LPAREN RPAREN"
    func = getattr(serv, p[2])
    func()


def p_servico_retorno(p):
    "comando : SERVICO ID LPAREN RPAREN RETURN ID"
    func = getattr(serv, p[2])
    variables[p[6]] = func()


def p_servico_argumentos(p):
    "comando : SERVICO ID LPAREN argumentos RPAREN"
    func = getattr(serv, p[2])
    args = []
    unpack_list(p[4], args)
    func(*args)


def p_servico_argumentos_retorno(p):
    "comando : SERVICO ID LPAREN argumentos RPAREN RETURN ID"
    func = getattr(serv, p[2])
    args = []
    unpack_list(p[4], args)
    variables[p[7]] = func(*args)


def p_argumentos_argumentos(p):
    "argumentos : argumento COMMA argumentos"
    p[0] = [p[1], p[3]]


def p_argumentos_argumento(p):
    "argumentos : argumento"
    p[0] = p[1]


# Error
def p_error(p):
    if p is None:
        print_error("Syntax error: Unexpected end of file (EOF).")
        return

    print_error(f"Syntax error at line {p.lineno}:")
    print_error(f"Unexpected token '{p.value}' of type '{p.type}'.")

    state = parser.state

    expected = list(parser.action[state].keys())
    print_error(f"Expected one of: {expected}.")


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


# Build the parser
parser = yacc.yacc()
