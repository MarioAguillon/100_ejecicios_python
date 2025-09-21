# Clase que imprime números usando un ciclo
class AguillonLoop:  # Crear clase AguillonLoop
    def contar(self, n):  # Método que recibe número
        for i in range(n):  # Recorrer desde 0 hasta n-1
            print(i)  # Imprimir valor

objeto = AguillonLoop()  # Crear objeto
objeto.contar(5)  # Llamar método