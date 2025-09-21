# Clase que guarda una lista
class DavisLista:  # Crear clase DavisLista
    def __init__(self):  # Constructor
        self.lista = []  # Crear lista vacía

    def agregar(self, valor):  # Método para agregar valor
        self.lista.append(valor)  # Agregar a la lista

# Crear objeto
objeto = DavisLista()

# Agregar valores
objeto.agregar(10)
objeto.agregar(20)

# Imprimir la lista
print(objeto.lista)