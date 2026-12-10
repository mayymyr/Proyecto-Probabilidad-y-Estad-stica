"""
 PROYECTO: ESTADÍSTICA DESCRIPTIVA
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
 Cada concepto está programado en su propia función, aplicando la
 definición paso a paso.

 ESTRUCTURA
   1) Datos precargados     2) Funciones de cálculo    3) Entrada de datos
   4) Funciones del menú    5) main (menú principal con match/case)

 REQUISITOS: Python 3.10 o superior (por el uso de match/case), matplotlib y el
 archivo datos.txt (datos precargados) en la misma carpeta que este programa.
- - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -
"""

import os
import inspect                      # para mostrar el código de las funciones
import matplotlib.pyplot as plt

CARPETA_DIAGRAMAS = "diagramas"     # aquí se guardan las gráficas como imagen

# 1) DATOS PRECARGADOS (se leen del archivo datos.txt al iniciar el programa)
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

ARCHIVO_DATOS = "datos.txt"   # debe estar en la misma carpeta que este programa
DATOS = {}                    # datos leídos del archivo:  NOMBRE -> lista de valores

# 2) FUNCIONES DE CÁLCULO
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

def calcular_media(datos):
    return sum(datos) / len(datos)


def calcular_mediana(datos):
    ordenados = sorted(datos)
    n = len(ordenados)
    mitad = n // 2
    if n % 2 == 1:                        # cantidad impar: el del centro
        return ordenados[mitad]
    return (ordenados[mitad - 1] + ordenados[mitad]) / 2   # par: promedio de los 2 centrales


def calcular_moda(datos):
    """ Moda = valor que más se repite.
    Si ningún valor se repite, la lista es vacía. """
    
    frecuencias = {}                      # cuántas veces aparece cada valor
    for x in datos:
        frecuencias[x] = frecuencias.get(x, 0) + 1
    mayor = max(frecuencias.values())
    if mayor == 1:
        return [], 1
    modas = []
    for x in frecuencias:
        if frecuencias[x] == mayor:
            modas.append(x)
    return sorted(modas), mayor


def calcular_varianza(datos):
    """ Varianza muestral = suma((x - media)^2) / (n - 1)."""
    media = calcular_media(datos)
    cuadrados = []
    for x in datos:
        cuadrados.append((x - media) ** 2)
    return sum(cuadrados) / (len(datos) - 1)


def calcular_desviacion(datos):
    """ Desviación estándar = raíz cuadrada de la varianza."""
    return calcular_varianza(datos) ** 0.5


def calcular_percentil(ordenados, p):
    """ Percentil p (0 a 100) de una lista YA ORDENADA, con interpolación lineal.
        posición = (n - 1) * p / 100 """
    n = len(ordenados)
    posicion = (n - 1) * p / 100
    inferior = int(posicion)              # índice del dato de abajo
    fraccion = posicion - inferior        # parte decimal
    if inferior + 1 >= n:                 # por si p = 100
        return ordenados[n - 1]
    return ordenados[inferior] + fraccion * (ordenados[inferior + 1] - ordenados[inferior])


def calcular_covarianza(x, y):
    """ Covarianza = suma((xi - media_x) * (yi - media_y)) / (n - 1)."""
    mx = calcular_media(x)
    my = calcular_media(y)
    productos = []
    for i in range(len(x)):
        productos.append((x[i] - mx) * (y[i] - my))
    return sum(productos) / (len(x) - 1)


def calcular_correlacion(x, y):
    """ Correlación: r = cov(x, y) / (desv_x * desv_y)."""
    return calcular_covarianza(x, y) / (calcular_desviacion(x) * calcular_desviacion(y))


def calcular_matriz_correlacion(variables):
    """ 'variables' es una lista de listas. Devuelve la correlación de cada par."""
    matriz = []
    for i in range(len(variables)):
        fila = []
        for j in range(len(variables)):
            fila.append(calcular_correlacion(variables[i], variables[j]))
        matriz.append(fila)
    return matriz


