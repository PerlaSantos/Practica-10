# Introducción: problemas decidibles e indecidibles

Un **problema de decisión** es una pregunta con respuesta sí o no sobre una entrada: "¿este número es
primo?", "¿este autómata acepta alguna cadena?", "¿este programa se detiene?". Si cada entrada se escribe
como una cadena, el problema se convierte en un **lenguaje**: el conjunto de las cadenas cuya respuesta
es sí. Resolver el problema es lo mismo que saber si una cadena pertenece al lenguaje.

La **máquina de Turing** es el modelo con el que se define qué significa resolver un problema con un
algoritmo. Según la tesis de Church-Turing, todo lo que puede calcular un procedimiento mecánico lo puede
calcular una máquina de Turing (Sipser, 2012, sección 3.3). Con una MT M y una entrada w hay tres
resultados posibles:

| Resultado | Qué pasa |
|---|---|
| Acepta | M se detiene en un estado de aceptación. |
| Rechaza | M se detiene en un estado que no es de aceptación (o sin transición). |
| No se detiene | M sigue dando pasos para siempre. |

De ahí salen dos clases de lenguajes:

- **Turing-reconocible** (recursivamente enumerable): alguna MT acepta exactamente las cadenas del
  lenguaje. Con las demás puede rechazar o no detenerse.
- **Decidible** (recursivo): alguna MT acepta las cadenas del lenguaje y **se detiene con toda entrada**.
  Esa máquina es un algoritmo para el problema.

Todo lenguaje decidible es reconocible, pero no al revés. El ejemplo clásico es
A_MT = {⟨M, w⟩ | M acepta w}: la máquina universal lo reconoce (simula M con w y acepta si M acepta),
pero ninguna MT lo decide (Turing, 1937; Sipser, 2012, teorema 4.11). Variantes como el **problema de la
detención** y, en general, cualquier propiedad no trivial del comportamiento de un programa (teorema de
Rice) también son indecidibles. En cambio, muchas preguntas sobre modelos más simples sí son decidibles:
si un AFD acepta una cadena, si su lenguaje es vacío, si una gramática independiente del contexto genera
una cadena (Sipser, 2012, sección 4.1).

Para demostrar que un problema es decidible no basta con probar la máquina con muchas entradas: una
simulación solo muestra los casos probados. Hace falta un **argumento de detención** que valga para
todas las entradas, por ejemplo, que cada pasada marca al menos un símbolo y que el número de pasadas
está acotado por una función de la longitud de la entrada.

Esta práctica recorre esas ideas en tres partes:

1. [Máquinas que deciden](01-maquinas-que-deciden.md) dos lenguajes definidos por propiedades
   aritméticas, con su argumento de detención, y [variantes que solo reconocen](02-reconocer-y-decidir.md)
   el mismo lenguaje.
2. [Modelado de problemas clásicos](03-modelado-de-problemas.md) como lenguajes, con autómatas, gráficas,
   grupos y gramáticas, distinguiendo decidible de eficiente.
3. [La teoría en los compiladores](04-compiladores.md): autómatas finitos en el análisis léxico,
   gramáticas y autómatas de pila en el sintáctico, y los límites que impone la indecidibilidad.
