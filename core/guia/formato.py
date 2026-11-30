"""
Utilidades de formato para la Guía del Examen Final.
Tema: lectura de matrices escritas como texto y presentación de fracciones,
      vectores, matrices y sistemas (aritmética exacta con Fraction, sin NumPy).
Elaborado por: Manuel Antonio Mayorga Mendoza, Andy Daivari Canales Reyes,
               Antonio Esteban Vargas Ramírez, Luis Xavier Aburto Mantilla.
"""

from __future__ import annotations

from fractions import Fraction

_SUB = "₀₁₂₃₄₅₆₇₈₉"


def sub(n: int) -> str:
    """Número en subíndice: 12 → ₁₂."""
    return "".join(_SUB[int(d)] for d in str(n))


def var(j: int, letra: str = "x") -> str:
    """Nombre de la variable j (base 0): 0 → x₁."""
    return f"{letra}{sub(j + 1)}"


def F(valor) -> Fraction:
    """Convierte '1/2', '-3', '0.25', 2 o Fraction a Fraction exacta."""
    if isinstance(valor, Fraction):
        return valor
    return Fraction(str(valor).replace("−", "-"))


def M(texto: str) -> list[list[Fraction]]:
    """Lee una matriz escrita por filas: '1 2 | 3; 4 5 | 6'.

    Las filas se separan con ';' y las columnas con espacios. La barra '|'
    (columna aumentada) es solo visual y se ignora.
    """
    filas = []
    for fila in texto.strip().split(";"):
        celdas = fila.replace("|", " ").split()
        if celdas:
            filas.append([F(c) for c in celdas])
    return filas


def V(texto: str) -> list[Fraction]:
    """Lee un vector escrito como '1 -2 3/4'."""
    return [F(c) for c in texto.replace(",", " ").split()]


def fmt(x, decimales: int | None = None) -> str:
    """Fracción exacta como texto ('-3/4'); con `decimales` agrega el valor decimal."""
    x = F(x) if not isinstance(x, float) else x
    if isinstance(x, float):
        return f"{x:.6f}"
    texto = str(x.numerator) if x.denominator == 1 else f"{x.numerator}/{x.denominator}"
    if decimales is not None and x.denominator != 1:
        texto += f" ≈ {float(x):.{decimales}f}"
    return texto.replace("-", "−")


def mat(A, marcar: set[tuple[int, int]] | None = None, barra: int | None = None, sangria: int = 3) -> str:
    """Matriz alineada entre corchetes.

    `marcar`: posiciones (i, j) que se muestran entre paréntesis (pivotes).
    `barra`: índice de columna antes del cual se dibuja '|' (matriz aumentada).
    """
    marcar = marcar or set()
    textos = [[(f"({fmt(v)})" if (i, j) in marcar else fmt(v)) for j, v in enumerate(fila)]
              for i, fila in enumerate(A)]
    ancho = max(3, max((len(c) for fila in textos for c in fila), default=1) + 1)
    lineas = []
    for fila in textos:
        celdas = [c.rjust(ancho) for c in fila]
        if barra is not None:
            celdas.insert(barra, " │")
        lineas.append(" " * sangria + "[ " + " ".join(celdas) + " ]")
    return "\n".join(lineas)


def vec(v, nombre: str | None = None) -> str:
    """Vector como columna escrita en una línea: [1, −2, 3]ᵀ."""
    cuerpo = "[ " + ", ".join(fmt(x) for x in v) + " ]ᵀ"
    return f"{nombre} = {cuerpo}" if nombre else cuerpo


def termino(coef, nombre: str, primero: bool) -> str:
    """Un término 'coef·nombre' con signo bien escrito (omite el 1)."""
    c = F(coef)
    signo = "−" if c < 0 else "+"
    abs_c = abs(c)
    cuerpo = nombre if abs_c == 1 else f"{fmt(abs_c)}{nombre}"
    if primero:
        return ("−" if c < 0 else "") + cuerpo
    return f" {signo} {cuerpo}"


def ecuacion(coefs, b, nombres=None) -> str:
    """Ecuación lineal legible: [1, 2, 0], 5 → 'x₁ + 2x₂ = 5'."""
    nombres = nombres or [var(j) for j in range(len(coefs))]
    partes = []
    for c, nom in zip(coefs, nombres):
        if F(c) != 0:
            partes.append(termino(c, nom, not partes))
    izquierda = "".join(partes) if partes else "0"
    return f"{izquierda} = {fmt(b)}"


def sistema(aug, nombres=None) -> str:
    """Sistema completo a partir de la matriz aumentada [A | b]."""
    return "\n".join("   " + ecuacion(fila[:-1], fila[-1], nombres) for fila in aug)


def lista_valores(valores, nombres=None, decimales: int | None = 6) -> str:
    nombres = nombres or [var(j) for j in range(len(valores))]
    return ",   ".join(f"{n} = {fmt(v, decimales)}" for n, v in zip(nombres, valores))
