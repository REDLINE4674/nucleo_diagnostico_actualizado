#Equipo 1
#Cruz Andrade Oscar Eduardo
#Contreras Pacheco Ever Adael
#Diaz Gonzalez Donovan Yanci
#Flores Hernandez Jose Manuel

#Seccion D02
#Calendario 2026B

def obtener_nombre_perfil(rol):
    perfiles = {
        "1": "Administrador",
        "2": "Empleado",
        "3": "Doctor"
    }
    return perfiles.get(str(rol), "Rol no definido")
