# programa   ::= INICIO comandos FIM
# comandos   ::= comando { comando }
# comando    ::= VAR ID = expr
#                | SERVICO ID ( [ argumentos ] ) [ -> ID ]
#                | IMPRIMIR expr
# argumentos ::= expr { , expr }
# expr       ::= ID | NUM | STR | VERDADEIRO | FALSO

# expr       ::= expr == expr
# expr       ::= expr != expr

# expr       ::= aritmetica
# aritmetica ::= (aritmetica)
# aritmetica ::= aritmetica + aritmetica
# aritmetica ::= aritmetica - aritmetica
# aritmetica ::= aritmetica * aritmetica
# aritmetica ::= aritmetica / aritmetica



import ply.yacc as yacc

from lex import tokens

#Precedence of operators
precedence = (
    ('right', 'ASSIGN'),
    ('left', 'EQUALS', 'NOTEQUALS', 'LESSER', 'LESSEREQUAL', 'GREATER', 'GREATEREQUAL'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'MULTIPLY', 'DIVIDE')
)

#Dictionary to store variables values
variables = {}


#Basic grammar
def p_programa(p):
    'programa : INICIO comandos FIM'
    p[0] = p[2]

def p_comandos_comandos(p):
    'comandos : comando comandos'
    p[0] = [p[1], p[2]]

def p_comandos_comando(p):
    'comandos : comando'
    p[0] = p[1]

def p_comando_var_id(p):
    'comando : VAR ID ASSIGN expr'
    variables[p[2]] = p[4]
    p[0] = p[4]

def p_comando_imprimir(p):
    'comando : IMPRIMIR expr'
    print(p[2])

def p_expr_id(p):
    'expr : ID'
    if variables.get(p[1]) == None:
        p[0] = 0
    else:
        p[0] = variables[p[1]]

def p_expr_num(p):
    'expr : NUM'
    p[0] = p[1]

def p_expr_str(p):
    'expr : STR'
    p[0] = p[1]

def p_expr_verdadeiro(p):
    'expr : VERDADEIRO'
    p[0] = True

def p_expr_falso(p):
    'expr : FALSO'
    p[0] = False

#Comparissons
def p_expr_igual(p):
    'expr : expr EQUALS expr'
    p[0] = (p[1] == p[3])

def p_expr_desigual(p):
    'expr : expr NOTEQUALS expr'
    p[0] = (p[1] != p[3])

def p_expr_menor(p):
    'expr : expr LESSER expr'
    p[0] = (p[1] < p[3])

def p_expr_menor_ou_igual(p):
    'expr : expr LESSEREQUAL expr'
    p[0] = (p[1] <= p[3])

def p_expr_maior(p):
    'expr : expr GREATER expr'
    p[0] = (p[1] > p[3])

def p_expr_maior_ou_igual(p):
    'expr : expr GREATEREQUAL expr'
    p[0] = (p[1] >= p[3])
    

#Arithmetic
def p_expr_aritmetica(p):
    'expr : aritmetica'
    p[0] =  p[1]

def p_artm_num(p):
    'aritmetica : NUM'
    p[0] =  p[1]

def p_artm_id(p):
    'aritmetica : ID'
    if variables.get(p[1]) == None:
        p[0] = 0
    else:
        if isinstance(variables[p[1]], int) or isinstance(variables[p[1]], float):
            p[0] =  variables[p[1]]
        else:
            print(f"Syntax error at line {p.lineno(1)}:")
            print(f"Cannot perform aritmetic between tokens of diferent types.")
            raise SyntaxError
    

def p_artm_parenteses(p):
    'aritmetica : LPAREN aritmetica RPAREN'
    p[0] =  p[2]

def p_artm_soma(p):
    'aritmetica : aritmetica PLUS aritmetica'
    p[0] =  p[1] + p[3]

def p_artm_subtracao(p):
    'aritmetica : aritmetica MINUS aritmetica'
    p[0] =  p[1] - p[3]

def p_artm_multiplicacao(p):
    'aritmetica : aritmetica MULTIPLY aritmetica'
    p[0] =  p[1] * p[3]

def p_artm_divisao(p):
    'aritmetica : aritmetica DIVIDE aritmetica'
    p[0] =  p[1] / p[3]

def p_artm_unary_minus(p):
    'aritmetica : MINUS aritmetica'
    p[0] =  (-1) * p[2]

# Error rule for syntax errors
def p_error(p):
    if p is None:
        print("Syntax error: Unexpected end of file (EOF).")
        return

    print(f"Syntax error at line {p.lineno}:")
    print(f"Unexpected token '{p.value}' of type '{p.type}'")

    state = parser.state

    expected = list(parser.action[state].keys())
    print(f"Expected one of: {expected}")


#Build the parser
parser = yacc.yacc()
