from src.code_generator import code_generator
from src.lexer import lexer
from src.parser import parser
from src.semantic_analyzer import semantic_analyzer


def generate(source: str) -> str:
    lexer.lineno = 1
    tree = parser.parse(source, lexer=lexer)
    analyzed = semantic_analyzer.analyze(tree)
    return code_generator.generate(analyzed)


def test_IF_indents_the_nearest_else():
    source = """INICIO
                SE a ENTAO
                SE b ENTAO
                IMPRIMIR 1
                SENAO
                IMPRIMIR 2
                FIM
                IMPRIMIR 3
                FIM
                FIM
            """
    assert generate(source) == (
        "from runtime.servicos import *\n"
        "\n"
        "if a:\n"
        "\tif b:\n"
        "\t\tprint(1)\n"
        "\telse:\n"
        "\t\tprint(2)\n"
        "\tprint(3)\n"
    )


def test_IF_passes_the_condition_to_python():
    source = """INICIO
                SE 0 ENTAO
                IMPRIMIR 1
                FIM
                FIM
            """
    assert generate(source) == (
        "from runtime.servicos import *\n" "\n" "if 0:\n" "\tprint(1)\n"
    )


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


def test_REPEAT_evaluates_the_count_once():
    source = """INICIO
                VAR i = 1
                REPITA i + 2 VEZES
                IMPRIMIR i
                VAR i = i + 1
                FIM
                FIM
            """
    assert generate(source) == (
        "from runtime.servicos import *\n"
        "\n"
        "i = 1\n"
        "for REPITA in range((i + 2)):\n"
        "\tprint(i)\n"
        "\ti = (i + 1)\n"
    )


def test_REPEAT_nests_the_indentation_level():
    source = """INICIO
                REPITA 2 VEZES
                REPITA 3 VEZES
                IMPRIMIR 1
                FIM
                FIM
                FIM
            """
    assert generate(source) == (
        "from runtime.servicos import *\n"
        "\n"
        "for REPITA in range(2):\n"
        "\tfor REPITA in range(3):\n"
        "\t\tprint(1)\n"
    )