def calcular_histograma(datos):
    """ Agrupa los datos en k clases del mismo ancho y cuenta cuántos caen en cada una.
      k = redondeo(raíz de n) ; ancho = (máximo - mínimo) / k """
      
    k = round(len(datos) ** 0.5)
    menor = min(datos)
    mayor = max(datos)
    ancho = (mayor - menor) / k

    limites = []
    for i in range(k):
        limites.append(menor + i * ancho)
    limites.append(mayor)

    frecuencias = []
    for i in range(k):
        contador = 0
        for x in datos:
            if i == k - 1:
                dentro = limites[i] <= x <= limites[i + 1]
            else:
                dentro = limites[i] <= x < limites[i + 1]
            if dentro:
                contador = contador + 1
        frecuencias.append(contador)
    return k, ancho, limites, frecuencias


def calcular_resumen_caja(datos):
    """ Datos de un diagrama de caja y bigote: Q1, mediana, Q3, RIC, bigotes y atípicos.
        Regla de Tukey: son atípicos los valores fuera de [Q1 - 1.5*RIC, Q3 + 1.5*RIC]. """
    ordenados = sorted(datos)
    q1 = calcular_percentil(ordenados, 25)
    q2 = calcular_percentil(ordenados, 50)
    q3 = calcular_percentil(ordenados, 75)
    ric = q3 - q1
    limite_inf = q1 - 1.5 * ric
    limite_sup = q3 + 1.5 * ric

    dentro = []                           # datos dentro de los límites
    atipicos = []                         # datos fuera de los límites
    for x in ordenados:
        if x < limite_inf or x > limite_sup:
            atipicos.append(x)
        else:
            dentro.append(x)

    return {"q1": q1, "q2": q2, "q3": q3, "ric": ric,
            "lim_inf": limite_inf, "lim_sup": limite_sup,
            "bigote_inf": min(dentro + [q1]), "bigote_sup": max(dentro + [q3]),
            "atipicos": atipicos}


def ajuste_lineal(x, y):
    """ Recta y = b0 + b1*x por mínimos cuadrados:
        b1 = suma((x-mx)(y-my)) / suma((x-mx)^2)        b0 = my - b1*mx """
        
    mx = calcular_media(x)
    my = calcular_media(y)
    productos = []
    cuadrados = []
    for i in range(len(x)):
        productos.append((x[i] - mx) * (y[i] - my))
        cuadrados.append((x[i] - mx) ** 2)
    b1 = sum(productos) / sum(cuadrados)
    b0 = my - b1 * mx
    return [b0, b1]


def resolver_sistema(A, b):
    """Resuelve A * c = b con el método de Gauss-Jordan (con pivoteo parcial)."""
    n = len(b)
    M = []                                # matriz aumentada [A | b]
    for i in range(n):
        M.append(A[i][:] + [b[i]])

    for col in range(n):
        # Pivoteo: buscamos la fila con el elemento más grande en esta columna
        fila_max = col
        for fila in range(col + 1, n):
            if abs(M[fila][col]) > abs(M[fila_max][col]):
                fila_max = fila
        M[col], M[fila_max] = M[fila_max], M[col]

        # Dividimos la fila pivote para que el pivote valga 1
        pivote = M[col][col]
        for j in range(col, n + 1):
            M[col][j] = M[col][j] / pivote

        # Hacemos cero el resto de la columna
        for fila in range(n):
            if fila != col:
                factor = M[fila][col]
                for j in range(col, n + 1):
                    M[fila][j] = M[fila][j] - factor * M[col][j]

    return [M[i][n] for i in range(n)]


def ajuste_polinomial(x, y, grado):
    """ Polinomio y = c0 + c1*x + ... + cg*x^g por mínimos cuadrados. """
    
    n = grado + 1
    A = []
    b = []
    for i in range(n):
        fila = []
        for j in range(n):
            potencias = []
            for k in range(len(x)):
                potencias.append(x[k] ** (i + j))
            fila.append(sum(potencias))
        A.append(fila)
        productos = []
        for k in range(len(x)):
            productos.append((x[k] ** i) * y[k])
        b.append(sum(productos))
    return resolver_sistema(A, b)


def evaluar_polinomio(coef, x):
    """Evalúa c0 + c1*x + c2*x^2 + ... en un valor x."""
    terminos = []
    for k in range(len(coef)):
        terminos.append(coef[k] * x ** k)
    return sum(terminos)


