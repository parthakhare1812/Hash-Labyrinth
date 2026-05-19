import random

OPERATORS = ["+", "-", "*"]


class Node:

    def __init__(self, value):

        self.value = value
        self.left = None
        self.right = None


class ExpressionTree:

    def generate_tree(self, depth=3):

        if depth == 0:
            return Node(random.randint(1, 9))

        node = Node(random.choice(OPERATORS))

        node.left = self.generate_tree(depth - 1)
        node.right = self.generate_tree(depth - 1)

        return node

    def evaluate(self, node):

        if isinstance(node.value, int):
            return node.value

        left = self.evaluate(node.left)
        right = self.evaluate(node.right)

        if node.value == "+":
            return left + right

        if node.value == "-":
            return left - right

        if node.value == "*":
            return left * right

    def to_string(self, node):

        if isinstance(node.value, int):
            return str(node.value)

        return f"({self.to_string(node.left)} {node.value} {self.to_string(node.right)})"