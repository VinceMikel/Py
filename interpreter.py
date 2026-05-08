from ast_nodes import *

class Interpreter:
    def __init__(self):
        self.variables = {}

    def visit(self, node):
        method_name = f"visit_{type(node).__name__}"
        method = getattr(self, method_name, self.no_visit_method)
        return method(node)

    def no_visit_method(self, node):
        raise Exception(f"No visit_{type(node).__name__} method defined")

    def visit_Program(self, node):
        for statement in node.statements:
            self.visit(statement)

    def visit_Assignment(self, node):
        value = self.visit(node.value)
        self.variables[node.name] = value

    def visit_Print(self, node):
        value = self.visit(node.expr)
        print(value)

    def visit_BinaryOp(self, node):
        left = self.visit(node.left)
        right = self.visit(node.right)

        if node.op == "PLUS":
            return left + right

        elif node.op == "MINUS":
            return left - right

        elif node.op == "STAR":
            return left * right

        elif node.op == "SLASH":
            return left / right

        else:
            raise Exception(f"Unknown operator {node.op}")

    def visit_Integer(self, node):
        return node.value

    def visit_Identifier(self, node):
        if node.name in self.variables:
            return self.variables[node.name]

        raise Exception(f"Undefined variable '{node.name}'")