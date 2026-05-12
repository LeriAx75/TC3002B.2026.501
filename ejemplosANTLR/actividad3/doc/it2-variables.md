---
iteracion: 2
tema: Variables enteras y asignación
tiempo_estimado: 30 min
---

# Iteración 2 — Variables

## Meta

Tu compilador puede ahora guardar valores en variables con nombre y recuperarlos.
Un programa como este debe funcionar:

```
x <-- 10
y <-- 3
print x
print y
```

## Lo que se añade a la gramática

- **Nombres de variable**: una secuencia de letras, números y guiones bajos que empieza
  con letra. Por ejemplo: `x`, `contador`, `valor_final`.
- **Sentencia de asignación**: la forma `nombre <-- expresión` guarda un valor en la variable.
  El operador es `<--` (dos guiones, no uno).
- **Variable como expresión**: escribir el nombre de una variable donde va una expresión
  significa "leer el valor de esa variable".

## Pruebas de aceptación

Genera tus propios programas de prueba y córrelos en QtSPIM.
Tu suite debe cubrir:

- Asignar un valor a una variable e imprimirla
- Asignar dos variables distintas, imprimir ambas en orden
- Reasignar una variable y verificar que `print` muestra el nuevo valor
- Una variable cuyo nombre sea una instrucción de MIPS (ej: `add`, `sub`, `div`) — este caso suele romper compiladores ingenuos; verifica que el tuyo lo maneja

**Trampa silenciosa** — pídele al LLM que genere un programa que lea una variable
sin haberla asignado. ¿Qué hace tu compilador? ¿Debería ser un error?

## Prompt de ejemplo para el LLM

---

> Mi compilador ya genera código para `print` con literales. Ahora necesito variables.
>
> En MIPS, las variables enteras se guardan en la sección `.data` como palabras de 32 bits.
> Cuando se asigna un valor a una variable, hay que almacenarlo en esa dirección de memoria.
> Cuando se lee una variable, hay que cargarla desde esa dirección a un registro.
>
> Necesito que el compilador haga esto automáticamente la primera vez que ve cada variable:
> reservar espacio en `.data` con un valor inicial de 0.

---

## Reflexión (llenar después de terminar esta iteración)

**¿Cómo decidió el modelo reservar espacio para la variable? ¿Dónde queda en el archivo `.asm`?**

> El creador reserva espacio para las variables mediante el método `_ensure_variable`, que mantiene un diccionario `self.variables` para registrar cada nombre de variable y su etiqueta correspondiente. Cuando se encuentra una variable por primera vez (ya sea en una asignación o al cargar su valor), se genera una etiqueta única con el formato `var_nombre` y se añade una directiva `.word 0` a la lista `self.data`, que luego aparecerá en la sección `.data` del archivo `.asm` final. Por ejemplo, si el programa usa una variable llamada `x`, en el ensamblador se verá `var_x: .word 0`, que reserva 4 bytes (una palabra) en memoria inicializados a cero, mientras que en la sección `.text` las instrucciones como `sw $t0, var_x` o `lw $t0, var_x` acceden a esa posición de memoria para leer o escribir el valor de la variable.

**Prueba b <-- 5 ¿Qué se genera, qué hace QtSpim? 

> ori `$8`, `$0`, 5 = li `$t0`, 5 - Carga el valor 5 en registro `$t0`
> lui `$1`, 4097 + sw `$8`, `0($1)` = sw `$t0`, var_b - Guarda el valor 5 en la variable var_b. > 4097 en hexadecimal es 0x1001, que junto con el desplazamiento 0 forma la dirección 0x10010000 (inicio de la sección .data)

**¿Qué pasa si asignas una variable dos veces? 

> Primero carga el valor 5 en el registro `$t0` y lo guarda en la dirección de memoria 0x10010000 correspondiente a var_b, luego inmediatamente después carga el valor 10 en $t0 y lo guarda en la misma dirección, sobrescribiendo el valor anterior.
