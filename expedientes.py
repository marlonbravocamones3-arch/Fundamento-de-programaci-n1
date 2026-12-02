import os

ARCHIVO = "expedientes.txt"

def nombre_tipo(num):
    if num == 1:
        return "Atencion medica de urgencia"
    if num == 2:
        return "Solicitud de medicamentos"
    if num == 3:
        return "Ambulancias"
    if num == 4:
        return "Personal sanitario"
    return "Apoyo estructural a centro de salud"

def posicion_insercion(prioridades, prio):
    i = 0
    while i < len(prioridades) and prioridades[i] >= prio:
        i = i + 1
    return i

def registrar_expediente(listas, codigo, nombre, dni, tel, tipo, grav, prio):
    codigos, nombres, dnis, telefonos, tipos, gravedades, prioridades, estados = listas
    pos = posicion_insercion(prioridades, prio)
    codigos.insert(pos, codigo)
    nombres.insert(pos, nombre)
    dnis.insert(pos, dni)
    telefonos.insert(pos, tel)
    tipos.insert(pos, tipo)
    gravedades.insert(pos, grav)
    prioridades.insert(pos, prio)
    estados.insert(pos, "Pendiente")

def buscar_lineal(codigos, dnis, criterio):
    i = 0
    while i < len(codigos):
        if codigos[i] == criterio or dnis[i] == criterio:
            return i
        i = i + 1
    return -1

def consultar_expediente(listas, criterio):
    codigos, nombres, dnis, telefonos, tipos, gravedades, prioridades, estados = listas
    idx = buscar_lineal(codigos, dnis, criterio)
    if idx == -1:
        print("Expediente no encontrado")
    else:
        print("Codigo:", codigos[idx])
        print("Solicitante:", nombres[idx])
        print("DNI:", dnis[idx])
        print("Telefono:", telefonos[idx])
        print("Solicitud:", tipos[idx])
        print("Gravedad:", gravedades[idx])
        print("Estado:", estados[idx])

def listar_priorizado(listas):
    codigos, nombres, dnis, telefonos, tipos, gravedades, prioridades, estados = listas
    if len(codigos) == 0:
        print("No hay expedientes registrados")
    else:
        print("===== LISTADO PRIORIZADO (mayor a menor urgencia) =====")
        for i in range(len(codigos)):
            print(i + 1, ")", codigos[i], "|", nombres[i], "|", dnis[i], "|",
                  telefonos[i], "|", tipos[i], "|", gravedades[i], "|", estados[i])

def guardar_expedientes(listas):
    codigos, nombres, dnis, telefonos, tipos, gravedades, prioridades, estados = listas
    with open(ARCHIVO, "w", encoding="utf-8") as f:
        for i in range(len(codigos)):
            linea = (codigos[i] + "|" + nombres[i] + "|" + dnis[i] + "|" + telefonos[i] + "|"
                     + tipos[i] + "|" + gravedades[i] + "|" + str(prioridades[i]) + "|" + estados[i])
            f.write(linea + "\n")

def cargar_expedientes(listas):
    codigos, nombres, dnis, telefonos, tipos, gravedades, prioridades, estados = listas
    correlativo = 1001
    if os.path.exists(ARCHIVO):
        with open(ARCHIVO, "r", encoding="utf-8") as f:
            for linea in f:
                linea = linea.strip()
                if linea != "":
                    p = linea.split("|")
                    codigos.append(p[0])
                    nombres.append(p[1])
                    dnis.append(p[2])
                    telefonos.append(p[3])
                    tipos.append(p[4])
                    gravedades.append(p[5])
                    prioridades.append(int(p[6]))
                    estados.append(p[7])
                    numero = int(p[0][4:])
                    if numero >= correlativo:
                        correlativo = numero + 1
    return correlativo