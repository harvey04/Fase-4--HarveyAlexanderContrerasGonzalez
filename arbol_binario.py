from nodo import Nodo


class ArbolBinarioBusqueda:

    def __init__(self):
        self.raiz = None

    def insertar(self, valor):

        nuevo = Nodo(valor)

        if self.raiz is None:
            self.raiz = nuevo
            return
        actual = self.raiz

        while True:

            if valor < actual.valor:
                if actual.izquierda is None:
                    actual.izquierda = nuevo
                    return
                actual = actual.izquierda

            elif valor == actual.valor:
                return
            else:
                if actual.derecha is None:
                    actual.derecha = nuevo
                    return
                actual = actual.derecha

    def buscar(self, valor):

        actual = self.raiz

        while actual:

            if valor == actual.valor:
                return True
            elif valor < actual.valor:
                actual = actual.izquierda
            else:
                actual = actual.derecha
        return False

    def altura(self, nodo):

        if nodo is None:
            return 0

        izquierda = self.altura(nodo.izquierda)
        derecha = self.altura(nodo.derecha)

        return max(izquierda, derecha) + 1
    