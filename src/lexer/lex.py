# '''
# programa   ::= INICIO comandos FIM
# comandos   ::= comando { comando }
# comando    ::= VAR ID = expr
#                | SERVICO ID ( [ argumentos ] ) [ -> ID ]
#                | IMPRIMIR expr
# argumentos ::= expr { , expr }
# expr       ::= ID | NUM | STR | VERDADEIRO | FALSO

# expr       ::= aritmetica
# aritmetica ::= (aritmetica)
# aritmetica ::= aritmetica + aritmetica
# aritmetica ::= aritmetica - aritmetica
# aritmetica ::= aritmetica * aritmetica
# aritmetica ::= aritmetica / aritmetica

import ply.lex as lex

#Reserved words
reserved = {
    'IMPRIMIR'   : 'IMPRIMIR',
    'INICIO'     : 'INICIO',
    'FIM'        : 'FIM',
    'VAR'        : 'VAR',
    'VERDADEIRO' : 'VERDADEIRO',
    'FALSO'      : 'FALSO',
    'SERVICO'    : 'SERVICO'
}

#List of token names
tokens = [
    #terminals
    'NUM',
    'ID',
    'STR',
    #assignment
    'ASSIGN',
    #return
    'RETURN',
    #parentheses
    'LPAREN',
    'RPAREN',
    #comparisson
    'EQUALS',
    'NOTEQUALS',
    'LESSER',
    'LESSEREQUAL',
    'GREATER',
    'GREATEREQUAL',
    #arithmetic
    'PLUS',
    'MINUS',
    'MULTIPLY',
    'DIVIDE',
    #comma
    'COMMA'
] + list(reserved.values())

#Regular expressions
t_ASSIGN       = r'='
t_RETURN       = r'->'
t_LPAREN       = r'\('
t_RPAREN       = r'\)'
t_EQUALS       = r'=='
t_NOTEQUALS    = r'!='
t_LESSER       = r'<'
t_LESSEREQUAL  = r'<='
t_GREATER      = r'>'
t_GREATEREQUAL = r'>='
t_PLUS         = r'\+'
t_MINUS        = r'-'
t_MULTIPLY     = r'\*'
t_DIVIDE       = r'/'
t_COMMA        = r','


def t_NUM(t):
    r'(?<![a-zA-Z:])[-+]?\d*\.?\d+'
    if '.' in t.value:
        t.value = float(t.value)
    else:
        t.value = int(t.value)
    return t

def t_ID(t):
    r'[a-zA-Z_][a-zA-Z_0-9]*'
    t.type = reserved.get(t.value,'ID') #check for reserved words
    return t

def t_STR(t):
    r'"(.*?)"'
    t.value = t.value[1:-1] #remove open and closing quotation marks
    return t

def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)


t_ignore  = ' \t' # ignored characters

def t_COMMENT(t):
    r'\#.*'
    pass

def t_error(t):
    print("Illegal character '%s'" % t.value[0])
    t.lexer.skip(1)

#Build the lexer
lexer = lex.lex(debug=True)
