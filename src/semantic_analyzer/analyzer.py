from src.parser.node import NodeSynProgram
from src.semantic_analyzer.error import SemanticError
from src.semantic_analyzer.logger import LoggerSemantic
from src.semantic_analyzer.node import NodeSemParallel, NodeSemProgram


class SemanticAnalyzer:
    def __init__(self, logger: LoggerSemantic):
        self.__tree: NodeSemProgram | None = None
        self.__logger = logger

    def analyze(self, tree: NodeSynProgram) -> NodeSemProgram:
        analyzed = NodeSemProgram(tree)
        self.__check(analyzed)
        self.__tree = analyzed
        return self.__tree

    def __check_parallel(self, node: NodeSemParallel) -> None:
        seen: list[str] = []
        for service in node.children():
            identifier = service.target.value

            if identifier in seen:
                message = self.__logger.err_duplicate_parallel_output(
                    identifier, service.target.lineno
                )
                raise SemanticError(message)

            seen.append(identifier)

    def __check(self, node) -> None:
        if isinstance(node, NodeSemParallel):
            self.__check_parallel(node)
        for child in node.children():
            self.__check(child)


semantic_analyzer = SemanticAnalyzer(LoggerSemantic())
