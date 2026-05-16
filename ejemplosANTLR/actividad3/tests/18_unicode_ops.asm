.data
division_zero_msg: .asciiz "Error: division entre cero\n"

.text
.globl main
main:
    li $t0, 10
    li $t1, 3
    beq $t1, $zero, division_zero_error
    div $t0, $t1
    mfhi $t1
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t1, 4
    li $t0, 5
    sll $t1, $t1, 1
    add $t0, $t1, $t0
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t0, 7
    li $t1, 3
    add $t1, $t0, $t1
    sra $t1, $t1, 1
    move $a0, $t1
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t1, 3
    sub $t1, $zero, $t1
    li $t0, 1
    sub $t0, $zero, $t0
    add $t0, $t1, $t0
    sra $t0, $t0, 1
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t0, 8
    sub $t0, $zero, $t0
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t0, 5
    sub $t0, $zero, $t0
    sub $t0, $zero, $t0
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $t0, 2
    li $t1, 3
    add $t1, $t0, $t1
    li $t0, 5
    sll $t1, $t1, 1
    add $t0, $t1, $t0
    move $a0, $t0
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
