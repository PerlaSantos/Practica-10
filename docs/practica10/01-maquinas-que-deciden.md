# Ejercicio 1. Detención de máquinas de Turing en problemas decidibles

Se eligieron dos problemas definidos por una propiedad aritmética de la entrada:

| Problema | Lenguaje | Propiedad |
|---|---|---|
| Potencias de dos | L₁ = {0^(2ⁿ) \| n ≥ 0} | la longitud de la cadena es una potencia de 2 |
| Multiplicación | L₂ = {aⁱ bʲ cᵏ \| i, j ≥ 1, k = i · j} | el número de letras c es el producto del número de a por el de b |

Las dos máquinas están en [`automatas/practica10/`](../../automatas/practica10/) como `.jff` (para abrirlas en
AUTECH o JFLAP) y como `.txt` (para el simulador del repositorio). En todas las tablas:

- el estado marcado con → es el inicial y el marcado con * es el de aceptación;
- la cabeza empieza sobre el primer símbolo de la entrada;
- una casilla con — significa que **no hay transición**: si la máquina llega a ese estado leyendo ese
  símbolo, **se detiene y rechaza** (no está en F). Así se representa el estado de rechazo sin agregar
  un estado extra; en AUTECH se ve como una simulación que termina en un estado que no es de aceptación.

## 1.1 Máquina M₁: potencias de dos

Es la máquina M₂ de Sipser (2012, ejemplo 3.7). En cada pasada de izquierda a derecha tacha (x) uno de
cada dos ceros que siguen sin tachar; si en alguna pasada el número de ceros es impar y mayor que 1,
rechaza. Cuando solo queda un 0, acepta.

`M = (Q, Σ, Γ, δ, q1, B, F) con Q = {q1, q2, q3, q4, q5, qa}, Σ = {0}, Γ = {0, x, B}, F = {qa}`

con el blanco B ∈ Γ y B ∉ Σ.

| δ | `0` | `x` | `B` |
|---|---|---|---|
| →q1 | (q2, B, R) | — | — |
| q2 | (q3, x, R) | (q2, x, R) | (qa, B, R) |
| q3 | (q4, 0, R) | (q3, x, R) | (q5, B, L) |
| q4 | (q3, x, R) | (q4, x, R) | — |
| q5 | (q5, 0, L) | (q5, x, L) | (q2, B, R) |
| *qa | — | — | — |

| Estado | Papel |
|---|---|
| q1 | Borra el primer 0 (lo cambia por B) para marcar el extremo izquierdo. Con la cadena vacía no tiene transición y rechaza. |
| q2 | Busca el primer 0 sin tachar. Si llega al blanco sin encontrar ninguno, quedaba un solo 0: **acepta** (qa). |
| q3 | Ya tachó un 0 en esta pasada (número impar de ceros vistos): deja el siguiente 0 sin tachar. Si llega al blanco, la cantidad era par y regresa (q5). |
| q4 | Vio un número par de ceros: tacha el siguiente. Si llega al blanco aquí, la cantidad de ceros de la pasada era impar y mayor que 1: **rechaza**. |
| q5 | Regresa a la izquierda hasta el B del extremo y empieza otra pasada. |
| qa | Aceptación; no tiene transiciones. |

**Aceptación:** solo al pasar de q2 a qa leyendo B. **Rechazo:** con λ (q1 lee B) o al terminar una
pasada con un número impar de ceros mayor que 1 (q4 lee B).

### Simulaciones

| Entrada | ¿En L? | Resultado | Pasos | Estado final | Cinta final |
|---|---|---|---|---|---|
| `0` | sí | acepta | 2 | qa | `λ` |
| `00` | sí | acepta | 7 | qa | `x` |
| `0000` | sí | acepta | 21 | qa | `xxx` |
| `00000000` | sí | acepta | 57 | qa | `xxxxxxx` |
| `0000000000000000` | sí | acepta | 145 | qa | `xxxxxxxxxxxxxxx` |
| `λ` | no | rechaza | 0 | q1 | `λ` |
| `000` | no | rechaza | 3 | q4 | `x0` |
| `00000` | no | rechaza | 5 | q4 | `x0x0` |
| `000000` | no | rechaza | 18 | q4 | `xxx0x` |
| `000000000000` | no | rechaza | 60 | q4 | `xxxxxxx0xxx` |

