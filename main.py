# caso estudio 1

# necesitamos implementar un ciclo que permita el registro de 5 estudiantes
# cada estudiante debe sumistrar su nombre correo y contraseña

integrantes=[]
for _ in range(5):
    integrante={
        "nombre": input("Digita tu nombre"),
        "correo": input("Digita tu correo"),
        "contraseña": input("🔒 Digita tu contraseña")
    }
    integrantes.append(integrante)
print(integrantes)
