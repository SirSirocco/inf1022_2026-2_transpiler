from src.code_generator.node import NodeGenProgram
from src.semantic_analyzer.node import NodeSemProgram


class CodeGenerator:
    def __init__(self):
        self.__tree: NodeGenProgram | None = None

    def generate(self, tree: NodeSemProgram) -> str:
        self.__tree = NodeGenProgram(tree)
        return "from runtime.servicos import *\n"


code_generator = CodeGenerator()
