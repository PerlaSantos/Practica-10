# Ejercicio 2. Modelado de problemas computacionales

Se modelaron cinco problemas de la lista. Para cada uno se da la versión de decisión (un lenguaje), el
modelo de la teoría que lo representa, su representación y la justificación de que es decidible. Las
implementaciones están en [`src/problemas.py`](../../src/problemas.py) y se prueban en
[`tests/test_practica10.py`](../../tests/test_practica10.py).

| Problema | Modelo | Representación | ¿Decidible? | ¿Algoritmo eficiente conocido? |
|---|---|---|---|---|
| Hobbits y ogros | Autómata finito | AFD en [`hobbits-ogros.jff`](../../automatas/practica10/hobbits-ogros.jff) | Sí | Sí: el espacio de estados es finito y pequeño |
| Jarrones | Gráfica de estados y autómata finito | AFD en [`jarrones.jff`](../../automatas/practica10/jarrones.jff) | Sí | Sí: basta revisar mcd(A, B) |
| Rompecabezas de 8 piezas | Grupo de permutaciones y gráfica | Pseudocódigo | Sí | Para 3×3 sí; la versión n×n con cota es NP-completa |
| Mochila (decisión) | Máquina de Turing / pseudocódigo | Pseudocódigo | Sí | No se conoce: es NP-completo |
| Torres de Hanói | Gramática | Gramática recursiva | Sí | La solución mide 2ⁿ − 1: verificar es rápido, escribirla no |

Hay dos ideas que se repiten:

- **Decidible** significa que hay un algoritmo que **siempre** termina con la respuesta correcta. En los
  cinco problemas eso pasa porque el espacio de búsqueda es finito: se pueden revisar todas las
  posibilidades.
- **Eficiente** significa que ese algoritmo tarda un tiempo polinomial en el tamaño de la entrada. Un
  problema puede ser decidible y no tener (o no conocerse) un algoritmo eficiente; por ejemplo, la
  mochila y el agente viajero son NP-completos (Sipser, 2012, cap. 7).

## 2.1 Hobbits y ogros

Tres hobbits y tres ogros deben cruzar un río en una balsa para dos. La balsa no cruza vacía y en
ninguna orilla puede haber más ogros que hobbits (si hay hobbits en ella).

**Como lenguaje.** Un viaje se escribe con una letra: `a` = 2 hobbits, `b` = 2 ogros, `c` = 1 hobbit y
1 ogro, `d` = 1 hobbit, `e` = 1 ogro; la dirección la da la orilla donde está la balsa. Una instancia es
una cadena de viajes y

L_HO = {w ∈ {a, b, c, d, e}* | aplicar w desde (3, 3, izquierda) nunca deja una orilla en peligro y
termina con todos del lado derecho}.

La pregunta "¿tiene solución el problema?" es la pregunta "¿L_HO ≠ ∅?".

**Modelo: autómata finito.** Un estado es (hobbits a la izquierda, ogros a la izquierda, orilla de la
balsa); hay a lo más 4 · 4 · 2 = 32 estados y solo 16 son seguros y alcanzables. Cada viaje es una
transición, y un viaje que deja una orilla en peligro va al estado muerto X. Como el número de estados
es finito y cada símbolo determina el siguiente estado, el problema es exactamente un AFD: L_HO es
regular. El nombre de cada estado es `hoL`: h hobbits y o ogros a la izquierda y la balsa en la orilla L
(I o D).

| δ | `a` | `b` | `c` | `d` | `e` |
|---|---|---|---|---|---|
| →33I | X | 31D | 22D | X | 32D |
| 31D | X | 33I | X | X | 32I |
| 22D | X | X | 33I | 32I | X |
| 32D | X | X | X | X | 33I |
| 32I | X | 30D | X | 22D | 31D |
| 30D | X | 32I | X | X | 31I |
| 31I | 11D | X | X | X | 30D |
| 11D | 31I | X | 22I | X | X |
| 22I | 02D | X | 11D | X | X |
| 02D | 22I | X | X | X | 03I |
| 03I | X | 01D | X | X | 02D |
| 01D | X | 03I | X | 11I | 02I |
| 11I | X | X | 00D | 01D | X |
| 02I | X | 00D | X | X | 01D |
| *00D | X | 02I | 11I | X | 01I |
| 01I | X | X | X | X | 00D |
| X | X | X | X | X | X |

La búsqueda en amplitud sobre el autómata encuentra la solución más corta, de 11 viajes:
`bebeacaebdc` (dos ogros van, uno regresa, …). El AFD la acepta, y las pruebas comparan el AFD con la
simulación directa del problema en todas las cadenas de hasta 7 viajes.

