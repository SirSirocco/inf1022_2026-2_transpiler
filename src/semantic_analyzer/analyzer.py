from src.parser.node import NodeSynProgram
from src.semantic_analyzer.node import NodeSemProgram


class SemanticAnalyzer:
    def __init__(self):
        self.__tree: NodeSemProgram | None = None

    def analyze(self, tree: NodeSynProgram) -> NodeSemProgram:
        self.__tree = NodeSemProgram(tree)
        return self.__tree


semantic_analyzer = SemanticAnalyzer()
