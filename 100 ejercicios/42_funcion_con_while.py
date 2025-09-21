#Función que us un ciclo while dentro
def davis_while(limite):#Definir función que recibe un número
    contador= 0 #Inicializar contador
    while contador<limite: #Mientras el contador sea menor al límite
        print(contador) #imprimir el valor del contador
        contador += 1 #Aumentar en 1 el contador
        
davis_while(4) #Llamar la función