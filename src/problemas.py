"""Problemas clasicos planteados como problemas de decision, con un algoritmo que siempre termina.

Cada problema tiene un decisor y, cuando el espacio de estados es finito, un automata finito cuyo
lenguaje son las secuencias de movimientos que resuelven la instancia.
"""

from __future__ import annotations

from collections import deque
from itertools import combinations
from math import gcd

from automata import Automata


def _bfs(inicial, sucesores, es_meta):
    """Busqueda en amplitud: regresa el camino mas corto (lista de acciones) o None."""
    padres = {inicial: None}
    cola = deque([inicial])
    while cola:
        actual = cola.popleft()
        if es_meta(actual):
            camino = []
            while padres[actual] is not None:
                actual, accion = padres[actual]
                camino.append(accion)
            return camino[::-1]
        for accion, siguiente in sucesores(actual):
            if siguiente not in padres:
                padres[siguiente] = (actual, accion)
                cola.append(siguiente)
    return None


def _automata(inicial, sucesores, es_meta, nombre_estado, alfabeto, nombre) -> Automata:
    """AFD completo con todos los estados alcanzables y un estado muerto 'X'."""
    a = Automata([], alfabeto, nombre_estado(inicial), set(), {}, nombre)
    a.estados.append(nombre_estado(inicial))
    vistos, cola, muerto = {inicial}, deque([inicial]), False
    while cola:
        actual = cola.popleft()
        if es_meta(actual):
            a.finales.add(nombre_estado(actual))
        destinos = dict(sucesores(actual))
        for s in alfabeto:
            if s in destinos:
                a.agregar_transicion(nombre_estado(actual), s, nombre_estado(destinos[s]))
                if destinos[s] not in vistos:
                    vistos.add(destinos[s])
                    cola.append(destinos[s])
            else:
                a.agregar_transicion(nombre_estado(actual), s, "X")
                muerto = True
    if muerto:
        for s in alfabeto:
            a.agregar_transicion("X", s, "X")
        a.estados = [q for q in a.estados if q != "X"] + ["X"]
    return a


# Hobbits y ogros
# Estado (hobbits en la orilla izquierda, ogros en la izquierda, orilla de la balsa: 0 izq, 1 der).
VIAJES = {"a": (2, 0), "b": (0, 2), "c": (1, 1), "d": (1, 0), "e": (0, 1)}


def seguro(h: int, o: int, total_h: int = 3, total_o: int = 3) -> bool:
    derecha_h, derecha_o = total_h - h, total_o - o
    return (h == 0 or h >= o) and (derecha_h == 0 or derecha_h >= derecha_o)


def viajes_hobbits(estado, total_h: int = 3, total_o: int = 3):
    h, o, lado = estado
    signo = -1 if lado == 0 else 1
    for simbolo, (dh, do) in VIAJES.items():
        nh, no = h + signo * dh, o + signo * do
        if 0 <= nh <= total_h and 0 <= no <= total_o and seguro(nh, no, total_h, total_o):
            yield simbolo, (nh, no, 1 - lado)


def hobbits_ogros(total_h: int = 3, total_o: int = 3) -> list[str] | None:
    return _bfs((total_h, total_o, 0), lambda e: viajes_hobbits(e, total_h, total_o), lambda e: e[:2] == (0, 0))


def es_solucion_hobbits(cadena: str, total_h: int = 3, total_o: int = 3) -> bool:
    estado = (total_h, total_o, 0)
    for s in cadena:
        destinos = dict(viajes_hobbits(estado, total_h, total_o))
        if s not in destinos:
            return False
        estado = destinos[s]
    return estado[:2] == (0, 0)


def afd_hobbits() -> Automata:
    return _automata((3, 3, 0), viajes_hobbits, lambda e: e[:2] == (0, 0),
                     lambda e: f"{e[0]}{e[1]}{'I' if e[2] == 0 else 'D'}", list(VIAJES), "hobbits-ogros")


# Jarrones
# Acciones: f/g llenar A/B, v/w vaciar A/B, p verter A en B, q verter B en A.
ACCIONES_JARRONES = ["f", "g", "p", "q", "v", "w"]


def acciones_jarrones(estado, cap_a: int, cap_b: int):
    a, b = estado
    pasa_ab, pasa_ba = min(a, cap_b - b), min(b, cap_a - a)
    yield from [("f", (cap_a, b)), ("g", (a, cap_b)), ("v", (0, b)), ("w", (a, 0)),
                ("p", (a - pasa_ab, b + pasa_ab)), ("q", (a + pasa_ba, b - pasa_ba))]


