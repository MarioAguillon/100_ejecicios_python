#Clase con varios metodos
class MarioClase: #Crear la clase MarioClase
    def saludar(self): # Método 1
        print("Hola, desde MarioClase") # Imprimir saludo
        
    def despedir(self): #Método dos
        print("Adiós, desde MarioClase") #imprimir despedida
        
        
        
objeto = MarioClase() #Crear Objeto
objeto.saludar() # Llama método saludar
objeto.despedir() #llamar método despedir
