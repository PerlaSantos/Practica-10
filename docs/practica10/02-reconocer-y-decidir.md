# Ejercicio 1 (continuación). Variantes que reconocen pero no deciden

Para cada máquina se construyó una variante que acepta **el mismo lenguaje** pero que con algunas
cadenas que no pertenecen a él nunca se detiene. Basta con cambiar un rechazo (casilla —) por un ciclo
infinito hacia la derecha:

| Variante | Cambio | Cadenas con las que no se detiene |
|---|---|---|
| [`potencias-de-dos-reconocedora`](../../automatas/practica10/potencias-de-dos-reconocedora.jff) | δ(q4, B) = (q6, B, R) y δ(q6, B) = (q6, B, R) | las que en alguna pasada tienen un número impar de ceros mayor que 1: 3, 5, 6, 7, 9, … |
| [`multiplicacion-reconocedora`](../../automatas/practica10/multiplicacion-reconocedora.jff) | δ(q7, B) = (q13, B, R) y δ(q13, B) = (q13, B, R) | las de formato correcto con menos c de las necesarias (k < i · j) |

Las demás cadenas fuera del lenguaje se siguen rechazando (por ejemplo λ, `ab` o `abcc`), y las cadenas
del lenguaje se aceptan igual que antes, porque las transiciones que llevan a qa no cambiaron.

### Simulaciones de las variantes (límite de 2000 pasos)

**Potencias de dos:**

| Entrada | ¿En L? | Resultado | Pasos | Estado final | Cinta final |
|---|---|---|---|---|---|
| `0` | sí | acepta | 2 | qa | `λ` |
| `0000` | sí | acepta | 21 | qa | `xxx` |
| `λ` | no | rechaza | 0 | q1 | `λ` |
| `000` | no | inconcluso | 2000 | q6 | — |
| `000000` | no | inconcluso | 2000 | q6 | — |

**Multiplicación:**

| Entrada | ¿En L? | Resultado | Pasos | Estado final | Cinta final |
|---|---|---|---|---|---|
| `abc` | sí | acepta | 18 | qa | `XbZ` |
| `aabbcccc` | sí | acepta | 65 | qa | `XXbbZZZZ` |
| `ab` | no | rechaza | 2 | q2 | `ab` |
| `abcc` | no | rechaza | 19 | q12 | `XbZc` |
| `aabbccc` | no | inconcluso | 2000 | q13 | — |
| `abbc` | no | inconcluso | 2000 | q13 | — |

En el simulador del repositorio la corrida con `000` llega al límite y el resultado es **inconcluso**:
la máquina está en q6, lee B, escribe B y se mueve a la derecha en cada paso, y la cinta solo crece con
blancos. En AUTECH la misma corrida no llega a un resultado: la máquina se queda en q6 avanzando a la
derecha sobre blancos y la simulación solo termina si se detiene a mano o si la herramienta tiene un
límite de pasos. La prueba `test_la_variante_sigue_sin_detenerse_con_mas_pasos` repite la corrida con
100, 10 000 y 100 000 pasos y siempre termina en q6 sin decidir.

![](../../evidencias/practica10/sw-05-potencias-reconocedora.png)

Captura de AUTECH de esta corrida: `evidencias/practica10/autech/potencias-reconocedora-000.png`.

## Reconocer y decidir

- Una MT **reconoce** (acepta) un lenguaje L si acepta exactamente las cadenas de L; con las que no
  están en L puede rechazar **o no detenerse**. L es entonces *Turing-reconocible* (recursivamente
  enumerable).
- Una MT **decide** L si además se detiene con **toda** entrada; es decir, siempre responde sí o no. L
  es entonces *decidible* (recursivo) (Sipser, 2012, definiciones 3.5 y 3.6).

Las dos versiones de cada máquina reconocen el mismo lenguaje, pero solo la original lo decide. La
diferencia importa en la práctica: si una simulación lleva un millón de pasos sin terminar, con la
variante no se puede saber si la respuesta será *sí* más adelante o si nunca llegará. Con la original,
el argumento de detención garantiza que la respuesta llegará en a lo más (2n + 2)(log₂ n + 2) o O(n²)
pasos.

Que exista una variante que no se detiene no cambia el lenguaje: un lenguaje es decidible si **alguna**
MT lo decide. Hay lenguajes reconocibles para los que no existe ninguna máquina que se detenga siempre,
como A_MT = {⟨M, w⟩ | M acepta w} (Sipser, 2012, teorema 4.11); la máquina universal de la Práctica 9 lo
reconoce, pero ninguna máquina lo decide.
