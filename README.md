**[English version ↓](#english-version)**

# Práctica 10

## Datos generales

- **Unidad de Aprendizaje:** Teoría de la Computación
- **Carrera:** Ingeniería en Sistemas Computacionales
- **Profesor:** Gabriel Hurtado Aviles
- **Fecha de entrega:** 14/12/26

## Nombres de los integrantes del equipo

- Iker Gael Cruz Vargas
- Maria Fernanda Santos Fuentes
- Perla Santos Martinez


---

## Contenido de la práctica

**Uso de AUTECH para identificar la detención de una máquina de Turing en problemas decidibles,
modelado de problemas computacionales y relación de la Teoría de la Computación con los compiladores.**

| Parte | Documento | Archivos |
|---|---|---|
| Introducción: problemas decidibles e indecidibles | [docs/practica10/00-introduccion.md](docs/practica10/00-introduccion.md) | |
| 1. Máquinas que deciden: tuplas, tablas, simulaciones y argumentos de detención | [docs/practica10/01-maquinas-que-deciden.md](docs/practica10/01-maquinas-que-deciden.md) | [`potencias-de-dos.jff`](automatas/practica10/potencias-de-dos.jff) · [`multiplicacion.jff`](automatas/practica10/multiplicacion.jff) |
| 1. Variantes que reconocen sin decidir | [docs/practica10/02-reconocer-y-decidir.md](docs/practica10/02-reconocer-y-decidir.md) | [`potencias-de-dos-reconocedora.jff`](automatas/practica10/potencias-de-dos-reconocedora.jff) · [`multiplicacion-reconocedora.jff`](automatas/practica10/multiplicacion-reconocedora.jff) |
| 2. Modelado: hobbits y ogros, jarrones, 8 piezas, mochila y Torres de Hanói | [docs/practica10/03-modelado-de-problemas.md](docs/practica10/03-modelado-de-problemas.md) | [`hobbits-ogros.jff`](automatas/practica10/hobbits-ogros.jff) · [`jarrones.jff`](automatas/practica10/jarrones.jff) · `src/problemas.py` |
| 3. Compiladores: fases, modelos, identificadores, expresiones y teorema de Rice | [docs/practica10/04-compiladores.md](docs/practica10/04-compiladores.md) | [`identificadores.jff`](automatas/practica10/identificadores.jff) · [`expresiones.jff`](gramaticas/practica10/expresiones.jff) |
| Conclusiones y referencias (APA) | [docs/practica10/05-conclusiones-y-referencias.md](docs/practica10/05-conclusiones-y-referencias.md) | |

### Índice de evidencias

| Evidencia | Ubicación |
|---|---|
| Tuplas M = (Q, Σ, Γ, δ, q₀, B, F) y tablas de transiciones | [Ejercicio 1](docs/practica10/01-maquinas-que-deciden.md) |
| 10 simulaciones por máquina (5 aceptadas y 5 rechazadas, con casos límite) | [Ejercicio 1](docs/practica10/01-maquinas-que-deciden.md) · [`casos/practica10/`](casos/practica10/) |
| Argumentos de detención y decidibilidad | [Ejercicio 1](docs/practica10/01-maquinas-que-deciden.md#por-qué-se-detiene-con-toda-entrada) |
| Variante que no se detiene y diferencia entre reconocer y decidir | [Variantes](docs/practica10/02-reconocer-y-decidir.md) |
| Capturas de AUTECH (Simulación y Grafo) | [`evidencias/practica10/autech/`](evidencias/practica10/autech/) |
| Capturas de las mismas corridas en el simulador del repositorio | [`evidencias/practica10/`](evidencias/practica10/) |
| Modelos, codificaciones y justificación de decidibilidad de los problemas | [Ejercicio 2](docs/practica10/03-modelado-de-problemas.md) |
| Expresión regular y AFD de identificadores, gramática y derivación, propiedad indecidible | [Ejercicio 3](docs/practica10/04-compiladores.md) |
| Pruebas automatizadas | [`tests/test_practica10.py`](tests/test_practica10.py) y pestaña **Actions** |

### Abrir las máquinas en AUTECH

1. Copia al teléfono los `.jff` de [`automatas/practica10/`](automatas/practica10/).
2. En AUTECH entra como invitado y abre **Herramientas → Máquina de Turing**; importa el `.jff` (por
   ejemplo `potencias-de-dos.jff`). Si prefieres capturarla a mano, la tupla y la tabla de cada máquina
   están en el Ejercicio 1.
3. En **Simulación** escribe la entrada y ejecútala paso a paso; en **Grafo** se ve el diagrama.
4. Guarda las capturas en `evidencias/practica10/autech/` con los nombres que indica cada documento
   (por ejemplo `potencias-de-dos-acepta-simulacion.png` y `potencias-de-dos-acepta-grafo.png`).

Herramienta de apoyo: [`scripts/practica10.py`](scripts/practica10.py) genera los `.jff`, los casos y
las tablas de los documentos.

Prácticas anteriores: [docs/practica9/](docs/practica9/) · [docs/practica8/](docs/practica8/) ·
[docs/practica7/](docs/practica7/) · [docs/practica6/](docs/practica6/) · [docs/practica5/](docs/practica5/) ·
[docs/practica4/](docs/practica4/).

---

## Cómo usar el software

### Requisitos

- Python 3.11, 3.12 o 3.13, **o** Docker Desktop.
- Git, o descargar el repositorio desde **Code → Download ZIP**.

### Opción 1. En tu computadora

Windows (PowerShell), desde la carpeta del repositorio:

```powershell
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install "flet[all]==0.86.5"
python src\app.py
```

Linux o macOS:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install "flet[all]==0.86.5"
python src/app.py
```

`flet[all]` agrega el componente de escritorio y abre la aplicación en una ventana. Para abrirla en el
navegador, en PowerShell ejecuta `$env:FLET_FORCE_WEB_SERVER="true"` (en Linux:
`export FLET_FORCE_WEB_SERVER=true`) antes de `python src/app.py` y abre <http://localhost:8550>.

### Opción 2. Con Docker

Desde la carpeta `entorno/`:

```bash
docker compose build
docker compose up py312
```

Abre <http://localhost:8550>. Los detalles, los requisitos y la solución de problemas están en
[DOCKER.md](DOCKER.md).

### Opción 3. Desde GitHub, sin instalar nada

En la página del repositorio: **Code → Codespaces → Create codespace on main**. Al terminar de preparar
el entorno, ejecuta `python src/app.py` en la terminal y abre el puerto 8550 cuando aparezca el aviso.

### Cargar autómatas

El software no abre un diálogo para elegir archivos de tu computadora, porque también funciona en el
navegador y en contenedores. Para usar un archivo tuyo, cópialo a `automatas/` y pulsa **↻** junto a
la lista de archivos de la sección. Las secciones de autómatas finitos solo muestran autómatas
finitos, las secciones **Pila** y **Equivalencia** muestran autómatas de pila (`.jff` de tipo *pda* o `.json` de pila), **Equivalencia** también muestra gramáticas (`.txt` de `gramaticas/` o `.jff` de tipo *grammar*), y
**Turing** muestra máquinas de Turing (definiciones `.txt` y `.jff` de tipo *turing*).

Todo lo que exporta el software se guarda en `salidas/`.


### Sección Turing (Práctica 8)

1. En la barra lateral, abre **Turing**. Se carga la máquina del reactivo 393 como ejemplo.
2. Para usar otra, elígela en la lista (definiciones `.txt` o `.jff` de JFLAP) y pulsa **Cargar**, o
   abre **Definir o editar la máquina** y escribe los estados, Σ, Γ, el blanco, el estado inicial, los
   de aceptación y una transición por renglón con el formato `q0, a > q1, X, R`. Luego pulsa
   **Aplicar definición**: si un símbolo no está en Γ, si el blanco está en Σ o si hay dos
   transiciones para el mismo estado y símbolo, el software lo indica. **Guardar .txt y .jff** lo
   guarda en `salidas/turing/`.
3. Escribe una entrada, ajusta el **límite de pasos** y pulsa **Iniciar**. Avanza o retrocede con
   **◀ ▶**, salta con **|◀ ▶|** o pulsa **Ejecutar de corrido**. En cada paso se muestran el estado, la
   operación (símbolo escrito y movimiento), la cinta con la cabeza resaltada, el estado y la
   transición en el diagrama, y las descripciones instantáneas. Si se alcanza el límite, el resultado
   es *inconcluso*.
4. En **Procesar varias entradas**, escribe las entradas separadas por comas y pulsa **Procesar**: cada
   una da *acepta*, *rechaza* o *inconcluso*, con el número de pasos y la cinta final. **Guardar
   reporte** lo escribe en `salidas/turing/`.
5. En **Máquina de Turing universal**, **Codificar la máquina con la entrada** muestra el código
   binario M111w y **Ejecutar en la MTU** lo ejecuta solo a partir del código.

Las secciones **Equivalencia** (Práctica 7), **Pila** (Práctica 6) y **Visualizar** (Práctica 5) siguen
disponibles.

### Sección Universal (Práctica 9)

1. En la barra lateral, abre **Universal**. Se carga el primer caso (palíndromos con `abba`).
2. Elige otro en **Caso de prueba** y pulsa **Cargar caso**, o escribe tu propia cadena ⟨M, w⟩ en el
   campo grande. En **Nombres de Γ** escribe los símbolos en el orden de sus códigos, empezando por el
   blanco (por ejemplo `B, a, b`); puedes dejarlo vacío.
3. Pulsa **Decodificar**: aparecen la tupla de M, el diagrama y la tabla δ. Si la cadena está mal
   formada, se muestra el error con su posición y una marca `^` en el fragmento.
4. Pulsa **Ejecutar M directamente y en la MTU**: se comparan el resultado, los pasos y la cinta final
   de las dos ejecuciones. Ajusta los límites de pasos si hace falta.
5. En **Paso a paso de la MTU**, pulsa **Reiniciar** y avanza con **+1** … **+10000** o **Hasta
   detenerse**. Se muestran el estado, la posición de la cabeza, la cinta y los últimos pasos.

La sección **Turing** también puede abrir `.jff` con bloques, como la MTU.

### Ejecutar las pruebas

```bash
pytest -q
```

En Docker: `docker compose run --rm py311 pytest -q` (y `py312`, `py313`). En GitHub, la pestaña
**Actions** las ejecuta con Python 3.11, 3.12 y 3.13 en cada *push*.

Las pruebas de esta práctica recorren todas las entradas hasta cierta longitud para comprobar que las
máquinas del Ejercicio 1 se detienen y responden según la propiedad, que las variantes no siempre se
detienen, y que los modelos del Ejercicio 2 coinciden con la búsqueda directa. Para ver las tablas o
volver a generar los archivos:

```bash
python scripts/practica10.py
python scripts/practica10.py --archivos
```

Las máquinas de esta práctica también se abren en la sección **Turing** (busca `practica10` en la lista
de máquinas); las entradas de `casos/practica10/` se cargan solas en **Procesar varias entradas**.

---

## Estructura del repositorio

```
.
├── README.md  DOCKER.md  requirements.txt  pytest.ini  main.py  pyproject.toml
├── .github/workflows/pruebas.yml     pruebas en Python 3.11, 3.12 y 3.13
├── entorno/                          Dockerfile y compose.yml
├── src/
│   ├── lenguajes.py  automata.py  formatos.py  conversiones.py  expresiones.py  ...
│   ├── automata_pila.py  simulacion_pila.py  gramatica_libre.py  conversion_pila.py  comparacion.py
│   ├── turing.py                     maquina de Turing y archivos .txt/.jff (sin Flet)
│   ├── simulacion_turing.py          cinta, pasos, descripciones instantaneas y reporte (sin Flet)
│   ├── universal.py                  codificacion binaria y maquina universal (sin Flet)
│   ├── codificacion_mtu.py           codificacion <M, w> de la MTU, validacion y comparacion (sin Flet)
│   ├── jflap_bloques.py              importar .jff con bloques y comodines de JFLAP (sin Flet)
│   ├── afd_codigo.py                 decisor del reactivo 461 (sin Flet)
│   ├── problemas.py                  problemas clasicos como lenguajes y sus decisores (sin Flet)
│   ├── disposicion.py  dibujo.py     posiciones y dibujo en el lienzo
│   └── app.py                        interfaz
├── tests/                            pruebas con pytest
├── automatas/practica10/             maquinas de Turing y AFD de la practica (.jff y .txt)
├── casos/practica10/                 entradas de cada maquina con su resultado esperado
├── gramaticas/practica10/            gramatica de expresiones aritmeticas
├── scripts/                          practica10.py, codificaciones.py, maquinas_turing.py, ...
├── docs/practica10/                  reporte de la Practica 10
└── evidencias/practica10/            capturas del simulador y de AUTECH
```

---

<a id="english-version"></a>

# English version

# Lab 10

## General information

- **Course:** Theory of Computation
- **Degree program:** Computer Systems Engineering
- **Professor:** Gabriel Hurtado Aviles
- **Due date:** as posted in Classroom

## Student

- Ángel Saúl Hernández Aguilar

---

## Lab contents

**Using AUTECH to identify when a Turing machine halts on decidable problems, modeling computational
problems, and relating the Theory of Computation to compilers.**

| Part | Document | Files |
|---|---|---|
| Introduction: decidable and undecidable problems | [docs/practica10/00-introduccion.md](docs/practica10/00-introduccion.md) | |
| 1. Deciding machines: tuples, tables, simulations and halting arguments | [docs/practica10/01-maquinas-que-deciden.md](docs/practica10/01-maquinas-que-deciden.md) | [`potencias-de-dos.jff`](automatas/practica10/potencias-de-dos.jff) · [`multiplicacion.jff`](automatas/practica10/multiplicacion.jff) |
| 1. Variants that recognize without deciding | [docs/practica10/02-reconocer-y-decidir.md](docs/practica10/02-reconocer-y-decidir.md) | [`potencias-de-dos-reconocedora.jff`](automatas/practica10/potencias-de-dos-reconocedora.jff) · [`multiplicacion-reconocedora.jff`](automatas/practica10/multiplicacion-reconocedora.jff) |
| 2. Modeling: hobbits and ogres, water jugs, 8-puzzle, knapsack and Towers of Hanoi | [docs/practica10/03-modelado-de-problemas.md](docs/practica10/03-modelado-de-problemas.md) | [`hobbits-ogros.jff`](automatas/practica10/hobbits-ogros.jff) · [`jarrones.jff`](automatas/practica10/jarrones.jff) · `src/problemas.py` |
| 3. Compilers: phases, models, identifiers, expressions and Rice's theorem | [docs/practica10/04-compiladores.md](docs/practica10/04-compiladores.md) | [`identificadores.jff`](automatas/practica10/identificadores.jff) · [`expresiones.jff`](gramaticas/practica10/expresiones.jff) |
| Conclusions and references (APA) | [docs/practica10/05-conclusiones-y-referencias.md](docs/practica10/05-conclusiones-y-referencias.md) | |

### Evidence index

| Evidence | Location |
|---|---|
| Tuples M = (Q, Σ, Γ, δ, q₀, B, F) and transition tables | [Exercise 1](docs/practica10/01-maquinas-que-deciden.md) |
| 10 simulations per machine (5 accepted and 5 rejected, with edge cases) | [Exercise 1](docs/practica10/01-maquinas-que-deciden.md) · [`casos/practica10/`](casos/practica10/) |
| Halting arguments and decidability | [Exercise 1](docs/practica10/01-maquinas-que-deciden.md#por-qué-se-detiene-con-toda-entrada) |
| Non-halting variant and the difference between recognizing and deciding | [Variants](docs/practica10/02-reconocer-y-decidir.md) |
| AUTECH screenshots (Simulation and Graph) | [`evidencias/practica10/autech/`](evidencias/practica10/autech/) |
| The same runs in the repository's simulator | [`evidencias/practica10/`](evidencias/practica10/) |
| Models, encodings and decidability of the problems | [Exercise 2](docs/practica10/03-modelado-de-problemas.md) |
| Identifier regular expression and DFA, grammar and derivation, undecidable property | [Exercise 3](docs/practica10/04-compiladores.md) |
| Automated tests | [`tests/test_practica10.py`](tests/test_practica10.py) and the **Actions** tab |

### Opening the machines in AUTECH

1. Copy the `.jff` files in [`automatas/practica10/`](automatas/practica10/) to the phone.
2. In AUTECH, sign in as a guest and open **Herramientas → Máquina de Turing**; import the `.jff` file
   (for example `potencias-de-dos.jff`). To enter it by hand instead, each machine's tuple and table are
   in Exercise 1.
3. In **Simulación**, type the input and run it step by step; **Grafo** shows the diagram.
4. Save the screenshots in `evidencias/practica10/autech/` with the names given in each document (for
   example `potencias-de-dos-acepta-simulacion.png` and `potencias-de-dos-acepta-grafo.png`).

Supporting tool: [`scripts/practica10.py`](scripts/practica10.py) writes the `.jff` files, the cases
and the tables in the documents.

Previous labs: [docs/practica9/](docs/practica9/) · [docs/practica8/](docs/practica8/) ·
[docs/practica7/](docs/practica7/) · [docs/practica6/](docs/practica6/) · [docs/practica5/](docs/practica5/) ·
[docs/practica4/](docs/practica4/).

The lab documents are written in Spanish.

---

## How to use the software

### Requirements

- Python 3.11, 3.12 or 3.13, **or** Docker Desktop.
- Git, or download the repository with **Code → Download ZIP**.

### Option 1. On your computer

Windows (PowerShell), from the repository folder:

```powershell
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
pip install "flet[all]==0.86.5"
python src\app.py
```

Linux or macOS:

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install "flet[all]==0.86.5"
python src/app.py
```

`flet[all]` adds the desktop component and opens the app in a window. To open it in the browser instead,
run `$env:FLET_FORCE_WEB_SERVER="true"` in PowerShell (Linux: `export FLET_FORCE_WEB_SERVER=true`)
before `python src/app.py`, then open <http://localhost:8550>.

### Option 2. With Docker

From the `entorno/` folder:

```bash
docker compose build
docker compose up py312
```

Open <http://localhost:8550>. Details, requirements and troubleshooting are in [DOCKER.md](DOCKER.md).

### Option 3. From GitHub, with nothing to install

On the repository page: **Code → Codespaces → Create codespace on main**. When the environment is ready,
run `python src/app.py` in the terminal and open port 8550 when prompted.

### Loading automata

The software does not open a file picker for your computer, because it also runs in the browser and in
containers. To use your own file, copy it into `automatas/` and press **↻** next to the section's file
list. The finite automata sections only list finite automata, the **Pila** and **Equivalencia** sections list
pushdown automata (`.jff` files of type *pda* or pushdown `.json` files), **Equivalencia** also lists grammars
(`.txt` files in `gramaticas/` or `.jff` files of type *grammar*), and **Turing** lists Turing machines
(`.txt` definitions and `.jff` files of type *turing*).

Everything the software exports is saved in `salidas/`.



### The Turing section (Lab 8)

1. In the side bar, open **Turing**. The machine from problem 393 is loaded as an example.
2. To use another one, pick it from the list (`.txt` definitions or JFLAP `.jff` files) and press
   **Cargar**, or open **Definir o editar la maquina** and enter the states, Σ, Γ, the blank, the
   initial state, the accepting states and one transition per line in the format `q0, a > q1, X, R`.
   Then press **Aplicar definicion**: the software reports any symbol outside Γ, a blank inside Σ, or
   two transitions for the same state and symbol. **Guardar .txt y .jff** saves it in `salidas/turing/`.
3. Type an input, set the **step limit** and press **Iniciar**. Step forward or back with **◀ ▶**, jump
   with **|◀ ▶|**, or press **Ejecutar de corrido** to run continuously. Each step shows the state, the
   operation (symbol written and move), the tape with the head highlighted, the state and transition
   on the diagram, and the instantaneous descriptions. If the limit is reached, the result is
   *inconcluso* (inconclusive).
4. In **Procesar varias entradas**, type the inputs separated by commas and press **Procesar**: each
   one gets *acepta* (accept), *rechaza* (reject) or *inconcluso*, with its step count and final tape.
   **Guardar reporte** saves the report in `salidas/turing/`.
5. In **Maquina de Turing universal**, **Codificar la maquina con la entrada** shows the binary code
   M111w and **Ejecutar en la MTU** runs it from the code alone.

The **Equivalencia** (Lab 7), **Pila** (Lab 6) and **Visualizar** (Lab 5) sections are still available.

### The Universal section (Lab 9)

1. In the side bar, open **Universal**. The first case (palindromes with `abba`) is loaded.
2. Pick another one in **Caso de prueba** and press **Cargar caso**, or type your own ⟨M, w⟩ string in
   the large field. In **Nombres de Γ** type the symbols in the order of their codes, starting with the
   blank (for example `B, a, b`); it may be left empty.
3. Press **Decodificar**: M's tuple, diagram and δ table appear. If the string is malformed, the error is
   shown with its position and a `^` mark under the fragment.
4. Press **Ejecutar M directamente y en la MTU**: the result, steps and final tape of both runs are
   compared. Change the step limits if needed.
5. In **Paso a paso de la MTU**, press **Reiniciar** and advance with **+1** … **+10000** or **Hasta
   detenerse**. The state, head position, tape and latest steps are shown.

The **Turing** section can also open `.jff` files with blocks, such as the UTM.

### Running the tests

```bash
pytest -q
```

With Docker: `docker compose run --rm py311 pytest -q` (and `py312`, `py313`). On GitHub, the
**Actions** tab runs them with Python 3.11, 3.12 and 3.13 on every push.

This lab's tests go through every input up to a given length to check that the Exercise 1 machines halt
and answer according to the property, that the variants do not always halt, and that the Exercise 2
models match the direct search. To see the tables or rewrite the files:

```bash
python scripts/practica10.py
python scripts/practica10.py --archivos
```

This lab's machines also open in the **Turing** section (look for `practica10` in the machine list); the
inputs in `casos/practica10/` load automatically into **Procesar varias entradas**.

---

## Repository layout

```
.
├── README.md  DOCKER.md  requirements.txt  pytest.ini  main.py  pyproject.toml
├── .github/workflows/pruebas.yml     tests on Python 3.11, 3.12 and 3.13
├── entorno/                          Dockerfile and compose.yml
├── src/
│   ├── lenguajes.py  automata.py  formatos.py  conversiones.py  expresiones.py  ...
│   ├── automata_pila.py  simulacion_pila.py  gramatica_libre.py  conversion_pila.py  comparacion.py
│   ├── turing.py                     Turing machine and .txt/.jff files (no Flet)
│   ├── simulacion_turing.py          tape, steps, instantaneous descriptions and report (no Flet)
│   ├── universal.py                  binary encoding and universal machine (no Flet)
│   ├── codificacion_mtu.py           UTM <M, w> encoding, validation and comparison (no Flet)
│   ├── jflap_bloques.py              import JFLAP .jff files with blocks and wildcards (no Flet)
│   ├── afd_codigo.py                 decider for problem 461 (no Flet)
│   ├── problemas.py                  classic problems as languages and their deciders (no Flet)
│   ├── disposicion.py  dibujo.py     layout and canvas drawing
│   └── app.py                        user interface
├── tests/                            pytest tests
├── automatas/practica10/             Turing machines and DFAs of the lab (.jff and .txt)
├── casos/practica10/                 inputs for each machine with the expected result
├── gramaticas/practica10/            arithmetic expression grammar
├── scripts/                          practica10.py, codificaciones.py, maquinas_turing.py, ...
├── docs/practica10/                  Lab 10 report
└── evidencias/practica10/            simulator and AUTECH screenshots
```
