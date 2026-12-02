def nombre_valido(nombre):
    return len(nombre.strip()) > 0

def dni_valido(dni):
    return len(dni) == 8 and dni.isdigit()

def telefono_valido(tel):
    return len(tel) == 9 and tel.isdigit()

def gravedad_valida(grav):
    return grav == "alta" or grav == "media" or grav == "baja"

def prioridad_de(grav):
    if grav == "alta":
        return 3
    if grav == "media":
        return 2
    return 1