Los casos límite son la cadena vacía (0 = 2ⁿ no tiene solución), la cadena de un solo 0 (2⁰ = 1), y
números cercanos a una potencia (3, 5, 6, 12) que fallan en distintas pasadas: 3 y 5 en la primera,
6 en la segunda y 12 en la tercera.

### ¿Por qué se detiene con toda entrada?

Sea n = |w|. Como Σ = {0}, la entrada es 0ⁿ.

1. **Cada pasada termina.** En q2, q3 y q4 la cabeza solo se mueve a la derecha y la zona escrita tiene
   n celdas; a lo más en n + 1 movimientos llega al blanco. En q5 solo se mueve a la izquierda y llega
   al B del extremo en a lo más n movimientos. No hay otro ciclo: los únicos regresos son q5 → q2.
2. **Cada pasada que no termina la máquina tacha al menos la mitad de los ceros que quedan.** Si en una
   pasada hay m ≥ 2 ceros sin tachar y m es par, se tachan m/2 (uno sí, uno no) y quedan m/2; si m es
   impar, la máquina se detiene en q4. Si m = 1, se detiene en qa. Entonces el número de ceros pasa de
   n − 1 a (n − 1)/2, …, y hay a lo más ⌊log₂ n⌋ + 2 pasadas.
3. **Cota total.** Cada pasada cuesta a lo más 2n + 2 pasos (ida y vuelta), así que la máquina da a lo
   más (2n + 2)(log₂ n + 2) pasos. La prueba `test_cota_de_pasos_de_potencias_de_dos` revisa la cota con
   todas las entradas hasta n = 40; el mayor número de pasos fue 145 para n = 16.

Como M₁ acepta exactamente L₁ y se detiene con toda entrada, **decide** L₁, y por eso **L₁ es
decidible (recursivo)**.

## 1.2 Máquina M₂: multiplicación

Basada en la máquina M₃ de Sipser (2012, ejemplo 3.11). Primero revisa el formato a⁺b⁺c⁺; después, por
cada a (que tacha con X) recorre las b (marcándolas con Y) y por cada una tacha una c (Z); al terminar
con una a, devuelve las Y a b. Al final acepta si no quedan c sin tachar.

`M = (Q, Σ, Γ, δ, q0, B, F) con Q = {q0, q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12, qa}, Σ = {a, b, c}, Γ = {a, b, c, X, Y, Z, B}, F = {qa}`

| δ | `a` | `b` | `c` | `X` | `Y` | `Z` | `B` |
|---|---|---|---|---|---|---|---|
| →q0 | (q1, a, R) | — | — | — | — | — | — |
| q1 | (q1, a, R) | (q2, b, R) | — | — | — | — | — |
| q2 | — | (q2, b, R) | (q3, c, R) | — | — | — | — |
| q3 | — | — | (q3, c, R) | — | — | — | (q4, B, L) |
| q4 | (q4, a, L) | (q4, b, L) | (q4, c, L) | — | — | — | (q5, B, R) |
| q5 | (q6, X, R) | (q12, b, R) | — | — | — | — | — |
| q6 | (q6, a, R) | (q7, Y, R) | — | — | — | — | — |
| q7 | — | (q7, b, R) | (q8, Z, L) | — | — | (q7, Z, R) | — |
| q8 | — | (q8, b, L) | — | — | (q9, Y, R) | (q8, Z, L) | — |
| q9 | — | (q7, Y, R) | — | — | — | (q10, Z, L) | — |
| q10 | (q11, a, L) | — | — | (q5, X, R) | (q10, b, L) | — | — |
| q11 | (q11, a, L) | — | — | (q5, X, R) | — | — | — |
| q12 | — | (q12, b, R) | — | — | — | (q12, Z, R) | (qa, B, R) |
| *qa | — | — | — | — | — | — | — |

| Estados | Papel |
|---|---|
| q0 – q3 | Revisan el formato: al menos una a, luego al menos una b, luego al menos una c y nada más. Cualquier otro orden no tiene transición y rechaza. |
| q4 | Regresa al inicio de la cinta. |
| q5 | Busca la siguiente a sin tachar y la tacha (X). Si ya no hay a (lee b), pasa a la revisión final (q12). |
| q6 | Avanza hasta la primera b y la marca (Y). |
| q7, q8 | q7 busca la primera c sin tachar y la tacha (Z); q8 regresa hasta la última Y. Si q7 llega al blanco, **faltan c: rechaza**. |
| q9 | Si hay otra b, la marca y repite q7; si ya no hay (lee Z), termina con esta a. |
| q10, q11 | Devuelven las Y a b y regresan hasta la última X. |
| q12 | Revisa que no queden c sin tachar: si encuentra c, **sobran c: rechaza**; si llega al blanco, **acepta**. |
| qa | Aceptación. |

