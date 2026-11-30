"""
Cargas de la Guía del Examen: qué datos pone cada numeral en cada módulo.
Tema: un numeral puede tener varias partes (por ejemplo u + v, luego A(u + v), luego
      Au…). Cada parte es una «carga»: el módulo destino, sus datos y una etiqueta
      corta. Se calcula solo con Fraction, sin resolver nada pesado, para que los
      selectores de cada módulo se llenen al instante.
Elaborado por: Manuel Antonio Mayorga Mendoza, Andy Daivari Canales Reyes,
               Antonio Esteban Vargas Ramírez, Luis Xavier Aburto Mantilla.
"""

from __future__ import annotations

from fractions import Fraction

from core.guia.banco import DATOS, TOTAL, titulo
from core.guia import extras
from core.guia.formato import fmt

# Módulo de la calculadora al que va cada tipo de carga
MODULO_DE = {
    "sistemas": "sistemas", "forma": "sistemas",
    "det": "determinantes", "cramer": "determinantes",
    "matrices": "operaciones", "inversa": "operaciones", "vectores": "operaciones",
    "comb_lineal": "operaciones", "independencia": "operaciones",
    "lu": "lu",
    "biseccion": "numericos", "posicional": "numericos", "errores": "numericos", "propagacion": "numericos",
    "iterativos": "iterativos",
    "newton": "newton",
}

SUMA, RESTA, ESCALAR, PRODUCTO, TRANSPUESTA, INV_GJ, INV_ADJ = range(7)


