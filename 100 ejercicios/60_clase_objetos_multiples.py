# Crear varios objetos de la misma clase
class AguillonPersona:  # Crear clase AguillonPersona
    def __init__(self, nombre):  # Constructor con atributo
        self.nombre = nombre  # Guardar nombre

persona1 = AguillonPersona("Mario")  # Crear primer objeto
persona2 = AguillonPersona("Davis")  # Crear segundo objeto
print(persona1.nombre)  # Imprimir nombre del primer objeto
print(persona2.nombre)  # Imprimir nombre del segundo objeto