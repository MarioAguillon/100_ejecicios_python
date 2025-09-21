#Verificar si un año es bisiesto

aguillon_davis = 2024 # Definir año
if (aguillon_davis % 4 == 0 and aguillon_davis % 100 != 0) or (aguillon_davis % 400 == 0): #Condición de bisiesto
    print("El año es bisiesto") # Imprimir resultado
else: # Si no cumple la condición
    print("El año no es bisiesto") # Imprimir resultado