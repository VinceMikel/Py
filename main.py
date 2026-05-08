from lexer import Lexer
from parser import Parser
from interpreter import Interpreter

filename = "test.ml"

with open(filename, "r") as f:
    text = f.read()

# Lexer
lexer = Lexer(text)
tokens = lexer.get_tokens()

# Parser
parser = Parser(tokens)
ast = parser.parse()

# Print AST
print("=== AST ===")
print(ast)

# Interpreter
print("=== OUTPUT ===")
interpreter = Interpreter()
interpreter.visit(ast)