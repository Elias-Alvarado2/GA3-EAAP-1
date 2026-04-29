#EAAP
#E3
print("\n --- PROGRAMA 3: Impresion de errores")
# Pedimos la cantidad de errores
errores= int(input("Ingrese el numero de errores a registrar: "))    
#Inicializamos el contador
for i in range(1,errores+1):
    #Imprimimos el erro con su numero
    print(f"Error #{i}: Fallo detectado en el sistema")