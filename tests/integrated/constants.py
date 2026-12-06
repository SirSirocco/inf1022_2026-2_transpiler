from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
KIT = ROOT / "OrqLang_Kit" / "orqlang-kit"
EXAMPLES = KIT / "exemplos"
EXPECTED = KIT / "testes"
KIT_GENERATED = KIT / "gerado"
KIT_EXPECTED_SUFFIX = ".esperado.txt"
SCRIPTS = ROOT / "scripts"
SCRIPTS_GENERATED = SCRIPTS / "generated"
SCRIPT_EXPECTED_SUFFIX = ".expected.txt"
TRANSPILE = ROOT / "transpile.py"

ORQ_SUFFIX = ".orq"
ORQ_GLOB = f"*{ORQ_SUFFIX}"
SOURCES = sorted(EXAMPLES.glob(ORQ_GLOB))
SCRIPT_SOURCES = sorted(SCRIPTS.glob(ORQ_GLOB))
PYTHON_SUFFIX = ".py"

SUCCESS = 0
FAILURE = 1

FAILED = "Failed to transpile: {names}."
