#Clase con dos atributos
class MarioDavis: #Crear la clase MarioDavis
    def __init__(self, edad, ciudad): # Constructor con dos atributos
        self.edad = edad #Guardar edad
        self.ciudad = ciudad # Guardar ciudad
    
objeto = MarioDavis(25, "Bogotá") # Crear objeto con datos
print(objeto.edad, objeto.ciudad) #Imprimir atributos
    