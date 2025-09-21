#Clase con atributo inicial
class Davis: #Crear la clase Davis
    def __init__(self,nombre): #Metodo constructor con atribuo nombre
        self.nombre=nombre #Guardar el valor en el objeto
        
objeto=Davis("Davis Aguillon") #Crear objeto con nombre
print(objeto.nombre) #imprimir el atributo nombre
