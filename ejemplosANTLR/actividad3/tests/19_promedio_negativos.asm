.data
var_a: .word 0
var_b: .word 0

.text
.globl main
main:
    li $t0, 3
    sub $t0, $zero, $t0
    sw $t0, var_a
    li $t0, 1
    sub $t0, $zero, $t0
    sw $t0, var_b
    lw $t0, var_a
    lw $t1, var_b
    add $t1, $t0, $t1
    sra $t1, $t1, 1
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
