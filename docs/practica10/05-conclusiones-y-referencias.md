# Conclusiones y referencias

## Retos

- **Demostrar la detención, no solo observarla.** Las simulaciones de cinco aceptadas y cinco rechazadas
  muestran que la máquina responde bien en esos casos, pero el argumento de detención (cada pasada tacha
  símbolos y el número de pasadas está acotado) es lo que garantiza que se detiene con todas las demás.
  Para apoyar el argumento se revisaron todas las entradas hasta cierta longitud (hasta 33 ceros y todas
  las cadenas sobre {a, b, c} de longitud 7).
- **Definir bien el rechazo.** En las tablas el rechazo es "no hay transición". Hay que tenerlo claro al
  pasar las máquinas a AUTECH, porque una casilla vacía no es un error del diseño sino la forma de
  rechazar.
- **Plantear problemas de la vida real como lenguajes.** Lo más difícil del Ejercicio 2 fue decidir qué
  es una instancia y cómo se escribe como cadena; una vez hecho eso, el modelo (autómata, gráfica, grupo o
  gramática) sale de la estructura del problema.

## Aprendizajes

1. Un lenguaje es decidible si **alguna** máquina lo decide. Las variantes del Ejercicio 1 reconocen el
   mismo lenguaje sin detenerse siempre, y eso no cambia que el lenguaje sea decidible.
2. Cuando el espacio de búsqueda es finito (hobbits y ogros, jarrones, 8 piezas, mochila, Hanói con n
   fijo) el problema es decidible: se pueden revisar todas las posibilidades.
3. Decidible no significa eficiente. La mochila es decidible con fuerza bruta en 2ⁿ pasos y no se conoce
   un algoritmo polinomial; Hanói se verifica en tiempo lineal pero su solución mide 2ⁿ − 1. A veces un
   buen modelo da un atajo: la paridad de las inversiones (teoría de grupos) decide si un tablero de
   8 piezas tiene solución sin buscar, y el mcd decide el problema de los jarrones.
4. Un mismo problema admite varios modelos: los jarrones son a la vez una gráfica, un autómata finito y
   un problema de aritmética (identidad de Bézout).

## Aplicaciones

Los compiladores usan directamente lo visto en el curso: expresiones regulares y autómatas finitos en el
análisis léxico, gramáticas independientes del contexto y autómatas de pila en el sintáctico. La
indecidibilidad explica por qué el análisis semántico y la optimización deben ser conservadores: ningún
compilador puede decidir en general si una línea de código se ejecuta. Lo mismo aplica a los
analizadores estáticos, los verificadores de programas y los antivirus, que también responden "no sé" o
se equivocan del lado seguro.

## Referencias

Aho, A. V., Lam, M. S., Sethi, R. y Ullman, J. D. (2007). *Compilers: Principles, techniques, and tools*
(2.ª ed.). Addison-Wesley.

AUTECH [Aplicación móvil]. (s. f.). Google Play.
https://play.google.com/store/apps/details?id=ovh.gabrielhuav.autech

Hopcroft, J. E., Motwani, R. y Ullman, J. D. (2007). *Introducción a la teoría de autómatas, lenguajes y
computación* (3.ª ed.). Pearson Educación.

Karp, R. M. (1972). Reducibility among combinatorial problems. En R. E. Miller y J. W. Thatcher (Eds.),
*Complexity of computer computations* (pp. 85–103). Plenum Press.

Ratner, D. y Warmuth, M. (1990). The (n² − 1)-puzzle and related relocation problems. *Journal of
Symbolic Computation, 10*(2), 111–137.

Sipser, M. (2012). *Introduction to the theory of computation* (3.ª ed.). Cengage Learning.

Turing, A. M. (1937). On computable numbers, with an application to the Entscheidungsproblem.
*Proceedings of the London Mathematical Society, s2-42*(1), 230–265. https://doi.org/10.1112/plms/s2-42.1.230
