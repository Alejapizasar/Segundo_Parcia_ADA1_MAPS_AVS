# Árboles: Taller práctico (HackerRank)

Segundo Examen Parcial 

Curso: Fundamentos de Análisis y Diseño de Algoritmos

## Integrantes

| Nombre | Código |
|---|---|
| Alejandro Valencia Sandoval | 2515411-2724 |
| Maria Alejandra Pizarro Sarria | 2519474-2724 |

Este repositorio tiene la solución en **Python 3** de dos ejercicios de
HackerRank del tema Árboles, con instrucciones para ejecutarlos, evidencia y
cálculo de complejidad.

| # | Ejercicio | Carpeta | Técnica |
|---|-----------|---------|---------|
| 1 | [Tree: Postorder Traversal](https://www.hackerrank.com/challenges/tree-postorder-traversal/problem) | `postorder/` | Recursión |
| 2 | [Tree: Huffman Decoding](https://www.hackerrank.com/challenges/tree-huffman-decoding/problem?isFullScreen=true) | `huffman/` | Recorrido del árbol de Huffman |

## Requisitos

- Python 3 (no necesita librerías extra).
- Para comprobarlo, en la terminal:

```
python --version
```

Si `python` no se reconoce, prueba con `py --version` (Windows) o
`python3 --version` (Linux o Mac) y usa ese mismo nombre en los comandos.

## Cómo abrir la terminal

En VS Code: clic derecho sobre la carpeta del ejercicio y **Abrir en terminal
integrada**. Con `ls` (o `dir` en CMD) debes ver los archivos del ejercicio.

---

# Ejercicio 1: Tree: Postorder Traversal

## Qué hace

Recibe los valores que se insertan, en ese orden, en un árbol binario de
búsqueda, y los imprime en **postorden**: primero el subárbol izquierdo, luego
el derecho y al final la raíz. La salida va en una sola línea, separada por
espacios.

## Formato de la entrada

- Primera línea: la cantidad de nodos.
- Segunda línea: los valores, separados por espacios, en el orden en que se
  insertan.

Ejemplo:

```
6
1 2 5 3 6 4
```

## Cómo se hace a mano

El árbol que resulta de insertar 1, 2, 5, 3, 6, 4 es:

```
  1
   \
    2
     \
      5
     / \
    3   6
     \
      4
```

Regla: en cada nodo se visita **izquierda, derecha, raíz**.

1. Del 1: no tiene hijo izquierdo, se va a la derecha (2).
2. Del 2: no tiene hijo izquierdo, se va a la derecha (5).
3. Del 5: se va primero a la izquierda (3).
4. Del 3: no tiene izquierdo, su derecho es el 4. El 4 no tiene hijos, se
   imprime **4**. Luego se imprime **3**.
5. De vuelta en el 5, se va a la derecha: el 6 no tiene hijos, se imprime
   **6**. Luego se imprime **5**.
6. De vuelta en el 2, ya terminó izquierda y derecha, se imprime **2**.
   Luego se imprime **1**.

Resultado: `4 3 6 5 2 1`. La raíz siempre sale al final.

## Ejecutarlo escribiendo los datos a mano

1. Entra a la carpeta del ejercicio:

```
cd postorder
```

2. Ejecuta el programa:

```
python postorder.py
```

3. El programa se queda esperando. Escribe la cantidad de nodos y pulsa Enter.
   Luego escribe los valores y pulsa Enter.

```
python postorder.py
6
1 2 5 3 6 4
4 3 6 5 2 1
```

Las dos primeras líneas después del comando son lo que escribes; la última es
la respuesta del programa.

## Ejecutarlo con el archivo `entrada.txt`

El archivo `entrada.txt` ya trae el ejemplo (las mismas dos líneas de arriba).
Para usarlo:

Windows (PowerShell):

```
cd postorder
Get-Content entrada.txt | python postorder.py
```

Windows (CMD), Linux o Mac:

```
cd postorder
python postorder.py < entrada.txt
```

Para probar otros datos, abre `entrada.txt`, cambia las dos líneas (la cantidad
de nodos y los valores) y vuelve a ejecutar el mismo comando.

## Salida esperada

```
4 3 6 5 2 1
```

La salida no termina con salto de línea, así que es normal que el siguiente
prompt de la terminal aparezca pegado a ella.

## Más pruebas

| Primera línea | Segunda línea | Salida | Qué prueba |
|---|---|---|---|
| `1` | `7` | `7` | un solo nodo |
| `5` | `1 2 3 4 5` | `5 4 3 2 1` | árbol torcido |
| `7` | `4 2 6 1 3 5 7` | `1 3 2 5 7 6 4` | árbol balanceado |

## Usarlo en HackerRank

En el editor se pega **solo la función `postOrder`**. La clase `Node`, la
clase `BinarySearchTree` y la parte final (que lee los datos y llama a la
función) ya vienen en la plantilla. En este repositorio se incluyen completas
para poder probarlo en el computador.

En el editor, el valor del nodo se llama `info`, así que se usa `root.info`.

## Complejidad

- Tiempo: Θ(n). Cada nodo se visita una vez, y un árbol con n nodos tiene
  n + 1 hijos vacíos, cada uno con una llamada que sale de inmediato: 2n + 1
  llamadas de costo constante. Con la recurrencia T(0) = d y
  T(n) = T(k) + T(n - k - 1) + c se demuestra por inducción que
  T(n) = (c + d)n + d.
- Espacio: O(h), con h la altura del árbol (pila de recursión). En el peor
  caso, con un árbol torcido, es O(n); con uno balanceado, O(log n).

---

# Ejercicio 2: Tree: Huffman Decoding

## Qué hace

La codificación de Huffman reemplaza cada letra por un código de ceros y unos:
las letras que más se repiten reciben códigos más cortos. El programa:

1. Lee un texto y cuenta cuántas veces aparece cada letra.
2. Construye el árbol de Huffman: une una y otra vez los dos nodos de menor
   frecuencia hasta que queda uno solo (la raíz).
3. Obtiene el código de cada letra recorriendo el árbol (izquierda = 0,
   derecha = 1).
4. Convierte el texto a una cadena de ceros y unos.
5. Llama a `decodeHuff(root, s)`, que es la función del ejercicio. Esta
   decodifica la cadena y debe imprimir el texto original.

La salida debe ser igual al texto que escribiste.

## Ejemplo: `ABRACADABRA`

Frecuencias: A = 5, B = 2, R = 2, C = 1, D = 1.

Códigos que genera el programa:

| Letra | Frecuencia | Código |
|---|---|---|
| A | 5 | `0` |
| R | 2 | `10` |
| B | 2 | `111` |
| C | 1 | `1100` |
| D | 1 | `1101` |

El texto codificado queda en 23 bits (en ASCII serían 11 letras × 8 = 88 bits):

```
01111001100011010111100
```

## Cómo decodifica `decodeHuff` (a mano)

Se empieza en la raíz y se lee la cadena bit por bit:

- Un `0` baja al hijo izquierdo y un `1` baja al hijo derecho.
- Si el nodo al que se llega es una hoja (no tiene hijos), se escribe su letra
  y se vuelve a la raíz.

Con `0 111 10 0 1100 0 1101 0 111 10 0`:

| Bits leídos | Letra |
|---|---|
| `0` | A |
| `111` | B |
| `10` | R |
| `0` | A |
| `1100` | C |
| `0` | A |
| `1101` | D |
| `0` | A |
| `111` | B |
| `10` | R |
| `0` | A |

Resultado: `ABRACADABRA`. Como ningún código es el comienzo de otro, siempre se
sabe cuándo termina una letra.

## Ejecutarlo escribiendo el texto a mano

```
cd huffman
python huffman_decoding.py
```

El programa espera un texto. Escríbelo y pulsa Enter:

```
python huffman_decoding.py
ABRACADABRA
ABRACADABRA
```

La primera línea es lo que escribes y la segunda es lo que imprime el programa.

## Ejecutarlo con el archivo `entrada.txt`

El archivo `entrada.txt` trae `ABRACADABRA`.

Windows (PowerShell):

```
cd huffman
Get-Content entrada.txt | python huffman_decoding.py
```

Windows (CMD), Linux o Mac:

```
cd huffman
python huffman_decoding.py < entrada.txt
```

Para probar otro texto, cambia la línea de `entrada.txt` y vuelve a ejecutar.

## Salida esperada

```
ABRACADABRA
```

## Usarlo en HackerRank

Solo se pega la función `decodeHuff` en la zona editable. El resto del
archivo (clase `Node`, `huffman_hidden`, `dfs_hidden` y el bloque principal) es
el código que HackerRank ya trae bloqueado; aquí se incluye para poder probarlo
en el computador.

## Complejidad (Revisar Informe_SegundoParcialPractico_ADA_MAPS_AVS.pdf)

- `decodeHuff`: Θ(m) en tiempo, con m la longitud de la cadena de ceros y
  unos. Cada bit hace un solo paso por el árbol. Espacio O(n) para el texto
  resultante, con n el número de letras.
- Construcción del árbol: O(k log k), con k letras distintas, porque se hacen
  k − 1 uniones y cada una usa la cola de prioridad.

## Limitación (Revisar Informe_SegundoParcialPractico_ADA_MAPS_AVS.pdf)

Con un texto de una sola letra repetida (por ejemplo `AAAA`) el programa da
error, porque la raíz es una hoja y `decodeHuff` intenta bajar a un hijo que no
existe. Los casos de prueba de HackerRank normalmente no lo incluyen.

---

# Evidencia

Todos los casos de prueba aprobados en HackerRank.

Postorder:

![Evidencia postorder](evidencia_postorder.png)

Huffman:

![Evidencia huffman](evidencia_huffman.png)

# Videos

[(enlace del video)](https://youtu.be/-4cbonrVO-0)
[(enlace del video)](https://youtu.be/pifJcxdSKs4)


# Problemas comunes

- **`python` no se reconoce:** usa `py` (Windows) o `python3`, o reinstala
  Python marcando *Add Python to PATH*.
- **No encuentra el archivo (`can't open file` o `Cannot find path`):** no
  estás en la carpeta del ejercicio. Revisa con `ls` y entra con `cd`.
- **`IndentationError`:** la sangría (espacios al inicio de las líneas) se
  dañó al copiar. Debe quedar igual al archivo original.
- **`EOFError`:** el programa pidió datos y no los recibió. Escríbelos cuando
  los pida o usa el archivo `entrada.txt`.