"""
Ideas clave y preguntas típicas de la defensa para cada tipo de ejercicio de la guía.
Cada entrada: (idea clave, [(pregunta, respuesta corta), ...]).
Elaborado por: Manuel Antonio Mayorga Mendoza, Andy Daivari Canales Reyes,
               Antonio Esteban Vargas Ramírez, Luis Xavier Aburto Mantilla.
"""

_GAUSS = [
    ("¿Qué operaciones elementales de fila existen?",
     "Tres: intercambiar dos filas, multiplicar una fila por un número distinto de cero y sumar a una fila "
     "un múltiplo de otra. Ninguna cambia el conjunto solución."),
    ("¿Qué es un pivote?",
     "La primera entrada distinta de cero de una fila en la forma escalonada. Su columna es una columna pivote "
     "y su variable es básica."),
    ("¿Cómo sabes si el sistema es inconsistente?",
     "Si al reducir aparece una fila [0 0 … 0 | c] con c ≠ 0, que dice 0 = c. Equivale a que la columna b "
     "sea columna pivote."),
    ("¿Cuándo hay infinitas soluciones?",
     "Cuando el sistema es consistente y hay al menos una variable libre (una columna de A sin pivote)."),
    ("¿Por qué haces pivoteo parcial?",
     "Subir la fila con el mayor valor absoluto evita dividir entre cero y reduce el error de redondeo. "
     "No cambia la solución porque intercambiar filas es una operación elemental."),
]

