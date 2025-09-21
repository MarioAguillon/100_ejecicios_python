# Clase que guarda un diccionario
class MarioDiccionario:  # Crear clase MarioDiccionario
    def __init__(self):  # Constructor
        self.datos = {}  # Crear diccionario vacío

    def agregar(self, clave, valor):  # Método para agregar clave y valor
        self.datos[clave] = valor  # Guardar en el diccionario

objeto = MarioDiccionario()  # Crear objeto
objeto.agregar("nombre", "Mario")  # Agregar dato
objeto.agregar("edad", 30)  # Agregar otro dato
print(objeto.datos)  # Imprimir diccionarios