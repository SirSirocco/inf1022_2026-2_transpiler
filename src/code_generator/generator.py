from src.code_generator.context import Context
from src.code_generator.node import NodeGenProgram
from src.semantic_analyzer.node import NodeSemProgram


class CodeGenerator:
    def __init__(self):
        self.__tree: NodeGenProgram | None = None

    def generate(self, tree: NodeSemProgram) -> str:
        self.__tree = NodeGenProgram(tree)
        return self.__tree.generate_code(Context())


code_generator = CodeGenerator()