TEORIA = {
    "sistema": (
        "Un sistema se escribe como matriz aumentada [A | b] y se reduce con operaciones elementales de fila "
        "(que no cambian las soluciones) hasta la forma escalonada reducida (FER). De la FER se lee todo: "
        "consistencia, variables básicas y libres, y la solución.",
        _GAUSS + [("¿Cómo verificas la solución?",
                   "Sustituyéndola en las ecuaciones originales (A·x = b): cada ecuación debe cumplirse.")],
    ),
    "formas": (
        "Forma escalonada (FE): filas nulas abajo, cada pivote a la derecha del de arriba y ceros debajo de los "
        "pivotes. Forma escalonada reducida (FER): además, cada pivote vale 1 y es el único número distinto de "
        "cero en su columna.",
        [("¿La FER de una matriz es única?", "Sí. La forma escalonada no es única, pero la reducida sí."),
         ("¿Una matriz con un pivote 2 puede estar en FER?", "No: en la FER todos los pivotes valen 1.")],
    ),
    "pivotes": (
        "Las posiciones pivote son los lugares donde quedan los 1 principales de la FER. Se marcan en la misma "
        "posición en la matriz original; sus columnas son las columnas pivote.",
        [("¿Las posiciones pivote dependen de cómo reduzcas?",
          "No: como la FER es única, las posiciones pivote también lo son."),
         ("¿Para qué sirven las columnas pivote?",
          "Indican las variables básicas; las columnas sin pivote dan variables libres.")] + _GAUSS[:2],
    ),
    "forma_matricial": (
        "Todo sistema lineal se escribe como Ax = b: A tiene los coeficientes (una fila por ecuación, una "
        "columna por variable), x es el vector de incógnitas y b el de términos independientes.",
        [("¿Qué dimensiones tiene A?", "m × n: m ecuaciones (filas) y n incógnitas (columnas)."),
         ("¿Por qué Ax reproduce el sistema?", "Porque la fila i de A por x es justo el lado izquierdo de la "
          "ecuación i.")],
    ),
    "producto_av": (
        "Av se calcula fila por columna, pero también es una combinación lineal de las columnas de A con los "
        "pesos v₁, v₂, …: Av = v₁a₁ + v₂a₂ + … + vₙaₙ.",
        [("¿Cuándo está definido Av?", "Cuando el número de columnas de A es igual al número de entradas de v."),
         ("¿Siempre es Av combinación lineal de las columnas de A?",
          "Sí, por definición de producto matriz-vector; los escalares son las entradas de v.")],
    ),
    "vectores": (
        "Suma y multiplicación por escalar se hacen componente a componente.",
        [("¿Qué significa geométricamente u + v?", "La diagonal del paralelogramo formado por u y v (regla del "
          "paralelogramo)."),
         ("¿Y −2v?", "Un vector con el doble de longitud que v y sentido opuesto.")],
    ),
    "vectorial": (
        "La ecuación vectorial x₁a₁ + … + xₙaₙ = b equivale al sistema con matriz aumentada [a₁ … aₙ | b]. "
        "Tiene solución si y solo si b es combinación lineal de los aᵢ.",
        [("¿Un sistema homogéneo siempre tiene solución?", "Sí, al menos la trivial x = 0."),
         ("¿Cuándo tiene soluciones no triviales?", "Cuando hay al menos una variable libre.")],
    ),
    "comb_lineal": (
        "b es combinación lineal de a₁, …, aₖ si existen escalares c₁, …, cₖ con c₁a₁ + … + cₖaₖ = b, es decir, "
        "si el sistema [a₁ … aₖ | b] es consistente.",
        [("¿Qué es Gen{a₁, …, aₖ}?", "El conjunto de todas las combinaciones lineales de esos vectores."),
         ("¿Cómo lo decides con la FER?", "Si la columna b no es pivote, el sistema es consistente y b sí está en "
          "el generado.")],
    ),
    "parametro_h": (
        "Se reduce [v₁ v₂ v₃ | y] tratando h como un número desconocido. Las filas que quedan en ceros en la "
        "parte de los vᵢ obligan a que su última entrada sea 0; de ahí sale h.",
        [("¿Por qué no puedes dividir entre una expresión con h?", "Porque podría valer cero; por eso h solo va "
          "en la última columna y se analiza al final."),
         ("¿Qué pasa si h no cumple la condición?", "Aparece una fila 0 = c ≠ 0: el sistema es inconsistente y y "
          "no está en el generado.")],
    ),
    "independencia": (
        "Un conjunto es linealmente independiente (LI) si c₁v₁ + … + cₖvₖ = 0 solo tiene la solución trivial, "
        "es decir, si [v₁ … vₖ] tiene un pivote en cada columna. Dos vectores son dependientes si uno es múltiplo "
        "del otro.",
        [("¿Más vectores que entradas?", "Si k > n (por ejemplo 4 vectores en ℝ³) el conjunto es dependiente."),
         ("¿Un conjunto con el vector cero?", "Siempre es dependiente."),
         ("¿Cómo lo ves en la FER?", "Si alguna columna no tiene pivote hay variable libre → dependiente.")],
    ),
    "polinomios": (
        "Cada polinomio a + bx + cx² se identifica con el vector de coeficientes (a, b, c). Los polinomios son LI "
        "si y solo si esos vectores lo son.",
        [("¿Por qué se pueden usar vectores?", "Porque sumar polinomios y multiplicarlos por escalares equivale a "
          "hacerlo con sus coeficientes."),
         ("¿Qué indica una fila de ceros en los coeficientes?", "Que todos los polinomios viven en un espacio más "
          "pequeño; con más polinomios que dimensión, son dependientes.")],
    ),
    "planos": (
        "Dos planos en ℝ³ se intersecan si el sistema de sus dos ecuaciones es consistente. Con una variable "
        "libre, la intersección es una recta x = p + t·v.",
        [("¿Cuándo no se cortan dos planos?", "Cuando son paralelos distintos: el sistema es inconsistente."),
         ("¿Qué representa la variable libre?", "El parámetro t que recorre la recta de intersección.")],
    ),
    "problema": (
        "Se definen las variables, cada condición del enunciado da una ecuación y el sistema se resuelve con "
        "Gauss-Jordan. La respuesta debe interpretarse en el contexto (unidades y valores con sentido físico).",
        [("¿El sistema es homogéneo?", "Es homogéneo si todos los términos independientes son 0."),
         ("¿Qué significa que las columnas sean LI?", "Que ninguna variable se puede expresar con las otras; si "
          "además el sistema es consistente, la solución es única.")] + _GAUSS[2:4],
    ),
    "balanceo": (
        "La ley de conservación de la masa exige el mismo número de átomos de cada elemento a ambos lados. Se "
        "plantea x₁r₁ + … − x_k p₁ − … = 0 (sistema homogéneo) y se escoge la solución entera positiva más pequeña.",
        [("¿Por qué el sistema es homogéneo?", "Porque se pasa todo al lado izquierdo: átomos de reactivos menos "
          "átomos de productos = 0."),
         ("¿Por qué hay infinitas soluciones?", "Porque si multiplicas toda la ecuación química por un número "
          "sigue balanceada; hay una variable libre."),
         ("¿Cómo eliges los enteros?", "Das a la variable libre el mínimo común denominador de las fracciones.")],
    ),
    "red": (
        "En cada nodo, el flujo que entra es igual al que sale. Cada nodo da una ecuación; el sistema suele tener "
        "variables libres y la solución general describe todos los patrones de flujo posibles.",
        [("¿Por qué hay variables libres?", "Porque hay más ramas que restricciones independientes."),
         ("¿De dónde salen los mínimos?", "De exigir que todos los flujos sean ≥ 0 (sentido indicado).")],
    ),
    "leontief": (
        "Modelo de intercambio de Leontief: los gastos de cada sector deben igualar sus ingresos. Si T es la tabla "
        "de intercambio, el equilibrio cumple p = Tp, es decir, (I − T)p = 0.",
        [("¿Por qué cada columna de la tabla suma 1?", "Porque toda la producción de un sector se reparte entre los "
          "sectores."),
         ("¿Por qué hace falta fijar un precio?", "El sistema homogéneo tiene infinitas soluciones proporcionales; "
          "fijar uno elige una.")],
    ),
    "distributiva": (
        "El producto matriz-vector es lineal: A(u + v) = Au + Av para cualquier A de m × n y u, v de ℝⁿ.",
        [("¿Se cumple siempre?", "Sí, es una propiedad de la multiplicación de matrices; el ejercicio lo comprueba "
          "con números."),
         ("¿Qué otra propiedad acompaña a esta?", "A(cu) = c(Au). Juntas dicen que x ↦ Ax es una transformación "
          "lineal.")],
    ),
    "expresion": (
        "Se respeta el orden de las operaciones: primero lo de adentro del paréntesis (escalar y resta), luego el "
        "producto. Antes de multiplicar se verifican dimensiones: (m × n)(n × p) = m × p.",
        [("¿Por qué AB ≠ BA en general?", "Porque el producto de matrices no es conmutativo; a veces ni siquiera "
          "está definido en el otro orden."),
         ("¿Cómo calculas una entrada de AB?", "Fila i de A por columna j de B (suma de productos).")],
    ),
    "transpuesta": (
        "Propiedades: (A + B)ᵀ = Aᵀ + Bᵀ y (rA)ᵀ = rAᵀ. Juntas dan (r(A + B))ᵀ = r(Aᵀ + Bᵀ).",
        [("¿Qué es la transpuesta?", "La matriz que se obtiene al convertir las filas en columnas."),
         ("¿Y (AB)ᵀ?", "Es BᵀAᵀ: se invierte el orden.")],
    ),
    "expresiones68": (
        "Para restar dos matrices deben tener las mismas dimensiones; el producto AB requiere columnas de A = "
        "filas de B.",
        [("¿Aᵀ − AB está definida?", "Sí, porque A y B son 3 × 3: Aᵀ y AB también son 3 × 3."),
         ("¿AB = BA?", "En general no; el producto no es conmutativo.")],
    ),
    "determinante": (
        "det(A) se puede calcular por Sarrus (solo 3 × 3), por cofactores (expandiendo por la fila o columna con más "
        "ceros) o por reducción a forma triangular: entonces es el producto de la diagonal, cambiando el signo por "
        "cada intercambio de filas.",
        [("¿Qué efecto tiene cada operación de fila?", "Intercambio: cambia el signo. Multiplicar una fila por k: "
          "multiplica det por k. Sumar múltiplo de otra fila: no cambia el det."),
         ("¿Qué significa det(A) = 0?", "Que A no es invertible y sus columnas son linealmente dependientes."),
         ("¿Por qué conviene expandir por una fila con ceros?", "Porque los términos con entrada 0 se anulan.")],
    ),
    "det_independencia": (
        "Las columnas de una matriz cuadrada son LI si y solo si su determinante es distinto de cero.",
        [("¿Por qué?", "det ≠ 0 ⇔ A es invertible ⇔ Ax = 0 solo tiene la solución trivial ⇔ columnas LI.")],
    ),
    "det_producto": (
        "El determinante es multiplicativo: det(AB) = det(A)·det(B).",
        [("¿También det(A + B) = det(A) + det(B)?", "No, en general es falso."),
         ("¿Qué consecuencia tiene para la inversa?", "det(A⁻¹) = 1/det(A).")],
    ),
    "inversa_gj": (
        "A es invertible si y solo si det(A) ≠ 0 (equivale a que A sea equivalente por filas a I). Se forma [A | I] "
        "y se reduce: si la izquierda llega a I, la derecha es A⁻¹. Se verifica que A·A⁻¹ = I.",
        [("¿Por qué [A | I] → [I | A⁻¹]?", "Las operaciones que convierten A en I, aplicadas a I, construyen A⁻¹."),
         ("¿Cómo sabes que no es invertible durante la reducción?", "Si aparece una fila de ceros en la parte "
          "izquierda (falta un pivote)."),
         ("¿Qué relación hay con el determinante?", "A invertible ⇔ det(A) ≠ 0.")],
    ),
    "inversa_adjunta": (
        "A⁻¹ = (1/det A)·adj(A), donde adj(A) es la transpuesta de la matriz de cofactores Cᵢⱼ = (−1)^(i+j)·Mᵢⱼ y "
        "Mᵢⱼ es el menor (determinante sin la fila i y la columna j).",
        [("¿Qué diferencia hay entre menor y cofactor?", "El cofactor es el menor con el signo (−1)^(i+j)."),
         ("¿Por qué se transpone la matriz de cofactores?", "Por definición de la adjunta: adj(A) = Cᵀ; así "
          "A·adj(A) = det(A)·I."),
         ("¿Cuándo no se puede usar?", "Si det(A) = 0 (dividiríamos entre cero).")],
    ),
    "cramer": (
        "Si det(A) ≠ 0, xᵢ = det(Aᵢ)/det(A), donde Aᵢ es A con la columna i reemplazada por b.",
        [("¿Cuándo no aplica Cramer?", "Cuando det(A) = 0: el sistema no tiene solución única."),
         ("¿Por qué no se usa en sistemas grandes?", "Porque requiere n + 1 determinantes: es muy costoso.")],
    ),
    "lu": (
        "Si A = LU (L triangular inferior con 1 en la diagonal, U triangular superior), Ax = b se resuelve en dos "
        "sustituciones: Ly = b hacia adelante y Ux = y hacia atrás.",
        [("¿Por qué conviene LU?", "Si hay que resolver con varios b, la factorización se hace una sola vez."),
         ("¿Qué guardan las entradas de L?", "Los multiplicadores usados para eliminar debajo de cada pivote."),
         ("¿Por qué se comprueba L·U = A?", "Para asegurar que la factorización dada es correcta antes de resolver.")],
    ),
    "posicional": (
        "En base b, cada cifra vale (cifra)·b^posición, contando posiciones desde 0 a la derecha. El valor del "
        "número es la suma de esos productos.",
        [("¿Por qué la potencia de la derecha es 0?", "Porque la última cifra son las unidades: b⁰ = 1."),
         ("¿Por qué las computadoras usan base 2?", "Porque los circuitos tienen dos estados (encendido/apagado).")],
    ),
    "propagacion": (
        "Si x tiene un error Δx, el error en f(x) se aproxima con la derivada: Δf ≈ |f′(x)|·Δx (aproximación de "
        "primer orden, válida para Δx pequeño).",
        [("¿De dónde sale la fórmula?", "De la serie de Taylor de primer orden: f(x + Δx) ≈ f(x) + f′(x)Δx."),
         ("¿Cuándo falla?", "Si Δx no es pequeño o f′(x) cambia mucho cerca de x.")],
    ),
    "error_verdadero": (
        "Error verdadero Eₜ = valor verdadero − aproximado. Error relativo porcentual εₜ = |Eₜ / verdadero|·100 %. "
        "El relativo permite comparar mediciones de tamaños distintos.",
        [("¿Por qué no basta el error absoluto?", "Porque 1 cm de error es poco en un puente y mucho en un remache."),
         ("¿Qué pasa si el valor verdadero es 0?", "εₜ no está definido.")],
    ),
    "maclaurin": (
        "Una serie de Maclaurin aproxima f sumando términos; cada término nuevo reduce el error de truncamiento. "
        "εₜ usa el valor verdadero; εa compara la aproximación actual con la anterior.",
        [("¿Qué tipo de error se reduce al agregar términos?", "El error de truncamiento."),
         ("¿Por qué εa sirve como criterio si no conoces el valor verdadero?",
          "Porque mide cuánto cambia la aproximación; cuando casi no cambia, ya está cerca.")],
    ),
    "biseccion": (
        "Si f es continua en [xl, xu] y f(xl)·f(xu) < 0, por el teorema de Bolzano hay al menos una raíz. Se toma "
        "xr = (xl + xu)/2 y se conserva la mitad donde cambia el signo. Se detiene cuando "
        "εa = |(xr nuevo − xr anterior)/xr nuevo|·100 % < εs.",
        [("¿Qué pasa si no hay cambio de signo?", "No se puede aplicar Bisección en ese intervalo (no se garantiza "
          "raíz), aunque podría haber raíces en otro."),
         ("¿Por qué se reduce el intervalo a la mitad?", "Porque el punto medio divide el intervalo y el cambio de "
          "signo dice en qué mitad está la raíz."),
         ("¿Cómo influye la tolerancia en las iteraciones?", "Una tolerancia más pequeña exige más iteraciones; "
          "cada iteración divide el error entre 2."),
         ("¿Por qué una asíntota puede producir cambio de signo sin raíz?", "Porque f no es continua: salta de −∞ "
          "a +∞ sin pasar por 0 (ej. 1/x en [−1, 1])."),
         ("¿Por qué εa no se calcula en la primera iteración?", "Porque todavía no hay una aproximación anterior.")],
    ),
    "newton": (
        "Newton-Raphson usa la recta tangente: xᵢ₊₁ = xᵢ − f(xᵢ)/f′(xᵢ). Converge muy rápido (cuadráticamente) si "
        "x₀ está cerca de la raíz y f′ no se anula.",
        [("¿De dónde sale la fórmula?", "De cortar la tangente en (xᵢ, f(xᵢ)) con el eje x."),
         ("¿Cuándo falla?", "Si f′(xᵢ) = 0 o es casi 0, o si x₀ está lejos y la iteración diverge u oscila."),
         ("¿Por qué converge más rápido que Bisección?", "Porque usa la pendiente: el número de cifras correctas "
          "casi se duplica en cada iteración."),
         ("¿Por qué radianes?", "Porque las derivadas de sen y cos solo son cos y −sen en radianes.")],
    ),
    "iterativo": (
        "Se despeja cada variable de su ecuación (xᵢ = (bᵢ − Σ aᵢⱼxⱼ)/aᵢᵢ) y se itera desde x⁽⁰⁾. Jacobi usa solo "
        "valores de la iteración anterior; Gauss-Seidel usa de inmediato los valores recién calculados. Si A es "
        "diagonalmente dominante, ambos convergen.",
        [("¿Qué es la dominancia diagonal?", "|aᵢᵢ| > Σ|aᵢⱼ| (j ≠ i) en cada fila. Garantiza la convergencia, pero "
          "no es necesaria."),
         ("¿Por qué Gauss-Seidel suele converger más rápido?", "Porque aprovecha la información más reciente dentro "
          "de la misma iteración."),
         ("¿Cuándo te detienes?", "Cuando TODAS las variables cumplen εa < εs.")],
    ),
}


def teoria(tema: str):
    return TEORIA.get(tema, ("", []))
