.data
var_z: .word 0

.text
.globl main
main:
    lw $t0, var_z
    move $a0, $t0
    li $v0, 1
    syscall
    li $a0, 10
    li $v0, 11
    syscall
    li $v0, 10
    syscall
