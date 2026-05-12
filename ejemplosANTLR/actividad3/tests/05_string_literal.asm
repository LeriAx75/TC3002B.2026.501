.data
str_0: .asciiz "hola mundo"

.text
.globl main
main:
    la $a0, str_0
    li $v0, 4
    syscall
    li $v0, 10
    syscall
