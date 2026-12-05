# Recorrido en orden de un árbol binario (Inorder Traversal)

Solución en Python al ejercicio **Tree: Inorder Traversal** de HackerRank
(dominio *Data Structures → Trees*).

Integrantes:  
            Marilyn Grijalba Bolaños -  202515702
	        Andres Felipe Rengifo Rodriguez - 202519613


## Descripción del problema

Dado un puntero a la raíz de un árbol binario de búsqueda, se deben imprimir
los valores del recorrido en orden en una sola línea, separados por espacios.

El recorrido en orden visita los nodos así:

1. Subárbol izquierdo
2. Nodo actual (raíz)
3. Subárbol derecho

En un árbol binario de búsqueda, esto produce los valores ordenados de menor
a mayor.

## Cómo funciona la solución

```python
def inOrder(root):
    if root is None:      # caso base: no hay nada que recorrer
        return
    inOrder(root.left)    # 1. recorrer subárbol izquierdo
    print(root.info, end=" ")  # 2. imprimir el nodo actual
    inOrder(root.right)   # 3. recorrer subárbol derecho
```

## Complejidad computacional

**Tiempo: O(n)**, donde n es el número de nodos.

La función visita cada nodo exactamente una vez y en cada visita realiza un
trabajo constante (una comparación y una impresión). Por lo tanto:
n visitas × O(1) = O(n).

## Requisitos

- Python 3.6 o superior (no requiere librerías externas)

## Cómo ejecutar el programa

### 1. Pruebas internas (modo por defecto)

```bash
python3 recorrido_arbol.py
```

Se ejecutan 9 pruebas. Cada una construye un árbol, ejecuta `inOrder` y
compara la salida con el resultado esperado:

| # | Prueba | Valores insertados | Salida esperada |
|---|--------|--------------------|-----------------|
| 1 | Ejemplo del enunciado | `1 2 5 3 6 4` | `1 2 3 4 5 6` |
| 2 | Árbol vacío | (ninguno) | (vacía) |
| 3 | Un solo nodo | `10` | `10` |
| 4 | Árbol balanceado | `4 2 6 1 3 5 7` | `1 2 3 4 5 6 7` |
| 5 | Degenerado a la izquierda | `5 4 3 2 1` | `1 2 3 4 5` |
| 6 | Degenerado a la derecha | `1 2 3 4 5` | `1 2 3 4 5` |
| 7 | Valores repetidos (se ignoran) | `3 1 3 2 1` | `1 2 3` |
| 8 | Valores negativos | `0 -5 5 -10 10` | `-10 -5 0 5 10` |
| 9 | 50 valores aleatorios | aleatorios | los mismos valores ordenados |

**Salida esperada:**

```
[OK    ] Ejemplo del enunciado
[OK    ] Árbol vacío
[OK    ] Un solo nodo
[OK    ] Árbol balanceado
[OK    ] Degenerado a la izquierda
[OK    ] Degenerado a la derecha
[OK    ] Valores repetidos (se ignoran)
[OK    ] Valores negativos
[OK    ] 50 valores aleatorios

Resultado: 9/9 pruebas aprobadas
```

Si alguna prueba falla, se muestra `FALLÓ` junto con el resultado esperado y el
obtenido, y el programa termina con código de salida 1.

### 2. Modo entrada manual (formato HackerRank)

```bash
python3 recorrido_arbol.py --entrada
```

Luego se escribe en la primera línea la cantidad de valores (`n`) y en la
segunda los `n` valores separados por espacios.

**Ejemplo de entrada:**

```
6
1 2 5 3 6 4
```

**Ejemplo de salida:**

```
1 2 3 4 5 6
```

También se puede pasar la entrada directamente:

```bash
printf "6\n1 2 5 3 6 4\n" | python3 recorrido_arbol.py --entrada
```

## Estructura del repositorio

```
.
├── recorrido_arbol.py   # Código fuente: árbol, inOrder y pruebas
└── README.md            # Este archivo
```