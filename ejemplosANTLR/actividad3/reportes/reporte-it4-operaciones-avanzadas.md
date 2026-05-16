# Iteración 4 — operaciones avanzadas.

## ¿Qué hace el compilador ahora que no hacía antes?

Ahora el compilador puede compilar expresiones enteras con operadores Unicode avanzados: módulo, doble más, promedio entero y negación unaria. Esto permite escribir programas RaraLang como `print 10 ⊞ 3`, `print 4 ⊠ 5`, `print 7 ≈ 3` y `print ±8`, generando código MIPS específico para cada operación.

También puede calcular promedios enteros con números negativos usando desplazamiento aritmético a la derecha, de modo que el resultado se redondea hacia abajo en lugar de truncarse hacia cero.

## ¿Qué se agregó a la gramática?

Se agregaron tres operadores binarios nuevos para expresiones enteras: `⊞` para obtener el residuo de una división, `⊠` para calcular `2*a + b`, y `≈` para calcular el promedio entero de dos expresiones. Estos operadores se aceptan en expresiones del mismo estilo que `+` y `-`.

También se agregó la negación unaria antes de una expresión. El lenguaje acepta `± expr` como forma principal de negación, y también acepta `- expr` para poder escribir literales negativos de manera natural en pruebas y asignaciones.

## ¿Qué métodos del Listener se implementaron?

- `exitAddSub`: se extendió para manejar `⊞`, `⊠` y `≈`, además de las operaciones anteriores `+` y `-`.
- `exitNeg`: toma el valor entero ya evaluado en el tope de la pila y lo convierte en su negativo usando `0 - valor`.

## ¿Qué decisión técnica tomaste que no estaba explícita en la especificación?

Decidí aceptar `- expr` como alias de `± expr`. La especificación pedía el operador unario `±`, pero en las pruebas de promedios negativos es natural escribir asignaciones como `a <-- -3`; si la gramática no acepta ese caso, el parser puede recuperarse de forma silenciosa y producir resultados engañosos.

También decidí reutilizar el manejador de división entre cero para `⊞`, porque módulo usa la instrucción `div` igual que la división entera. Si el divisor vale cero, el programa generado salta al mismo mensaje de error en tiempo de ejecución.

## Pruebas que pasan:

- `tests/18_unicode_ops.rara`: imprime `1`, `13`, `5`, `-2`, `-8`, `5` y `15`.
- `tests/19_promedio_negativos.rara`: imprime `-2`, verificando el promedio entero con operandos negativos.

## Limitaciones conocidas:

El compilador todavía no reporta todos los errores semánticos de forma controlada. Por ejemplo, usar una cadena dentro de una operación aritmética termina en un error del listener, y leer una variable no asignada todavía la reserva con valor inicial `0`.

La precedencia de los operadores Unicode queda definida por el orden de alternativas de la gramática, por lo que expresiones mezcladas pueden necesitar paréntesis para dejar clara la intención. Además, no se detecta overflow aritmético en suma, resta, multiplicación, doble más ni promedio.

> *Revisado por Arely. Correcciones: ninguna.*