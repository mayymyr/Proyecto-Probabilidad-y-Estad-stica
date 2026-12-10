**Estadística descriptiva con menú (Python)** 
Programa de consola con un menú en el que cada concepto de la estadística descriptiva está programado en su propia función, aplicando la definición paso a paso. 
**Archivos** 
  
|  |  | 
| - | - | 
| **Archivo** |  **Qué es** | 
| `proyecto_estadistica.py` |  El programa | 
| `datos.txt` |  Datos precargados que lee el programa (debe estar en la misma carpeta que el `.py`) | 
| `reporte_estadistica.docx` |  Reporte del proyecto | 
| `diagramas/` |  Carpeta donde el programa guarda las gráficas (se crea sola al graficar) | 
  
  
**Requisitos** 
- **Python 3.10 o superior** (el menú usa `match/case`). Revisa tu versión con `python --version`. 
- **matplotlib**: `pip install matplotlib` 
**Cómo ejecutarlo** 
1. Deja `proyecto_estadistica.py` y `datos.txt` en la misma carpeta. 
2. Abre una terminal en esa carpeta y ejecuta: 
```  
python proyecto_estadistica.py  
   
```  
**Menú**  
  
|  |  |  |  |  
| - | - | - | - |  
| **#** |  **Opción** |  **#** |  **Opción** |  
| 1 |  Media |  8 |  Caja y bigote |  
| 2 |  Mediana |  9 |  Covarianza |  
| 3 |  Moda |  10 |  Correlación |  
| 4 |  Varianza |  11 |  Matriz de correlación |  
| 5 |  Desviación estándar |  12 |  Gráficos XY |  
| 6 |  Percentiles (cuartiles y deciles) |  13 |  Ajuste de curvas |  
| 7 |  Histograma |  14 |  Análisis de clusters (K-means) |  
| 0 |  Salir |  15 |  Ver el código |  
  
   
Al entrar a una opción (1 a 14), el programa pregunta:  
1. **Datos precargados**: usa los datos de `datos.txt`.  
2. **Ingresar mis propios datos**: tú escribes los valores. El programa muestra el formato y un ejemplo, y si algo está mal escrito, vuelve a preguntar.  
La **opción 15** muestra en pantalla el código de las funciones del concepto que elijas (1 a 14; 0 para volver).  
**Cómo escribir tus propios datos**  
  
|  |  |  |  
| - | - | - |  
| **Opción** |  **Qué se escribe** |  **Ejemplo** |  
| 1 a 7 |  Una lista de números |  `78 85 92 67 85` |  
| 8 |  Dos grupos de datos (mínimo 4 valores cada uno) |  `12 15 14 10 18 16 13` |  
| 9, 10, 12 |  Listas X e Y del mismo tamaño |  `2 4 5 1 6 8` y `55 65 70 50 78 90` |  
| 11 |  Cuántas variables (2 a 6) y la lista de cada una |  `8 7 6 5 7 6` |  
| 13 |  Listas X e Y con al menos 3 valores distintos |  `1 2 3 4 5 6` y `2.3 4.1 7.0 11.8 18.5 26.2` |  
| 14 |  Puntos separados por `;` y el número de grupos k |  `1 2; 1.5 1.8; 8 8; 9 7.5` |  
  
   
Reglas: los números van separados por espacios o comas, y el decimal es **punto** (`3.5`, no `3,5`). En el gráfico de línea (opción 12), escribe X de menor a mayor.  
**Formato de** `datos.txt`  
```  
# Los comentarios empiezan con #                                                                      CALIFICACIONES: 78 85 92 67 85 74 90  
 PUNTOS_CLUSTER: 1.5 2.0; 7.5 8.2; 7.9 2.1  
   
```  
- Una línea por dato, con el formato `NOMBRE: valores`.  
- Puedes cambiar los **valores**, pero no los **nombres** (el programa los busca): `CALIFICACIONES`, `ESTATURAS`, `TIEMPOS_A`, `TIEMPOS_B`, `HORAS_ESTUDIO`, `NOTA_FINAL`, `HORAS_SUENO`, `FALTAS`, `MESES`, `TEMPERATURA`, `X_AJUSTE`, `Y_AJUSTE`, `PUNTOS_CLUSTER`, `CENTROIDES_INICIALES`.  
- Si el archivo no existe o un dato es inválido, el programa avisa y te pide que escribas los datos; no se cierra.  
**Estructura del código**  
1. **Datos precargados**: se leen de `datos.txt`.  
2. **Funciones de cálculo**: una por definición (`calcular_media`, `calcular_varianza`...).  
3. **Entrada de datos**: leer el archivo, pedir y validar los datos del usuario.  
4. **Funciones del menú**: `opcion_media`, ... Cada una elige los datos, calcula, imprime y grafica.  
5. **`main()`**: ciclo `while` con un `match/case` (como un switch) que llama a la función elegida.  
**Problemas comunes**  
  
|  |  |  
| - | - |  
| **Mensaje o síntoma** |  **Solución** |  
| `SyntaxError` en la línea de `match` |  Tu Python es anterior a 3.10: actualízalo |  
| `No module named 'matplotlib'` |  `pip install matplotlib` |  
| `Aviso: no se pudo abrir 'datos.txt'` |  Pon `datos.txt` en la misma carpeta que el `.py` |  
| `Aviso: la línea N de datos.txt no es válida` |  Revisa esa línea: debe ser `NOMBRE: valores`, sin texto extra |  
  
   
