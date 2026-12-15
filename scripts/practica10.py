"""Archivos y tablas de la Practica 10: deciden, reconocedoras, modelos de problemas y compiladores.

Uso:
    python scripts/practica10.py              imprime las tablas en Markdown
    python scripts/practica10.py --archivos   escribe los .jff y los casos
"""

from __future__ import annotations

import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "src"))

import formatos  # noqa: E402
import gramatica_libre as gl  # noqa: E402
import problemas as pr  # noqa: E402
import simulacion_turing as st  # noqa: E402
import turing as tu  # noqa: E402
from automata import Automata  # noqa: E402
from disposicion import aristas_en_renglones, posiciones_iniciales  # noqa: E402

MAQUINAS = RAIZ / "automatas" / "practica10"
CASOS = RAIZ / "casos" / "practica10"
GRAMATICAS = RAIZ / "gramaticas" / "practica10"
LIMITE_VARIANTE = 2000

# nombre: (tipo, limite, [entradas]); el resultado esperado lo da la propiedad del lenguaje.
DECIDEN = {
    "potencias-de-dos": ["0", "00", "0000", "00000000", "0000000000000000",
                         "", "000", "00000", "000000", "000000000000"],
    "multiplicacion": ["abc", "abbcc", "aabcc", "aabbcccc", "aaabbcccccc",
                       "", "ab", "abcc", "aabbccc", "acb"],
}
# En las variantes se anota el resultado esperado: con algunas cadenas fuera de L no se detienen.
VARIANTES = {
    "potencias-de-dos-reconocedora": [("0", "acepta"), ("0000", "acepta"), ("", "rechaza"),
                                      ("000", "inconcluso"), ("000000", "inconcluso")],
    "multiplicacion-reconocedora": [("abc", "acepta"), ("aabbcccc", "acepta"), ("ab", "rechaza"),
                                    ("abcc", "rechaza"), ("aabbccc", "inconcluso"), ("abbc", "inconcluso")],
}


def en_l(nombre: str, w: str) -> bool:
    if nombre.startswith("potencias-de-dos"):
        n = len(w)
        return n > 0 and set(w) == {"0"} and n & (n - 1) == 0
    i = len(w) - len(w.lstrip("a"))
    resto = w[i:]
    j = len(resto) - len(resto.lstrip("b"))
    k = len(resto[j:])
    return i >= 1 and j >= 1 and resto[j:] == "c" * k and k == i * j


def cargar(nombre: str) -> tu.MaquinaTuring:
    return tu.leer_archivo(MAQUINAS / f"{nombre}.txt")


def posiciones(m: tu.MaquinaTuring) -> dict:
    aristas = aristas_en_renglones([(t.estado, t.etiqueta, t.destino) for t in m.transiciones])
    pos = posiciones_iniciales(m.estados, m.inicial, aristas, 700, 320)
    return {q: (x * 1.6, y * 1.4) for q, (x, y) in pos.items()}


def afd_identificadores() -> Automata:
    """[letra _][letra digito _]*: l = letra, d = digito, _ = guion bajo."""
    a = Automata(["q0", "q1", "X"], ["l", "d", "_"], "q0", {"q1"}, {}, "identificadores")
    for o, s, d in [("q0", "l", "q1"), ("q0", "_", "q1"), ("q0", "d", "X"), ("q1", "l", "q1"),
                    ("q1", "d", "q1"), ("q1", "_", "q1"), ("X", "l", "X"), ("X", "d", "X"), ("X", "_", "X")]:
        a.agregar_transicion(o, s, d)
    return a


def afds() -> dict[str, Automata]:
    return {"hobbits-ogros": pr.afd_hobbits(), "jarrones": pr.afd_jarrones(), "identificadores": afd_identificadores()}


def gramatica_expresiones() -> gl.Gramatica:
    return gl.leer_archivo(GRAMATICAS / "expresiones.txt")


def texto_casos(nombre: str) -> str:
    variante = nombre in VARIANTES
    entradas = VARIANTES[nombre] if variante else [
        (w, "acepta" if en_l(nombre, w) else "rechaza") for w in DECIDEN[nombre]]
    limite = LIMITE_VARIANTE if variante else st.LIMITE
    lineas = [f"# {nombre} · {'reconoce' if variante else 'decide'} · limite: {limite}",
              "# entrada (λ = vacia), resultado esperado y contenido final de la cinta (- sin revisar)"]
    m = cargar(nombre)
    for w, esperado in entradas:
        cinta = "-" if esperado == "inconcluso" else (st.simular(m, w, limite).cinta_final() or "λ")
        lineas.append(f"{w or 'λ':<20} {esperado:<11} {cinta}")
    return "\n".join(lineas) + "\n"


