# Hecho por: Andres Felipe Guaqueta (2242034) y Sergio Andres Martinez (2242039)

class Nodo:
    def __init__(self, dato):
        self.dato = dato
        self.hijos = []

    def agregar_hijo(self, nodo_hijo):
        self.hijos.append(nodo_hijo)


class Arbol:
    def __init__(self, raiz):
        self.raiz = raiz

    def peso(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
        total = 1 
        for hijo in nodo.hijos:
            total += self.peso(hijo)
        return total

    def orden(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
        max_hijos = len(nodo.hijos)
        for hijo in nodo.hijos:
            max_hijos = max(max_hijos, self.orden(hijo))
        return max_hijos

    def altura(self, nodo=None):
        if nodo is None:
            nodo = self.raiz
        if not nodo.hijos:
            return 1
        alturas = [self.altura(hijo) for hijo in nodo.hijos]
        return 1 + max(alturas)


def crear_arbol():
    dato = input("Ingrese el dato para el nodo: ")
    nodo = Nodo(dato)
    num_hijos = int(input(f"Ingrese cuantos hijos tiene el nodo '{dato}': "))

    for i in range(num_hijos):
        print(f"Creando hijo {i+1} de '{dato}'...")
        nodo_hijo = crear_arbol()
        nodo.agregar_hijo(nodo_hijo)

    return nodo


print("--Creacion del arbol--")
raiz = crear_arbol()
arbol = Arbol(raiz)


print("--Resumen del Arbol--")
print("Peso del arbol:", arbol.peso())
print("Orden del arbol:", arbol.orden())
print("Altura del arbol:", arbol.altura())