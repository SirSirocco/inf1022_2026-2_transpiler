class CodeGenerator:
    def generate(self, tree) -> str:
        return "from runtime.servicos import *\n"


code_generator = CodeGenerator()
