#Definir una función con un parámero por defecto
def davis_aguillon (ciudad= "Bucaramanga"): #Parámetro con valor por defecto
    print("Vivo en", ciudad) #imprimir mensaje con la ciudad
    
davis_aguillon #Llamar sin pasar argumento
davis_aguillon("Medellín") # Llamar pasando argumento
