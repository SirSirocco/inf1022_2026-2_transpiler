INITIAL_LINE = 1
ENCODING = "utf-8"
ORQ_SUFFIX = ".orq"
PYTHON_SUFFIX = ".py"

SUCCESS = 0
FAILURE = 1

DESCRIPTION = "Transpile an OrqLang program (.orq) into Python (.py)."
SOURCE_ARGUMENT = "source"
SOURCE_HELP = "Input .orq file"
OUTPUT_SHORT = "-o"
OUTPUT_LONG = "--output"
OUTPUT_HELP = "Output .py file. Defaults to the input path with a .py suffix."
UNEXPECTED_SUFFIX = "Expected a .orq file, got '{path}'."
MISSING_FILE = "File not found: '{path}'."
MISSING_OUTPUT = "Output path not found: '{path}'."
TRANSPILED = "Transpiled '{source}' into '{output}'."
