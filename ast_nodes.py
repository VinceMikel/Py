class Program:
    def __init__(self, statements):
        self.statements = statements

    def __repr__(self):
        result = "Program\n"
        for stmt in self.statements:
            result += "  " + repr(stmt) + "\n"
        return result


class Assignment:
    def __init__(self, name, value):
        self.name = name
        self.value = value

    def __repr__(self):
        return f"Assignment\n    {self.name}\n    {self.value}"


class Print:
    def __init__(self, expr):
        self.expr = expr

    def __repr__(self):
        return f"Print\n    {self.expr}"


class BinaryOp:
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self):
        return f"BinaryOp({self.op})\n      {self.left}\n      {self.right}"


class Integer:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return str(self.value)


class Identifier:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return self.name