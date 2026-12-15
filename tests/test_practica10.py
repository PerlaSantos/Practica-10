"""Maquinas que deciden y que solo reconocen, modelos de los problemas clasicos y ejemplos de compiladores."""
import importlib.util
import random
from itertools import product
from pathlib import Path

import pytest

import formatos
import gramatica_libre as gl
import problemas as pr
import simulacion_turing as st
import turing as tu

RAIZ = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location("script_practica10", RAIZ / "scripts" / "practica10.py")
p10 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(p10)


@pytest.mark.parametrize("nombre, longitud", [("potencias-de-dos", 33), ("multiplicacion", 7)])
def test_las_maquinas_deciden_su_lenguaje(nombre, longitud):
    """Todas las cadenas hasta cierta longitud: la maquina se detiene y responde segun la propiedad."""
    m = p10.cargar(nombre)
    for n in range(longitud + 1):
        for w in product(m.entrada, repeat=n):
            w = "".join(w)
            r = st.simular(m, w, 10 ** 5, historial=False)
            assert r.resultado == ("acepta" if p10.en_l(nombre, w) else "rechaza"), w


@pytest.mark.parametrize("nombre", list(p10.DECIDEN) + list(p10.VARIANTES))
def test_casos_documentados(nombre):
    m = p10.cargar(nombre)
    limite = p10.LIMITE_VARIANTE if nombre in p10.VARIANTES else st.LIMITE
    casos = st.leer_casos((RAIZ / "casos" / "practica10" / f"{nombre}.txt").read_text(encoding="utf-8"))
    assert casos
    for w, esperado, cinta in casos:
        r = st.simular(m, w, limite)
        assert r.resultado == esperado, w
        if cinta is not None:
            assert r.cinta_final() == cinta


@pytest.mark.parametrize("nombre", list(p10.DECIDEN))
def test_al_menos_cinco_aceptadas_y_cinco_rechazadas(nombre):
    entradas = p10.DECIDEN[nombre]
    assert sum(p10.en_l(nombre, w) for w in entradas) >= 5
    assert sum(not p10.en_l(nombre, w) for w in entradas) >= 5
    assert "" in entradas


@pytest.mark.parametrize("nombre, longitud", [("potencias-de-dos-reconocedora", 20),
                                              ("multiplicacion-reconocedora", 6)])
def test_la_variante_reconoce_el_mismo_lenguaje_pero_no_siempre_se_detiene(nombre, longitud):
    m = p10.cargar(nombre)
    no_termina = 0
    for n in range(longitud + 1):
        for w in product(m.entrada, repeat=n):
            w = "".join(w)
            r = st.simular(m, w, 3000, historial=False)
            if p10.en_l(nombre, w):
                assert r.resultado == "acepta", w
            else:
                assert r.resultado != "acepta", w
                no_termina += r.resultado == "inconcluso"
    assert no_termina > 0


def test_la_variante_sigue_sin_detenerse_con_mas_pasos():
    m = p10.cargar("potencias-de-dos-reconocedora")
    for limite in (100, 10_000, 100_000):
        r = st.simular(m, "000", limite, historial=False)
        assert r.resultado == "inconcluso" and r.final.estado == "q6"


def test_cota_de_pasos_de_potencias_de_dos():
    """El argumento de detencion da a lo mas (2n + 2)(log2 n + 2) pasos."""
    import math
    for n, mayor in p10.pasos_maximos("potencias-de-dos", 40):
        assert mayor <= (2 * n + 2) * (math.log2(max(n, 1)) + 2)


@pytest.mark.parametrize("nombre", list(p10.DECIDEN) + list(p10.VARIANTES))
def test_jff_de_las_maquinas(nombre):
    m = p10.cargar(nombre)
    texto = (RAIZ / "automatas" / "practica10" / f"{nombre}.jff").read_text(encoding="utf-8")
    assert texto == tu.escribir_jff_texto(m, p10.posiciones(m))
    assert set(tu.leer_jff_texto(texto, entrada=m.entrada).transiciones) == set(m.transiciones)


