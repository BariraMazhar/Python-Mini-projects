import re

# Define token types using regex
token_specification = [
    ("NUMBER",   r'\d+(\.\d*)?'),   # Integer or decimal number
    ("ID",       r'[A-Za-z_]\w*'), # Identifiers
    ("OP",       r'[+\-*/=]'),     # Arithmetic operators
    ("LPAREN",   r'\('),           # Left Parenthesis
    ("RPAREN",   r'\)'),           # Right Parenthesis
    ("SEMI",     r';'),            # Semicolon
    ("SKIP",     r'[ \t]+'),       # Skip spaces/tabs
    ("MISMATCH", r'.'),            # Any other character (error)
]

# Build the regex
tok_regex = '|'.join(f'(?P<{name}>{pattern})' for name, pattern in token_specification)

def tokenize(code):
    tokens = []
    for mo in re.finditer(tok_regex, code):
        kind = mo.lastgroup
        value = mo.group()
        if kind == "NUMBER":
            value = float(value) if "." in value else int(value)
            tokens.append((kind, value))
        elif kind == "ID":
            tokens.append((kind, value))
        elif kind == "OP":
            tokens.append((kind, value))
        elif kind == "LPAREN" or kind == "RPAREN" or kind == "SEMI":
            tokens.append((kind, value))
        elif kind == "SKIP":
            continue
        elif kind == "MISMATCH":
            raise RuntimeError(f"Unexpected character: {value}")
    return tokens


# Example run
if __name__ == "__main__":
    code = input("Enter expression: ")
    print("Input Code:", code)
    tokens = tokenize(code)
    print("Tokens:")
    for token in tokens:
        print(token)
