"""
Cálculos nuevos que pide la Guía del Examen Final y que la calculadora no tenía.
Tema: parámetro h en Gen{v₁, …, vₖ}, independencia de polinomios, balanceo de
      ecuaciones químicas, modelo de intercambio de Leontief y serie de Maclaurin.
Las partes de las Unidades I y II usan solo Fraction (sin NumPy ni SciPy).
Elaborado por: Manuel Antonio Mayorga Mendoza, Andy Daivari Canales Reyes,
               Antonio Esteban Vargas Ramírez, Luis Xavier Aburto Mantilla.
"""

from __future__ import annotations

import math
from fractions import Fraction

from core.eliminacion_gaussiana import reducir_por_filas, solucion_general
from core.guia.formato import F, fmt, mat


# ─────────────────────────────────────────────────────────────────────────────
# Parámetro h: ¿para qué h el vector y está en Gen{v₁, …, vₖ}?
# ─────────────────────────────────────────────────────────────────────────────

def _fmt_lineal(c, k) -> str:
    """Expresión c + k·h como texto."""
    c, k = F(c), F(k)
    if k == 0:
        return fmt(c)
    parte_h = "h" if k == 1 else "−h" if k == -1 else f"{fmt(k)}h"
    if c == 0:
        return parte_h
    signo = "+" if c > 0 else "−"
    return f"{parte_h} {signo} {fmt(abs(c))}"


def parametro_h(vectores, y_const, y_coef_h):
    """Reduce [v₁ … vₖ | y] cuando y tiene entradas de la forma c + k·h.

    La última columna se guarda como pares (constante, coeficiente de h) y recibe
    exactamente las mismas operaciones de fila que la parte numérica.
    Retorna un dict con los pasos (texto) y los valores de h que hacen consistente el sistema.
    """
    n = len(y_const)
    k = len(vectores)
    A = [[F(vectores[j][i]) for j in range(k)] for i in range(n)]
    col = [[F(y_const[i]), F(y_coef_h[i])] for i in range(n)]
    pasos = []

    def foto(titulo):
        filas = []
        textos = [[fmt(v) for v in A[i]] + [_fmt_lineal(*col[i])] for i in range(n)]
        ancho = max(len(t) for fila in textos for t in fila) + 1
        for fila in textos:
            filas.append("   [ " + " ".join(t.rjust(ancho) for t in fila[:-1]) + "  │ "
                         + fila[-1].rjust(ancho) + " ]")
        pasos.append((titulo, "\n".join(filas)))

    foto("Matriz aumentada [v₁ v₂ v₃ | y]")
    fila_piv = 0
    for c in range(k):
        piv = next((r for r in range(fila_piv, n) if A[r][c] != 0), None)
        if piv is None:
            continue
        if piv != fila_piv:
            A[piv], A[fila_piv] = A[fila_piv], A[piv]
            col[piv], col[fila_piv] = col[fila_piv], col[piv]
            foto(f"R{fila_piv + 1} ↔ R{piv + 1}")
        for r in range(fila_piv + 1, n):
            if A[r][c] != 0:
                factor = A[r][c] / A[fila_piv][c]
                A[r] = [a - factor * p for a, p in zip(A[r], A[fila_piv])]
                col[r] = [col[r][0] - factor * col[fila_piv][0], col[r][1] - factor * col[fila_piv][1]]
                foto(f"R{r + 1} = R{r + 1} − ({fmt(factor)})·R{fila_piv + 1}")
        fila_piv += 1

    # Las filas de ceros en la parte numérica exigen que su última entrada sea 0
    condiciones = []
    for i in range(fila_piv, n):
        c0, kh = col[i]
        if kh == 0:
            condiciones.append(("siempre" if c0 == 0 else "nunca", None, c0, kh))
        else:
            condiciones.append(("h", -c0 / kh, c0, kh))

    valores = [h for tipo, h, *_ in condiciones if tipo == "h"]
    nunca = any(tipo == "nunca" for tipo, *_ in condiciones)
    if nunca or len(set(valores)) > 1:
        conclusion = "Ningún valor de h hace consistente el sistema."
        h_valido = None
    elif valores:
        h_valido = valores[0]
        conclusion = f"y está en Gen{{v₁, v₂, v₃}} solo si h = {fmt(h_valido)}."
    else:
        h_valido = "todo"
        conclusion = "y está en Gen{v₁, v₂, v₃} para cualquier valor de h."
    return {"pasos": pasos, "condiciones": condiciones, "h": h_valido, "conclusion": conclusion,
            "rango": fila_piv}


# ─────────────────────────────────────────────────────────────────────────────
# Balanceo de ecuaciones químicas (sistema homogéneo)
# ─────────────────────────────────────────────────────────────────────────────

