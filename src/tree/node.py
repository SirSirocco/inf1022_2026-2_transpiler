from abc import ABC, abstractmethod


class Node(ABC):
    """Component of the Composite pattern."""

    @abstractmethod
    def children(self) -> tuple[Node, ...]:
        pass


class Leaf(Node):
    """Leaf of the Composite pattern."""

    def children(self) -> tuple[Node, ...]:
        return ()
