#EAAP
#E2
print("\n --- PROGRAMA 2: Registro de tareas")
# Pedimos la cantidad de tareas
total_tareas = int(input("Ingrese el numero de tareas a registrar: "))    
#Inicializamos el contador
contador = 0
# Lista para almacenar las tareas
tareas = []
# Inicia el bucle while
while contador < total_tareas:
# Solicitamos la tarea
    nombre = input(f"Ingrese el nombre de la tarea #{contador + 1}: ")

# Agregamos a la lista
    tareas.append (nombre)

# Confirmación de registro
    print (f"{nombre} ha sido registrada")

# Incrementamos el contador
    contador += 1
# Mostramos las tareas registradas
print("\nListado completo:")
for tarea in tareas:
    print("- " + tarea)