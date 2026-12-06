"""A node's lineno is the lineno of the first symbol of the production that created it,
even when that symbol is not stored in the tree.
A terminal leaf receives the token lineno.
"""

from src.tree import Leaf, Node


class LeafSynNumber(Leaf):
    def __init__(self, value: int | float, lineno: int):
        self.value = value
        self.lineno = lineno


class LeafSynIdentifier(Leaf):
    def __init__(self, value: str, lineno: int):
        self.value = value
        self.lineno = lineno


class LeafSynString(Leaf):
    def __init__(self, value: str, lineno: int):
        self.value = value
        self.lineno = lineno


class LeafSynBoolean(Leaf):
    def __init__(self, value: bool, lineno: int):
        self.value = value
        self.lineno = lineno


class NodeSynComposite(Node):
    def __init__(self, children: tuple[Node, ...], lineno: int):
        self.__children = children
        self.lineno = lineno

    def children(self) -> tuple[Node, ...]:
        return self.__children


class NodeSynProgram(NodeSynComposite):
    def __init__(self, commands: tuple[Node, ...], lineno: int):
        super().__init__(commands, lineno)


class NodeSynAssign(NodeSynComposite):
    def __init__(self, identifier: LeafSynIdentifier, expression: Node, lineno: int):
        self.identifier = identifier
        super().__init__((identifier, expression), lineno)


class NodeSynParallel(NodeSynComposite):
    def __init__(self, services: tuple[Node, ...], lineno: int):
        super().__init__(services, lineno)


class NodeSynPrint(NodeSynComposite):
    def __init__(self, expression: Node, lineno: int):
        super().__init__((expression,), lineno)


class NodeSynService(NodeSynComposite):
    def __init__(
        self,
        function_identifier: LeafSynIdentifier,
        arguments: tuple[Node, ...],
        target: LeafSynIdentifier | None,
        lineno: int,
    ):
        self.function_identifier = function_identifier
        self.arguments = arguments
        self.target = target
        children = (function_identifier, *arguments)

        if target is not None:
            children = children + (target,)

        super().__init__(children, lineno)


class NodeSynBinary(NodeSynComposite):
    def __init__(self, left: Node, operator: str, right: Node, lineno: int):
        self.operator = operator
        super().__init__((left, right), lineno)


class NodeSynUnary(NodeSynComposite):
    def __init__(self, operator: str, operand: Node, lineno: int):
        self.operator = operator
        super().__init__((operand,), lineno)
