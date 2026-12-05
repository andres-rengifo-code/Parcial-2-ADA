"""
Recorrido en orden (inorder) de un árbol binario de búsqueda.

Uso:
    python3 recorrido_arbol.py            -> ejecuta las pruebas internas
    python3 recorrido_arbol.py --entrada  -> lee la entrada en formato HackerRank
                                             (n en la primera línea y los n valores
                                             en la segunda) e imprime el recorrido
"""

import io
import random
import sys
from contextlib import redirect_stdout


class Node:
    def __init__(self, info):
        self.info = info
        self.left = None
        self.right = None
        self.level = None

    def __str__(self):
        return str(self.info)


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def create(self, val):
        if self.root is None:
            self.root = Node(val)
        else:
            current = self.root

            while True:
                if val < current.info:
                    if current.left:
                        current = current.left
                    else:
                        current.left = Node(val)
                        break
                elif val > current.info:
                    if current.right:
                        current = current.right
                    else:
                        current.right = Node(val)
                        break
                else:
                    # Valor repetido: se ignora
                    break


# Complejidad de tiempo: O(n)
def inOrder(root):
    """Imprime el recorrido en orden: izquierda -> raíz -> derecha."""
    if root is None:
        return
    inOrder(root.left)
    print(root.info, end=" ")
    inOrder(root.right)


# ---------------------------------------------------------------------------
# Pruebas internas
# ---------------------------------------------------------------------------

def construir_arbol(valores):
    arbol = BinarySearchTree()
    for v in valores:
        arbol.create(v)
    return arbol


def capturar_recorrido(arbol):
    """Ejecuta inOrder y devuelve lo que imprimió, sin espacios sobrantes."""
    salida = io.StringIO()
    with redirect_stdout(salida):
        inOrder(arbol.root)
    return salida.getvalue().strip()


def ejecutar_pruebas():
    random.seed(7)
    aleatorios = random.sample(range(1, 1000), 50)

    casos = [
        ("Ejemplo del enunciado", [1, 2, 5, 3, 6, 4], "1 2 3 4 5 6"),
        ("Árbol vacío", [], ""),
        ("Un solo nodo", [10], "10"),
        ("Árbol balanceado", [4, 2, 6, 1, 3, 5, 7], "1 2 3 4 5 6 7"),
        ("Degenerado a la izquierda", [5, 4, 3, 2, 1], "1 2 3 4 5"),
        ("Degenerado a la derecha", [1, 2, 3, 4, 5], "1 2 3 4 5"),
        ("Valores repetidos (se ignoran)", [3, 1, 3, 2, 1], "1 2 3"),
        ("Valores negativos", [0, -5, 5, -10, 10], "-10 -5 0 5 10"),
        (
            "50 valores aleatorios",
            aleatorios,
            " ".join(map(str, sorted(aleatorios))),
        ),
    ]

    aprobadas = 0
    for nombre, valores, esperado in casos:
        obtenido = capturar_recorrido(construir_arbol(valores))
        ok = obtenido == esperado
        aprobadas += ok
        estado = "OK    " if ok else "FALLÓ "
        print(f"[{estado}] {nombre}")
        if not ok:
            print(f"    esperado: {esperado}")
            print(f"    obtenido: {obtenido}")

    print(f"\nResultado: {aprobadas}/{len(casos)} pruebas aprobadas")
    return aprobadas == len(casos)


def ejecutar_entrada():
    """Modo HackerRank: lee n y luego n valores desde la entrada estándar."""
    n = int(input())
    valores = list(map(int, input().split()))
    arbol = construir_arbol(valores[:n])
    inOrder(arbol.root)
    print()


if __name__ == "__main__":
    if "--entrada" in sys.argv:
        ejecutar_entrada()
    else:
        sys.exit(0 if ejecutar_pruebas() else 1)