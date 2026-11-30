"""
Banco de ejercicios de la Guía del Examen Final (III Corte, Álgebra Lineal, UAM).
Contiene los 131 numerales de la guía con sus datos exactos. Las respuestas NO
están escritas aquí: se calculan en vivo con los módulos de la calculadora
(ver core/guia/resolutor.py), así que si el docente cambia un dato el
procedimiento sigue siendo válido.
Elaborado por: Manuel Antonio Mayorga Mendoza, Andy Daivari Canales Reyes,
               Antonio Esteban Vargas Ramírez, Luis Xavier Aburto Mantilla.
"""

from core.guia.formato import M, V, F, fmt, ecuacion

TOTAL = 131

UNIDADES = {
    1: "Unidad I · Ecuaciones lineales en Álgebra Lineal",
    2: "Unidad II · Álgebra de matrices y determinantes",
    4: "Unidad IV · Métodos numéricos",
}

# (desde, hasta, unidad, sección)
SECCIONES = [
    (1, 11, 1, "Sistemas de ecuaciones y operaciones elementales por filas"),
    (12, 27, 1, "Forma escalonada reducida, variables libres y solución paramétrica"),
    (28, 43, 1, "Forma matricial, producto matriz-vector y combinaciones lineales"),
    (44, 49, 1, "Independencia lineal"),
    (50, 60, 1, "Problemas de aplicación"),
    (61, 68, 2, "Operaciones con matrices y propiedades"),
    (69, 76, 2, "Determinantes"),
    (77, 89, 2, "Matriz inversa"),
    (90, 95, 2, "Regla de Cramer"),
    (96, 100, 2, "Factorización LU"),
    (101, 108, 4, "Errores y representación numérica"),
    (109, 116, 4, "Método de Bisección"),
    (117, 125, 4, "Método de Newton-Raphson"),
    (126, 131, 4, "Métodos iterativos: Jacobi y Gauss-Seidel"),
]

# Enunciados comunes: (desde, hasta, texto)
COMUNES = [
    (1, 2, "Resuelve el sistema por el método matricial (operaciones elementales por filas) y verifica tu solución."),
    (3, 7, "Determina si el sistema es consistente o inconsistente y si tiene solución única, infinitas "
           "soluciones o ninguna. Luego resuélvelo con operaciones elementales por filas."),
    (8, 9, "Resuelve el sistema con operaciones elementales de fila sobre la matriz aumentada."),
    (10, 11, "Encuentra el punto de intersección de las rectas planteando y resolviendo el sistema."),
    (12, 13, "Determina cuáles de estas matrices están en forma escalonada reducida y cuáles solo en forma "
             "escalonada. Justifica cada respuesta."),
    (14, 15, "Aplica reducción por filas hasta la forma escalonada reducida. Encierra en un círculo las "
             "posiciones pivote en la matriz original y en la final, e indica las columnas pivote."),
    (16, 16, "Encuentra la solución general del sistema lineal cuya matriz aumentada es la dada."),
    (17, 26, "Lleva la matriz aumentada a la forma escalonada reducida. Con base en el resultado: a) indica "
             "las variables básicas y las libres; b) señala las columnas pivote; c) determina si el sistema "
             "es consistente o inconsistente; d) escribe la solución general (parametrizada)."),
    (27, 27, "Determina si el sistema es consistente. Si lo es, obtén su solución general; si no lo es, "
             "justifícalo con la forma escalonada reducida."),
    (28, 30, "Escribe el sistema en su forma matricial Ax = b, identificando la matriz de coeficientes A, el "
             "vector incógnita x y el vector de términos independientes b."),
    (31, 33, "Con tu calculadora, resuelve el producto Av. a) Escribe el resultado numérico. b) Explica si el "
             "resultado puede expresarse como combinación lineal de las columnas de A. c) Escribe de forma "
             "explícita esa combinación lineal, indicando los escalares que multiplican a cada columna."),
    (34, 34, "Calcula u + v y u − 2v en cada caso."),
    (35, 36, "Escribe un sistema de ecuaciones equivalente a la ecuación vectorial dada y analiza si tiene "
             "solución (en el caso homogéneo, si existe una solución distinta de la trivial)."),
    (37, 38, "Escribe una ecuación vectorial equivalente al sistema dado y analiza su solución."),
    (39, 42, "Determina si b es una combinación lineal de las columnas de A (o de los vectores a₁, a₂, a₃)."),
    (43, 43, "Obtén el valor o los valores de h para que y esté en Gen{v₁, v₂, v₃}."),
    (44, 45, "Sean u, v, w y z los vectores dados. Determina si los conjuntos indicados son linealmente "
             "independientes y explica por qué."),
    (46, 46, "Determina si los polinomios x − 2x², x² − 4x y −7x + 8x² son linealmente dependientes o "
             "independientes."),
    (47, 47, "Determina si los vectores v₁ y v₂ son linealmente dependientes o independientes."),
    (48, 48, "Verifica si la familia de vectores es linealmente independiente o dependiente."),
    (49, 49, "Cada ecuación determina un plano en ℝ³. ¿Se intersecan los dos planos? Si es así, describe su "
             "intersección."),
    (50, 60, "Lee con atención, define las variables, plantea las ecuaciones y el sistema, y resuélvelo con "
             "Gauss-Jordan. Indica además si el sistema es homogéneo o no homogéneo y si los vectores son "
             "dependientes o independientes."),
    (51, 55, "Balancea cada ecuación química con el enfoque de ecuación vectorial: construye un vector con el "
             "número de átomos de cada elemento en cada compuesto y plantea el sistema que iguala los átomos "
             "de ambos lados."),
    (61, 63, "Verifica la propiedad distributiva A(u + v) = Au + Av. 1) Calcula primero u + v y luego A(u + v). "
             "2) Calcula por separado Au y Av. 3) Comprueba si se cumple la igualdad. 4) Escribe tu conclusión."),
    (64, 65, "Resuelve la operación indicada."),
    (66, 67, "Verifica que (r(A + B))ᵀ = r(Aᵀ + Bᵀ)."),
    (68, 68, "Calcula a) Aᵀ − AB y b) AB − Bᵀ."),
    (69, 73, "Calcula el determinante de la matriz (Sarrus, cofactores o reducción por filas)."),
    (74, 74, "Calcula el determinante en el menor número de pasos posible, apoyándote en las propiedades y en "
             "la reducción por filas."),
    (75, 75, "Usa un determinante para decidir si v₁, v₂ y v₃ son linealmente independientes."),
    (76, 76, "Calcula det(A), det(B) y det(AB), y verifica que det(AB) = det(A) · det(B)."),
    (77, 77, "Usa tu calculadora para encontrar la inversa de A, si existe. Justifica tu respuesta con el "
             "determinante."),
    (78, 78, "Determina si A es invertible y justifica tu respuesta."),
    (79, 79, "Calcula A⁻¹ con Gauss-Jordan formando [A | I] y verifica que A · A⁻¹ = I."),
    (80, 85, "Para la inversa usa el método de la matriz adjunta y los cofactores: 1) calcula det(A); 2) determina "
             "si A tiene inversa; 3) calcula los menores y cofactores de cada elemento; 4) construye la matriz de "
             "cofactores y su transpuesta, la adjunta; 5) calcula A⁻¹ = (1/det A) · adj(A) y simplifica; "
             "6) verifica que determinante, cofactores, adjunta e inversa sean coherentes."),
    (86, 89, "Considera la matriz A de orden 5 × 5. Determina si es invertible y, en caso afirmativo, calcula A⁻¹ "
             "con Gauss-Jordan sobre [A | I] (no uses la adjunta). a) Calcula det(A) mediante operaciones "
             "elementales por filas, indicando cada operación y su efecto sobre el determinante. b) Aplica "
             "Gauss-Jordan a [A | I] (aritmética de fracciones). c) Verifica que A·A⁻¹ = I."),
    (90, 95, "Determina la solución del sistema por el método de Cramer (deja los resultados en fracciones si no "
             "son enteros)."),
    (96, 100, "Resuelve Ax = b usando la factorización LU dada para A: primero Ly = b y luego Ux = y. "
              "Comprueba que L · U reproduce la matriz A antes de resolver."),
    (101, 105, "Descompón cada número según su base: potencias de 2 para los binarios y potencias de 10 para los "
               "decimales. Multiplica cada cifra por su valor posicional y suma los resultados."),
    (109, 112, "Verifica primero que f sea continua en [xl, xu] y que f(xl) · f(xu) < 0. Tolerancia εs = 0.01 % "
               "(equivale a 10⁻⁴ en forma decimal). Aproxima una raíz de la función en el intervalo dado."),
    (114, 116, "Criterio de paro del examen: εs = 1.5 %. 1) Verifica que puedes aplicar Bisección. 2) Trabaja con "
               "6 decimales. 3) Incluye el signo de f(xl) · f(xr). 4) Detente cuando εa < εs, con un máximo de 6 "
               "iteraciones. 5) Indica la raíz aproximada xr y el εa final."),
    (117, 121, "Aproxima una raíz de la función con el valor inicial dado (xᵢ₊₁ = xᵢ − f(xᵢ)/f′(xᵢ), "
               "εs = 0.01 %, 6 decimales, radianes)."),
    (126, 127, "Sistema con tolerancia εs = 5 %, partiendo de x⁽⁰⁾ = (0, 0, 0). Verifica antes la dominancia "
               "diagonal y detente cuando todas las variables cumplan εa < εs."),
    (128, 129, "Reactores: el balance de masa de tres reactores conectados produce este sistema para las "
               "concentraciones c₁, c₂ y c₃, con tolerancia εs = 5 %."),
    (130, 131, "Sistema con tolerancia εs = 1 %, partiendo de x⁽⁰⁾ = (0, 0, 0)."),
]


