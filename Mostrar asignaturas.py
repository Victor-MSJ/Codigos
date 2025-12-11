asignaturas = []

cantidad = int(input("¿cuantas asignaturas quieres ingresar? "))

for i in range(cantidad):
    materia = input(f"Escribe la asignatura #{i+1}: ")
    asignaturas.append(materia)

print("\nLas asignaturas que ingresaste son: ")
print(asignaturas)