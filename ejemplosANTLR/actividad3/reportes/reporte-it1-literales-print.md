# Iteración 1 — números con diferentes bases y cadenas de texto

## ¿Qué hace el compilador ahora que no hacía antes?

Ahora el compilador puede generar código MIPS para instrucciones `print` con enteros decimales, números escritos en otras bases y cadenas de texto. Esto permite compilar programas RaraLang como `print 42`, `print [FF:16]` y `print "hola"` para ejecutarlos en QtSPIM.

## ¿Qué se agregó a la gramática?

Se agregó soporte para literales numéricos con formato `[dígitos:base]`, donde los dígitos se interpretan según la base indicada. También se agregó soporte para cadenas de texto entre comillas dobles, además de permitir que estos nuevos literales aparezcan después de `print`.

## ¿Qué métodos del Listener se implementaron?

- `exitPrintStmt`: genera el código MIPS correspondiente a cada instrucción `print`, usando `print_int` para números y `print_string` para cadenas.

## ¿Qué decisión técnica tomaste que no estaba explícita en la especificación?

Decidí guardar cada cadena de texto en `.data` con una etiqueta única como `str_0`, `str_1`, etc. Esto evita conflictos cuando hay varios `print` de strings en el mismo programa y permite cargar cada dirección con `la` antes de llamar a la syscall `4`.

## Pruebas que pasan:

- `tests/01_int_literal.rara`: imprime `42`, `0`, `100`, `255` y `255`. Los dos últimos valores verifican que `[FF:16]` y `255` generan el mismo resultado decimal.

## Limitaciones conocidas:

El compilador todavía no maneja variables, expresiones aritméticas, asignaciones, condicionales ni ciclos. Si un número con base contiene dígitos inválidos para esa base, como `[29:2]`, el error ocurre en Python durante la conversión con `int(...)` en lugar de reportarse como un error semántico controlado del compilador.

> *Revisado por Arely. Correcciones: ninguna.*