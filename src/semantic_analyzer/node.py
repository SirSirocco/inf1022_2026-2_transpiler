from src.parser.node import *

_SEMANTIC: dict[type[Node], type[Node]] = {}


def semantic_node(node: Node) -> Node:
    return _SEMANTIC[type(node)](node)


class LeafSemNumber(Leaf):
    def __init__(self, node: LeafSynNumber):
        self.value = node.value
        self.lineno = node.lineno


class LeafSemIdentifier(Leaf):
    def __init__(self, node: LeafSynIdentifier):
        self.value = node.value
        self.lineno = node.lineno


class LeafSemString(Leaf):
    def __init__(self, node: LeafSynString):
        self.value = node.value
        self.lineno = node.lineno


class LeafSemBoolean(Leaf):
    def __init__(self, node: LeafSynBoolean):
        self.value = node.value
        self.lineno = node.lineno


class NodeSemComposite(Node):
    def __init__(self, children: tuple[Node, ...], lineno: int):
        self.__children = children
        self.lineno = lineno

    def children(self) -> tuple[Node, ...]:
        return self.__children


class NodeSemProgram(NodeSemComposite):
    def __init__(self, node: NodeSynProgram):
        commands = tuple(semantic_node(command) for command in node.children())
        super().__init__(commands, node.lineno)
        self.__parallel = node.parallel

    @property
    def parallel(self) -> bool:
        return self.__parallel


class NodeSemAssign(NodeSemComposite):
    def __init__(self, node: NodeSynAssign):
        self.identifier = LeafSemIdentifier(node.identifier)
        expression = semantic_node(node.children()[1])
        super().__init__((self.identifier, expression), node.lineno)


class NodeSemParallel(NodeSemComposite):
    def __init__(self, node: NodeSynParallel):
        services = tuple(semantic_node(service) for service in node.children())
        super().__init__(services, node.lineno)


class NodeSemPrint(NodeSemComposite):
    def __init__(self, node: NodeSynPrint):
        expression = semantic_node(node.children()[0])
        super().__init__((expression,), node.lineno)


class NodeSemRepeat(NodeSemComposite):
    def __init__(self, node: NodeSynRepeat):
        count = semantic_node(node.count)
        commands = tuple(semantic_node(command) for command in node.commands)
        self.count = count
        self.commands = commands
        super().__init__((count, *commands), node.lineno)


class NodeSemIf(NodeSemComposite):
    def __init__(self, node: NodeSynIf):
        condition = semantic_node(node.condition)
        then_commands = tuple(semantic_node(command) for command in node.then_commands)
        else_commands = tuple(semantic_node(command) for command in node.else_commands)
        self.condition = condition
        self.then_commands = then_commands
        self.else_commands = else_commands
        super().__init__((condition, *then_commands, *else_commands), node.lineno)


class NodeSemService(NodeSemComposite):
    def __init__(self, node: NodeSynService):
        self.function_identifier = LeafSemIdentifier(node.function_identifier)
        syntax_children = node.children()

        if node.target is None:
            argument_nodes = syntax_children[1:]
        else:
            argument_nodes = syntax_children[1:-1]

        self.arguments = tuple(semantic_node(argument) for argument in argument_nodes)
        self.target = None if node.target is None else LeafSemIdentifier(node.target)
        children = (self.function_identifier, *self.arguments)

        if self.target is not None:
            children = children + (self.target,)

        super().__init__(children, node.lineno)


class NodeSemBinary(NodeSemComposite):
    def __init__(self, node: NodeSynBinary):
        self.operator = node.operator
        left = semantic_node(node.children()[0])
        right = semantic_node(node.children()[1])
        super().__init__((left, right), node.lineno)


class NodeSemUnary(NodeSemComposite):
    def __init__(self, node: NodeSynUnary):
        self.operator = node.operator
        operand = semantic_node(node.children()[0])
        super().__init__((operand,), node.lineno)


_SEMANTIC.update(
    {
        LeafSynNumber: LeafSemNumber,
        LeafSynIdentifier: LeafSemIdentifier,
        LeafSynString: LeafSemString,
        LeafSynBoolean: LeafSemBoolean,
        NodeSynProgram: NodeSemProgram,
        NodeSynAssign: NodeSemAssign,
        NodeSynParallel: NodeSemParallel,
        NodeSynPrint: NodeSemPrint,
        NodeSynRepeat: NodeSemRepeat,
        NodeSynIf: NodeSemIf,
        NodeSynService: NodeSemService,
        NodeSynBinary: NodeSemBinary,
        NodeSynUnary: NodeSemUnary,
    }
)
