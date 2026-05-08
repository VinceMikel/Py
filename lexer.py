class Token:
    def __init__(self, type_, value):
        self.type = type_
        self.value = value

    def __repr__(self):
        return f"{self.type}({self.value})"


class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = 0

    def current_char(self):
        if self.pos >= len(self.text):
            return None
        return self.text[self.pos]

    def advance(self):
        self.pos += 1

    def skip_whitespace(self):
        while self.current_char() and self.current_char().isspace():
            self.advance()

    def number(self):
        result = ""
        while self.current_char() and self.current_char().isdigit():
            result += self.current_char()
            self.advance()
        return Token("INTEGER", int(result))

    def identifier(self):
        result = ""
        while self.current_char() and self.current_char().isalnum():
            result += self.current_char()
            self.advance()

        if result == "print":
            return Token("PRINT", result)

        return Token("IDENTIFIER", result)

    def get_tokens(self):
        tokens = []

        while self.current_char():
            char = self.current_char()

            if char.isspace():
                self.skip_whitespace()

            elif char.isdigit():
                tokens.append(self.number())

            elif char.isalpha():
                tokens.append(self.identifier())

            elif char == "+":
                tokens.append(Token("PLUS", "+"))
                self.advance()

            elif char == "-":
                tokens.append(Token("MINUS", "-"))
                self.advance()

            elif char == "*":
                tokens.append(Token("STAR", "*"))
                self.advance()

            elif char == "/":
                tokens.append(Token("SLASH", "/"))
                self.advance()

            elif char == "=":
                tokens.append(Token("EQUAL", "="))
                self.advance()

            elif char == ";":
                tokens.append(Token("SEMICOLON", ";"))
                self.advance()

            elif char == "(":
                tokens.append(Token("LPAREN", "("))
                self.advance()

            elif char == ")":
                tokens.append(Token("RPAREN", ")"))
                self.advance()

            else:
                raise Exception(f"Unknown character: {char}")

        tokens.append(Token("EOF", None))
        return tokens