def calcular_r2(y, y_ajustada):
    """R^2 = 1 - SC_residual / SC_total  (1 = la curva explica bien los datos)."""
    my = calcular_media(y)
    residuales = []
    totales = []
    for i in range(len(y)):
        residuales.append((y[i] - y_ajustada[i]) ** 2)
        totales.append((y[i] - my) ** 2)
    return 1 - sum(residuales) / sum(totales)


def distancia(p, q):
    """Distancia euclidiana entre dos puntos (x, y)."""
    return ((p[0] - q[0]) ** 2 + (p[1] - q[1]) ** 2) ** 0.5


def calcular_kmeans(puntos, centroides, max_iteraciones=100):
    """
    K-means:  1) asignar cada punto al centroide más cercano,
              2) mover cada centroide al promedio de sus puntos,
              3) repetir hasta que los centroides ya no cambien.
    Devuelve (etiquetas, centroides_finales, iteraciones). """
    
    k = len(centroides)
    etiquetas = []
    iteraciones = 0
    for iteracion in range(1, max_iteraciones + 1):
        iteraciones = iteracion

        etiquetas = []
        for p in puntos:
            mejor = 0
            for c in range(1, k):
                if distancia(p, centroides[c]) < distancia(p, centroides[mejor]):
                    mejor = c
            etiquetas.append(mejor)

        nuevos = []
        for c in range(k):
            xs = []
            ys = []
            for i in range(len(puntos)):
                if etiquetas[i] == c:
                    xs.append(puntos[i][0])
                    ys.append(puntos[i][1])
            if len(xs) > 0:
                nuevos.append((calcular_media(xs), calcular_media(ys)))
            else:
                nuevos.append(centroides[c])
                
        if nuevos == centroides:
            break
        centroides = nuevos

    return etiquetas, centroides, iteraciones


# 3) ENTRADA DE DATOS (archivo datos.txt o escritos por el usuario)
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

def titulo(texto):
    """Imprime un titulo con estilo."""
    print()
    print("=" * 40)
    print(" " + texto)
    print("=" * 40)


def guardar_y_mostrar(nombre):
    """Guarda la figura actual como PNG en la carpeta de diagramas y la muestra."""
    os.makedirs(CARPETA_DIAGRAMAS, exist_ok=True)
    plt.tight_layout()
    plt.savefig(CARPETA_DIAGRAMAS + "/" + nombre + ".png", dpi=150)
    plt.show()
    plt.close()


def leer_numeros(texto):
    """ Convierte un texto como '3 4.5, 7' en una lista de números.
    Devuelve None si alguna parte no es un número válido """
    
    numeros = []
    for pedazo in texto.replace(",", " ").split():
        try:
            valor = float(pedazo)
        except ValueError:
            return None
        if not abs(valor) < 1e15:         # también rechaza 'nan' e 'inf'
            return None
        if valor == int(valor):
            valor = int(valor)            # 3.0 se guarda como 3
        numeros.append(valor)
    return numeros


def leer_puntos(texto):
    """Convierte 'x y; x y; ...' en [(x, y), ...]. Devuelve None si hay algún error."""
    puntos = []
    for trozo in texto.split(";"):
        if trozo.strip() == "":
            continue
        numeros = leer_numeros(trozo)
        if numeros is None or len(numeros) != 2:
            return None
        puntos.append((numeros[0], numeros[1]))
    return puntos


def leer_datos():
    """ Lee el archivo datos.txt. Cada línea 'NOMBRE: valores' se guarda en DATOS."""
    
    ruta = os.path.join(os.path.dirname(os.path.abspath(__file__)), ARCHIVO_DATOS)
    try:
        with open(ruta, encoding="utf-8-sig", errors="replace") as archivo:
            lineas = archivo.readlines()
    except OSError:
        print(f"Aviso: no se pudo abrir '{ARCHIVO_DATOS}'. Solo podrás usar tus propios datos.")
        return

    for numero in range(len(lineas)):
        linea = lineas[numero].strip()
        if linea == "" or linea.startswith("#"):
            continue
        nombre, dos_puntos, texto = linea.partition(":")
        nombre = nombre.strip().upper()
        if nombre.startswith("PUNTOS") or nombre.startswith("CENTROIDES"):
            valores = leer_puntos(texto)        # pares x y separados por ;
        else:
            valores = leer_numeros(texto)       # lista de números
        if dos_puntos == "" or valores is None or len(valores) == 0:
            print(f"Aviso: la línea {numero + 1} de {ARCHIVO_DATOS} no es válida y se ignoró.")
        else:
            DATOS[nombre] = valores


