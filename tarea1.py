# Registro de Calificaciones con Diccionario

# Pedir datos generales
asignatura = input("Ingrese el nombre de la asignatura: ")
docente = input("Ingrese el nombre del docente: ")

# Diccionario vacío para guardar matrícula y calificación
calificaciones = {}

# Registrar estudiantes sin límite fijo
print("\n--- Registro de estudiantes ---")
while True:
    matricula = input("Ingrese la matrícula del estudiante: ")
    nota = float(input(f"Ingrese la calificación de {matricula}: "))
    calificaciones[matricula] = nota
    
    continuar = input("¿Desea añadir otro estudiante? (s/n): ").lower()
    if continuar != "s":
        break

# Consultar calificación por matrícula
print("\n--- Consulta de calificación ---")
buscar = input("Ingrese la matrícula del estudiante a consultar: ")
if buscar in calificaciones:
    print(f"La calificación de {buscar} es: {calificaciones[buscar]}")
else:
    print("La matrícula no existe.")

# Calcular promedio general
promedio = sum(calificaciones.values()) / len(calificaciones)

# Mostrar resultados
print("\n--- Resultados del curso ---")
print(f"Asignatura: {asignatura}")
print(f"Docente: {docente}")
print("\nLista de estudiantes y calificaciones:")

for mat, nota in calificaciones.items():
    print(f"Matrícula: {mat} - Calificación: {nota}")

print(f"\nPromedio general del curso: {promedio:.2f}")