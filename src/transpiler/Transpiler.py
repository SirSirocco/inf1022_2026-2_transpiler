import argparse
import sys
from pathlib import Path
from src.transpiler.constants import *


class Transpiler:
    def __init__(self, lexer, parser, semantic_analyzer, code_generator):
        self.lexer = lexer
        self.parser = parser
        self.semantic_analyzer = semantic_analyzer
        self.code_generator = code_generator

    def transpile(self, argv: list[str] | None = None) -> None:
        arguments = self._argument_parser()
        args = arguments.parse_args(argv)
        sys.exit(self._transpile_arguments(args))

    def _transpile_source(self, source: str) -> str:
        self.lexer.lineno = INITIAL_LINE
        tree = self.parser.parse(source, lexer=self.lexer)
        analyzed = self.semantic_analyzer.analyze(tree)
        return self.code_generator.generate(analyzed)

    def _transpile_file(
        self, source_path: Path, output_path: Path | None = None
    ) -> Path:
        source = source_path.read_text(encoding=ENCODING)
        python = self._transpile_source(source)

        if output_path is None:
            output_path = source_path.with_suffix(PYTHON_SUFFIX)
        output_path.write_text(python, encoding=ENCODING)

        return output_path

    def _transpile_arguments(self, args: argparse.Namespace) -> int:
        if args.source.suffix != ORQ_SUFFIX:
            print(UNEXPECTED_SUFFIX.format(path=args.source), file=sys.stderr)
            return FAILURE

        output = self._transpile_file(args.source, args.output)
        print(TRANSPILED.format(source=args.source, output=output))
        return SUCCESS

    def _argument_parser(self) -> argparse.ArgumentParser:
        arguments = argparse.ArgumentParser(description=DESCRIPTION)
        arguments.add_argument(SOURCE_ARGUMENT, type=Path, help=SOURCE_HELP)
        arguments.add_argument(
            OUTPUT_SHORT,
            OUTPUT_LONG,
            type=Path,
            help=OUTPUT_HELP,
        )
        return arguments