def problema_lista(datos, minimo, longitud, distintos):
    """ Revisa una lista de números. Devuelve un texto que explica el problema,
        o None si la lista está bien. (Sirve para datos escritos y para datos del archivo.)
         minimo   : cantidad mínima de valores
         longitud : si se indica, exige exactamente esa cantidad
         distintos: cantidad mínima de valores diferentes (2 = no pueden ser todos iguales) """
    if datos is None:
        return f"no se encontraron en {ARCHIVO_DATOS}"
    if longitud is not None and len(datos) != longitud:
        return f"deben ser exactamente {longitud} valores"
    if len(datos) < minimo:
        return f"se necesitan al menos {minimo} valores"
    if len(set(datos)) < distintos:
        return f"se necesitan al menos {distintos} valores distintos"
    return None


def usar_precargados():
    """Devuelve True si se usan los datos de datos.txt y False si el usuario escribe los suyos."""
    print("\n¿Qué datos quieres usar?")
    print("  1. Datos precargados (archivo datos.txt)")
    print("  2. Ingresar mis propios datos")
    while True:
        respuesta = input("Elige 1 o 2: ").strip()
        if respuesta == "1":
            return True
        if respuesta == "2":
            return False
        print("  Opción no válida. Escribe 1 o 2.")


def cargar_precargados(nombres, minimo=2, distintos=1, misma_longitud=False):
    """ Devuelve las listas de DATOS con esos nombres, si existen y son válidas.
    Si alguna no sirve, avisa y devuelve None (entonces se piden al usuario). """
    listas = []
    for nombre in nombres:
        longitud = None
        if misma_longitud and len(listas) > 0:
            longitud = len(listas[0])         # todas deben medir lo mismo que la primera
        problema = problema_lista(DATOS.get(nombre), minimo, longitud, distintos)
        if problema is not None:
            print(f"  Los datos precargados {nombre} no sirven ({problema}). Escribe tus datos.")
            return None
        listas.append(DATOS[nombre])
    return listas


def pedir_lista(descripcion, ejemplo, minimo=2, longitud=None, distintos=1):
    """Pide una lista de números y repite la pregunta hasta que sea válida."""
    print(f"\nIngresa {descripcion}, separados por espacios o comas (punto para decimales).")
    print(f"Ejemplo: {ejemplo}")
    while True:
        datos = leer_numeros(input("> "))
        if datos is None:
            print("  Hay un valor que no es un número. Intenta de nuevo.")
            continue
        problema = problema_lista(datos, minimo, longitud, distintos)
        if problema is None:
            return datos
        print(f"  {problema.capitalize()}. Intenta de nuevo.")


def pedir_entero(mensaje, menor, mayor):
    """Pide un número entero entre 'menor' y 'mayor' (incluidos)."""
    while True:
        texto = input(mensaje).strip()
        if texto.isdecimal() and menor <= int(texto) <= mayor:
            return int(texto)
        print(f"  Escribe un número entero entre {menor} y {mayor}.")


def pedir_par(ejemplo_x, ejemplo_y, minimo=3, distintos=2):
    """Pide dos listas del mismo tamaño (x e y)."""
    x = pedir_lista("los valores de X", ejemplo_x, minimo, None, distintos)
    y = pedir_lista("los valores de Y (uno por cada valor de X)", ejemplo_y, minimo, len(x), distintos)
    return x, y


def pedir_puntos(minimo=3):
    """Pide puntos escritos como 'x y; x y; ...' y devuelve una lista de tuplas (x, y)."""
    print("\nIngresa los puntos como 'x y', separados por punto y coma.")
    print("Ejemplo: 1 2; 1.5 1.8; 8 8; 9 7.5")
    while True:
        puntos = leer_puntos(input("> "))
        if puntos is None:
            print("  Cada punto debe tener exactamente 2 números (x y). Intenta de nuevo.")
        elif len(puntos) < minimo:
            print(f"  Escribe al menos {minimo} puntos. Intenta de nuevo.")
        else:
            return puntos