@pytest.mark.parametrize("nombre", ["hobbits-ogros", "jarrones", "identificadores"])
def test_jff_de_los_afd(nombre):
    a = p10.afds()[nombre]
    leido = formatos.leer_jff_texto((RAIZ / "automatas" / "practica10" / f"{nombre}.jff").read_text(encoding="utf-8"))
    assert leido.es_determinista() and leido.es_completo()
    assert set(leido.estados) == set(a.estados) and leido.finales == a.finales
    assert leido.transiciones == a.transiciones


def test_hobbits_ogros():
    solucion = "".join(pr.hobbits_ogros())
    assert len(solucion) == 11
    assert pr.es_solucion_hobbits(solucion)
    a = pr.afd_hobbits()
    assert a.acepta(solucion)
    for n in range(8):
        for w in product("abcde", repeat=n):
            w = "".join(w)
            assert a.acepta(w) == pr.es_solucion_hobbits(w)


def test_hobbits_sin_solucion_con_cuatro_y_cuatro():
    """Con balsa de dos lugares, 4 hobbits y 4 ogros no pueden cruzar."""
    assert pr.hobbits_ogros(4, 4) is None


def test_jarrones():
    assert len(pr.jarrones(4, 3, 2)) == 4
    a = pr.afd_jarrones()
    assert a.acepta("".join(pr.jarrones(4, 3, 2)))
    assert not a.acepta("fv")
    for ca in range(1, 8):
        for cb in range(1, 8):
            for meta in range(0, 9):
                assert (pr.jarrones(ca, cb, meta) is not None) == pr.jarrones_tiene_solucion(ca, cb, meta)


def test_ocho_piezas_paridad():
    alcanzables = {pr.META_8}
    frontera = [pr.META_8]
    while frontera:
        nueva = []
        for t in frontera:
            for _, s in pr.movimientos_8(t):
                if s not in alcanzables:
                    alcanzables.add(s)
                    nueva.append(s)
        frontera = nueva
    assert len(alcanzables) == 181440
    rnd = random.Random(10)
    for _ in range(300):
        t = list(pr.META_8)
        rnd.shuffle(t)
        t = "".join(t)
        assert pr.ocho_resoluble(t) == (t in alcanzables)


def test_ocho_piezas_solucion():
    assert pr.ocho_piezas("1234_5786") == ["r", "d"]
    assert pr.ocho_piezas("21345678_") is None
    with pytest.raises(ValueError):
        pr.ocho_resoluble("123")


def test_mochila():
    rnd = random.Random(3)
    for _ in range(200):
        n = rnd.randint(0, 7)
        pesos = [rnd.randint(1, 9) for _ in range(n)]
        valores = [rnd.randint(1, 9) for _ in range(n)]
        cap, cota = rnd.randint(0, 20), rnd.randint(0, 30)
        cert = pr.mochila_fuerza_bruta(pesos, valores, cap, cota)
        assert (cert is not None) == (pr.mochila_programacion_dinamica(pesos, valores, cap) >= cota)
        if cert is not None:
            assert pr.verificar_mochila(pesos, valores, cap, cota, cert)
    assert not pr.verificar_mochila([2], [3], 5, 1, [0, 0])


def test_hanoi():
    for n in range(8):
        movimientos = pr.hanoi(n)
        assert len(movimientos) == 2 ** n - 1
        assert pr.es_solucion_hanoi(n, movimientos)
    assert not pr.es_solucion_hanoi(2, ["AC", "AC"])
    assert not pr.es_solucion_hanoi(2, ["AB"])


def test_gramatica_de_expresiones():
    g = p10.gramatica_expresiones()
    a = gl.analizar(g, "i+i*i")
    assert a.aceptada
    assert gl.ver_simbolos(a.derivacion()[-1]) == "i+i*i"
    for buena in ("i", "(i)", "i*(i+i)", "((i))+i*i"):
        assert gl.analizar(g, buena).aceptada
    for mala in ("", "i+", "+i", "i*+i", "(i", "ii"):
        assert not gl.analizar(g, mala).aceptada


def test_afd_de_identificadores():
    a = p10.afd_identificadores()
    for buena in ("l", "_", "ld", "l_d", "__", "lldd_"):
        assert a.acepta(buena)
    for mala in ("", "d", "dl", "d_"):
        assert not a.acepta(mala)