**Decidibilidad.** "¿L(A) ≠ ∅?" se decide recorriendo los estados alcanzables desde el inicial: termina
porque hay un número finito de estados (Hopcroft et al., 2007, sección 4.3). Con h hobbits, o ogros y
balsa de dos lugares el autómata tiene O(h · o) estados, así que también es eficiente. Por ejemplo, con
4 hobbits y 4 ogros el recorrido termina y responde que no hay solución.

## 2.2 Jarrones

Hay un jarrón A de 4 litros y uno B de 3, sin marcas, y una llave. ¿Se pueden medir exactamente 2 litros?

**Como lenguaje.** Instancia general: ⟨A, B, m⟩ en binario separados por `#`.

L_J = {⟨A, B, m⟩ | con llenar, vaciar y verter de un jarrón al otro se puede tener m litros en algún jarrón}.

Para una instancia fija, las acciones son `f`/`g` (llenar A/B), `v`/`w` (vaciar A/B), `p` (verter A en B)
y `q` (verter B en A), y el conjunto de secuencias que miden m litros es un lenguaje regular.

**Modelo: gráfica de estados y AFD.** Los estados son las parejas (a, b) con 0 ≤ a ≤ A y 0 ≤ b ≤ B; cada
acción es una arista. Para A = 4, B = 3 y m = 2 hay 14 estados alcanzables; los de aceptación son los
que tienen 2 litros en algún jarrón. El nombre de cada estado es `a-b`.

| δ | `f` | `g` | `p` | `q` | `v` | `w` |
|---|---|---|---|---|---|---|
| →0-0 | 4-0 | 0-3 | 0-0 | 0-0 | 0-0 | 0-0 |
| 4-0 | 4-0 | 4-3 | 1-3 | 4-0 | 0-0 | 4-0 |
| 0-3 | 4-3 | 0-3 | 0-3 | 3-0 | 0-3 | 0-0 |
| 4-3 | 4-3 | 4-3 | 4-3 | 4-3 | 0-3 | 4-0 |
| 1-3 | 4-3 | 1-3 | 1-3 | 4-0 | 0-3 | 1-0 |
| 3-0 | 4-0 | 3-3 | 0-3 | 3-0 | 0-0 | 3-0 |
| 1-0 | 4-0 | 1-3 | 0-1 | 1-0 | 0-0 | 1-0 |
| 3-3 | 4-3 | 3-3 | 3-3 | 4-2 | 0-3 | 3-0 |
| 0-1 | 4-1 | 0-3 | 0-1 | 1-0 | 0-1 | 0-0 |
| *4-2 | 4-2 | 4-3 | 3-3 | 4-2 | 0-2 | 4-0 |
| 4-1 | 4-1 | 4-3 | 2-3 | 4-1 | 0-1 | 4-0 |
| *0-2 | 4-2 | 0-3 | 0-2 | 2-0 | 0-2 | 0-0 |
| *2-3 | 4-3 | 2-3 | 2-3 | 4-1 | 0-3 | 2-0 |
| *2-0 | 4-0 | 2-3 | 0-2 | 2-0 | 0-0 | 2-0 |

La solución más corta tiene 4 pasos: `gqgq` (llenar B, verter en A, llenar B, verter en A hasta
llenarlo: quedan 2 litros en B).

**Decidibilidad y eficiencia.** Hay (A + 1)(B + 1) estados, así que la búsqueda en amplitud siempre
termina. Además hay un criterio directo: por la identidad de Bézout, m se puede medir si y solo si
m ≤ máx(A, B) y m es múltiplo de mcd(A, B). Ese criterio se calcula con el algoritmo de Euclides en
tiempo polinomial en el número de bits de A y B; las pruebas lo comparan con la búsqueda en todas las
instancias con A, B ≤ 7 y m ≤ 8.

## 2.3 Rompecabezas de 8 piezas

Un tablero de 3 × 3 con las fichas 1 a 8 y un hueco; un movimiento desliza al hueco una ficha vecina.

**Como lenguaje.** Un tablero se codifica leyendo las filas de arriba abajo, con `_` para el hueco
(`1234_5786`). La versión de decisión con cota es

L_8 = {⟨t, k⟩ | desde el tablero t se llega a `12345678_` en a lo más k movimientos}.

**Modelo: grupo de permutaciones.** Cada tablero es una permutación de los 9 símbolos, es decir, un
elemento del grupo simétrico S₉, y cada movimiento compone con una transposición del hueco con una
ficha vecina. Si se ignora el hueco, un movimiento horizontal no cambia el orden de las fichas y uno
vertical mueve una ficha dos lugares, lo que cambia el número de inversiones en 0 o ±2. Por eso la
**paridad del número de inversiones es un invariante**: los tableros alcanzables desde la meta son
exactamente los de paridad par, la mitad de S₉ (9!/2 = 181 440). Así, el problema "¿tiene solución?"
se decide en tiempo constante (36 comparaciones) sin buscar.