def elegir_lista(nombre, descripcion, ejemplo, minimo=2, distintos=1):
    """Pregunta el origen de los datos y devuelve una lista (nombre = nombre en datos.txt)."""
    if usar_precargados():
        listas = cargar_precargados([nombre], minimo, distintos)
        if listas is not None:
            return listas[0]
    return pedir_lista(descripcion, ejemplo, minimo, None, distintos)


def elegir_par(nombre_x, nombre_y, ejemplo_x, ejemplo_y, minimo=3, distintos=2):
    """Pregunta el origen de los datos y devuelve dos listas (x, y) del mismo tamaño."""
    if usar_precargados():
        listas = cargar_precargados([nombre_x, nombre_y], minimo, distintos, True)
        if listas is not None:
            return listas[0], listas[1]
    return pedir_par(ejemplo_x, ejemplo_y, minimo, distintos)


# 4) FUNCIONES DEL MENÚ (una por concepto)
#    Cada una: elige datos -> calcula -> imprime -> grafica (si aplica)
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

def opcion_media():
    titulo("MEDIA ARITMÉTICA")
    datos = elegir_lista("CALIFICACIONES", "los datos", "78 85 92 67 85", 1)
    print(f"\nMedia = {calcular_media(datos):.2f}")


def opcion_mediana():
    titulo("MEDIANA")
    datos = elegir_lista("CALIFICACIONES", "los datos", "78 85 92 67 85", 1)
    print("\nDatos ordenados:", sorted(datos))
    print(f"Mediana = {calcular_mediana(datos):.2f}")


def opcion_moda():
    titulo("MODA")
    datos = elegir_lista("CALIFICACIONES", "los datos", "78 85 92 67 85 85", 1)
    modas, frecuencia = calcular_moda(datos)
    if len(modas) == 0:
        print("\nNo hay moda: ningún valor se repite.")
    else:
        print("\nModa:", modas, "(aparece", frecuencia, "veces)")


def opcion_varianza():
    titulo("VARIANZA")
    datos = elegir_lista("CALIFICACIONES", "los datos", "78 85 92 67 85")
    print(f"\nVarianza = {calcular_varianza(datos):.2f}")


def opcion_desviacion():
    titulo("DESVIACIÓN ESTÁNDAR")
    datos = elegir_lista("CALIFICACIONES", "los datos", "78 85 92 67 85")
    print(f"\nDesviación estándar = {calcular_desviacion(datos):.2f}")


def opcion_percentiles():
    titulo("PERCENTILES: CUARTILES Y DECILES")
    datos = elegir_lista("CALIFICACIONES", "los datos", "78 85 92 67 85")
    ordenados = sorted(datos)
    print("\nDatos ordenados:", ordenados)

    print("\nCuartiles (dividen los datos en 4 partes)")
    for k in range(1, 4):
        print(f"  Q{k} = P{25 * k} = {calcular_percentil(ordenados, 25 * k):.2f}")

    print("\nDeciles (dividen los datos en 10 partes)")
    for k in range(1, 10):
        print(f"  D{k} = P{10 * k} = {calcular_percentil(ordenados, 10 * k):.2f}")


def opcion_histograma():
    titulo("HISTOGRAMA")
    datos = elegir_lista("ESTATURAS", "los datos", "158 162 165 170 172 168 175 180", 2, 2)

    # Todo el cálculo está en calcular_histograma; plt.hist solo dibuja
    k, ancho, limites, frecuencias = calcular_histograma(datos)
    print(f"\nClases k = {k}, ancho de clase = {ancho:.2f}")
    print("\n  Intervalo           Frecuencia")
    for i in range(k):
        if i == k - 1:
            cierre = "]"                  # la última clase incluye el máximo
        else:
            cierre = ")"
        print(f"  [{limites[i]:6.2f}, {limites[i + 1]:6.2f}{cierre}   {frecuencias[i]:3d}")

    plt.figure(figsize=(7, 4))
    plt.hist(datos, bins=limites, color="#4C78A8", edgecolor="black")
    plt.title("Histograma")
    plt.xlabel("Valor")
    plt.ylabel("Frecuencia")
    guardar_y_mostrar("histograma")


