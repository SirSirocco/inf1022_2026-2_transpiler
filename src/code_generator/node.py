from src.semantic_analyzer.node import *

_GENERATION: dict[type[Node], type[Node]] = {}


def generation_node(node: Node) -> Node:
    return _GENERATION[type(node)](node)


class LeafGenNumber(Leaf):
    def __init__(self, node: LeafSemNumber):
        self.value = node.value


class LeafGenIdentifier(Leaf):
    def __init__(self, node: LeafSemIdentifier):
        self.value = node.value


class LeafGenString(Leaf):
    def __init__(self, node: LeafSemString):
        self.value = node.value


class LeafGenBoolean(Leaf):
    def __init__(self, node: LeafSemBoolean):
        self.value = node.value


class NodeGenComposite(Node):
    def __init__(self, children: tuple[Node, ...]):
        self.__children = children

    def children(self) -> tuple[Node, ...]:
        return self.__children


class NodeGenProgram(NodeGenComposite):
    def __init__(self, node: NodeSemProgram):
        commands = tuple(generation_node(command) for command in node.children())
        super().__init__(commands)


class NodeGenAssign(NodeGenComposite):
    def __init__(self, node: NodeSemAssign):
        self.identifier = LeafGenIdentifier(node.identifier)
        expression = generation_node(node.children()[1])
        super().__init__((self.identifier, expression))


class NodeGenPrint(NodeGenComposite):
    def __init__(self, node: NodeSemPrint):
        expression = generation_node(node.children()[0])
        super().__init__((expression,))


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


class NodeGenBinary(NodeGenComposite):
    def __init__(self, node: NodeSemBinary):
        self.operator = node.operator
        left = generation_node(node.children()[0])
        right = generation_node(node.children()[1])
        super().__init__((left, right))


class NodeGenUnary(NodeGenComposite):
    def __init__(self, node: NodeSemUnary):
        self.operator = node.operator
        operand = generation_node(node.children()[0])
        super().__init__((operand,))


_GENERATION.update(
    {
        LeafSemNumber: LeafGenNumber,
        LeafSemIdentifier: LeafGenIdentifier,
        LeafSemString: LeafGenString,
        LeafSemBoolean: LeafGenBoolean,
        NodeSemProgram: NodeGenProgram,
        NodeSemAssign: NodeGenAssign,
        NodeSemPrint: NodeGenPrint,
        NodeSemService: NodeGenService,
        NodeSemBinary: NodeGenBinary,
        NodeSemUnary: NodeGenUnary,
    }
)
