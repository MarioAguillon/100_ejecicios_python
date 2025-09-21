# Clase que retorna múltiples valores
class MarioValores:  # Crear clase MarioValores
    def devolver(self):  # Método que retorna valores
        return "Hola", 123, False  # Retornar varios valores

objeto = MarioValores()  # Crear objeto
print(objeto.devolver())  # Llamar método