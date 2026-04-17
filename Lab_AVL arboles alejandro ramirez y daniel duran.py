import sys 

#aqui se crea la clase nodo, almacenando el valor, los hijos y su altura
class Node:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1 

#función para obtener la altura de un nodo
def getHeight(node):
    if not node:
        return 0
    return node.height

#función para obtener el balance de un nodo
def getBalance(node):
    if not node:
        return 0
    return getHeight(node.left) - getHeight(node.right)

#función para actualizar la altura de un nodo
def updateHeight(node):
    if node:
        node.height = 1 + max(getHeight(node.left), getHeight(node.right))

#función para rotar a la derecha
def rotate_right(y):
    x = y.left
    T2 = x.right

    x.right = y
    y.left = T2

    updateHeight(y)
    updateHeight(x)

    return x

#función para rotar a la izquierda
def rotate_left(x):
    y = x.right
    T2 = y.left

    y.left = x
    x.right = T2

    updateHeight(x)
    updateHeight(y)

    return y

#clase para el árbol AVL
class AVLTree:
    def __init__(self):
        self.root = None

    #función para insertar un valor en el árbol, que incluye en si misma la llamada recursiva
    def insert(self, value):
        self.root = self._insert_recursive(self.root, value)

    #función recursiva para insertar un valor en el árbol
    def _insert_recursive(self, node, value):
        if not node:
            return Node(value)

        if value < node.value:
            node.left = self._insert_recursive(node.left, value)
        elif value > node.value:
            node.right = self._insert_recursive(node.right, value)
        else:
            return node 
        
        updateHeight(node)
        
        balance = getBalance(node)

        if balance > 1 and getBalance(node.left) >= 0:
            return rotate_right(node)                  # se arregló: se añadió return
        elif balance > 1 and getBalance(node.left) < 0:
            node.left = rotate_left(node.left)
            return rotate_right(node)                  # se arregló: se añadió return
        elif balance < -1 and getBalance(node.right) <= 0:
            return rotate_left(node)                   # se arregló: se añadió return
        elif balance < -1 and getBalance(node.right) > 0:
            node.right = rotate_right(node.right)
            return rotate_left(node)                   # se arregló: se añadió return
        
        return node 

    # ── Eliminación ───────────────────────────────────────────────────
    #función para eliminar un valor del árbol
    def delete(self, value):
        self.root = self._delete_recursive(self.root, value)

    #función recursiva para eliminar un valor del árbol
    def _delete_recursive(self, node, value):
        if not node:
            return node

        if value < node.value:
            node.left = self._delete_recursive(node.left, value)
        elif value > node.value:
            node.right = self._delete_recursive(node.right, value)
        else:
            if not node.left:
                return node.right
            elif not node.right:
                return node.left

            # Nodo con dos hijos: sucesor in-order (mínimo del subárbol derecho)
            successor = self._get_min_node(node.right)
            node.value = successor.value
            node.right = self._delete_recursive(node.right, successor.value)

        updateHeight(node)

        balance = getBalance(node)

        if balance > 1 and getBalance(node.left) >= 0:
            return rotate_right(node)
        elif balance > 1 and getBalance(node.left) < 0:
            node.left = rotate_left(node.left)
            return rotate_right(node)
        elif balance < -1 and getBalance(node.right) <= 0:
            return rotate_left(node)
        elif balance < -1 and getBalance(node.right) > 0:
            node.right = rotate_right(node.right)
            return rotate_left(node)

        return node

    #función para obtener el nodo mínimo del subárbol derecho
    def _get_min_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    # ── Recorrido In-Order ────────────────────────────────────────────
    #función para obtener el recorrido in-order del árbol
    def inorder(self):
        result = []
        self._inorder_recursive(self.root, result)
        return result

    #función recursiva para obtener el recorrido in-order del árbol
    def _inorder_recursive(self, node, result):
        if node:
            self._inorder_recursive(node.left, result)
            result.append(node.value)
            self._inorder_recursive(node.right, result)

    # ── Visualización ─────────────────────────────────────────────────
    #función para visualizar el árbol
    def visualize(self):
        print("\n── Estructura del árbol AVL ──")
        if not self.root:
            print("  (árbol vacío)")
        else:
            self._visualize_recursive(self.root, "", False)
        print()

    #función recursiva para visualizar el árbol
    def _visualize_recursive(self, node, prefix, is_left):
        if node is None:
            return
        self._visualize_recursive(
            node.right,
            prefix + ("│   " if is_left else "    "),
            False
        )
        connector = "└── " if is_left else "┌── "
        print(f"{prefix}{connector}[{node.value}] h={node.height} b={getBalance(node)}")
        self._visualize_recursive(
            node.left,
            prefix + ("    " if is_left else "│   "),
            True
        )


avl = AVLTree()
def mostrar_menu():
    print("MENU")
    print("1. Insertar")
    print("2. Eliminar")
    print("3. mostrar árbol")
    print("4. mostrar recorrido in-orden")
    print("5. Salir")


while True:
    mostrar_menu()
    try:
        opcion = int(input("Opcion: "))
    except ValueError:
        print("Ingresa un número válido")
        continue
    if opcion == 1:
        try:
            val = int(input("Valor a insertar: "))
            avl.insert(val)
        except ValueError:
            print("Ingresa un número válido")
    elif opcion == 2:
        try:
            val = int(input("Valor a eliminar: "))
            avl.delete(val)
        except ValueError:
            print("Ingresa un número válido")
    elif opcion == 3:
        avl.visualize()
    elif opcion == 4:
        print("Recorrido in-order:", avl.inorder())
    elif opcion == 5:
        break
    else:
        print("Opcion invalida")


