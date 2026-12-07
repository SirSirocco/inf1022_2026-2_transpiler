"""A node's lineno is the lineno of the first symbol of the production that created it,
even when that symbol is not stored in the tree.
A terminal leaf receives the token lineno.
The root keeps the relevant flags.
"""

from src.tree import Leaf, Node


class LeafSyn(Leaf):
    def has_parallel(self) -> bool:
        return False


class LeafSynNumber(LeafSyn):
    def __init__(self, value: int | float, lineno: int):
        self.value = value
        self.lineno = lineno


class LeafSynIdentifier(LeafSyn):
    def __init__(self, value: str, lineno: int):
        self.value = value
        self.lineno = lineno


class LeafSynString(LeafSyn):
    def __init__(self, value: str, lineno: int):
        self.value = value
        self.lineno = lineno


class LeafSynBoolean(LeafSyn):
    def __init__(self, value: bool, lineno: int):
        self.value = value
        self.lineno = lineno


class NodeSynComposite(Node):
    def __init__(self, children: tuple[Node, ...], lineno: int):
        self.__children = children
        self.lineno = lineno

    def children(self) -> tuple[Node, ...]:
        return self.__children

    def has_parallel(self) -> bool:
        return any(child.has_parallel() for child in self.children())


class NodeSynProgram(NodeSynComposite):
    def __init__(self, commands: tuple[Node, ...], lineno: int):
        super().__init__(commands, lineno)
        self.__parallel = self.has_parallel()

    @property
    def parallel(self) -> bool:
        return self.__parallel


class NodeSynAssign(NodeSynComposite):
    def __init__(self, identifier: LeafSynIdentifier, expression: Node, lineno: int):
        self.identifier = identifier
        super().__init__((identifier, expression), lineno)


class NodeSynParallel(NodeSynComposite):
    def __init__(self, services: tuple[Node, ...], lineno: int):
        super().__init__(services, lineno)

    def has_parallel(self) -> bool:
        return True


class NodeSynPrint(NodeSynComposite):
    def __init__(self, expression: Node, lineno: int):
        super().__init__((expression,), lineno)


class NodeSynRepeat(NodeSynComposite):
    def __init__(self, count: Node, commands: tuple[Node, ...], lineno: int):
        self.count = count
        self.commands = commands
        super().__init__((count, *commands), lineno)


class NodeSynIf(NodeSynComposite):
    def __init__(
        self,
        condition: Node,
        then_commands: tuple[Node, ...],
        else_commands: tuple[Node, ...],
        lineno: int,
    ):
        self.condition = condition
        self.then_commands = then_commands
        self.else_commands = else_commands
        super().__init__((condition, *then_commands, *else_commands), lineno)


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
