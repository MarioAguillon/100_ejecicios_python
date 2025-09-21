# Clase que evalúa si un número es positivo o negativo
class AguillonNumero:  # Crear clase AguillonNumero
    def evaluar(self, numero):  # Método con condicional
        if numero >= 0:  # Verificar si es positivo
            print("Número positivo")  # Imprimir positivo
        else:  # En otro caso
            print("Número negativo")  # Imprimir negativo

objeto = AguillonNumero()  # Crear objeto
objeto.evaluar(-5)  # Probar con un número