### Simulaciones

| Entrada | ¿En L? | Resultado | Pasos | Estado final | Cinta final |
|---|---|---|---|---|---|
| `abc` | sí | acepta | 18 | qa | `XbZ` |
| `abbcc` | sí | acepta | 32 | qa | `XbbZZ` |
| `aabcc` | sí | acepta | 34 | qa | `XXbZZ` |
| `aabbcccc` | sí | acepta | 65 | qa | `XXbbZZZZ` |
| `aaabbcccccc` | sí | acepta | 108 | qa | `XXXbbZZZZZZ` |
| `λ` | no | rechaza | 0 | q0 | `λ` |
| `ab` | no | rechaza | 2 | q2 | `ab` |
| `abcc` | no | rechaza | 19 | q12 | `XbZc` |
| `aabbccc` | no | rechaza | 47 | q7 | `XXYYZZZ` |
| `acb` | no | rechaza | 1 | q1 | `acb` |

Casos límite: la cadena vacía; `ab` (falta el bloque de c); `acb` (orden incorrecto); `abcc` (sobra una
c, se detecta en q12) y `aabbccc` (falta una c, se detecta en q7).

### ¿Por qué se detiene con toda entrada?

Sea n = |w|.

1. **Revisión de formato (q0 – q4):** una pasada a la derecha y una a la izquierda, a lo más 2n + 2 pasos.
   Si el formato falla se detiene ahí.
2. **Ciclo externo (q5 – q11):** cada vuelta tacha una a con X y las X nunca se borran, así que hay a lo
   más i ≤ n vueltas.
3. **Ciclo interno (q7 – q9):** cada vuelta marca una b con Y y tacha una c con Z; las Z nunca se borran,
   así que el ciclo interno se repite a lo más k ≤ n veces en total, y cada vuelta se mueve dentro de
   las n celdas de la entrada (no hay transiciones que salgan a la derecha del blanco final salvo hacia
   qa, ni a la izquierda del blanco inicial).
4. Cada vuelta cuesta O(n) pasos, así que la máquina se detiene en O(n²) pasos, sin importar la entrada.
   Con todas las cadenas de longitud 7 el máximo fue de 54 pasos.

Por lo tanto M₂ **decide** L₂ y **L₂ es decidible**. Las pruebas recorren todas las cadenas sobre
{a, b, c} hasta longitud 7 (3 280 cadenas) y comprueban que la máquina se detiene y responde según la
propiedad k = i · j.

## 1.3 Capturas

Capturas de AUTECH (pestañas Simulación y Grafo) de una corrida aceptada y una rechazada de cada
máquina, en [`evidencias/practica10/autech/`](../../evidencias/practica10/autech/):

| Máquina | Corrida aceptada | Corrida rechazada |
|---|---|---|
| M₁ | `0000`: `potencias-de-dos-acepta-simulacion.png`, `potencias-de-dos-acepta-grafo.png` | `000000`: `potencias-de-dos-rechaza-simulacion.png`, `potencias-de-dos-rechaza-grafo.png` |
| M₂ | `aabbcccc`: `multiplicacion-acepta-simulacion.png`, `multiplicacion-acepta-grafo.png` | `aabbccc`: `multiplicacion-rechaza-simulacion.png`, `multiplicacion-rechaza-grafo.png` |

Las mismas corridas en el simulador del repositorio (sección **Turing**):

| Captura | Corrida |
|---|---|
| ![](../../evidencias/practica10/sw-01-potencias-acepta.png) | M₁ con `0000`: acepta. |
| ![](../../evidencias/practica10/sw-02-potencias-rechaza.png) | M₁ con `000000`: se detiene en q4 y rechaza; abajo, las 10 entradas. |
| ![](../../evidencias/practica10/sw-03-multiplicacion-acepta.png) | M₂ con `aabbcccc`: acepta. |
| ![](../../evidencias/practica10/sw-04-multiplicacion-rechaza.png) | M₂ con `aabbccc`: se detiene en q7 (faltan c) y rechaza; abajo, las 10 entradas. |

La variante que reconoce sin decidir está en [02-reconocer-y-decidir.md](02-reconocer-y-decidir.md).
