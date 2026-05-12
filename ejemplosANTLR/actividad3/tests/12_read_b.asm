.data
var_b: .word 0

.text
.globl main
main:
    li $t0, 5
    sw $t0, var_b
    li $t0, 10
    sw $t0, var_b
    li $v0, 10
    syscall
