# Iteración 3 — aritmética básica con + - × ÷.

## ¿Qué hace el compilador ahora que no hacía antes?

Ahora el compilador puede evaluar expresiones aritméticas enteras usando suma, resta, multiplicación y división. Esto permite compilar programas RaraLang que combinan literales, variables y paréntesis, por ejemplo `print 2 + 3 × 4` o `print (x + 2) × (y - 1)`.

## ¿Qué se agregó a la gramática?

Se agregaron operadores binarios para suma `+`, resta `-`, multiplicación `×` y división `÷`. También se agregaron paréntesis para agrupar expresiones, y la gramática quedó organizada para que multiplicación y división tengan mayor precedencia que suma y resta.

## ¿Qué métodos del Listener se implementaron?

- `exitInt`: carga un entero decimal en un registro temporal y lo deja en la pila de valores.
- `exitBased`: convierte un número con base explícita a decimal, lo carga en un registro temporal y lo deja en la pila.
- `exitString`: deja una cadena en la pila de valores para que `print` pueda emitirla como texto.
- `exitVar`: carga desde memoria el valor de una variable y lo deja en un registro temporal.
- `exitAddSub`: toma los operandos derecho e izquierdo desde la pila y genera `add` o `sub`.
- `exitMulDiv`: toma los operandos derecho e izquierdo desde la pila y genera `mult`/`mflo` o `div`/`mflo`.
- `exitAssignStmt`: se actualizó para tomar el resultado ya evaluado desde la pila y guardarlo con `sw`.
- `exitPrintStmt`: se actualizó para imprimir el resultado ya evaluado desde la pila, ya sea entero o cadena.

## ¿Qué decisión técnica tomaste que no estaba explícita en la especificación?

Decidí agregar una verificación en tiempo de ejecución antes de cada división para detectar si el divisor vale cero. Si ocurre, el programa generado salta a una etiqueta de error, imprime `Error: division entre cero` y termina, porque dejar que MIPS continúe producía un resultado engañoso como `0`.

También decidí reutilizar registros temporales liberándolos después de combinar operandos. Esto permite evaluar expresiones más largas sin consumir un registro nuevo para cada operación intermedia.

> NOTA: la identificación de si el divisor vale 0 si se le fue especificado en su instrucción.

## Pruebas que pasan:

- `tests/13_arithmetic_ops.rara`: imprime `13`, `7`, `30` y `3`.
- `tests/14_precedence.rara`: imprime `14`, verificando que `×` tiene mayor precedencia que `+`.
- `tests/15_parentheses.rara`: imprime `20`, verificando que los paréntesis cambian el orden de evaluación.
- `tests/16_nested_arithmetic.rara`: imprime `24`, usando variables, suma, resta, multiplicación y paréntesis.
- `tests/17_division_zero.rara`: imprime `Error: division entre cero` y termina sin imprimir un resultado numérico falso.

## Limitaciones conocidas:

El compilador todavía no maneja operadores unarios, módulo, promedio entero, condicionales ni ciclos. La división entre cero ya se reporta en tiempo de ejecución, pero otros errores semánticos todavía no tienen mensajes propios del compilador; por ejemplo, leer una variable no asignada sigue creando la variable silenciosamente con valor inicial `0`, y usar cadenas dentro de operaciones aritméticas produce un error desde el listener.

> *Revisado por Arely. Correcciones: revisar NOTA.*