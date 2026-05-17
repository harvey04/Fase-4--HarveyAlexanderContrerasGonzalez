def inorden(nodo):
    if nodo is not None:
        inorden(nodo.izquierda)
        print(nodo.valor)
        inorden(nodo.derecha)

def preorden(nodo):
    if nodo is not None:
        print(nodo.valor)
        preorden(nodo.izquierda)
        preorden(nodo.derecha)

def posorden(nodo):
    if nodo is not None:
        posorden(nodo.izquierda)
        posorden(nodo.derecha)
        print(nodo.valor)