def seccion_de(numero: int):
    for desde, hasta, unidad, nombre in SECCIONES:
        if desde <= numero <= hasta:
            return unidad, nombre
    raise KeyError(numero)


def comunes_de(numero: int) -> list[str]:
    return [t for d, h, t in COMUNES if d <= numero <= h]


# ─────────────────────────────────────────────────────────────────────────────
# Datos de cada numeral: numero → (resolutor, datos, texto propio)
# ─────────────────────────────────────────────────────────────────────────────

def _sis(texto, **extra):
    return ("sistema", dict(aug=M(texto), **extra), "")


_U = {"u": V("3 2 -4"), "v": V("-6 1 7"), "w": V("0 -5 2"), "z": V("3 7 -5")}

DATOS = {
    # ── Unidad I · Sistemas ──
    1: _sis("1 2 1 | -6; 4 -2 -1 | -4; 2 -1 3 | 19"),
    2: _sis("1 2 -3 | 16; 3 1 -1 | 1; 2 -3 -4 | 3"),
    3: _sis("2 3 1 | 1; 5 3 4 | 2; 1 1 -1 | 1"),
    4: _sis("3 1 -1 | 1; 1 -1 2 | 3; 2 1 1 | 2"),
    5: _sis("2 1 1 | 2; 1 -1 2 | 4; 3 1 -1 | 1"),
    6: _sis("2 -1 1 | 3; 1 1 1 | 6; 1 2 -1 | 2"),
    7: _sis("1 2 -1 | 3; 2 4 -2 | 5; 1 -1 1 | 2"),
    8: _sis("1 5 | 7; -2 -7 | -5"),
    9: _sis("3 6 | -3; 5 7 | 10"),
    10: _sis("1 2 | -13; 3 -2 | 1", rectas=True),
    11: _sis("1 2 | 4; 1 -1 | 1", rectas=True),
    12: ("formas", dict(matrices=[
        ("a", M("1 0 0 0; 0 1 0 0; 0 0 1 1")),
        ("b", M("1 0 1 0; 0 1 1 0; 0 0 0 1")),
        ("c", M("1 0 0 0; 0 1 1 0; 0 0 0 0; 0 0 0 1")),
        ("d", M("1 1 0 1 1; 0 2 0 2 2; 0 0 0 3 3; 0 0 0 0 4")),
        ("e", M("0 1 1 1 1; 0 0 1 1 1; 0 0 0 0 1; 0 0 0 0 0")),
    ]), ""),
    13: ("formas", dict(matrices=[
        ("a", M("1 0 1 1; 0 1 1 1; 0 0 0 0")),
        ("b", M("1 0 0 0; 0 2 0 0; 0 0 1 1")),
        ("c", M("0 0 0 0; 1 2 0 0; 0 0 1 0; 0 0 0 1")),
    ]), ""),
    14: ("pivotes", dict(A=M("1 2 4 8; 2 4 6 8; 3 6 9 12")), ""),
    15: ("pivotes", dict(A=M("1 2 4 5; 2 4 5 4; 4 5 4 2")), ""),
    16: _sis("1 -3 -5 | 0; 0 1 1 | 3"),
    17: _sis("0 0 0 1 1 | 2; 1 2 3 4 5 | 10; 0 1 1 1 1 | 3; 0 0 1 2 3 | 4"),
    18: _sis("1 1 1 1 1 | 5; 1 1 1 1 1 | 5; 0 0 1 2 1 | 3; 0 0 0 1 1 | 2"),
    19: _sis("1 1 1 1 1 | 5; 0 1 2 1 0 | 4; 0 0 1 2 1 | 3; 0 0 0 1 1 | 2"),
    20: _sis("1 1 1 1 | 6; 2 2 2 2 | 12; 1 -1 1 -1 | 0; 3 1 2 1 | 10"),
    21: _sis("1 2 1 0 1 | 3; 2 4 0 1 2 | 6; 1 2 1 1 1 | 4; 3 6 2 1 4 | 9"),
    22: _sis("1 0 2 1 3 | 4; 0 1 1 2 1 | 3; 2 0 4 2 6 | 8; 1 1 3 3 4 | 7"),
    23: _sis("1 2 3 0 1 | 4; 2 4 6 0 2 | 8; 1 2 3 0 1 | 5"),
    24: _sis("1 2 0 1 1 | 4; 0 1 1 0 0 | 2; 0 0 1 1 -1 | 3; 0 0 0 1 2 | 5; 0 0 0 0 1 | 1"),
    25: _sis("1 2 1 0 3 | 6; 2 4 2 0 6 | 12; 1 0 -1 1 0 | 0; 0 1 1 1 0 | 3; 2 2 1 1 3 | 5"),
    26: _sis("1 2 1 -1 | 5; 2 4 3 1 | 14; 1 2 2 2 | 9"),
    27: _sis("1 -2 -1 3 | 0; -2 4 5 -5 | 3; 3 -6 -6 8 | 2"),
    # ── Forma matricial y combinaciones lineales ──
    28: ("forma_matricial", dict(aug=M("3 2 -1 | 5; -1 0 4 | 2; 0 2 3 | -1")), ""),
    29: ("forma_matricial", dict(aug=M("1 -1 0 | 1; 2 1 1 | 2; 0 1 -1 | 0")), ""),
    30: ("forma_matricial", dict(aug=M("1 1 0 | 3; 2 -1 1 | 4; 0 1 2 | 3")), ""),
    31: ("producto_av", dict(A=M("1 2 0; -1 3 2; 2 0 -1"), v=V("2 -1 3")), ""),
    32: ("producto_av", dict(A=M("1/2 0 1/3; 0 1/2 1/3; 1/3 1/3 0"), v=V("1 1 1")), ""),
    33: ("producto_av", dict(A=M("2 1 -1; 1 1 0; 0 1 1"), v=V("1 2 1")), ""),
    34: ("vectores", dict(casos=[("a", V("-1 2"), V("-3 -1")), ("b", V("3 2"), V("2 -1"))]), ""),
    35: ("vectorial_a_sistema", dict(columnas=[V("3 -2 8"), V("5 0 -9")], b=V("2 -3 8")), ""),
    36: ("vectorial_a_sistema", dict(columnas=[V("3 -2"), V("7 3"), V("-2 1")], b=V("0 0")), ""),
    37: ("sistema_a_vectorial", dict(aug=M("0 1 5 | 0; 4 6 -1 | 0; -1 3 -8 | 0")), ""),
    38: ("sistema_a_vectorial", dict(aug=M("3 -2 4 | 3; -2 -7 5 | 1; 5 4 -3 | 2")), ""),
    39: ("comb_lineal", dict(columnas=[V("1 0 -2"), V("-4 3 8"), V("2 5 -4")], b=V("3 -7 -3"), nombre="A"), ""),
    40: ("comb_lineal", dict(columnas=[V("1 -2 0"), V("0 1 2"), V("5 -6 8")], b=V("2 -1 6"), nombre="A"), ""),
    41: ("comb_lineal", dict(columnas=[V("1 -2 0"), V("0 1 2"), V("5 -6 8")], b=V("2 -1 6"), nombre="a"), ""),
    42: ("comb_lineal", dict(columnas=[V("1 0 1"), V("-2 3 -2"), V("-6 7 5")], b=V("11 -5 9"), nombre="a"), ""),
    43: ("parametro_h", dict(vectores=[V("1 -1 -2"), V("5 -4 -7"), V("-3 1 0")],
                             y_const=V("-4 3 0"), y_h=V("0 0 1")), ""),
    # ── Independencia lineal ──
    44: ("independencia", dict(conjuntos=[("a", ["u", "v"]), ("b", ["u", "w"]), ("c", ["u", "z"])],
                               vectores=_U), ""),
    45: ("independencia", dict(conjuntos=[("d", ["v", "w"]), ("e", ["v", "z"]), ("f", ["w", "z"])],
                               vectores=_U), ""),
    46: ("polinomios", dict(polinomios=[("x − 2x²", V("0 1 -2")), ("x² − 4x", V("0 -4 1")),
                                       ("−7x + 8x²", V("0 -7 8"))]), ""),
    47: ("independencia", dict(conjuntos=[("", ["v₁", "v₂"])],
                               vectores={"v₁": V("1 2 0"), "v₂": V("0 3 1")}), ""),
    48: ("independencia", dict(conjuntos=[("", ["v₁", "v₂", "v₃"])],
                               vectores={"v₁": V("1 -1 0"), "v₂": V("1 1 2"), "v₃": V("1 0 1")}), ""),
    49: ("planos", dict(aug=M("1 4 -5 | 0; 2 -1 8 | 9")), ""),
    # ── Problemas de aplicación ──
    50: ("problema", dict(
        aug=M("30 40 | 240; 600 380 | 2824"),
        variables=["x₁ = días que opera la mina 1", "x₂ = días que opera la mina 2"],
        ecuaciones=["Cobre: 30x₁ + 40x₂ = 240 (toneladas)", "Plata: 600x₁ + 380x₂ = 2824 (kg)"],
        vectorial="x₁·(30, 600) + x₂·(40, 380) = (240, 2824)",
        extra=["a) 5v₁ = (150, 3000): es la producción de la mina 1 en 5 días: 150 t de cobre y 3 000 kg de plata."],
    ), "Una compañía minera posee dos minas. En un día, la mina 1 produce mineral con 30 t de cobre y 600 kg "
       "de plata; la mina 2, con 40 t de cobre y 380 kg de plata. Sean v₁ = (30, 600) y v₂ = (40, 380). "
       "a) ¿Qué interpretación física tiene 5v₁? b) Escribe la ecuación vectorial para producir 240 t de cobre y "
       "2 824 kg de plata. c) Resuélvela."),
    51: ("balanceo", dict(reactivos=[("Al₂O₃", {"Al": 2, "O": 3}), ("C", {"C": 1})],
                          productos=[("Al", {"Al": 1}), ("CO₂", {"C": 1, "O": 2})]),
         "El óxido de aluminio y el carbón reaccionan para producir aluminio y dióxido de carbono: "
         "Al₂O₃ + C → Al + CO₂"),
    52: ("balanceo", dict(reactivos=[("NaHCO₃", {"Na": 1, "H": 1, "C": 1, "O": 3}),
                                     ("H₃C₆H₅O₇", {"H": 8, "C": 6, "O": 7})],
                          productos=[("Na₃C₆H₅O₇", {"Na": 3, "C": 6, "H": 5, "O": 7}),
                                     ("H₂O", {"H": 2, "O": 1}), ("CO₂", {"C": 1, "O": 2})]),
         "Alka-Seltzer: x₁ NaHCO₃ + x₂ H₃C₆H₅O₇ → x₃ Na₃C₆H₅O₇ + x₄ H₂O + x₅ CO₂"),
    53: ("balanceo", dict(reactivos=[("H₃O", {"H": 3, "O": 1}), ("CaCO₃", {"Ca": 1, "C": 1, "O": 3})],
                          productos=[("H₂O", {"H": 2, "O": 1}), ("Ca", {"Ca": 1}), ("CO₂", {"C": 1, "O": 2})]),
         "La piedra caliza neutraliza el ácido de la lluvia ácida: x₁ H₃O + x₂ CaCO₃ → x₃ H₂O + x₄ Ca + x₅ CO₂"),
    54: ("balanceo", dict(reactivos=[("B₂S₃", {"B": 2, "S": 3}), ("H₂O", {"H": 2, "O": 1})],
                          productos=[("H₃BO₃", {"H": 3, "B": 1, "O": 3}), ("H₂S", {"H": 2, "S": 1})]),
         "El sulfuro de boro reacciona con agua para formar ácido bórico y sulfuro de hidrógeno: "
         "B₂S₃ + H₂O → H₃BO₃ + H₂S"),
    55: ("balanceo", dict(reactivos=[("CO₂", {"C": 1, "O": 2}), ("H₂O", {"H": 2, "O": 1})],
                          productos=[("C₆H₁₂O₆", {"C": 6, "H": 12, "O": 6}), ("O₂", {"O": 2})]),
         "Fotosíntesis: busca enteros positivos sin divisor común: x₁ CO₂ + x₂ H₂O → x₃ C₆H₁₂O₆ + x₄ O₂"),
    56: ("red", dict(
        aug=M("1 -1 0 0 0 0 | -50; 0 -1 1 -1 1 0 | 0; 0 0 0 0 1 -1 | 60; 0 0 0 1 0 -1 | 50; 1 0 -1 0 0 0 | -40"),
        nodos=["A: entra 30 + x₂, sale 80 + x₁  →  x₁ − x₂ = −50",
               "B: entra x₃ + x₅, sale x₂ + x₄  →  −x₂ + x₃ − x₄ + x₅ = 0",
               "C: entra 100 + x₆, sale 40 + x₅  →  x₅ − x₆ = 60",
               "D: entra 40 + x₄, sale 90 + x₆  →  x₄ − x₆ = 50",
               "E: entra 60 + x₁, sale 20 + x₃  →  x₁ − x₃ = −40"],
        minimos=[1, 2, 3, 4],  # x₂, x₃, x₄, x₅ (base 0)
    ), "a) Encuentra el patrón de flujo general de la red de la figura (nodos A, B, C, D, E; flujos externos "
       "30, 80, 60, 20, 40, 100, 90, 40). b) Si los flujos deben ir en los sentidos indicados, encuentra los "
       "flujos mínimos en las ramas x₂, x₃, x₄ y x₅."),
    57: ("problema", dict(
        aug=M("110 130 | 295; 4 3 | 9; 20 18 | 48; 2 5 | 8"),
        variables=["x₁ = porciones de Cheerios", "x₂ = porciones de Quaker 100 % Natural"],
        ecuaciones=["Calorías: 110x₁ + 130x₂ = 295", "Proteínas: 4x₁ + 3x₂ = 9",
                    "Carbohidratos: 20x₁ + 18x₂ = 48", "Grasa: 2x₁ + 5x₂ = 8"],
        vectorial="x₁·(110, 4, 20, 2) + x₂·(130, 3, 18, 5) = (295, 9, 48, 8)",
        extra=["Cada vector columna es la información nutricional de UNA porción de ese cereal."],
    ), "Se quiere preparar una mezcla de dos cereales con exactamente 295 calorías, 9 g de proteínas, 48 g de "
       "carbohidratos y 8 g de grasa. Por porción: Cheerios (110 cal, 4 g, 20 g, 2 g) y Quaker 100 % Natural "
       "(130 cal, 3 g, 18 g, 5 g). a) Establece una ecuación vectorial y explica cada variable. b) Escribe la "
       "ecuación matricial equivalente y determina si es posible preparar la mezcla."),
    58: ("leontief", dict(
        sectores=["Combustibles y energía", "Manufactura", "Servicios"],
        tabla=M("1/10 1/10 1/5; 4/5 1/10 2/5; 1/10 4/5 2/5"), fijo=2, valor=100,
    ), "Economía con tres sectores: combustibles y energía (CE), manufactura (M) y servicios (S). CE vende 80 % "
       "a M, 10 % a S y retiene el resto. M vende 10 % a CE, 80 % a S y conserva el resto. S vende 20 % a CE, "
       "40 % a M y retiene el resto. a) Construye la tabla de intercambio. b) Plantea el sistema y la matriz "
       "aumentada. c) Encuentra precios de equilibrio si el precio de servicios es 100."),
    59: ("problema", dict(
        aug=M("2 3 5 | 180; 10 8 16 | 600; 3 4 6 | 240"),
        variables=["x₁ = sillas", "x₂ = mesas", "x₃ = escritorios"],
        ecuaciones=["Madera: 2x₁ + 3x₂ + 5x₃ = 180 (m²)", "Tornillos: 10x₁ + 8x₂ + 16x₃ = 600",
                    "Horas: 3x₁ + 4x₂ + 6x₃ = 240"],
        vectorial="x₁·(2, 10, 3) + x₂·(3, 8, 4) + x₃·(5, 16, 6) = (180, 600, 240)",
        enteros=True,
    ), "Una fábrica produce sillas, mesas y escritorios. Cada silla requiere 2 m² de madera, 10 tornillos y 3 h; "
       "cada mesa, 3 m², 8 tornillos y 4 h; cada escritorio, 5 m², 16 tornillos y 6 h. Dispone de 180 m², 600 "
       "tornillos y 240 h y quiere aprovecharlos por completo. ¿Cuántas sillas, mesas y escritorios debe producir?"),
    60: ("problema", dict(
        aug=M("1 1 1 | 12000; 4/100 6/100 8/100 | 780; -2 0 1 | 0"),
        variables=["x₁ = dinero en el fondo del 4 %", "x₂ = dinero en el fondo del 6 %",
                   "x₃ = dinero en el fondo del 8 %"],
        ecuaciones=["Total: x₁ + x₂ + x₃ = 12 000", "Intereses: 0.04x₁ + 0.06x₂ + 0.08x₃ = 780",
                    "Condición: x₃ = 2x₁  →  −2x₁ + x₃ = 0"],
        vectorial="x₁·(1, 0.04, −2) + x₂·(1, 0.06, 0) + x₃·(1, 0.08, 1) = (12000, 780, 0)",
    ), "Una persona invierte $12 000 en tres fondos que pagan 4 %, 6 % y 8 % anual. Al cabo de un año recibe "
       "$780 de intereses y lo invertido en el fondo del 8 % es el doble de lo invertido en el del 4 %. "
       "¿Cuánto invirtió en cada fondo?"),
    # ── Unidad II ──
    61: ("distributiva", dict(A=M("3 -2; 4 1"), u=V("2 -1"), v=V("1 3")), ""),
    62: ("distributiva", dict(A=M("1/2 1/3; -1/3 1/2"), u=V("1 0"), v=V("0 1")), ""),
    63: ("distributiva", dict(A=M("2 -1; 1 3"), u=V("1 2"), v=V("3 -1")), ""),
    64: ("expresion", dict(forma="izq", A=M("3 -1; 0 -3; 5 1"), c=F("5/3"), B=M("12 -6; -9 0; 0 6"),
                           C=M("-3 -1 -5; -2 0 1")), "Calcula (A − (5/3)·B) · C."),
    65: ("expresion", dict(forma="der", A=M("-1 8 -3; 0 10 -4"), B=M("5 -6; -1 0; 0 3"), c=F("1/2"),
                           C=M("-2 4; 0 2; -4 -6")), "Calcula A · (B − (1/2)·C)."),
    66: ("transpuesta", dict(A=M("2 -1; 0 3; -4 5"), B=M("-1 4; 2 -2; 1 0"), r=F(-2)), ""),
    67: ("transpuesta", dict(A=M("1 -2; 3 4; -1 2"), B=M("2 1; -3 0; 5 -4"), r=F(3)), ""),
    68: ("expresiones68", dict(A=M("-1 0 2; 1 3 -2; 0 2 -3"), B=M("-2 0 -3; 2 -2 -1; 3 1 0")), ""),
    69: ("determinante", dict(A=M("3 4 1; 1 1 2; 2 2 1"), nombre="A"), ""),
    70: ("determinante", dict(A=M("1 0 0 3; 0 -1 0 4; 2 3 0 0; 1 5 -2 6"), nombre="B"), ""),
    71: ("determinante", dict(A=M("1 0 -1 0; 2 1 0 -3; 0 -2 1 1; 1 2 0 -1"), nombre="A"), ""),
    72: ("determinante", dict(A=M("1 0 1 1; 0 2 0 0; 0 1 -2 0; -1 0 -2 1"), nombre="B"), ""),
    73: ("determinante", dict(A=M("1 3 5 2; 0 -1 3 4; 2 1 9 6; 3 2 4 8"), nombre="B"), ""),
    74: ("determinante", dict(A=M("1 -3 1 -2; 2 -5 -1 -2; 0 -4 5 1; -3 10 -6 8"), nombre="A",
                              solo_reduccion=True), ""),
    75: ("det_independencia", dict(vectores=[V("5 -7 9"), V("-3 3 -5"), V("2 -7 5")]), ""),
    76: ("det_producto", dict(A=M("2 1 0; 1 3 1; 0 1 2"), B=M("1 0 2; 0 1 1; 1 1 0")), ""),
    77: ("inversa_gj", dict(A=M("1 -2 -1; -1 5 6; 5 -4 5")), ""),
    78: ("inversa_gj", dict(A=M("2 3 4; 2 3 4; 2 3 4")), ""),
    79: ("inversa_gj", dict(A=M("2 1 1; 1 3 2; 1 0 0")), ""),
    80: ("inversa_adjunta", dict(A=M("1/2 1/2 0; 0 1/2 1/2; 1/2 0 1")), ""),
    81: ("inversa_adjunta", dict(A=M("2 1 0; 1 1 1; 0 2 1")), ""),
    82: ("inversa_adjunta", dict(A=M("1 2 0; 0 1 1; 1 0 1")), ""),
    83: ("inversa_adjunta", dict(A=M("1 1 1; 3 0 -4; 1 2 5")), ""),
    84: ("inversa_adjunta", dict(A=M("2 1 -1; 1 2 3; -1 1 2")), ""),
    85: ("inversa_adjunta", dict(A=M("1 2 3; 2 3 4; 3 1 2")), ""),
    86: ("inversa_gj", dict(A=M("1 0 1 2 1; 2 1 0 1 1; 1 2 1 0 1; 0 1 2 1 2; 1 0 1 1 1"), grande=True), ""),
    87: ("inversa_gj", dict(A=M("1 1 2 2 1; 2 0 1 0 1; 1 1 0 0 1; 1 1 0 1 0; 2 0 1 1 1"), grande=True), ""),
    88: ("inversa_gj", dict(A=M("0 1 1 1 0; 1 1 0 1 0; 1 1 1 1 1; 1 0 1 2 1; 1 0 1 0 0"), grande=True), ""),
    89: ("inversa_gj", dict(A=M("1 0 0 0 0; 2 1 0 0 0; 1 1 1 0 0; 0 1 2 1 0; 1 0 1 1 3"), grande=True), ""),
    90: ("cramer", dict(aug=M("3 -4 | 15; -2 3 | -12")), ""),
    91: ("cramer", dict(aug=M("5 -3 | -19; 2 -7 | -25")), ""),
    92: ("cramer", dict(aug=M("2 -4 | 5; 4 12 | 15")), ""),
    93: ("cramer", dict(aug=M("2 1 1 | 6; 3 -2 -3 | 5; 8 2 5 | 11")), ""),
    94: ("cramer", dict(aug=M("2 2 1 | 7; 1 2 1 | 0; -1 1 3 | 1")), ""),
    95: ("cramer", dict(aug=M("-5 8 10 | -8; 1 -7 0 | -2; 10 10 6 | 9")), ""),
    96: ("lu", dict(A=M("2 -6 4; -4 8 0; 0 -4 6"), b=V("2 -4 6"),
                    L=M("1 0 0; -2 1 0; 0 1 1"), U=M("2 -6 4; 0 -4 8; 0 0 -2")), ""),
    97: ("lu", dict(A=M("3 -7 -2; -3 5 1; 6 -4 0"), b=V("-7 5 2"),
                    L=M("1 0 0; -1 1 0; 2 -5 1"), U=M("3 -7 -2; 0 -2 -1; 0 0 -1")), ""),
    98: ("lu", dict(A=M("1 -1 2; 1 -3 1; 3 7 5"), b=V("0 -5 7"),
                    L=M("1 0 0; 1 1 0; 3 -5 1"), U=M("1 -1 2; 0 -2 -1; 0 0 -6")), ""),
    99: ("lu", dict(A=M("2 -4 2; -4 5 2; 6 -9 1"), b=V("6 0 6"),
                    L=M("1 0 0; -2 1 0; 3 -1 1"), U=M("2 -4 2; 0 -3 6; 0 0 1")), ""),
    100: ("lu", dict(A=M("2 1 1; 4 3 3; 8 7 9"), b=V("4 10 24"),
                     L=M("1 0 0; 2 1 0; 4 3 1"), U=M("2 1 1; 0 1 1; 0 0 2")), ""),
    # ── Unidad IV ──
    101: ("posicional", dict(numeros=[("a", "1101011", 2), ("b", "1011100", 2)]), ""),
    102: ("posicional", dict(numeros=[("c", "1110101", 2), ("d", "1001110", 2)]), ""),
    103: ("posicional", dict(numeros=[("e", "1111111", 2), ("f", "57203", 10)]), ""),
    104: ("posicional", dict(numeros=[("g", "34518", 10), ("h", "92406", 10)]), ""),
    105: ("posicional", dict(numeros=[("i", "61782", 10), ("j", "20145", 10)]), ""),
    106: ("propagacion", dict(f="x**3", x=2.5, dx=0.01),
          "Dado x = 2.5 con un error Δx = 0.01, estima el error resultante en la función f(x) = x³."),
    107: ("error_verdadero", dict(mediciones=[("Puente", 10000, 9999), ("Remache", 10, 9)]),
          "Al medir un puente y un remache se obtienen 9 999 cm y 9 cm; los valores verdaderos son 10 000 cm y "
          "10 cm. Calcula, para cada medición, el error verdadero Eₜ y el error relativo porcentual verdadero εₜ. "
          "¿En cuál de las dos mediciones es más grave el error?"),
    108: ("maclaurin", dict(x=0.5, es=0.05, verdadero=1.648721),
          "Aproxima exp(0.5) con la serie de Maclaurin eˣ = 1 + x + x²/2! + x³/3! + …, agregando un término a la "
          "vez. En cada paso calcula εₜ (valor verdadero 1.648721) y εa. Detente cuando εa < εs = 0.05 %."),
    109: ("biseccion", dict(f="x**3 - 2*x - 5", a=2, b=3, es=0.01, max_iter=100), "f(x) = x³ − 2x − 5, [2, 3]"),
    110: ("biseccion", dict(f="x**3 + x - 1", a=0, b=1, es=0.01, max_iter=100), "f(x) = x³ + x − 1, [0, 1]"),
    111: ("biseccion", dict(f="exp(x) - 3*x", a=0, b=1, es=0.01, max_iter=100), "f(x) = eˣ − 3x, [0, 1]"),
    112: ("biseccion", dict(f="x**4 - x - 10", a=1, b=2, es=0.01, max_iter=100), "f(x) = x⁴ − x − 10, [1, 2]"),
    113: ("biseccion", dict(f="x**3 - 4*x - 1", a=2, b=3, es=0.01, max_iter=5, fijas=True),
          "Realiza 5 iteraciones de Bisección para f(x) = x³ − 4x − 1 en [2, 3], con εs = 0.01 %. En cada "
          "iteración calcula xl, xu, xr, f(xl), f(xu), f(xr) y εa. Determina si después de las 5 iteraciones "
          "se cumple εa < εs y escribe la aproximación de la raíz."),
    114: ("biseccion", dict(f="x**3 - x - 2", a=1, b=2, es=1.5, max_iter=6), "f(x) = x³ − x − 2, [1, 2]"),
    115: ("biseccion", dict(f="x**4 - 5*x**2 + 4", a=0.6, b=1.2, es=1.5, max_iter=6),
          "f(x) = x⁴ − 5x² + 4, [0.6, 1.2]"),
    116: ("biseccion", dict(f="x**3 + 4*x**2 - 10", a=1, b=2, es=1.5, max_iter=6), "f(x) = x³ + 4x² − 10, [1, 2]"),
    117: ("newton", dict(f="x**3 - x - 2", x0=1.5, es=0.01), "f(x) = x³ − x − 2, x₀ = 1.5"),
    118: ("newton", dict(f="x**3 - 2*x - 5", x0=2.0, es=0.01), "f(x) = x³ − 2x − 5, x₀ = 2.0"),
    119: ("newton", dict(f="exp(-x) - x", x0=0, es=0.01), "f(x) = e⁻ˣ − x, x₀ = 0"),
    120: ("newton", dict(f="x**10 - 1", x0=1.1, es=0.01), "f(x) = x¹⁰ − 1, x₀ = 1.1"),
    121: ("newton", dict(f="x**5 - 4*x**4 + 5*x**3 - 6*x + 4", x0=-1.25, es=0.01),
          "f(x) = x⁵ − 4x⁴ + 5x³ − 6x + 4, x₀ = −1.25"),
    122: ("newton", dict(f="x**3 - 2*x - 5", x0=2, es=0.01, max_iter=3, fijas=True),
          "Realiza 3 iteraciones de Newton-Raphson para f(x) = x³ − 2x − 5 con x₀ = 2. En cada paso calcula el "
          "error absoluto |xᵢ₊₁ − xᵢ| y el error relativo aproximado εa en %."),
    123: ("newton", dict(f="cos(x) - x", x0=0.5, es=0.001),
          "Aproxima la raíz de f(x) = cos(x) − x con x₀ = 0.5 y tolerancia εs = 10⁻⁵ (0.001 %)."),
    124: ("newton", dict(f="cos(x) - x", x0=1, es=0.0001),
          "Resuelve cos(x) − x = 0 con x₀ = 1 y tolerancia εs = 10⁻⁶ (0.0001 %)."),
    125: ("newton", dict(f="x**2 - 5", x0=2, es=0.0001),
          "Aproxima √5 resolviendo x² − 5 = 0 con x₀ = 2 y tolerancia εs = 10⁻⁶ (0.0001 %)."),
    126: ("iterativo", dict(metodo="Gauss-Seidel", A=M("10 2 -1; -3 -6 2; 1 1 5"), b=V("27 -61.5 -21.5"), es=5),
          "Resuélvelo con el método de Gauss-Seidel."),
    127: ("iterativo", dict(metodo="Jacobi", A=M("10 2 -1; -3 -6 2; 1 1 5"), b=V("27 -61.5 -21.5"), es=5),
          "Resuélvelo con el método de Jacobi."),
    128: ("iterativo", dict(metodo="Gauss-Seidel", A=M("15 -3 -1; -3 18 -6; -4 -1 12"), b=V("3800 1200 2350"),
                            es=5, nombres=["c₁", "c₂", "c₃"]), "Resuélvelo con el método de Gauss-Seidel."),
    129: ("iterativo", dict(metodo="Jacobi", A=M("15 -3 -1; -3 18 -6; -4 -1 12"), b=V("3800 1200 2350"),
                            es=5, nombres=["c₁", "c₂", "c₃"]), "Resuélvelo con el método de Jacobi."),
    130: ("iterativo", dict(metodo="Gauss-Seidel", A=M("4 -1 1; 4 -8 1; -2 1 5"), b=V("7 -21 15"), es=1),
          "Resuélvelo con el método de Gauss-Seidel."),
    131: ("iterativo", dict(metodo="Jacobi", A=M("4 -1 1; 4 -8 1; -2 1 5"), b=V("7 -21 15"), es=1),
          "Resuélvelo con el método de Jacobi."),
}


