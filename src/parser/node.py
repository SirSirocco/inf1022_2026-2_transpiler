from src.tree import Leaf, Node


class LeafSynNumber(Leaf):
    def __init__(self, value: int | float):
        self.value = value


class LeafSynIdentifier(Leaf):
    def __init__(self, value: str):
        self.value = value


class LeafSynString(Leaf):
    def __init__(self, value: str):
        self.value = value


class LeafSynBoolean(Leaf):
    def __init__(self, value: bool):
        self.value = value


class NodeSynComposite(Node):
    def __init__(self, children: tuple[Node, ...]):
        self.__children = children

    def children(self) -> tuple[Node, ...]:
        return self.__children


class NodeSynProgram(NodeSynComposite):
    def __init__(self, commands: tuple[Node, ...]):
        super().__init__(commands)


class NodeSynAssign(NodeSynComposite):
    def __init__(self, identifier: LeafSynIdentifier, expression: Node):
        self.identifier = identifier
        super().__init__((identifier, expression))


class NodeSynParallel(NodeSynComposite):
    def __init__(self, services: tuple[Node, ...]):
        super().__init__(services)


class NodeSynPrint(NodeSynComposite):
    def __init__(self, expression: Node):
        super().__init__((expression,))


class NodeSynService(NodeSynComposite):
    def __init__(
        self,
        function_identifier: LeafSynIdentifier,
        arguments: tuple[Node, ...],
        target: LeafSynIdentifier | None,
    ):
        self.function_identifier = function_identifier
        self.arguments = arguments
        self.target = target
        children = (function_identifier, *arguments)

        if target is not None:
            children = children + (target,)

        super().__init__(children)


class NodeSynBinary(NodeSynComposite):
    def __init__(self, left: Node, operator: str, right: Node):
        self.operator = operator
        super().__init__((left, right))


class NodeSynUnary(NodeSynComposite):
    def __init__(self, operator: str, operand: Node):
        self.operator = operator
        super().__init__((operand,))
