# Ejercicio 3. La Teoría de la Computación en los compiladores

Un compilador traduce un programa escrito en un lenguaje fuente a un programa equivalente en un lenguaje
destino. Aho, Lam, Sethi y Ullman (2007, sección 1.2) lo dividen en una parte de **análisis** (front end),
que entiende el programa fuente, y una de **síntesis** (back end), que construye el programa destino.

```text
programa fuente
   │  caracteres
   ▼
[1] análisis léxico ─────────────── expresiones regulares, autómatas finitos
   │  tokens  (id, +, num, …)
   ▼
[2] análisis sintáctico ──────────── gramáticas independientes del contexto, autómatas de pila
   │  árbol sintáctico
   ▼
[3] análisis semántico ───────────── gramáticas con atributos; límite: indecidibilidad (Rice)
   │  árbol con tipos
   ▼
[4] código intermedio ───────────── traducción dirigida por la sintaxis (transductores)
   │  código de tres direcciones
   ▼
[5] optimización ─────────────────── análisis de flujo de datos (retículas); límite: Rice
   │
   ▼
[6] generación de código ─────────── coloración de gráficas (NP-completo), autómatas de árboles
   │
   ▼
programa destino              tabla de símbolos: compartida por todas las fases
```

## 3.1 Fases y el modelo que las sustenta

| Fase | Qué hace | Modelo de la teoría |
|---|---|---|
| 1. Análisis léxico | Agrupa los caracteres en *lexemas* y produce *tokens* (identificador, número, palabra reservada, operador); quita espacios y comentarios. | Cada token se describe con una **expresión regular**; el analizador es el **AFD** que se obtiene con la construcción de Thompson (AFN-λ), la de subconjuntos y la minimización (Hopcroft et al., 2007, sección 3.3). Herramientas como Lex o Flex generan ese autómata. |
| 2. Análisis sintáctico | Revisa que la secuencia de tokens siga la estructura del lenguaje y construye el árbol sintáctico. | **Gramáticas independientes del contexto** (Hopcroft et al., 2007, sección 5.3) y **autómatas de pila**: los analizadores LL y LR son autómatas de pila deterministas construidos a partir de la gramática (Yacc, Bison, ANTLR). |
| 3. Análisis semántico | Revisa lo que la gramática no puede expresar: variables declaradas antes de usarse, tipos compatibles, número de argumentos. | **Gramáticas con atributos** y reglas de tipos sobre el árbol. Estas revisiones son decidibles porque son *conservadoras*: miran el texto, no la ejecución. Propiedades del comportamiento (¿se usa una variable sin valor en alguna ejecución?) chocan con el **teorema de Rice** (Hopcroft et al., 2007, sección 9.3). |
| 4. Código intermedio | Traduce el árbol a una representación sencilla e independiente de la máquina, como el código de tres direcciones. | **Traducción dirigida por la sintaxis**: a cada producción se le asocia una acción; es una transducción guiada por la gramática. |
| 5. Optimización | Transforma el código intermedio para que sea más rápido o más chico sin cambiar su significado: constantes, código muerto, subexpresiones comunes. | **Análisis de flujo de datos** sobre la gráfica de flujo (puntos fijos en retículas finitas, que siempre terminan). El límite lo pone la **indecidibilidad**: no existe un optimizador que produzca siempre el programa óptimo, porque decidir si dos programas son equivalentes es indecidible. |
| 6. Generación de código | Elige instrucciones de la máquina destino y asigna registros. | Selección de instrucciones con **autómatas de árboles** o gramáticas de árboles; asignación de registros como **coloración de gráficas**, que es NP-completa (Sipser, 2012, cap. 7), por eso se usan heurísticas. |

La **máquina de Turing** está detrás de todo el esquema: es el modelo de lo que un programa puede
calcular. Un lenguaje de programación de propósito general es Turing-completo, y por eso las preguntas
sobre lo que hace un programa al ejecutarse heredan los resultados de indecidibilidad del problema de la
detención.

## 3.2 Ejemplo léxico: identificadores

En C, Java o Python un identificador empieza con una letra o un guion bajo y sigue con letras, dígitos o
guiones bajos. Con las clases de caracteres l = [A-Za-z], d = [0-9]:

```text
id = (l | _)(l | d | _)*          es decir    [A-Za-z_][A-Za-z0-9_]*
```

El autómata que la reconoce tiene un estado inicial q0, un estado de aceptación q1 y un estado muerto X
para lo que empieza con dígito. Está en
[`automatas/practica10/identificadores.jff`](../../automatas/practica10/identificadores.jff), con los
símbolos `l`, `d` y `_` en lugar de cada clase (un analizador léxico real lee el carácter y primero lo
clasifica; así la tabla tiene 3 columnas en lugar de 63).

| δ | `l` | `d` | `_` |
|---|---|---|---|
| →q0 | q1 | X | q1 |
| *q1 | q1 | q1 | q1 |
| X | X | X | X |