def escribir_archivos() -> list[Path]:
    rutas = []
    for nombre in list(DECIDEN) + list(VARIANTES):
        m = cargar(nombre)
        ruta = MAQUINAS / f"{nombre}.jff"
        ruta.write_text(tu.escribir_jff_texto(m, posiciones(m)), encoding="utf-8")
        caso = CASOS / f"{nombre}.txt"
        caso.parent.mkdir(parents=True, exist_ok=True)
        caso.write_text(texto_casos(nombre), encoding="utf-8")
        rutas += [ruta, caso]
    for nombre, a in afds().items():
        ruta = MAQUINAS / f"{nombre}.jff"
        ruta.write_text(formatos.escribir_jff_texto(a), encoding="utf-8")
        rutas.append(ruta)
    ruta = GRAMATICAS / "expresiones.jff"
    ruta.write_text(gl.escribir_jff_texto(gramatica_expresiones()), encoding="utf-8")
    return rutas + [ruta]


def tabla_delta(m: tu.MaquinaTuring) -> str:
    encabezado = ["δ"] + [f"`{s}`" for s in m.cinta]
    lineas = ["| " + " | ".join(encabezado) + " |", "|" + "---|" * len(encabezado)]
    for q in m.estados:
        celdas = []
        for s in m.cinta:
            t = m.delta(q, (s,))
            celdas.append(f"({t.destino}, {t.escribe[0]}, {t.mueve[0]})" if t else "—")
        marca = ("→" if q == m.inicial else "") + ("*" if q in m.aceptacion else "")
        lineas.append("| " + " | ".join([f"{marca}{q}"] + celdas) + " |")
    return "\n".join(lineas)


def tabla_afd(a: Automata) -> str:
    lineas = ["| δ | " + " | ".join(f"`{s}`" for s in a.alfabeto) + " |", "|" + "---|" * (len(a.alfabeto) + 1)]
    for q in a.estados:
        marca = ("→" if q == a.inicial else "") + ("*" if q in a.finales else "")
        lineas.append(f"| {marca}{q} | " + " | ".join(", ".join(sorted(a.destinos(q, s))) or "—"
                                                     for s in a.alfabeto) + " |")
    return "\n".join(lineas)


def tabla_simulaciones(nombre: str) -> str:
    m = cargar(nombre)
    variante = nombre in VARIANTES
    limite = LIMITE_VARIANTE if variante else st.LIMITE
    lineas = ["| Entrada | ¿En L? | Resultado | Pasos | Estado final | Cinta final |", "|---|---|---|---|---|---|"]
    for w, esperado, _ in st.leer_casos((CASOS / f"{nombre}.txt").read_text(encoding="utf-8")):
        r = st.simular(m, w, limite, historial=False)
        cinta = "—" if r.resultado == "inconcluso" else f"`{st.ver(r.cinta_final())}`"
        lineas.append(f"| `{st.ver(w)}` | {'sí' if en_l(nombre, w) else 'no'} | {r.resultado} | "
                      f"{r.numero_pasos} | {r.final.estado} | {cinta} |")
    return "\n".join(lineas)


def pasos_maximos(nombre: str, hasta: int) -> list[tuple[int, int]]:
    """Mayor numero de pasos entre todas las entradas de cada longitud (para el argumento de detencion)."""
    from itertools import product
    m = cargar(nombre)
    salida = []
    for n in range(hasta + 1):
        mayor = max(st.simular(m, "".join(w), 10 ** 6, historial=False).numero_pasos
                    for w in product(m.entrada, repeat=n))
        salida.append((n, mayor))
    return salida


if __name__ == "__main__":
    if "--archivos" in sys.argv:
        for ruta in escribir_archivos():
            print(ruta.relative_to(RAIZ))
    else:
        for nombre in list(DECIDEN) + list(VARIANTES):
            m = cargar(nombre)
            print(f"## {nombre}\n\n`{m.tupla()}`\n\n{tabla_delta(m)}\n\n{tabla_simulaciones(nombre)}\n")
        for nombre, a in afds().items():
            print(f"## {nombre}\n\n{tabla_afd(a)}\n")
