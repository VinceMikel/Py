from ast_nodes import *

class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        return self.tokens[self.pos]

    def eat(self, type_):
        if self.current().type == type_:
            self.pos += 1
        else:
            raise Exception(f"Expected {type_}, got {self.current().type}")

    def parse(self):
        statements = []
        while self.current().type != "EOF":
            statements.append(self.statement())
        return Program(statements)

    def statement(self):
        if self.current().type == "IDENTIFIER":
            return self.assignment()
        elif self.current().type == "PRINT":
            return self.print_stmt()
        else:
            raise Exception("Invalid statement")

    def assignment(self):
        name = self.current().value
        self.eat("IDENTIFIER")
        self.eat("EQUAL")
        expr = self.expression()
        self.eat("SEMICOLON")
        return Assignment(name, expr)

    def print_stmt(self):
        self.eat("PRINT")
        expr = self.expression()
        self.eat("SEMICOLON")
        return Print(expr)

    def expression(self):
        node = self.term()

        while self.current().type in ("PLUS", "MINUS"):
            op = self.current().type
            self.eat(op)
            node = BinaryOp(node, op, self.term())

        return node

    def term(self):
        node = self.factor()

        while self.current().type in ("STAR", "SLASH"):
            op = self.current().type
            self.eat(op)
            node = BinaryOp(node, op, self.factor())

        return node

    def factor(self):
        token = self.current()

        if token.type == "INTEGER":
            self.eat("INTEGER")
            return Integer(token.value)

        elif token.type == "IDENTIFIER":
            self.eat("IDENTIFIER")
            return Identifier(token.value)

        elif token.type == "LPAREN":
            self.eat("LPAREN")
            node = self.expression()
            self.eat("RPAREN")
            return node

        else:
            raise Exception("Invalid factor")