def _mul(A, B):
    return [[sum(A[i][k] * B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]


def _suma(A, B, signo=1):
    return [[a + signo * b for a, b in zip(fa, fb)] for fa, fb in zip(A, B)]


def _esc(c, A):
    return [[c * a for a in f] for f in A]


def _t(A):
    return [list(col) for col in zip(*A)]


def _col(v):
    return [[x] for x in v]


def _plano(C):
    return [f[0] for f in C]


def _inversa(A):
    """Inversa exacta por Gauss-Jordan (solo para precargar A·A⁻¹)."""
    n = len(A)
    M = [list(map(Fraction, f)) + [Fraction(int(i == j)) for j in range(n)] for i, f in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[p] = M[p], M[c]
        piv = M[c][c]
        M[c] = [x / piv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return [f[n:] for f in M]


def _det(A) -> Fraction:
    n = len(A)
    M = [list(map(Fraction, f)) for f in A]
    det = Fraction(1)
    for c in range(n):
        p = next((r for r in range(c, n) if M[r][c] != 0), None)
        if p is None:
            return Fraction(0)
        if p != c:
            M[c], M[p] = M[p], M[c]
            det = -det
        det *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    return det


def _aug(A, b):
    return [list(f) + [x] for f, x in zip(A, b)]


def cargas(numero: int) -> list[dict]:
    """Lista de partes que se pueden abrir en la calculadora para este numeral."""
    r, d, _ = DATOS[numero]
    nombre = titulo(numero)

    def una(**datos):
        return [dict(datos, etiqueta=nombre)]

    if r in ("sistema", "forma_matricial", "sistema_a_vectorial", "planos", "problema", "red"):
        return una(modulo="sistemas", aug=d["aug"])
    if r == "formas":
        return [{"modulo": "forma", "aug": A, "etiqueta": f"Matriz {et})"} for et, A in d["matrices"]]
    if r == "pivotes":
        return una(modulo="sistemas", aug=d["A"])
    if r == "vectorial_a_sistema":
        cols, b = d["columnas"], d["b"]
        return una(modulo="sistemas", aug=[[c[i] for c in cols] + [b[i]] for i in range(len(b))])
    if r == "producto_av":
        return una(modulo="matrices", op=PRODUCTO, A=d["A"], B=_col(d["v"]))
    if r == "vectores":
        partes = []
        for et, u, v in d["casos"]:
            dos_v = [2 * x for x in v]
            partes += [{"modulo": "vectores", "op": SUMA, "v1": u, "v2": v, "etiqueta": f"{et}) u + v"},
                       {"modulo": "vectores", "op": ESCALAR, "v1": v, "c": Fraction(2), "etiqueta": f"{et}) 2v"},
                       {"modulo": "vectores", "op": RESTA, "v1": u, "v2": dos_v, "etiqueta": f"{et}) u − 2v"}]
        return partes
    if r == "comb_lineal":
        return una(modulo="comb_lineal", columnas=d["columnas"], b=d["b"])
    if r == "parametro_h":
        h = extras.parametro_h(d["vectores"], d["y_const"], d["y_h"])["h"]
        if isinstance(h, Fraction):
            y = [c + k * h for c, k in zip(d["y_const"], d["y_h"])]
            return [{"modulo": "comb_lineal", "columnas": d["vectores"], "b": y,
                     "etiqueta": f"Comprobar con h = {fmt(h)}"}]
        return []
    if r == "independencia":
        return [{"modulo": "independencia", "vectores": [d["vectores"][k] for k in nombres],
                 "etiqueta": (f"{et}) " if et else "") + "{" + ", ".join(nombres) + "}"}
                for et, nombres in d["conjuntos"]]
    if r == "polinomios":
        return una(modulo="independencia", vectores=[v for _, v in d["polinomios"]])
    if r == "balanceo":
        return una(modulo="sistemas", aug=extras.balancear(d["reactivos"], d["productos"])["A"])
    if r == "leontief":
        return una(modulo="sistemas", aug=extras.leontief(d["tabla"], d["fijo"], d["valor"])["A"])

    # ── Unidad II ──
    if r == "distributiva":
        A, u, v = d["A"], d["u"], d["v"]
        upv = [a + b for a, b in zip(u, v)]
        Au, Av = _plano(_mul(A, _col(u))), _plano(_mul(A, _col(v)))
        return [{"modulo": "vectores", "op": SUMA, "v1": u, "v2": v, "etiqueta": "1) u + v"},
                {"modulo": "matrices", "op": PRODUCTO, "A": A, "B": _col(upv), "etiqueta": "1) A(u + v)"},
                {"modulo": "matrices", "op": PRODUCTO, "A": A, "B": _col(u), "etiqueta": "2) Au"},
                {"modulo": "matrices", "op": PRODUCTO, "A": A, "B": _col(v), "etiqueta": "2) Av"},
                {"modulo": "vectores", "op": SUMA, "v1": Au, "v2": Av, "etiqueta": "2) Au + Av"}]
    if r == "expresion":
        A, B, C, c = d["A"], d["B"], d["C"], d["c"]
        if d["forma"] == "izq":
            cB = _esc(c, B)
            D = _suma(A, cB, -1)
            return [{"modulo": "matrices", "op": ESCALAR, "A": B, "c": c, "etiqueta": f"({fmt(c)})·B"},
                    {"modulo": "matrices", "op": RESTA, "A": A, "B": cB, "etiqueta": f"A − ({fmt(c)})·B"},
                    {"modulo": "matrices", "op": PRODUCTO, "A": D, "B": C, "etiqueta": "(A − cB)·C"}]
        cC = _esc(c, C)
        D = _suma(B, cC, -1)
        return [{"modulo": "matrices", "op": ESCALAR, "A": C, "c": c, "etiqueta": f"({fmt(c)})·C"},
                {"modulo": "matrices", "op": RESTA, "A": B, "B": cC, "etiqueta": f"B − ({fmt(c)})·C"},
                {"modulo": "matrices", "op": PRODUCTO, "A": A, "B": D, "etiqueta": "A·(B − cC)"}]
    if r == "transpuesta":
        A, B, k = d["A"], d["B"], d["r"]
        S = _suma(A, B)
        St = _suma(_t(A), _t(B))
        return [{"modulo": "matrices", "op": SUMA, "A": A, "B": B, "etiqueta": "A + B"},
                {"modulo": "matrices", "op": ESCALAR, "A": S, "c": k, "etiqueta": f"r(A + B), r = {fmt(k)}"},
                {"modulo": "matrices", "op": TRANSPUESTA, "A": _esc(k, S), "etiqueta": "(r(A + B))ᵀ"},
                {"modulo": "matrices", "op": SUMA, "A": _t(A), "B": _t(B), "etiqueta": "Aᵀ + Bᵀ"},
                {"modulo": "matrices", "op": ESCALAR, "A": St, "c": k, "etiqueta": "r(Aᵀ + Bᵀ)"}]
    if r == "expresiones68":
        A, B = d["A"], d["B"]
        AB = _mul(A, B)
        return [{"modulo": "matrices", "op": TRANSPUESTA, "A": A, "etiqueta": "Aᵀ"},
                {"modulo": "matrices", "op": PRODUCTO, "A": A, "B": B, "etiqueta": "AB"},
                {"modulo": "matrices", "op": RESTA, "A": _t(A), "B": AB, "etiqueta": "a) Aᵀ − AB"},
                {"modulo": "matrices", "op": TRANSPUESTA, "A": B, "etiqueta": "Bᵀ"},
                {"modulo": "matrices", "op": RESTA, "A": AB, "B": _t(B), "etiqueta": "b) AB − Bᵀ"}]
    if r == "determinante":
        A = d["A"]
        metodos = [("reduccion", "por reducción")] if d.get("solo_reduccion") else \
            ([("sarrus", "por Sarrus")] if len(A) == 3 else []) + [("cofactores", "por cofactores"),
                                                                    ("reduccion", "por reducción")]
        return [{"modulo": "det", "A": A, "metodo": m, "etiqueta": f"det {t}"} for m, t in metodos]
    if r == "det_independencia":
        vs = d["vectores"]
        return una(modulo="det", A=[[v[i] for v in vs] for i in range(3)], metodo="sarrus")
    if r == "det_producto":
        A, B = d["A"], d["B"]
        return [{"modulo": "det", "A": A, "metodo": "sarrus", "etiqueta": "det(A)"},
                {"modulo": "det", "A": B, "metodo": "sarrus", "etiqueta": "det(B)"},
                {"modulo": "matrices", "op": PRODUCTO, "A": A, "B": B, "etiqueta": "AB"},
                {"modulo": "det", "A": _mul(A, B), "metodo": "sarrus", "etiqueta": "det(AB)"}]
    if r in ("inversa_gj", "inversa_adjunta"):
        A = d["A"]
        metodo = "sarrus" if len(A) == 3 else "reduccion"
        partes = [{"modulo": "det", "A": A, "metodo": metodo, "etiqueta": "det(A)"}]
        if _det(A) != 0:
            adj = r == "inversa_adjunta"
            partes += [{"modulo": "inversa", "A": A, "metodo": "adjunta" if adj else "gauss",
                        "etiqueta": "A⁻¹ por adjunta" if adj else "A⁻¹ por Gauss-Jordan"},
                       {"modulo": "matrices", "op": PRODUCTO, "A": A, "B": _inversa(A),
                        "etiqueta": "Verificar A·A⁻¹ = I"}]
        return partes
    if r == "cramer":
        return una(modulo="cramer", aug=d["aug"])
    if r == "lu":
        return [{"modulo": "matrices", "op": PRODUCTO, "A": d["L"], "B": d["U"], "etiqueta": "Comprobar L·U = A"},
                {"modulo": "lu", "A": d["A"], "b": d["b"], "etiqueta": "Resolver Ax = b con LU"}]

    # ── Unidad IV ──
    if r == "posicional":
        return [{"modulo": "posicional", "valor": ("0b" + n) if base == 2 else n,
                 "etiqueta": f"{et}) ({n}){'₂' if base == 2 else '₁₀'}"} for et, n, base in d["numeros"]]
    if r == "propagacion":
        return una(modulo="propagacion", f=d["f"], x=d["x"], dx=d["dx"])
    if r == "error_verdadero":
        return [{"modulo": "errores", "xv": v, "xa": a, "etiqueta": n} for n, v, a in d["mediciones"]]
    if r == "biseccion":
        return una(modulo="biseccion", f=d["f"], a=d["a"], b=d["b"], es=d["es"], max_iter=d["max_iter"])
    if r == "newton":
        return una(modulo="newton", f=d["f"].replace("**", "^"), x0=d["x0"], es=d["es"],
                   max_iter=d.get("max_iter", 50))
    if r == "iterativo":
        return una(modulo="iterativos", A=d["A"], b=d["b"], es=d["es"],
                   metodo=2 if d["metodo"] == "Gauss-Seidel" else 1)
    return []   # p. ej. la serie de Maclaurin (108) solo se resuelve en la guía


def por_modulo(modulo: str) -> list[tuple[int, dict]]:
    """Todas las partes de la guía que se abren en un módulo («sistemas», «numericos»…)."""
    resultado = []
    for n in range(1, TOTAL + 1):
        for c in cargas(n):
            if MODULO_DE[c["modulo"]] == modulo:
                resultado.append((n, c))
    return resultado