def opcion_caja_bigote():
    titulo("GRÁFICO DE CAJA Y BIGOTE")
    listas = None
    if usar_precargados():
        listas = cargar_precargados(["TIEMPOS_A", "TIEMPOS_B"], 4)
    if listas is None:
        print("\nSe comparan dos grupos de datos.")
        listas = [pedir_lista("los datos del GRUPO A", "12 15 14 10 18 16 13", 4),
                  pedir_lista("los datos del GRUPO B", "20 22 25 19 24 27 23", 4)]
    nombres = ["Grupo A", "Grupo B"]

    # Los números los calcula calcular_resumen_caja
    print()
    for i in range(len(listas)):
        r = calcular_resumen_caja(listas[i])
        print(f"{nombres[i]}: Q1={r['q1']:.2f}  Mediana={r['q2']:.2f}  Q3={r['q3']:.2f}  "
              f"RIC={r['ric']:.2f}")
        print(f"   Límites [{r['lim_inf']:.2f}, {r['lim_sup']:.2f}]  "
              f"Bigotes [{r['bigote_inf']}, {r['bigote_sup']}]  "
              f"Atípicos: {r['atipicos']}")

    # plt.boxplot solo dibuja las cajas
    plt.figure(figsize=(6, 5))
    plt.boxplot(listas)
    plt.xticks([1, 2], nombres)
    plt.title("Caja y bigote")
    plt.grid(axis="y", alpha=0.3)
    guardar_y_mostrar("caja_bigote")


def opcion_covarianza():
    titulo("COVARIANZA")
    x, y = elegir_par("HORAS_ESTUDIO", "NOTA_FINAL", "2 4 5 1 6 8", "55 65 70 50 78 90", 2, 1)
    print(f"\nCovarianza(x, y) = {calcular_covarianza(x, y):.2f}")


def opcion_correlacion():
    titulo("CORRELACIÓN DE PEARSON")
    x, y = elegir_par("HORAS_ESTUDIO", "NOTA_FINAL", "2 4 5 1 6 8", "55 65 70 50 78 90")
    print(f"\nCorrelación r(x, y) = {calcular_correlacion(x, y):.3f}")


def opcion_matriz_correlacion():
    titulo("MATRIZ DE CORRELACIÓN")
    variables = None
    if usar_precargados():
        variables = cargar_precargados(["HORAS_ESTUDIO", "NOTA_FINAL", "HORAS_SUENO", "FALTAS"], 3, 2, True)
        nombres = ["Estudio", "Nota", "Sueño", "Faltas"]
    if variables is None:
        cantidad = pedir_entero("\n¿Cuántas variables quieres comparar? (2 a 6): ", 2, 6)
        nombres = []
        variables = []
        for i in range(cantidad):
            nombres.append(f"V{i + 1}")
            longitud = None                   # la primera fija el tamaño; las demás deben igualarlo
            if i > 0:
                longitud = len(variables[0])
            variables.append(pedir_lista(f"los valores de V{i + 1}", "8 7 6 5 7 6", 3, longitud, 2))

    matriz = calcular_matriz_correlacion(variables)
    n = len(nombres)

    print("\n          " + "".join(f"{nom:>9}" for nom in nombres))
    for i in range(n):
        print(f"{nombres[i]:<10}" + "".join(f"{matriz[i][j]:9.3f}" for j in range(n)))

    # Mapa de calor: cada celda se pinta según su valor de r
    plt.figure(figsize=(5.5, 4.5))
    plt.imshow(matriz, cmap="coolwarm", vmin=-1, vmax=1)
    plt.colorbar(label="Correlación r")
    plt.xticks(range(n), nombres)
    plt.yticks(range(n), nombres)
    for i in range(n):
        for j in range(n):
            plt.text(j, i, f"{matriz[i][j]:.2f}", ha="center", va="center")
    plt.title("Matriz de correlación")
    guardar_y_mostrar("matriz_correlacion")