```text
resoluble(t):
    fichas := t sin el hueco
    inv := número de parejas i < j con fichas[i] > fichas[j]
    regresa inv es par
```

**Modelo: gráfica.** Para la versión con cota, los tableros son vértices y los movimientos son aristas;
la búsqueda en amplitud desde t, cortada en profundidad k, siempre termina porque la gráfica tiene
181 440 vértices alcanzables. El tablero más lejano necesita 31 movimientos (por ejemplo `8672543_1`).
Las pruebas generan toda la componente de la meta y comprueban que la paridad predice correctamente si
300 tableros al azar tienen solución.

**Decidible, pero no siempre eficiente.** Para 3 × 3 todo es finito. Para el rompecabezas de n × n la
pregunta con cota k es NP-completa (Ratner y Warmuth, 1990): se puede decidir revisando todas las
secuencias de k movimientos, pero no se conoce un algoritmo polinomial.

## 2.4 Mochila (versión de decisión)

**Como lenguaje.** Instancia: pesos p₁, …, pₙ, valores v₁, …, vₙ, capacidad W y una cota V, todos en
binario y separados por `#`.

L_M = {⟨p, v, W, V⟩ | existe S ⊆ {1, …, n} con Σ_{i∈S} pᵢ ≤ W y Σ_{i∈S} vᵢ ≥ V}.

La versión de optimización ("¿cuál es el mayor valor?") se reduce a esta: se busca el mayor V que
cumple, por ejemplo con búsqueda binaria.

**Modelo: máquina de Turing (algoritmo) y verificador.** Una MT que decide L_M:

```text
decidir(p, v, W, V):
    para cada subconjunto S de {1..n}:          # 2^n subconjuntos, siempre termina
        si peso(S) <= W y valor(S) >= V: acepta
    rechaza
```

Siempre se detiene porque hay 2ⁿ subconjuntos, pero tarda un tiempo exponencial en n. En cambio,
**verificar** un certificado S es rápido (sumar y comparar, tiempo lineal), por eso L_M ∈ NP; además es
NP-completo (Karp, 1972; Sipser, 2012, sección 7.5).

La programación dinámica calcula el mejor valor en O(n · W). Parece polinomial, pero W está escrito en
binario: con b bits W puede valer hasta 2ᵇ, así que el tiempo es exponencial en el tamaño de la entrada
(algoritmo *seudopolinomial*). Ejemplo: con pesos (2, 3, 4, 5), valores (3, 4, 5, 6), W = 5 y V = 7, el
certificado {1, 2} pesa 5 y vale 7, así que la instancia pertenece a L_M. Las pruebas comparan la
fuerza bruta, la programación dinámica y el verificador en 200 instancias al azar.

## 2.5 Torres de Hanói

Mover n discos de la torre A a la C con ayuda de B, uno a la vez y sin poner un disco sobre uno más
chico.

**Como lenguaje.** Un movimiento se escribe con dos letras (origen y destino, por ejemplo `AC`):

L_H = {⟨n, w⟩ | w es una secuencia de movimientos válidos que lleva los n discos de A a C}.

**Modelo: gramática.** La solución tiene una estructura recursiva que se describe con una gramática.
Con una variable H(k, o, d, a) para "mover k discos de o a d usando a":

```text
H(k, o, d, a) → H(k−1, o, a, d)  o d  H(k−1, a, d, o)      para k ≥ 1
H(0, o, d, a) → λ
```

Para n fijo hay un número finito de variables y la gramática es independiente del contexto (de hecho
genera una sola cadena). Para n = 2, con S = H(2, A, C, B), X = H(1, A, B, C) e Y = H(1, B, C, A):

```text
S → X AC Y        X → AB        Y → BC
S ⇒ X AC Y ⇒ AB AC Y ⇒ AB AC BC
```

La derivación para n = 3 da los 7 movimientos `AC AB CB AC BA BC AC`; en general la cadena mide 2ⁿ − 1
movimientos, que es el mínimo posible.

**Decidibilidad y eficiencia.** Decidir si ⟨n, w⟩ ∈ L_H es fácil: se simulan las tres torres movimiento
por movimiento (tiempo lineal en |w|) y se revisa el estado final. El problema de **producir** la
solución no es difícil por falta de un buen algoritmo, sino porque la respuesta misma tiene 2ⁿ − 1
movimientos: ningún algoritmo puede escribirla en tiempo polinomial en n. Es un ejemplo de que
"decidible" y "eficiente" son preguntas distintas.
