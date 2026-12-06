from src.code_generator import code_generator
from src.lexer import lexer
from src.parser import parser
from src.semantic_analyzer import semantic_analyzer


def generate(source: str) -> str:
    lexer.lineno = 1
    tree = parser.parse(source, lexer=lexer)
    analyzed = semantic_analyzer.analyze(tree)
    return code_generator.generate(analyzed)


def test_PARALLEL_runs_calls_together_and_keeps_following_commands():
    source = """INICIO
                PARALELO
                SERVICO consultar_sistema_a(10) -> a
                SERVICO consultar_sistema_b(10) -> b
                FIM
                SERVICO combinar_resultados(a, b) -> resultado
                IMPRIMIR resultado
                FIM
            """
    assert generate(source) == (
        "from runtime.servicos import *\n"
        "from runtime.orqlang_runtime import executar_paralelo\n"
        "\n"
        'PARALELO = executar_paralelo([("a", lambda: consultar_sistema_a(10)), ("b", lambda: consultar_sistema_b(10))])\n'
        'a = PARALELO["a"]\n'
        'b = PARALELO["b"]\n'
        "resultado = combinar_resultados(a, b)\n"
        "print(resultado)\n"
    )


def test_PROGRAM_without_parallel_imports_only_services():
    assert (
        generate("INICIO\nIMPRIMIR 1\nFIM\n")
        == "from runtime.servicos import *\n\nprint(1)\n"
    )
