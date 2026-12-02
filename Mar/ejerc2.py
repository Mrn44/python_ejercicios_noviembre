"""Solicita usuario, contraseña y rol (admin, editor, visitante). Verifica si las credenciales
son válidas y muestra los permisos disponibles según el rol. Usa múltiples condicionales
y lógica anidada"""

# Credenciales válidas de prueba por rol:
# - admin     -> usuario: "admin",     contraseña: "admin123"
# - editor    -> usuario: "editor",    contraseña: "editor123"
# - visitante -> usuario: "visitante", contraseña: "visita123"

usuario = input("Ingrese su usuario: ")
contrasena = input("Ingrese su contraseña: ")
print("Roles disponibles: admin / editor / visitante")
rol = input("Ingrese su rol (admin, editor, visitante): ")

usuario="admin"
contraseña="123"
Rol1="admin"
Rol2="editor"
Rol3="visitante"


if usuario=="admin" and contrasena=="123" and rol==Rol1:
    print("Acceso como admin")
elif usuario=="admin" and contrasena=="123" and rol==Rol2:
    print("Acceso como editor")
elif usuario=="admin" and contrasena=="123" and rol==Rol3:
    print("Acceso como visitante")
else:
    print("Acceso Denegado")