def opcion_graficos_xy():
    titulo("GRÁFICOS XY")
    print("\nSe dibujan dos gráficos con los mismos datos: dispersión (puntos) y línea.")
    print("Para que la línea se vea bien, los valores de X deben ir de menor a mayor.")
    x, y = elegir_par("MESES", "TEMPERATURA", "1 2 3 4 5 6", "2.5 3.1 4.8 6.2 7.9 9.4", 2, 1)

    plt.figure(figsize=(10, 4))

    plt.subplot(1, 2, 1)                  # gráfico 1: solo puntos
    plt.scatter(x, y, color="#4C78A8")
    plt.title("Dispersión")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(alpha=0.3)

    plt.subplot(1, 2, 2)                  # gráfico 2: línea con marcadores
    plt.plot(x, y, marker="o", color="#E45756")
    plt.title("Línea")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(alpha=0.3)
    guardar_y_mostrar("graficos_xy")


def opcion_ajuste_curvas():
    titulo("AJUSTE DE CURVAS (MÍNIMOS CUADRADOS)")
    print("\nSe compara una recta con una parábola (polinomio de grado 2).")
    print("Se necesitan al menos 3 valores distintos en X y en Y.")
    x, y = elegir_par("X_AJUSTE", "Y_AJUSTE", "1 2 3 4 5 6 7 8",
                      "2.3 4.1 7.0 11.8 18.5 26.2 35.6 45.3", 3, 3)

    recta = ajuste_lineal(x, y)
    parabola = ajuste_polinomial(x, y, 2)
    y_recta = [evaluar_polinomio(recta, xi) for xi in x]
    y_parabola = [evaluar_polinomio(parabola, xi) for xi in x]

    print(f"\nRecta    : b0 = {recta[0]:.3f}, b1 = {recta[1]:.3f}"
          f"   R2 = {calcular_r2(y, y_recta):.4f}")
    print(f"Parábola : c0 = {parabola[0]:.3f}, c1 = {parabola[1]:.3f}, c2 = {parabola[2]:.3f}"
          f"   R2 = {calcular_r2(y, y_parabola):.4f}")
    print("-> El modelo con R2 más cercano a 1 explica mejor los datos.")

    xs = []
    for i in range(100):
        xs.append(min(x) + (max(x) - min(x)) * i / 99)
    plt.figure(figsize=(7, 4.5))
    plt.scatter(x, y, color="black", label="Datos", zorder=3)
    plt.plot(xs, [evaluar_polinomio(recta, v) for v in xs], "--", color="#4C78A8", label="Recta")
    plt.plot(xs, [evaluar_polinomio(parabola, v) for v in xs], color="#E45756", label="Parábola")
    plt.title("Ajuste de curvas")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.legend()
    plt.grid(alpha=0.3)
    guardar_y_mostrar("ajuste_curvas")


