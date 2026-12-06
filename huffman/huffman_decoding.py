import queue as Queue

# contador global para numerar los nodos (sirve de desempate)
cntr = 0


# nodo del árbol de Huffman
class Node:
    def __init__(self, freq, data):
        self.freq = freq      # frecuencia de la letra (o suma de los hijos)
        self.data = data      # letra; '\0' si es nodo interno
        self.left = None      # hijo izquierdo
        self.right = None     # hijo derecho
        global cntr
        self._count = cntr    # orden de creación
        cntr = cntr + 1

    # compara nodos: primero por frecuencia, luego por orden de creación
    def __lt__(self, other):
        if self.freq != other.freq:
            return self.freq < other.freq
        return self._count < other._count


# construye el árbol con cola de prioridad y devuelve la raíz
def huffman_hidden():
    q = Queue.PriorityQueue()

    # un nodo por cada letra distinta
    for key in freq:
        q.put((freq[key], key, Node(freq[key], key)))

    # une los dos menores hasta que quede uno solo
    while q.qsize() != 1:
        a = q.get()
        b = q.get()
        obj = Node(a[0] + b[0], '\0')   # nodo padre sin letra
        obj.left = a[2]
        obj.right = b[2]
        q.put((obj.freq, obj.data, obj))

    root = q.get()
    root = root[2]   # saca el nodo de la tupla
    return root


# recorre el árbol y guarda el código binario de cada letra
def dfs_hidden(obj, already):
    if obj is None:
        return
    elif obj.data != '\0':
        code_hidden[obj.data] = already   # hoja: guarda su código

    dfs_hidden(obj.right, already + "1")
    dfs_hidden(obj.left, already + "0")


# se encarga de decodificar el texto binario usando el árbol
def decodeHuff(root, s):
    actual = root       # nodo donde estamos parados
    resultado = ""      # letras decodificadas

    for caracter in s:
        # 0 = izquierda, 1 = derecha
        if caracter == '0':
            actual = actual.left
        else:
            actual = actual.right

        # hoja: no tiene hijos, hay letra
        if actual.left is None and actual.right is None:
            resultado += actual.data
            actual = root   # vuelve a la raíz

    print(resultado)


# lee el texto original
ip = input()
freq = {}   # letra -> frecuencia

cntr = 0

# cuenta la frecuencia de cada letra
for ch in ip:
    if freq.get(ch) is None:
        freq[ch] = 1
    else:
        freq[ch] += 1

root = huffman_hidden()   # raíz del árbol

code_hidden = {}   # letra -> código binario

dfs_hidden(root, "")

# caso de una sola letra distinta
if len(code_hidden) == 1:
    for key in code_hidden:
        code_hidden[key] = "0"

# texto original convertido a binario
toBeDecoded = ""

for ch in ip:
    toBeDecoded += code_hidden[ch]

decodeHuff(root, toBeDecoded)
