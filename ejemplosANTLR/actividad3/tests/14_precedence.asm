.data

.text
.globl main
main:
    li $t0, 2
    li $t1, 3
    li $t2, 4
    mult $t1, $t2
    mflo $t2
    add $t2, $t0, $t2
    move $a0, $t2
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
