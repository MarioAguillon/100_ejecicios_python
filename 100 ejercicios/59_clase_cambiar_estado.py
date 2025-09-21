# Clase que cambia un estado
class DavisEstado:  # Crear clase DavisEstado
    def __init__(self):  # Constructor
        self.encendido = False  # Estado inicial apagado

    def prender(self):  # Método para prender
        self.encendido = True  # Cambiar a encendido

objeto = DavisEstado()  # Crear objeto
print(objeto.encendido)  # Estado inicial
objeto.prender()  # Llamar método
print(objeto.encendido)  # Estado después de prender