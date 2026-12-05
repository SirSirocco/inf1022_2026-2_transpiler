from src.code_generator import code_generator
from src.lexer import lexer
from src.parser import parser
from src.semantic_analyzer import semantic_analyzer
from src.transpiler import Transpiler

transpiler = Transpiler(lexer, parser, semantic_analyzer, code_generator)
