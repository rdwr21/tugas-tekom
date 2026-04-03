import streamlit as st
import re

st.set_page_config(page_title="Mini Compiler - Parser Aritmatika", layout="centered")

st.title("🧠 Mini Compiler: Parser Aritmatika")
st.write("Masukkan ekspresi matematika, lalu lihat proses parsing dan hasilnya.")

# ======================
# TOKENIZER
# ======================
def tokenize(expr):
    tokens = re.findall(r'\d+|[()+\-*/]', expr)
    return tokens

# ======================
# PARSER
# ======================
class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def eat(self, token):
        if self.current() == token:
            self.pos += 1
        else:
            raise Exception(f"Syntax Error: expected {token}")

    def parse(self):
        node = self.expr()
        if self.current() is not None:
            raise Exception("Syntax Error: token tidak habis")
        return node

    def expr(self):
        node = self.term()
        while self.current() in ('+', '-'):
            op = self.current()
            self.eat(op)
            node = (op, node, self.term())
        return node

    def term(self):
        node = self.factor()
        while self.current() in ('*', '/'):
            op = self.current()
            self.eat(op)
            node = (op, node, self.factor())
        return node

    def factor(self):
        token = self.current()

        if token is None:
            raise Exception("Syntax Error: ekspresi tidak lengkap")

        if token.isdigit():
            self.eat(token)
            return int(token)

        elif token == '(':
            self.eat('(')
            node = self.expr()
            self.eat(')')
            return node

        else:
            raise Exception(f"Syntax Error: token tidak valid -> {token}")

# ======================
# EVALUATOR
# ======================
def evaluate(node):
    if isinstance(node, int):
        return node

    op, left, right = node

    if op == '+':
        return evaluate(left) + evaluate(right)
    elif op == '-':
        return evaluate(left) - evaluate(right)
    elif op == '*':
        return evaluate(left) * evaluate(right)
    elif op == '/':
        return evaluate(left) / evaluate(right)

# ======================
# PRINT AST
# ======================
def print_ast(node):
    if isinstance(node, int):
        return str(node)
    op, left, right = node
    return f"({op} {print_ast(left)} {print_ast(right)})"

# ======================
# UI INPUT
# ======================
expr = st.text_input("✏️ Masukkan ekspresi:", "(3+5)*2")

if st.button("🚀 Parse & Hitung"):
    try:
        tokens = tokenize(expr)
        parser = Parser(tokens)
        ast = parser.parse()

        st.success("✅ Parsing berhasil!")

        st.subheader("🔍 Token")
        st.write(tokens)

        st.subheader("🌳 AST (Abstract Syntax Tree)")
        st.code(print_ast(ast))

        st.subheader("🧮 Hasil Evaluasi")
        st.write(evaluate(ast))

    except Exception as e:
        st.error(f"❌ Error: {e}")