_TITULOS_FIJOS = {
    50: "Minas de cobre y plata", 56: "Flujo en una red", 57: "Mezcla de dos cereales",
    58: "Economía de Leontief", 59: "Sillas, mesas y escritorios", 60: "Inversión en tres fondos",
    64: "(A − 5/3·B)·C", 65: "A·(B − 1/2·C)", 106: "Propagación del error en x³",
    107: "Error verdadero: puente y remache", 108: "Serie de Maclaurin de e^0.5",
}


def _bonita(f: str) -> str:
    """'x**3 - 2*x' → 'x³ − 2x' para títulos."""
    sup = str.maketrans("0123456789", "⁰¹²³⁴⁵⁶⁷⁸⁹")
    import re
    f = re.sub(r"\*\*(\d+)", lambda m: m.group(1).translate(sup), f)
    return f.replace("*", "").replace("exp(x)", "eˣ").replace("exp(-x)", "e⁻ˣ").replace(" - ", " − ")


def _tupla(v) -> str:
    return "(" + ", ".join(fmt(x) for x in v) + ")"


def _fila1(A) -> str:
    return "fila 1: " + " ".join(fmt(x) for x in A[0])


def _ec1(aug) -> str:
    return ecuacion(aug[0][:-1], aug[0][-1])


def _base_titulo(numero: int) -> str:
    """Tipo de ejercicio (se repite entre numerales del mismo grupo)."""
    if numero in _TITULOS_FIJOS:
        return _TITULOS_FIJOS[numero]
    r, d, _ = DATOS[numero]
    if r == "sistema":
        m, n = len(d["aug"]), len(d["aug"][0]) - 1
        return "Intersección de rectas" if d.get("rectas") else f"Sistema {m}×{n}"
    if r == "balanceo":
        return "Balanceo: " + " + ".join(f for f, _ in d["reactivos"]) + " → " + \
               " + ".join(f for f, _ in d["productos"])
    if r == "determinante":
        n = len(d["A"])
        return f"Determinante {n}×{n}" + (" con propiedades" if d.get("solo_reduccion") else "")
    if r == "inversa_gj":
        n = len(d["A"])
        return f"Inversa {n}×{n} por Gauss-Jordan" if numero != 78 else "¿Es invertible?"
    if r == "cramer":
        return f"Cramer {len(d['aug'])}×{len(d['aug'])}"
    if r == "biseccion":
        return f"Bisección: {_bonita(d['f'])}"
    if r == "newton":
        return f"Newton: {_bonita(d['f'])}"
    if r == "iterativo":
        return f"{d['metodo']}{' · reactores' if d.get('nombres') else ''} (εs = {d['es']} %)"
    if r == "posicional":
        return "Notación posicional: " + ", ".join(n for _, n, _ in d["numeros"])
    return {
        "formas": "¿Escalonada o reducida?", "pivotes": "FER y pivotes",
        "forma_matricial": "Forma matricial Ax = b", "producto_av": "Producto Av",
        "vectores": "u + v y u − 2v", "vectorial_a_sistema": "Ecuación vectorial → sistema",
        "sistema_a_vectorial": "Sistema → ecuación vectorial", "comb_lineal": "¿b es combinación lineal?",
        "parametro_h": "Valor de h para y ∈ Gen{v₁, v₂, v₃}", "independencia": "Independencia lineal",
        "polinomios": "Polinomios: ¿LI o LD?", "planos": "Intersección de dos planos",
        "distributiva": "A(u + v) = Au + Av", "transpuesta": "(r(A + B))ᵀ = r(Aᵀ + Bᵀ)",
        "expresiones68": "Aᵀ − AB y AB − Bᵀ", "det_independencia": "Independencia con determinante",
        "det_producto": "det(AB) = det(A)·det(B)", "inversa_adjunta": "Inversa por adjunta",
        "lu": "Ax = b con LU",
    }.get(r, r)


