# Iteración 2 — guardar y acceder a variables

## ¿Qué hace el compilador ahora que no hacía antes?

Ahora el compilador puede guardar valores enteros en variables con nombre y leer esos valores después dentro de una expresión. Esto permite compilar programas RaraLang con asignaciones como `x <-- 10` y lecturas como `print x`, algo que antes no era posible porque solo se aceptaban literales directamente en `print`.

## ¿Qué se agregó a la gramática?

Se agregó el concepto de identificador para representar nombres de variable formados por letras, números y guiones bajos, empezando con una letra. También se agregó una sentencia de asignación con el operador `<--`, y se permitió usar el nombre de una variable como expresión para indicar que debe leerse su valor almacenado.

## ¿Qué métodos del Listener se implementaron?

- `exitAssignStmt`: genera el código MIPS para evaluar la expresión del lado derecho y guardar el resultado en la dirección de memoria de la variable con `sw`.
- `exitPrintStmt`: se actualizó para que, además de imprimir literales, pueda leer variables desde memoria con `lw` antes de imprimirlas como enteros.

## ¿Qué decisión técnica tomaste que no estaba explícita en la especificación?

Decidí que las etiquetas MIPS de variables no usen directamente el nombre escrito en RaraLang, sino un prefijo `var_`, por ejemplo `add` se guarda como `var_add`. Esto evita conflictos cuando una variable tiene el mismo nombre que una instrucción de MIPS, como `add`, `sub` o `div`.

También decidí reservar automáticamente una variable incluso si se lee antes de asignarse. En ese caso queda inicializada como `.word 0`, por lo que `print z` imprime `0` en lugar de producir un error. 

>NOTA: esto auque si se implementó si fue especificado en su instrucción. Además no menciona que decidió leer el doc de it2 y se basó en el a pesar de que no se lo insytruí.

## Pruebas que pasan:

- `tests/07_variable_assign.rara`: asigna `x <-- 10` e imprime `10`.
- `tests/08_two_variables.rara`: asigna `x <-- 10` y `y <-- 3`, e imprime `10` y `3` en ese orden.
- `tests/09_reassign_variable.rara`: asigna `x <-- 10`, luego `x <-- 20`, e imprime `20`.
- `tests/10_mips_keyword_variable.rara`: usa `add` como nombre de variable, asigna `7` e imprime `7`.
- `tests/11_read_unassigned_variable.rara`: lee `z` sin asignarla antes; el compilador reserva `z` con valor inicial `0` e imprime `0`.

## Limitaciones conocidas:

El compilador todavía no maneja expresiones aritméticas, operaciones entre variables, condicionales, ciclos ni tipos distintos de enteros y cadenas impresas directamente. Leer una variable no asignada no se reporta como error; se reserva silenciosamente con valor inicial `0`, lo cual puede ocultar errores en programas RaraLang.

Además, si se intenta asignar una cadena a una variable entera, el compilador produce un error de Python en el listener en lugar de reportar un error semántico propio del compilador.

> *Revisado por Arely. Correcciones: buscar NOTA.*
