from validaciones import nombre_valido, dni_valido, telefono_valido, gravedad_valida, prioridad_de
from expedientes import nombre_tipo, registrar_expediente, consultar_expediente, listar_priorizado, guardar_expedientes, cargar_expedientes

# listas paralelas
codigos = []
nombres = []
dnis = []
telefonos = []
tipos = []
gravedades = []
prioridades = []
estados = []
listas = (codigos, nombres, dnis, telefonos, tipos, gravedades, prioridades, estados)

correlativo = cargar_expedientes(listas)

opcion = ""
while opcion != "4":
    print("")
    print("===== MESA DE PARTES DIGITAL EN SALUD =====")
    print("1. Registrar solicitud")
    print("2. Consultar expediente (por codigo o DNI)")
    print("3. Ver listado priorizado")
    print("4. Salir")
    opcion = input("Elija una opcion: ").strip()

    if opcion == "1":
        nombre = input("Nombre completo: ").strip()
        while not nombre_valido(nombre):
            print("El nombre no puede estar vacio")
            nombre = input("Nombre completo: ").strip()

        dni = input("DNI (8 digitos): ").strip()
        while not dni_valido(dni):
            print("DNI invalido, debe tener 8 numeros")
            dni = input("DNI (8 digitos): ").strip()

        tel = input("Telefono (9 digitos): ").strip()
        while not telefono_valido(tel):
            print("Telefono invalido, debe tener 9 numeros")
            tel = input("Telefono (9 digitos): ").strip()

        print("Tipo: 1=Atencion urgente, 2=Medicamentos, 3=Ambulancia, 4=Personal, 5=Apoyo")
        tipo = input("Elija el tipo: ").strip()
        while tipo != "1" and tipo != "2" and tipo != "3" and tipo != "4" and tipo != "5":
            print("Tipo invalido")
            tipo = input("Elija el tipo (1-5): ").strip()
        tipo_txt = nombre_tipo(int(tipo))

        grav = input("Gravedad (alta/media/baja): ").strip().lower()
        while not gravedad_valida(grav):
            print("Gravedad invalida")
            grav = input("Gravedad (alta/media/baja): ").strip().lower()
        prio = prioridad_de(grav)

        codigo = "EXP-" + str(correlativo)
        correlativo = correlativo + 1
        registrar_expediente(listas, codigo, nombre, dni, tel, tipo_txt, grav, prio)
        guardar_expedientes(listas)
        print("Expediente registrado. Codigo de confirmacion:", codigo)

    elif opcion == "2":
        criterio = input("Ingrese el codigo (EXP-xxxx) o el DNI: ").strip().upper()
        consultar_expediente(listas, criterio)

    elif opcion == "3":
        listar_priorizado(listas)

    elif opcion == "4":
        guardar_expedientes(listas)
        print("Fin del programa. Datos respaldados correctamente.")

    else:
        print("Opcion invalida. Intente nuevamente.")