def _distintivo(numero: int) -> str:
    """Dato corto que distingue el numeral de sus vecinos del mismo tipo."""
    r, d, _ = DATOS[numero]
    if r in ("sistema", "forma_matricial", "sistema_a_vectorial", "cramer"):
        # La primera ecuación que no comparte con otro numeral del mismo tipo (18 y 19 empiezan igual)
        base = _base_titulo(numero)
        otros = [DATOS[k][1]["aug"] for k in DATOS if k != numero and _base_titulo(k) == base]
        for i, fila in enumerate(d["aug"]):
            if all(i >= len(o) or o[i] != fila for o in otros):
                return ecuacion(fila[:-1], fila[-1])
        return _ec1(d["aug"])
    if r == "formas":
        return f"matrices a) a {d['matrices'][-1][0]})"
    if r in ("pivotes", "determinante", "inversa_gj", "inversa_adjunta"):
        return _fila1(d["A"])
    if r == "producto_av":
        return f"v = {_tupla(d['v'])}"
    if r == "vectorial_a_sistema":
        return f"= {_tupla(d['b'])}"
    if r == "comb_lineal":
        de = "columnas de A" if d.get("nombre") == "A" else "a₁, a₂, a₃"
        return f"{de}, b = {_tupla(d['b'])}"
    if r == "independencia":
        return ", ".join("{" + ", ".join(c) + "}" for _, c in d["conjuntos"])
    if r == "distributiva":
        return f"u = {_tupla(d['u'])}, v = {_tupla(d['v'])}"
    if r == "transpuesta":
        return f"r = {fmt(d['r'])}"
    if r == "lu":
        return f"b = {_tupla(d['b'])}"
    if r == "newton":
        extra = f", {d['max_iter']} iteraciones" if d.get("fijas") else f", εs = {d['es']} %"
        return f"x₀ = {d['x0']:g}{extra}"
    return ""


