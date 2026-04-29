#EAAP
#E4
print("\n --- PROGRAMA 4: Carga de servicios")
#pedimos el numero de servidores y procesos
servidores= int(input("Ingrese el numero de servidores a registrar: "))    
procesos= int(input("Ingrese el numero de procesos a registrar: "))
#mostramos los servidores con sus respectivos procesos
for i in range(1,servidores+1):
   print(f"Servidor #{i}: ")
   for j in range(1,procesos+1):
         print(f"  Proceso #{j}: Cargando proceso")
