from antlr.RaraLangListener import RaraLangListener


class MIPSListener(RaraLangListener):
    def __init__(self):
        self.data = []
        self.text = [
            ".globl main",
            "main:",
        ]
        self.string_count = 0
        self.variables = {}

    def exitPrintStmt(self, ctx):
        expr = ctx.expr()
        value = expr.getText()

        if self._is_string(expr):
            label = self._add_string(value)
            self.text.extend([
                f"    la $a0, {label}",
                "    li $v0, 4",
                "    syscall",
            ])
        else:
            self._load_expr(expr)
            self.text.extend([
                "    move $a0, $t0",
                "    li $v0, 1",
                "    syscall",
                "    li $a0, 10",
                "    li $v0, 11",
                "    syscall",
            ])

    def exitAssignStmt(self, ctx):
        name = ctx.ID().getText()
        label = self._ensure_variable(name)
        self._load_expr(ctx.expr())
        self.text.append(f"    sw $t0, {label}")

    def output(self):
        lines = [".data"]
        lines.extend(self.data)
        lines.extend([
            "",
            ".text",
        ])
        lines.extend(self.text)
        lines.extend([
            "    li $v0, 10",
            "    syscall",
        ])
        return "\n".join(lines) + "\n"

    def _add_string(self, token):
        label = f"str_{self.string_count}"
        self.string_count += 1
        self.data.append(f'{label}: .asciiz {token}')
        return label

    def _ensure_variable(self, name):
        if name not in self.variables:
            label = f"var_{name}"
            self.variables[name] = label
            self.data.append(f"{label}: .word 0")
        return self.variables[name]

    def _load_expr(self, ctx):
        token = ctx.getText()

        if token.startswith('"'):
            raise ValueError("No se puede usar una cadena como valor entero")

        if token[0].isalpha():
            label = self._ensure_variable(token)
            self.text.append(f"    lw $t0, {label}")
        else:
            number = self._parse_number(token)
            self.text.append(f"    li $t0, {number}")

    def _is_string(self, ctx):
        return ctx.getText().startswith('"')

    def _parse_number(self, token):
        if token.startswith("[") and token.endswith("]"):
            digits, base = token[1:-1].split(":")
            return int(digits, int(base))
        return int(token)
