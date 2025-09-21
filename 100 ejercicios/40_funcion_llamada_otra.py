#Una función que llama a otra
def davis_saludo(): #Definir primera función
    print("Hola desde davis_saludo") # Imprimir mensaje
    
def aguillon_saludo(): #Definir segunda función
    davis_saludo() # Llamar a la primera función
aguillon_saludo() # Llamar a la segunda función