def opcion_clusters():
    titulo("ANÁLISIS DE CLUSTERS (K-MEANS)")
    puntos = None
    if usar_precargados():
        puntos = DATOS.get("PUNTOS_CLUSTER")
        centroides_ini = DATOS.get("CENTROIDES_INICIALES")
        # Se necesitan al menos 3 puntos y entre 2 y 6 centroides (no más que puntos)
        if (puntos is None or centroides_ini is None or len(puntos) < 3
                or not 2 <= len(centroides_ini) <= min(6, len(puntos))):
            print("  Los datos precargados de clusters no existen o no son válidos. Escribe tus datos.")
            puntos = None
    if puntos is None:
        puntos = pedir_puntos(3)
        tope = min(6, len(puntos))
        k = pedir_entero(f"\n¿Cuántos grupos (k) quieres? (2 a {tope}): ", 2, tope)
        centroides_ini = []               # k puntos repartidos a lo largo de la lista
        for i in range(k):
            centroides_ini.append(puntos[i * len(puntos) // k])

    etiquetas, centroides, iteraciones = calcular_kmeans(puntos, centroides_ini)
    print("\nCentroides iniciales:", centroides_ini)
    print(f"Convergió en {iteraciones} iteraciones")
    for c in range(len(centroides)):
        print(f"  Grupo {c + 1}: {etiquetas.count(c)} puntos, centroide = "
              f"({centroides[c][0]:.2f}, {centroides[c][1]:.2f})")

    colores = ["#4C78A8", "#E45756", "#54A24B", "#B279A2", "#F58518", "#72B7B2"]
    plt.figure(figsize=(10, 4.5))

    plt.subplot(1, 2, 1)                  # antes: datos sin agrupar
    plt.scatter([p[0] for p in puntos], [p[1] for p in puntos], color="gray")
    plt.scatter([c[0] for c in centroides_ini], [c[1] for c in centroides_ini],
                color="black", marker="X", s=120, label="Centroides iniciales")
    plt.title("Antes: datos sin agrupar")
    plt.legend()
    plt.grid(alpha=0.3)

    plt.subplot(1, 2, 2)                  # después: cada grupo con su color
    for c in range(len(centroides)):
        px = [puntos[i][0] for i in range(len(puntos)) if etiquetas[i] == c]
        py = [puntos[i][1] for i in range(len(puntos)) if etiquetas[i] == c]
        plt.scatter(px, py, color=colores[c], label=f"Grupo {c + 1}")
    plt.scatter([c[0] for c in centroides], [c[1] for c in centroides],
                color="black", marker="X", s=120, label="Centroides finales")
    plt.title("Después: K-means")
    plt.legend()
    plt.grid(alpha=0.3)
    guardar_y_mostrar("clusters")


def opcion_ver_codigo():
    titulo("VER EL CÓDIGO")
    funciones = {
        1: [calcular_media, opcion_media],
        2: [calcular_mediana, opcion_mediana],
        3: [calcular_moda, opcion_moda],
        4: [calcular_varianza, opcion_varianza],
        5: [calcular_desviacion, opcion_desviacion],
        6: [calcular_percentil, opcion_percentiles],
        7: [calcular_histograma, opcion_histograma],
        8: [calcular_resumen_caja, opcion_caja_bigote],
        9: [calcular_covarianza, opcion_covarianza],
        10: [calcular_correlacion, opcion_correlacion],
        11: [calcular_matriz_correlacion, opcion_matriz_correlacion],
        12: [opcion_graficos_xy],
        13: [ajuste_lineal, ajuste_polinomial, resolver_sistema, evaluar_polinomio,
             calcular_r2, opcion_ajuste_curvas],
        14: [distancia, calcular_kmeans, opcion_clusters],
    }
    numero = pedir_entero("\nNúmero del concepto (1 a 14, como en el menú; 0 para volver): ", 0, 14)
    if numero == 0:
        return
    for funcion in funciones[numero]:
        print("\n" + "-" * 60)
        print(inspect.getsource(funcion))      # imprime el texto del código de la función


# 5) MENÚ PRINCIPAL (match/case funciona como un "switch")
# - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - - -

def mostrar_menu():
    print()
    print("-" * 55)
    print("           ESTADÍSTICA DESCRIPTIVA - MENÚ ")
    print("-" * 55)
    print("  1. Media                     8. Caja y bigote")
    print("  2. Mediana                   9. Covarianza")
    print("  3. Moda                     10. Correlación")
    print("  4. Varianza                 11. Matriz de correlación")
    print("  5. Desviación estándar      12. Gráficos XY")
    print("  6. Percentiles              13. Ajuste de curvas")
    print("  7. Histograma               14. Análisis de clusters")
    print("                              15. Ver el código")
    print("  0. Salir")


def main():
    leer_datos()                          # carga los datos precargados de datos.txt
    while True:                           # el menú se repite hasta elegir 0
        mostrar_menu()
        eleccion = input("\nElige una opción: ").strip()

        match eleccion: 
            case "1":
                opcion_media()
            case "2":
                opcion_mediana()
            case "3":
                opcion_moda()
            case "4":
                opcion_varianza()
            case "5":
                opcion_desviacion()
            case "6":
                opcion_percentiles()
            case "7":
                opcion_histograma()
            case "8":
                opcion_caja_bigote()
            case "9":
                opcion_covarianza()
            case "10":
                opcion_correlacion()
            case "11":
                opcion_matriz_correlacion()
            case "12":
                opcion_graficos_xy()
            case "13":
                opcion_ajuste_curvas()
            case "14":
                opcion_clusters()
            case "15":
                opcion_ver_codigo()
            case "0":
                print("¡Hasta luego!")
                break
            case _: 
                print("Opción no válida, intenta de nuevo.")


if __name__ == "__main__":
    main()
