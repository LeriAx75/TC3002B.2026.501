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
        self.value_stack = []
        self.free_registers = [f"$t{i}" for i in range(9, -1, -1)]
        self.needs_division_zero_handler = False

    def exitPrintStmt(self, ctx):
        value = self._pop_value()

        if value["type"] == "string":
            label = self._add_string(value["token"])
            self.text.extend([
                f"    la $a0, {label}",
                "    li $v0, 4",
                "    syscall",
            ])
        else:
            self.text.extend([
                f"    move $a0, {value['reg']}",
                "    li $v0, 1",
                "    syscall",
                "    li $a0, 10",
                "    li $v0, 11",
                "    syscall",
            ])
            self._release_register(value["reg"])

    def exitAssignStmt(self, ctx):
        name = ctx.ID().getText()
        label = self._ensure_variable(name)
        value = self._pop_int()
        self.text.append(f"    sw {value['reg']}, {label}")
        self._release_register(value["reg"])

    def exitInt(self, ctx):
        self._push_number(ctx.getText())

    def exitBased(self, ctx):
        self._push_number(ctx.getText())

    def exitString(self, ctx):
        self.value_stack.append({
            "type": "string",
            "token": ctx.getText(),
        })

    def exitVar(self, ctx):
        name = ctx.getText()
        label = self._ensure_variable(name)
        reg = self._claim_register()
        self.text.append(f"    lw {reg}, {label}")
        self._push_int(reg)

    def exitAddSub(self, ctx):
        right = self._pop_int()
        left = self._pop_int()
        dest = self._claim_result_register(left["reg"], right["reg"])
        op = ctx.op.text

        if op == "+":
            self.text.append(f"    add {dest}, {left['reg']}, {right['reg']}")
        elif op == "-":
            self.text.append(f"    sub {dest}, {left['reg']}, {right['reg']}")
        elif op == "⊞":
            self.needs_division_zero_handler = True
            self.text.extend([
                f"    beq {right['reg']}, $zero, division_zero_error",
                f"    div {left['reg']}, {right['reg']}",
                f"    mfhi {dest}",
            ])
        elif op == "⊠":
            if dest == right["reg"]:
                temp = self._claim_register()
                self.text.extend([
                    f"    sll {temp}, {left['reg']}, 1",
                    f"    add {dest}, {temp}, {right['reg']}",
                ])
                if temp not in (left["reg"], right["reg"], dest):
                    self._release_register(temp)
            else:
                self.text.extend([
                    f"    sll {dest}, {left['reg']}, 1",
                    f"    add {dest}, {dest}, {right['reg']}",
                ])
        elif op == "≈":
            self.text.extend([
                f"    add {dest}, {left['reg']}, {right['reg']}",
                f"    sra {dest}, {dest}, 1",
            ])
        else:
            raise ValueError(f"Operador entero no soportado: {op}")

        self._release_binary_registers(left["reg"], right["reg"], dest)
        self._push_int(dest)

    def exitMulDiv(self, ctx):
        right = self._pop_int()
        left = self._pop_int()
        dest = self._claim_result_register(left["reg"], right["reg"])
        op = ctx.op.text

        if op == "×":
            self.text.extend([
                f"    mult {left['reg']}, {right['reg']}",
                f"    mflo {dest}",
            ])
        else:
            self.needs_division_zero_handler = True
            self.text.extend([
                f"    beq {right['reg']}, $zero, division_zero_error",
                f"    div {left['reg']}, {right['reg']}",
                f"    mflo {dest}",
            ])

        self._release_binary_registers(left["reg"], right["reg"], dest)
        self._push_int(dest)

    def exitNeg(self, ctx):
        value = self._pop_int()
        self.text.append(f"    sub {value['reg']}, $zero, {value['reg']}")
        self._push_int(value["reg"])

    def output(self):
        lines = [".data"]
        lines.extend(self.data)
        if self.needs_division_zero_handler:
            lines.append('division_zero_msg: .asciiz "Error: division entre cero\\n"')
        lines.extend([
            "",
            ".text",
        ])
        lines.extend(self.text)
        lines.extend([
            "    li $v0, 10",
            "    syscall",
        ])
        if self.needs_division_zero_handler:
            lines.extend([
                "",
                "division_zero_error:",
                "    la $a0, division_zero_msg",
                "    li $v0, 4",
                "    syscall",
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

    def _push_number(self, token):
        reg = self._claim_register()
        number = self._parse_number(token)
        self.text.append(f"    li {reg}, {number}")
        self._push_int(reg)

    def _push_int(self, reg):
        self.value_stack.append({
            "type": "int",
            "reg": reg,
        })

    def _pop_value(self):
        if not self.value_stack:
            raise ValueError("La pila de valores esta vacia")
        return self.value_stack.pop()

    def _pop_int(self):
        value = self._pop_value()
        if value["type"] != "int":
            raise ValueError("No se puede usar una cadena como valor entero")
        return value

    def _claim_register(self):
        if not self.free_registers:
            raise ValueError("No hay registros temporales disponibles")
        return self.free_registers.pop()

    def _claim_result_register(self, left_reg, right_reg):
        self._release_register(left_reg)
        self._release_register(right_reg)
        return self._claim_register()

    def _release_binary_registers(self, left_reg, right_reg, dest):
        for reg in (left_reg, right_reg):
            if reg != dest:
                self._release_register(reg)

    def _release_register(self, reg):
        if reg not in self.free_registers:
            self.free_registers.append(reg)

    def _parse_number(self, token):
        if token.startswith("[") and token.endswith("]"):
            digits, base = token[1:-1].split(":")
            return int(digits, int(base))
        return int(token)
