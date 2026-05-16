.data
var_x: .word 0
var_y: .word 0
division_zero_msg: .asciiz "Error: division entre cero\n"

.text
.globl main
main:
    li $t0, 10
    sw $t0, var_x
    li $t0, 0
    sw $t0, var_y
    lw $t0, var_x
    lw $t1, var_y
    beq $t1, $zero, division_zero_error
    div $t0, $t1
    mflo $t1
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall

division_zero_error:
    la $a0, division_zero_msg
    li $v0, 4
    syscall
    li $v0, 10
    syscall
