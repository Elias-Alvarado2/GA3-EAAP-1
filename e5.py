#EAAP
#E5
print("\n --- PROGRAMA 5: Puestos por departamento")
#pedimos el numero de departamentos
departamentos = int(input("Ingrese el numero de departamentos a registrar: "))
#mostramos la lista de los nombres
nombres_departamentos = []
#hacemos el bucle para pedir el nombre de cada departamento y el numero de puestos
for i in range(departamentos):
    nombre=input(f"Ingrese el nombre del departamento {i+1}: " )
    nombres_departamentos.append(nombre)
    #pedimos el numero de puestos para cada departamento
    puestos = int(input("Ingrese el numero de puestos del departamento: "))    
    #Imprimimos el nombre del departamento y el numero de puestos
    print(f"Puestos en el departamento {nombre}: ")
    print(puestos)
    