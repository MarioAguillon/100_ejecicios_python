#Adivinar número con while
numero_secreto = 7 #Número a adivinar
mario = 0 # Variable para guardar intento
while mario != numero_secreto: #Repetir hasta acertar
    mario = int(input("Adivina el número:")) #pedir intento
print("¡Adivinaste!") # mensaje cuando acierta