def balancear(reactivos, productos):
    """Balancea una ecuación química.

    reactivos / productos: lista de (fórmula, {elemento: átomos}).
    Plantea x₁·r₁ + … = x_k·p₁ + …  →  [r … −p …] x = 0 y busca la solución
    entera positiva más pequeña (variable libre = mínimo común denominador).
    """
    compuestos = reactivos + productos
    elementos = []
    for _, atomos in compuestos:
        for e in atomos:
            if e not in elementos:
                elementos.append(e)
    k = len(compuestos)
    n_r = len(reactivos)
    # Cada fila es un elemento; los productos pasan al lado izquierdo con signo negativo
    A = []
    for e in elementos:
        fila = []
        for idx, (_, atomos) in enumerate(compuestos):
            cant = F(atomos.get(e, 0))
            fila.append(cant if idx < n_r else -cant)
        A.append(fila + [Fraction(0)])
    m = len(elementos)
    res = reducir_por_filas(A, m, k)
    despejes = solucion_general(res["rref"], m, k, res["pivotes"])
    libres = [d["var"] for d in despejes if d["libre"]]
    if len(libres) != 1:
        return {"error": "La ecuación no tiene una única familia de soluciones (más de una variable libre).",
                "elementos": elementos, "A": A, "res": res}
    libre = libres[0]
    # Solución con la variable libre = 1
    base = []
    for d in despejes:
        base.append(Fraction(1) if d["libre"] else d["coefs"].get(libre, Fraction(0)))
    mcm = 1
    for x in base:
        mcm = mcm * x.denominator // math.gcd(mcm, x.denominator)
    enteros = [int(x * mcm) for x in base]
    if any(x < 0 for x in enteros):
        enteros = [-x for x in enteros]
    g = 0
    for x in enteros:
        g = math.gcd(g, abs(x))
    enteros = [x // g for x in enteros]
    return {"elementos": elementos, "A": A, "res": res, "despejes": despejes, "libre": libre,
            "base": base, "coeficientes": enteros, "error": None}


def ecuacion_quimica(reactivos, productos, coefs=None) -> str:
    def lado(lista, offset):
        partes = []
        for i, (formula, _) in enumerate(lista):
            c = coefs[offset + i] if coefs else None
            partes.append(f"{c} {formula}" if c and c != 1 else formula)
        return " + ".join(partes)
    return f"{lado(reactivos, 0)} → {lado(productos, len(reactivos))}"


# ─────────────────────────────────────────────────────────────────────────────
# Modelo de intercambio de Leontief: precios de equilibrio
# ─────────────────────────────────────────────────────────────────────────────

def leontief(tabla, fijo_indice: int, fijo_valor):
    """tabla[i][j] = fracción de la producción del sector j que compra el sector i.

    Equilibrio: gasto del sector i = ingreso del sector i
        p_i = Σ_j tabla[i][j] · p_j   →   (I − T) p = 0.
    Se resuelve el sistema homogéneo y se fija p[fijo_indice] = fijo_valor.
    """
    n = len(tabla)
    T = [[F(x) for x in fila] for fila in tabla]
    A = [[(Fraction(1) if i == j else Fraction(0)) - T[i][j] for j in range(n)] + [Fraction(0)]
         for i in range(n)]
    res = reducir_por_filas(A, n, n)
    despejes = solucion_general(res["rref"], n, n, res["pivotes"])
    libres = [d["var"] for d in despejes if d["libre"]]
    precios = None
    if len(libres) == 1:
        libre = libres[0]
        base = [Fraction(1) if d["libre"] else d["coefs"].get(libre, Fraction(0)) for d in despejes]
        escala = F(fijo_valor) / base[fijo_indice]
        precios = [x * escala for x in base]
    return {"T": T, "A": A, "res": res, "despejes": despejes, "libres": libres, "precios": precios}


# ─────────────────────────────────────────────────────────────────────────────
# Serie de Maclaurin de eˣ (errores verdadero y aproximado)
# ─────────────────────────────────────────────────────────────────────────────

def maclaurin_exp(x: float, es_pct: float, valor_verdadero: float | None = None, max_terminos: int = 30):
    """Suma 1 + x + x²/2! + … término a término.

    En cada paso: εt = |(verdadero − aproximado)/verdadero|·100 y
    εa = |(actual − anterior)/actual|·100 (desde el 2.º término). Se detiene cuando εa < εs.
    """
    verdadero = math.exp(x) if valor_verdadero is None else valor_verdadero
    filas = []
    suma = 0.0
    anterior = None
    cumple = None
    for n in range(max_terminos):
        termino = x ** n / math.factorial(n)
        suma += termino
        et = abs((verdadero - suma) / verdadero) * 100
        ea = None if anterior is None else abs((suma - anterior) / suma) * 100
        filas.append({"n": n + 1, "termino": termino, "aprox": suma, "et": et, "ea": ea})
        if ea is not None and ea < es_pct:
            cumple = n + 1
            break
        anterior = suma
    return {"filas": filas, "verdadero": verdadero, "cumple": cumple, "x": x, "es": es_pct}


def texto_mat_aumentada(A) -> str:
    return mat(A, barra=len(A[0]) - 1)
