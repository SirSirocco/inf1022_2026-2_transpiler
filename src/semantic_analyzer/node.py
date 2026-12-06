from src.parser.node import *

_SEMANTIC: dict[type[Node], type[Node]] = {}


def semantic_node(node: Node) -> Node:
    return _SEMANTIC[type(node)](node)


class LeafSemNumber(Leaf):
    def __init__(self, node: LeafSynNumber):
        self.value = node.value


class LeafSemIdentifier(Leaf):
    def __init__(self, node: LeafSynIdentifier):
        self.value = node.value


class LeafSemString(Leaf):
    def __init__(self, node: LeafSynString):
        self.value = node.value


class LeafSemBoolean(Leaf):
    def __init__(self, node: LeafSynBoolean):
        self.value = node.value


class NodeSemComposite(Node):
    def __init__(self, children: tuple[Node, ...]):
        self.__children = children

    def children(self) -> tuple[Node, ...]:
        return self.__children


class NodeSemProgram(NodeSemComposite):
    def __init__(self, node: NodeSynProgram):
        commands = tuple(semantic_node(command) for command in node.children())
        super().__init__(commands)


class NodeSemAssign(NodeSemComposite):
    def __init__(self, node: NodeSynAssign):
        self.identifier = LeafSemIdentifier(node.identifier)
        expression = semantic_node(node.children()[1])
        super().__init__((self.identifier, expression))


class NodeSemPrint(NodeSemComposite):
    def __init__(self, node: NodeSynPrint):
        expression = semantic_node(node.children()[0])
        super().__init__((expression,))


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

        super().__init__(children)


class NodeSemBinary(NodeSemComposite):
    def __init__(self, node: NodeSynBinary):
        self.operator = node.operator
        left = semantic_node(node.children()[0])
        right = semantic_node(node.children()[1])
        super().__init__((left, right))


class NodeSemUnary(NodeSemComposite):
    def __init__(self, node: NodeSynUnary):
        self.operator = node.operator
        operand = semantic_node(node.children()[0])
        super().__init__((operand,))


_SEMANTIC.update(
    {
        LeafSynNumber: LeafSemNumber,
        LeafSynIdentifier: LeafSemIdentifier,
        LeafSynString: LeafSemString,
        LeafSynBoolean: LeafSemBoolean,
        NodeSynProgram: NodeSemProgram,
        NodeSynAssign: NodeSemAssign,
        NodeSynPrint: NodeSemPrint,
        NodeSynService: NodeSemService,
        NodeSynBinary: NodeSemBinary,
        NodeSynUnary: NodeSemUnary,
    }
)
