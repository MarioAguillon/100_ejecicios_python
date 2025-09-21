# Cuántas vocales tiene una palabra
contador_mario = 0 #Iniciar contador en 0
for mario in "Esternocleidomastoideo": #Recorrer ada letra
    if mario.lower() in "aeiou": #Verificar si es vocal
        contador_mario += 1 #Aumentar el contador
print("Cantidad de vocales:", contador_mario) #Mostrar resultado
        