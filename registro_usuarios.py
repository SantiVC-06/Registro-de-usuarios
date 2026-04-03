usuarios = []

def registro(persona):
    persona["Nombre"] = str(input("Ingresar nombre de usuario: "))
    if persona["Nombre"].strip().lower() == "salir":
        return False
    persona["Correo"] = str(input("Ingresar correo electrónico: "))
    persona["Contrasena"] = str(input("Ingresar contraseña: "))
    return True

def login():
    correo = str(input("Ingresar correo electrónico: "))
    contrasena = str(input("Ingresar contraseña: "))
    for usuario in usuarios:
        if correo == usuario["Correo"] and contrasena == usuario["Contrasena"]:
            print(f"Inicio de sesión exitoso. Bienvenido, {usuario['Nombre']}!")
            return
    print("Correo electrónico o contraseña incorrectos.")

# Menú principal
print("=== Sistema de Registro e Inicio de Sesión ===\n")

while True:
    print("1. Registrar usuario")
    print("2. Iniciar sesión")
    print("3. Salir")
    opcion = input("\nElegí una opción: ").strip()

    if opcion == "1":
        persona = {"Nombre": None, "Correo": None, "Contrasena": None}
        continuar = registro(persona)
        if not continuar:
            break
        usuarios.append(persona)
        print(f"Usuario '{persona['Nombre']}' registrado exitosamente.\n")

    elif opcion == "2":
        if not usuarios:
            print("No hay usuarios registrados aún.\n")
        else:
            login()
            print()

    elif opcion == "3":
        print("Hasta luego!")
        break

    else:
        print("Opción inválida, intentá de nuevo.\n")