```text
            l, _                 l, d, _
  ──► (q0) ───────► ((q1)) ◄──────┐
        │                └────────┘
        │ d
        ▼
       (X) ◄── l, d, _
```

| Cadena | Lexema real | Resultado |
|---|---|---|
| `l` | `x` | acepta |
| `_` | `_` | acepta |
| `l_d` | `x_1` | acepta |
| `lldd_` | `ab12_` | acepta |
| λ | (vacía) | rechaza |
| `d` | `9` | rechaza |
| `dl` | `9x` | rechaza: no puede empezar con dígito |

Captura de AUTECH del autómata y de una simulación:
`evidencias/practica10/autech/identificadores.png`.

En un analizador real, el AFD de los identificadores se une con los de las palabras reservadas, números
y operadores; ante varias coincidencias se elige el lexema más largo y, si empatan, el token que aparece
primero en la especificación (así `if` es palabra reservada y no identificador).

## 3.3 Ejemplo sintáctico: expresiones aritméticas

Gramática (en [`gramaticas/practica10/expresiones.txt`](../../gramaticas/practica10/expresiones.txt) y
[`expresiones.jff`](../../gramaticas/practica10/expresiones.jff)), con `i` para el token identificador:

```text
E → E + T | T
T → T * F | F
F → ( E ) | i
```

Las tres variables codifican la precedencia: `*` queda más abajo en el árbol que `+`, y la recursión por
la izquierda hace que los dos operadores asocien a la izquierda. Por eso la gramática no es ambigua.

Derivación por la izquierda de `i + i * i` (por ejemplo, `x + y * z`):

```text
E ⇒ E + T ⇒ T + T ⇒ F + T ⇒ i + T ⇒ i + T * F ⇒ i + F * F ⇒ i + i * F ⇒ i + i * i
```

Árbol sintáctico:

```text
            E
          / | \
         E  +  T
         |   / | \
         T  T  *  F
         |  |     |
         F  F     i
         |  |
         i  i
```

El árbol agrupa `i * i` antes de sumar, que es la precedencia correcta. Con paréntesis, `(i + i) * i`
se deriva como E ⇒ T ⇒ T * F ⇒ F * F ⇒ (E) * F ⇒ … ⇒ (i + i) * i y la suma queda más abajo. El
simulador del repositorio (sección **Equivalencia**, que carga las gramáticas de `gramaticas/`) analiza las dos cadenas con esta gramática y
muestra la derivación.

A partir del árbol, la traducción dirigida por la sintaxis genera el código intermedio:

```text
t1 = y * z
t2 = x + t1
```

## 3.4 Una propiedad que ningún compilador puede decidir

**Teorema de Rice** (Hopcroft et al., 2007, sección 9.3.3): toda propiedad no trivial de los lenguajes
recursivamente enumerables es indecidible. Para programas: toda propiedad no trivial **de lo que hace un
programa** (no de cómo está escrito) es indecidible.

Ejemplo: **"¿la instrucción de la línea L se ejecuta alguna vez?"** (código muerto). Si un compilador
pudiera decidirlo para cualquier programa, también decidiría el problema de la detención: dado un
programa P y una entrada w, se construye

```text
Q():
    P(w)          # simula P con w
    print("hola") # línea L
```

La línea L se ejecuta si y solo si P se detiene con w. Como el problema de la detención es indecidible
(Turing, 1937), tampoco se puede decidir si una línea es alcanzable.

Otras propiedades igual de indecidibles: si una variable se usa alguna vez sin valor, si un programa
termina con toda entrada, si dos funciones calculan lo mismo, si un índice siempre está dentro del
arreglo. Por eso los compiladores hacen análisis **conservadores**: avisan de "posible variable sin
inicializar" o eliminan solo el código que es muerto por razones sintácticas (`if (false) …`). Pueden
equivocarse en el lado seguro (no optimizar algo que se podía optimizar, o dar una advertencia de más),
pero nunca cambian el significado del programa.

## 3.5 Discusión

La Teoría de la Computación da a los compiladores tres cosas:

1. **Modelos que se pueden construir automáticamente.** Una expresión regular se convierte en un AFD
   mínimo y una gramática LR en un autómata de pila determinista con algoritmos conocidos. Por eso las
   dos primeras fases casi nunca se programan a mano: se generan con Lex/Yacc, Flex/Bison o ANTLR.
2. **Garantías.** Los algoritmos de esas construcciones son correctos y terminan; el análisis léxico es
   lineal en la longitud del programa y el sintáctico con gramáticas LR también.
3. **Límites.** La jerarquía de Chomsky indica qué herramienta alcanza para cada nivel (lo regular no
   puede contar paréntesis, una gramática independiente del contexto no puede revisar declaraciones), y
   la indecidibilidad explica por qué el análisis semántico y la optimización solo pueden aproximar: no
   es falta de ingenio, es un resultado matemático.

Así, cada fase usa el modelo más simple que basta: autómatas finitos para lo que no necesita memoria,
autómatas de pila para estructuras anidadas, y para el resto, aproximaciones decidibles de propiedades
que en general son indecidibles.