def _repetidos() -> set[str]:
    vistos, repetidos = set(), set()
    for n in DATOS:
        base = _base_titulo(n)
        (repetidos if base in vistos else vistos).add(base)
    return repetidos


def titulo(numero: int) -> str:
    """Nombre corto del numeral para la lista. Si el tipo se repite en otros
    numerales, se agrega el dato que lo distingue (primera ecuación, fila 1, v…)."""
    base = _base_titulo(numero)
    if base in _REPETIDOS:
        extra = _distintivo(numero)
        if extra:
            return f"{base} · {extra}"
    return base


def ejercicio(numero: int) -> dict:
    """Ficha completa de un numeral de la guía."""
    if numero not in DATOS:
        raise KeyError(f"El numeral {numero} no existe en la guía (1 a {TOTAL}).")
    resolutor, datos, propio = DATOS[numero]
    unidad, seccion = seccion_de(numero)
    es_problema = 50 <= numero <= 60
    return {
        "numero": numero,
        "unidad": unidad,
        "unidad_nombre": UNIDADES[unidad],
        "seccion": seccion,
        "titulo": titulo(numero),
        "tipo": "Problema" if es_problema else "Ejercicio",
        "minutos": 10 if es_problema else 5,
        "enunciado": " ".join(comunes_de(numero)),
        "propio": propio,
        "resolutor": resolutor,
        "datos": datos,
    }


def todos() -> list[dict]:
    return [ejercicio(n) for n in range(1, TOTAL + 1)]


_REPETIDOS = _repetidos()
