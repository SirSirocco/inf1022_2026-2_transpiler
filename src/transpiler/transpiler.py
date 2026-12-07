import argparse
import sys
from pathlib import Path
from src.lexer import LexicalError
from src.parser import SyntacticError
from src.semantic_analyzer import SemanticError
from src.transpiler.constants import *
from src.utils import Logger

logger = Logger()


class TranspileError(Exception):
    def __init__(self, message: str):
        self.message = message


class Transpiler:
    def __init__(self, lexer, parser, semantic_analyzer, code_generator):
        self.lexer = lexer
        self.parser = parser
        self.semantic_analyzer = semantic_analyzer
        self.code_generator = code_generator

    def transpile(self, argv: list[str] | None = None) -> None:
        arguments = self.__argument_parser()
        args = arguments.parse_args(argv)
        sys.exit(self.__transpile_arguments(args))

    def __argument_parser(self) -> argparse.ArgumentParser:
        arguments = argparse.ArgumentParser(description=DESCRIPTION)
        arguments.add_argument(SOURCE_ARGUMENT, type=Path, help=SOURCE_HELP)
        arguments.add_argument(OUTPUT_SHORT, OUTPUT_LONG, type=Path, help=OUTPUT_HELP)
        return arguments

    def __transpile_source(self, source: str) -> str:
        self.lexer.lineno = INITIAL_LINE
        tree = self.parser.parse(source, lexer=self.lexer)
        analyzed = self.semantic_analyzer.analyze(tree)
        return self.code_generator.generate(analyzed)

    def __output_omitted(self, output_path: Path | None) -> bool:
        return output_path is None

    def __transpile_file(
        self, source_path: Path, output_path: Path | None = None
    ) -> Path:
        source = source_path.read_text(encoding=ENCODING)
        python = self.__transpile_source(source)

        if self.__output_omitted(output_path):
            output_path = source_path.with_suffix(PYTHON_SUFFIX)

        elif output_path.is_dir():
            output_name = source_path.with_suffix(PYTHON_SUFFIX).name
            # The '/' is a path operator. It joins the directory and the file name.
            output_path = output_path / output_name

        output_path.write_text(python, encoding=ENCODING)

        return output_path

    def __validate_suffix(self, path: Path) -> None:
        if path.suffix != ORQ_SUFFIX:
            message = UNEXPECTED_SUFFIX.format(path=path)
            raise TranspileError(message)

    def __validate_source(self, path: Path) -> None:
        if not path.is_file():
            message = MISSING_FILE.format(path=path)
            raise TranspileError(message)

    def __validate_output(self, path: Path | None) -> None:
        if not self.__output_omitted(path) and not path.exists():
            message = MISSING_OUTPUT.format(path=path)
            raise TranspileError(message)

    def __transpile_arguments(self, args: argparse.Namespace) -> int:
        try:
            self.__validate_suffix(args.source)
            self.__validate_source(args.source)
            self.__validate_output(args.output)
        except TranspileError as error:
            logger.print_error(error.message)
            return FAILURE

        try:
            output = self.__transpile_file(args.source, args.output)
        except (LexicalError, SyntacticError, SemanticError):
            return FAILURE

        message = TRANSPILED.format(source=args.source, output=output)
        print(message)
        return SUCCESS
