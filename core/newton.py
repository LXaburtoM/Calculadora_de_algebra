"""Aproximación de raíces reales mediante tangentes sucesivas."""
import ast
from dataclasses import dataclass

import numpy as np
import pandas as pd
import sympy as sp

from core.parser import LOCAL_MATH_DICT

X = sp.Symbol("x", real=True)
COLUMNAS = ["i", "xᵢ", "f(xᵢ)", "f′(xᵢ)", "xᵢ₊₁", "|xᵢ₊₁ − xᵢ|", "εa (%)"]
CRITERIO = ("Criterio de la guía: se detiene cuando εa = |(xᵢ₊₁ − xᵢ) / xᵢ₊₁| · 100 % < εs "
            "(tolerancia en %), o si f(xᵢ₊₁) = 0. Si xᵢ₊₁ = 0, εa no está definido y se usa "
            "el error absoluto |xᵢ₊₁ − xᵢ|.")


def interpretar(texto):
    simbolos = dict(LOCAL_MATH_DICT, x=X)
    texto = texto.strip().replace("^", "**").replace("√", "sqrt")
    try:
        arbol = ast.parse(texto, mode="eval")
        for nodo in ast.walk(arbol):
            if isinstance(nodo, ast.Call):
                if not (isinstance(nodo.func, ast.Name) and callable(simbolos.get(nodo.func.id))
                        and len(nodo.args) == 1 and not nodo.keywords):
                    raise ValueError
            elif isinstance(nodo, ast.Name):
                if nodo.id not in simbolos:
                    raise ValueError
            elif isinstance(nodo, ast.Constant):
                if type(nodo.value) not in (float, int):
                    raise ValueError
            elif not isinstance(nodo, (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Load,
                                       ast.Add, ast.Sub, ast.Mult, ast.Div, ast.Pow,
                                       ast.USub, ast.UAdd)):
                raise ValueError
        funcion = sp.sympify(texto, locals=simbolos, evaluate=False)
        if not isinstance(funcion, sp.Expr):
            raise ValueError
        return funcion
    except (SyntaxError, TypeError, ValueError, AttributeError, sp.SympifyError) as exc:
        raise ValueError("Revisá f(x). Usá x, operaciones como 2*x y funciones como sen(x).") from exc


@dataclass
class Resultado:
    funcion: sp.Expr
    derivada: sp.Expr
    evaluar: object
    tabla: pd.DataFrame
    estado: str
    x: float
    residuo: float
    iteracion_tolerancia: int | None = None


def valor_real(evaluar, punto):
    try:
        with np.errstate(all="ignore"):
            valor = evaluar(np.float64(punto))
        if np.isrealobj(valor) and np.isfinite(valor):
            return float(valor)
    except (ArithmeticError, ValueError, TypeError):
        pass
    return np.nan


def resolver(texto, inicial, tolerancia, maximo):
    if not np.isfinite(inicial):
        raise ValueError("Ingresá un valor inicial finito.")
    if not np.isfinite(tolerancia) or tolerancia <= 0:
        raise ValueError("La tolerancia debe ser positiva y finita.")
    if not isinstance(maximo, int) or maximo < 1:
        raise ValueError("El máximo de iteraciones debe ser un entero positivo.")

    funcion = interpretar(texto)
    derivada = sp.diff(funcion, X)
    try:
        evaluar = sp.lambdify(X, funcion, "numpy")
        pendiente = sp.lambdify(X, derivada, "numpy")
    except (TypeError, ValueError, NotImplementedError, KeyError) as exc:
        raise ValueError("La función o su derivada no admite evaluación numérica real.") from exc

    x = float(inicial)
    fx = valor_real(evaluar, x)
    filas = []
    estado = "Máximo de iteraciones alcanzado sin cumplir εa < εs."
    cumplio = None
    if not np.isfinite(fx):
        estado = "La función no tiene un valor real finito en x₀."
    elif fx == 0:
        estado = "Convergencia alcanzada en el valor inicial."
    else:
        for i in range(1, maximo + 1):
            df = valor_real(pendiente, x)
            if not np.isfinite(df):
                estado = "La derivada no tiene un valor real finito en la aproximación actual."
                break
            if abs(df) <= 1e-12:
                estado = "Derivada nula o cercana a cero. No se puede dar otro paso."
                break
            siguiente = x - fx / df
            if not np.isfinite(siguiente):
                estado = "La siguiente aproximación no es finita."
                break
            paso = abs(siguiente - x)
            # εa (%) solo está definido si xᵢ₊₁ ≠ 0
            error = abs((siguiente - x) / siguiente) * 100 if siguiente else np.nan
            filas.append((i, x, fx, df, siguiente, paso, error))
            x = siguiente
            fx = valor_real(evaluar, x)
            if not np.isfinite(fx):
                estado = "La función salió del dominio real finito."
                break
            criterio = error < tolerancia if np.isfinite(error) else paso < tolerancia
            if fx == 0 or criterio:
                cumplio = i
                estado = (f"Convergencia alcanzada en la iteración {i}: "
                          + (f"εa = {error:.6f} % < εs = {tolerancia:g} %." if np.isfinite(error)
                             else "f(x) = 0 o |xᵢ₊₁ − xᵢ| < tolerancia."))
                break
    return Resultado(funcion, derivada, evaluar, pd.DataFrame(filas, columns=COLUMNAS),
                     estado, x, abs(fx), cumplio)