def jarrones(cap_a: int, cap_b: int, meta: int) -> list[str] | None:
    return _bfs((0, 0), lambda e: acciones_jarrones(e, cap_a, cap_b), lambda e: meta in e)


def jarrones_tiene_solucion(cap_a: int, cap_b: int, meta: int) -> bool:
    """Criterio de Bezout: se puede medir 'meta' en un jarron si cabe y es multiplo del mcd."""
    return 0 <= meta <= max(cap_a, cap_b) and meta % gcd(cap_a, cap_b) == 0


def afd_jarrones(cap_a: int = 4, cap_b: int = 3, meta: int = 2) -> Automata:
    return _automata((0, 0), lambda e: acciones_jarrones(e, cap_a, cap_b), lambda e: meta in e,
                     lambda e: f"{e[0]}-{e[1]}", ACCIONES_JARRONES, "jarrones")


# Rompecabezas de 8 piezas
META_8 = "12345678_"


def inversiones(tablero: str) -> int:
    fichas = [c for c in tablero if c != "_"]
    return sum(1 for i, j in combinations(range(len(fichas)), 2) if fichas[i] > fichas[j])


def ocho_resoluble(tablero: str, meta: str = META_8) -> bool:
    """En un tablero de 3x3 cada movimiento conserva la paridad de las inversiones."""
    if sorted(tablero) != sorted(meta):
        raise ValueError("El tablero debe tener las fichas 1 a 8 y un hueco '_'.")
    return inversiones(tablero) % 2 == inversiones(meta) % 2


def movimientos_8(tablero: str):
    h = tablero.index("_")
    fila, col = divmod(h, 3)
    # La letra dice hacia donde se mueve el hueco.
    for letra, df, dc in (("u", -1, 0), ("d", 1, 0), ("l", 0, -1), ("r", 0, 1)):
        f, c = fila + df, col + dc
        if 0 <= f < 3 and 0 <= c < 3:
            otro = f * 3 + c
            lista = list(tablero)
            lista[h], lista[otro] = lista[otro], lista[h]
            yield letra, "".join(lista)


def ocho_piezas(tablero: str, meta: str = META_8) -> list[str] | None:
    if not ocho_resoluble(tablero, meta):
        return None
    return _bfs(tablero, movimientos_8, lambda t: t == meta)


# Mochila (version de decision)
def mochila_fuerza_bruta(pesos: list[int], valores: list[int], capacidad: int, cota: int) -> list[int] | None:
    """Revisa los 2^n subconjuntos: siempre termina, pero en tiempo exponencial."""
    n = len(pesos)
    for r in range(n + 1):
        for sub in combinations(range(n), r):
            if sum(pesos[i] for i in sub) <= capacidad and sum(valores[i] for i in sub) >= cota:
                return list(sub)
    return None


def mochila_programacion_dinamica(pesos: list[int], valores: list[int], capacidad: int) -> int:
    """Mejor valor en O(n * capacidad): seudopolinomial, depende del valor numerico de la capacidad."""
    mejor = [0] * (capacidad + 1)
    for p, v in zip(pesos, valores):
        for c in range(capacidad, p - 1, -1):
            mejor[c] = max(mejor[c], mejor[c - p] + v)
    return mejor[capacidad]


def verificar_mochila(pesos, valores, capacidad, cota, certificado: list[int]) -> bool:
    """Verificar un certificado es rapido (tiempo lineal): por eso el problema esta en NP."""
    if len(set(certificado)) != len(certificado) or any(not 0 <= i < len(pesos) for i in certificado):
        return False
    return sum(pesos[i] for i in certificado) <= capacidad and sum(valores[i] for i in certificado) >= cota


# Torres de Hanoi
def hanoi(n: int, origen: str = "A", destino: str = "C", auxiliar: str = "B") -> list[str]:
    """Sigue la gramatica H(n) -> H(n-1) m H(n-1): cada movimiento es 'origen destino'."""
    if n == 0:
        return []
    return (hanoi(n - 1, origen, auxiliar, destino) + [origen + destino]
            + hanoi(n - 1, auxiliar, destino, origen))


def es_solucion_hanoi(n: int, movimientos: list[str]) -> bool:
    torres = {"A": list(range(n, 0, -1)), "B": [], "C": []}
    for m in movimientos:
        if len(m) != 2 or m[0] not in torres or m[1] not in torres or not torres[m[0]]:
            return False
        disco = torres[m[0]][-1]
        if torres[m[1]] and torres[m[1]][-1] < disco:
            return False
        torres[m[1]].append(torres[m[0]].pop())
    return torres["C"] == list(range(n, 0, -1))
