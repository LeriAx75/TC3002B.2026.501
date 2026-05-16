.data
var_x: .word 0
var_y: .word 0

.text
.globl main
main:
    li $t0, 10
    sw $t0, var_x
    li $t0, 3
    sw $t0, var_y
    lw $t0, var_x
    li $t1, 2
    add $t1, $t0, $t1
    lw $t0, var_y
    li $t2, 1
    sub $t2, $t0, $t2
    mult $t1, $t2
    mflo $t2
    move $a0, $t2
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
