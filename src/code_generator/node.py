from src.code_generator.context import Context
from src.semantic_analyzer.node import *

# PARALELO is reserved, so generated code cannot clash with a program name.
RESULTS = "PARALELO"
# REPITA is reserved, so the loop name cannot clash with a program name.
REPEAT = "REPITA"

_GENERATION: dict[type[Node], type[Node]] = {}


def generation_node(node: Node) -> Node:
    return _GENERATION[type(node)](node)


class LeafGenNumber(Leaf):
    def __init__(self, node: LeafSemNumber):
        self.value = node.value

    def generate_code(self) -> str:
        return str(self.value)


class LeafGenIdentifier(Leaf):
    def __init__(self, node: LeafSemIdentifier):
        self.value = node.value

    def generate_code(self) -> str:
        return self.value


class LeafGenString(Leaf):
    def __init__(self, node: LeafSemString):
        self.value = node.value

    def generate_code(self) -> str:
        return repr(self.value)


class LeafGenBoolean(Leaf):
    def __init__(self, node: LeafSemBoolean):
        self.value = node.value

    def generate_code(self) -> str:
        return str(self.value)


class NodeGenComposite(Node):
    def __init__(self, children: tuple[Node, ...]):
        self.__children = children

    def children(self) -> tuple[Node, ...]:
        return self.__children


class NodeGenProgram(NodeGenComposite):
    def __init__(self, node: NodeSemProgram):
        commands = tuple(generation_node(command) for command in node.children())
        super().__init__(commands)
        self.__parallel = node.parallel

    @property
    def parallel(self) -> bool:
        return self.__parallel

    def generate_code(self, context: Context) -> str:
        commands = "\n".join(
            command.generate_code(context) for command in self.children()
        )
        imports = "from runtime.servicos import *"
        if self.parallel:
            imports += "\nfrom runtime.orqlang_runtime import executar_paralelo"
        return f"{imports}\n\n{commands}\n"


class NodeGenAssign(NodeGenComposite):
    def __init__(self, node: NodeSemAssign):
        self.identifier = LeafGenIdentifier(node.identifier)
        expression = generation_node(node.children()[1])
        super().__init__((self.identifier, expression))

    def generate_code(self, context: Context) -> str:
        identifier = self.identifier.generate_code()
        expression = self.children()[1].generate_code()
        return context.statement(f"{identifier} = {expression}")


class NodeGenParallel(NodeGenComposite):
    def __init__(self, node: NodeSemParallel):
        services = tuple(generation_node(service) for service in node.children())
        super().__init__(services)

    def __arguments(self, service) -> str:
        return ", ".join(argument.generate_code() for argument in service.arguments)

    def __call(self, service) -> str:
        return f"{service.function_identifier.generate_code()}({self.__arguments(service)})"

    def __identifier(self, service) -> str:
        return service.target.generate_code()

    def __task(self, service) -> str:
        return f'("{self.__identifier(service)}", lambda: {self.__call(service)})'

    def __assignment(self, service) -> str:
        identifier = self.__identifier(service)
        return f'{identifier} = {RESULTS}["{identifier}"]'

    def generate_code(self, context: Context) -> str:
        tasks = ", ".join(self.__task(service) for service in self.children())
        assignments = [self.__assignment(service) for service in self.children()]
        lines = [f"{RESULTS} = executar_paralelo([{tasks}])", *assignments]
        return "\n".join(context.statement(line) for line in lines)


class NodeGenPrint(NodeGenComposite):
    def __init__(self, node: NodeSemPrint):
        expression = generation_node(node.children()[0])
        super().__init__((expression,))

    def generate_code(self, context: Context) -> str:
        expression = self.children()[0].generate_code()
        return context.statement(f"print({expression})")


class NodeGenIf(NodeGenComposite):
    def __init__(self, node: NodeSemIf):
        condition = generation_node(node.condition)
        then_commands = tuple(
            generation_node(command) for command in node.then_commands
        )
        else_commands = tuple(
            generation_node(command) for command in node.else_commands
        )
        self.condition = condition
        self.then_commands = then_commands
        self.else_commands = else_commands
        super().__init__((condition, *then_commands, *else_commands))

    def generate_code(self, context: Context) -> str:
        header = context.statement(f"if {self.condition.generate_code()}:")

        context.enter()
        then_body = "\n".join(
            command.generate_code(context) for command in self.then_commands
        )
        context.leave()

        if not self.else_commands:
            return f"{header}\n{then_body}"

        else_header = context.statement("else:")
        context.enter()
        else_body = "\n".join(
            command.generate_code(context) for command in self.else_commands
        )
        context.leave()

        return f"{header}\n{then_body}\n{else_header}\n{else_body}"


class NodeGenRepeat(NodeGenComposite):
    def __init__(self, node: NodeSemRepeat):
        count = generation_node(node.count)
        commands = tuple(generation_node(command) for command in node.commands)
        self.count = count
        self.commands = commands
        super().__init__((count, *commands))

    def generate_code(self, context: Context) -> str:
        count = self.count.generate_code()
        header = context.statement(f"for {REPEAT} in range({count}):")
        context.enter()
        body = "\n".join(command.generate_code(context) for command in self.commands)
        context.leave()
        return f"{header}\n{body}"


class NodeGenService(NodeGenComposite):
    def __init__(self, node: NodeSemService):
        self.function_identifier = LeafGenIdentifier(node.function_identifier)
        semantic_children = node.children()

        if node.target is None:
            argument_nodes = semantic_children[1:]
        else:
            argument_nodes = semantic_children[1:-1]

        self.arguments = tuple(generation_node(argument) for argument in argument_nodes)
        self.target = None if node.target is None else LeafGenIdentifier(node.target)
        children = (self.function_identifier, *self.arguments)

        if self.target is not None:
            children = children + (self.target,)

        super().__init__(children)

    def generate_code(self, context: Context) -> str:
        arguments = ", ".join(argument.generate_code() for argument in self.arguments)
        call = f"{self.function_identifier.generate_code()}({arguments})"
        if self.target is None:
            return context.statement(call)
        return context.statement(f"{self.target.generate_code()} = {call}")


class NodeGenBinary(NodeGenComposite):
    def __init__(self, node: NodeSemBinary):
        self.operator = node.operator
        left = generation_node(node.children()[0])
        right = generation_node(node.children()[1])
        super().__init__((left, right))

    def generate_code(self) -> str:
        left = self.children()[0].generate_code()
        right = self.children()[1].generate_code()
        return f"({left} {self.operator} {right})"


class NodeGenUnary(NodeGenComposite):
    def __init__(self, node: NodeSemUnary):
        self.operator = node.operator
        operand = generation_node(node.children()[0])
        super().__init__((operand,))

    def generate_code(self) -> str:
        operand = self.children()[0].generate_code()
        return f"({self.operator}{operand})"


_GENERATION.update(
    {
        LeafSemNumber: LeafGenNumber,
        LeafSemIdentifier: LeafGenIdentifier,
        LeafSemString: LeafGenString,
        LeafSemBoolean: LeafGenBoolean,
        NodeSemProgram: NodeGenProgram,
        NodeSemAssign: NodeGenAssign,
        NodeSemParallel: NodeGenParallel,
        NodeSemPrint: NodeGenPrint,
        NodeSemIf: NodeGenIf,
        NodeSemRepeat: NodeGenRepeat,
        NodeSemService: NodeGenService,
        NodeSemBinary: NodeGenBinary,
        NodeSemUnary: NodeGenUnary,
    }
)
