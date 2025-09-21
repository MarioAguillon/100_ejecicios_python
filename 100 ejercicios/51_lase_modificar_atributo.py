#Modificar un atributo de un objeto
class AguillonMario: #Crear clase AguillonMario
    def __init__(self, color): # Constructor con color
        self.color =color #Guardar color
        
objeto = AguillonMario("Rojo") # Crear objeto con color
print(objeto.color) # Imprimir color inicial
objeto.color = "Azul" #Cambiar color
print(objeto.color) # Imprimir olor cambiado

    