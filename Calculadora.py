import os
"""
La biblioteca 'os' permite interactuar con el sistema operativo
lo usamos específicamente para crear carpetas (os.makedirs) y asegurarnos
de que el directorio 'documentos' exista antes de intentar guardar o leer el archivo
"""


def calcular_intereses(cantidad, intereses, plazo):
    """
    (uso de operadores y funciones)
    recibe: cantidad valor numérico, intereses valor numérico,
    plazo valor numérico
    calcula los intereses del préstamo usando la tasa anual
    y el plazo expresado en meses
    devuelve: los intereses del préstamo
    """
    tasa = intereses / 100
    tiempo = plazo / 12
    intereses_finales = cantidad * tasa * tiempo
    return intereses_finales


def guardar_prestamo(prestamo):
    """
    (uso de archivos)
    recibe: prestamo, lista anidada con los datos
    guarda la información del usuario y del préstamo en un archivo de texto
    devuelve: no devuelve ningún valor en específico, solo guarda datos
    """
    os.makedirs("documentos", exist_ok=True)
    archivo = open("documentos/historial.txt", "a", encoding="utf-8") 
    archivo.write(str(prestamo[3][0]) + "," +
                  str(prestamo[0][0]) + "," +
                  str(prestamo[0][1]) + "," +
                  str(prestamo[0][2]) + "," +
                  str(prestamo[1][0]) + "," +
                  str(prestamo[1][1]) + "," +
                  str(prestamo[1][2]) + "\n")
    archivo.close()


def historial_prestamo():
    """
    (uso de archivos, listas anidadas y ciclos)
    lee los prestamos guardados en el archivo de texto
    recupera la información y reconstruye el historial
    devuelve: una lista con los prestamos registrados anteriormente
    """
    historial = []
    os.makedirs("documentos", exist_ok=True)
    archivo = open("documentos/historial.txt", "a", encoding="utf-8")
    archivo.close()
    
    archivo = open("documentos/historial.txt", "r", encoding="utf-8")
    registros = archivo.readlines()
    archivo.close()
    
    for registro in registros:
        if registro.strip() == "":
            continue
        datos = registro.strip().split(",")
        usuario = datos[0]
        cantidad = float(datos[1])
        intereses = float(datos[2])
        plazo = int(datos[3])
        intereses_finales = float(datos[4])
        seguro = float(datos[5])
        total = float(datos[6])
        
        pago_mensual = calcular_pago(total, plazo)
        pagos_mensuales = crear_pagos(pago_mensual, plazo)
        prestamo = crear_prestamo(
            cantidad,
            intereses,
            plazo,
            intereses_finales,
            seguro,
            total,
            pagos_mensuales,
            usuario)
        historial.append(prestamo)
    return historial


def calcular_total(cantidad, intereses, seguro):
    """
    (uso de operadores y funciones)
    recibe: cantidad valor numérico, intereses valor numérico,
    seguro valor numérico
    suma la cantidad del préstamo, los intereses y el seguro
    devuelve: total a pagar
    """
    total = cantidad + intereses + seguro
    return total


def calcular_pago(total, plazo):
    """
    (uso de operadores y funciones)
    recibe: total valor numérico, plazo valor numérico
    divide el total del préstamo entre el número de meses
    devuelve: pago mensual
    """
    pago = total / plazo
    return pago


def crear_pagos(pago_mensual, plazo):
    """
    (uso de funciones, listas y ciclo for)
    recibe: pago_mensual valor numérico, plazo valor entero
    crea una lista con el número de cada mes y el pago
    correspondiente a ese mes
    devuelve: lista anidada con los meses y sus pagos
    """
    pagos_mensuales = []

    for mes in range(1, plazo + 1):
        pago = round(pago_mensual, 2)
        pagos_mensuales.append([mes, pago])

    return pagos_mensuales


def crear_prestamo(cantidad, intereses, plazo,
                   intereses_finales, seguro, total,
                   pagos_mensuales, usuario):
    """
    (uso de funciones y listas anidadas)
    recibe: cantidad, intereses, plazo, intereses_finales,
    seguro, total, pagos_mensuales y usuario
    organiza los datos básicos, los datos financieros,
    los pagos mensuales y el nombre del cliente en listas separadas
    devuelve: una lista anidada con toda la información
    del préstamo
    """
    datos_basicos = [cantidad,
                     intereses,
                     plazo]
    datos_financieros = [intereses_finales,
                         seguro,
                         total]
    datos_usuario = [usuario]
    prestamo = [datos_basicos,
                datos_financieros,
                pagos_mensuales,
                datos_usuario]

    return prestamo


def mostrar_prestamo(prestamo):
    """
    (uso de funciones, listas anidadas y ciclo for)
    recibe: prestamo, una lista anidada con los datos
    muestra la información del préstamo, el usuario y sus pagos mensuales
    devuelve: no devuelve ningún valor, solamente muestra
    los resultados en pantalla
    """
    print()
    print("=" * 40)
    print("__Resumen del préstamo__")
    print("=" * 40)
    print("Cliente:", prestamo[3][0])
    print("-" * 40)
    print("Cantidad solicitada: $", round(prestamo[0][0], 2))
    print("Tasa anual de intereses:", prestamo[0][1], "%")
    print("Plazo en meses:", prestamo[0][2])
    print("Total de intereses: $", round(prestamo[1][0], 2))
    print("Monto del seguro: $", round(prestamo[1][1], 2))
    print("Total a pagar: $", round(prestamo[1][2], 2))
    print("=" * 40)

    print()
    print("Tabla de pagos mensuales: ")

    for pago in prestamo[2]:
        print("Mes", pago[0], "- Pago: $", pago[1])


def mostrar_historial(historial):
    """
    (uso de funciones, listas anidadas y ciclo for)
    recibe: historial, una lista que contiene los préstamos
    muestra el número, usuario, cantidad, el total y el plazo
    de cada préstamo registrado, además de un resumen general
    devuelve: no devuelve ningún valor, solamente muestra
    los resultados en pantalla
    """
    print()
    print("=" * 45)
    print("__Historial de préstamos__")
    print("=" * 45)

    if len(historial) == 0:
        print("Aún no hay préstamos registrados.")
        return

    suma_total_prestada = 0

    for numero in range(len(historial)):
        print("Préstamo número:", numero + 1)
        print("Cliente:", historial[numero][3][0])
        print("Cantidad: $", round(historial[numero][0][0], 2))
        print("Total a pagar: $", round(historial[numero][1][2], 2))
        print("Plazo:", historial[numero][0][2], "meses")
        print("-" * 45)
        suma_total_prestada += historial[numero][0][0]

    promedio = suma_total_prestada / len(historial)
    print("Total de registros:", len(historial))
    print("Monto total prestado entre todos los usuarios: $", round(suma_total_prestada, 2))
    print("Promedio por préstamo: $", round(promedio, 2))
    print("=" * 45)


def buscar_por_usuario(historial, nombre_buscar):
    """
    (uso de funciones, listas anidadas, cadenas y ciclo for)
    recibe: historial (lista de préstamos) y nombre_buscar (cadena de texto)
    filtra y muestra únicamente los préstamos que pertenecen al usuario indicado
    devuelve: no devuelve ningún valor, muestra las coincidencias en pantalla
    """
    print()
    print("=" * 45)
    print("__Busqueda de préstamos__")
    print("=" * 45)
    encontrados = 0

    for numero in range(len(historial)):
        cliente_registrado = historial[numero][3][0]
        if nombre_buscar.lower() in cliente_registrado.lower():
            encontrados += 1
            print("Registro #", encontrados)
            print("Cliente:", cliente_registrado)
            print("Cantidad: $", round(historial[numero][0][0], 2))
            print("Total a pagar: $", round(historial[numero][1][2], 2))
            print("Plazo:", historial[numero][0][2], "meses")
            print("-" * 45)

    if encontrados == 0:
        print("No se encontraron préstamos registrados para:", nombre_buscar)


def borrar_historial():
    """
    (uso de archivos)
    recibe: no recibe parámetros
    limpia el contenido del archivo de texto historial.txt
    devuelve: una lista vacía para reiniciar el historial en memoria
    """
    os.makedirs("documentos", exist_ok=True)
    archivo = open("documentos/historial.txt", "w", encoding="utf-8")
    archivo.close()
    print("El historial de registros ha sido borrado exitosamente.")
    return []


def simular_abonos_extra():
    """
    (uso de funciones, operadores y ciclo while)
    recibe: no recibe parámetros
    calcula en cuántos meses se liquida una deuda si el usuario aporta
    una cantidad extra cada mes, mostrando los meses ahorrados
    devuelve: no devuelve ningún valor, muestra la simulación en pantalla
    """
    print("\n" + "=" * 45)
    print("__Simulador de abonos extra__")
    print("=" * 45)
    try:
        total_deuda = float(input("Ingresa el monto total de tu deuda actual ($): "))
        plazo_original = int(input("Ingresa el plazo original en meses: "))
        abono_extra = float(input("¿Cuánto dinero extra puedes aportar cada mes? ($): "))
    except ValueError:
        print("Error: Porfavor ingresa únicamente valores numéricos")
        return

    if total_deuda <= 0 or plazo_original <= 0 or abono_extra < 0:
        print("Los valores ingresados deben ser positivos.")
        return

    pago_normal = calcular_pago(total_deuda, plazo_original)
    nuevo_pago = pago_normal + abono_extra

    saldo_restante = total_deuda
    meses_nuevos = 0

    while saldo_restante > 0:
        meses_nuevos += 1
        saldo_restante -= nuevo_pago

    meses_ahorrados = plazo_original - meses_nuevos

    print("__Resultados de la simulación__")
    print("Tu pago mensual normal era: $", round(pago_normal, 2))
    print("Tu nuevo pago con abono extra será: $", round(nuevo_pago, 2))
    print("Plazo original:", plazo_original, "meses")
    print("Nuevo tiempo para liquidar:", meses_nuevos, "meses")
    if meses_ahorrados > 0:
        print("¡Felicidades! Terminarías de pagar", meses_ahorrados, "mes(es) antes.")
    else:
        print("El plazo se mantiene igual.")
    print("=" * 45)


def comparar_prestamos():
    """
    (uso de funciones, listas y condicionales)
    recibe: no recibe parámetros
    solicita los datos de dos opciones distintas de préstamo y compara
    su pago mensual y costo total para indicar cuál conviene más
    devuelve: no devuelve ningún valor, muestra la comparativa en pantalla
    """
    print("\n" + "=" * 45)
    print("__Comparador de préstamos__")
    print("=" * 45)
    try:
        cantidad = float(input("Monto que deseas solicitar ($): "))
        print("Datos de la opción A")
        tasa_a = float(input("Tasa anual Opción A (%): "))
        plazo_a = int(input("Plazo en meses Opción A: "))

        print("Datos de la opcióm B")
        tasa_b = float(input("Tasa anual Opción B (%): "))
        plazo_b = int(input("Plazo en meses Opción B: "))
    except ValueError:
        print("Ocurrió un error: Debes ingresar únicamente números.")
        return

    if cantidad <= 0 or plazo_a <= 0 or plazo_b <= 0 or tasa_a < 0 or tasa_b < 0:
        print("Error: Verifica que los montos y plazos sean mayores a cero.")
        return

    int_a = calcular_intereses(cantidad, tasa_a, plazo_a)
    tot_a = calcular_total(cantidad, int_a, 0)
    pag_a = calcular_pago(tot_a, plazo_a)

    int_b = calcular_intereses(cantidad, tasa_b, plazo_b)
    tot_b = calcular_total(cantidad, int_b, 0)
    pag_b = calcular_pago(tot_b, plazo_b)

    print("\n" + "=" * 45)
    print("Resultado de la comparación")
    print("=" * 45)
    print("OPCIÓN A -> Pago mensual: $", round(pag_a, 2), "| Total a pagar: $", round(tot_a, 2))
    print("OPCIÓN B -> Pago mensual: $", round(pag_b, 2), "| Total a pagar: $", round(tot_b, 2))
    print("-" * 45)

    diferencia = abs(tot_a - tot_b)
    if tot_a < tot_b:
        print("Recomendación: La opción A es más barata en total.")
        print("Te ahorras $", round(diferencia, 2), "en intereses respecto a la Opción B.")
    elif tot_b < tot_a:
        print("Recomendación: La opción B es más barata en total.")
        print("Te ahorras $", round(diferencia, 2), "en intereses respecto a la Opción A.")
    else:
        print("Ambas opciones tienen exactamente el mismo costo total.")
    print("=" * 45)


def evaluar_capacidad_pago():
    """
    (uso de funciones, operadores y condicionales)
    recibe: no recibe parámetros
    evalúa si el pago mensual de un préstamo supera el 30% de los ingresos
    mensuales del usuario para recomendar si es viable adquirirlo
    devuelve: no devuelve ningún valor, muestra el diagnóstico en pantalla
    """
    print("\n" + "=" * 45)
    print("__Evaluador de la capacidad de pago__")
    print("=" * 45)
    try:
        ingreso = float(input("¿Cuál es tu ingreso mensual neto? ($): "))
        pago_mensual = float(input("¿De cuánto sería la mensualidad del préstamo? ($): "))
    except ValueError:
        print("Error: Ingresa valores numéricos válidos.")
        return

    if ingreso <= 0 or pago_mensual <= 0:
        print("Los montos deben ser mayores a cero.")
        return

    limite_saludable = ingreso * 0.30
    porcentaje_usado = (pago_mensual / ingreso) * 100

    print("__Diagnóstico financiero__")
    print("Tu mensualidad representa el", round(porcentaje_usado, 1), "% de tus ingresos.")
    print("Tu límite máximo recomendado (30%) es de: $", round(limite_saludable, 2))

    if pago_mensual <= limite_saludable:
        print("Estado: VIABLE. Este préstamo se ajusta saludablemente a tu presupuesto.")
    else:
        exceso = pago_mensual - limite_saludable
        print("Estado: RIESGO ALTO. La mensualidad supera tu límite recomendado por $", round(exceso, 2))
        print("Consejo: Intenta pedir un plazo mayor o un monto menor.")
    print("=" * 45)


def nuevo_registro(nombre, historial):
    """
    (uso de funciones, validaciones y ciclos)
    recibe: nombre del usuario actual y la lista historial
    solicita los datos del préstamo, valida entradas, realiza los cálculos,
    guarda en el archivo y actualiza la lista en memoria
    devuelve: no devuelve ningún valor en específico
    """
    try:
        cantidad = float(input("Ingresa la cantidad del préstamo en pesos: "))
        intereses = float(input("Ingresa la tasa anual de intereses en porcentaje: "))
        plazo = int(input("Ingresa el plazo para pagar en meses: "))
    except ValueError:
        print("Error: Debes ingresar únicamente valores numéricos.")
        return

    if cantidad <= 0:
        print("La cantidad debe ser mayor a cero.")
    elif intereses < 0:
        print("La tasa de intereses no puede ser negativa.")
    elif plazo <= 0:
        print("El plazo debe ser mayor a cero.")
    else:
        intereses_finales = calcular_intereses(cantidad, intereses, plazo)

        seguror = ""
        while seguror != "si" and seguror != "no":
            seguror = input("¿El préstamo cuenta con seguro? si/no: ")
            seguror = seguror.strip().lower()
            
            if seguror != "si" and seguror != "no":
                print("Opción no válida. Intenta nuevamente respondiendo con si/no: ")
                
        if seguror == "si":
            try:
                seguro = float(input("Ingresa el monto del seguro en pesos: "))
                while seguro < 0:
                    print("El seguro no puede ser negativo.")
                    seguro = float(input("Ingresa nuevamente el seguro: "))
            except ValueError:
                print("Monto inválido. Se asignará seguro de $0")
                seguro = 0
        else:
            seguro = 0

        total = calcular_total(cantidad, intereses_finales, seguro)
        pago_mensual = calcular_pago(total, plazo)
        pagos_mensuales = crear_pagos(pago_mensual, plazo)
        
        prestamo = crear_prestamo(cantidad,
                                  intereses,
                                  plazo,
                                  intereses_finales,
                                  seguro,
                                  total,
                                  pagos_mensuales,
                                  nombre)

        guardar_prestamo(prestamo)
        historial.append(prestamo)
        mostrar_prestamo(prestamo)


def mostrar_menu():
    """
    (uso de funciones y salida en pantalla)
    recibe: no recibe parámetros
    muestra las opciones disponibles en el menú principal del sistema
    devuelve: no devuelve ningún valor
    """
    print("\n" + "=" * 45)
    print("__Menú principal__")
    print("=" * 45)
    print("1. Calcular y registrar un nuevo préstamo")
    print("2. Simulador de abonos")
    print("3. Comparar dos opciones de préstamo")
    print("4. Evaluar mi capacidad de pago")
    print("5. Ver historial completo de usuarios")
    print("6. Buscar préstamos por nombre de usuario")
    print("7. Cambiar de usuario actual")
    print("8. Borrar historial de registros")
    print("9. Salir")
    print("=" * 45)



print("=" * 45)
print("Bienvenido a tu calculadora de préstamos de confianza")
print("=" * 45)

nombre = input("Por favor ingresa tu nombre completo: ")
nombre = nombre.strip().title()

print("Hola,", nombre)

historial = historial_prestamo()
opcion = ""

while opcion != "9":
    mostrar_menu()
    opcion = input("Selecciona una opción (1-9): ").strip()

    if opcion == "1":
        nuevo_registro(nombre, historial)
    elif opcion == "2":
        simular_abonos_extra()
    elif opcion == "3":
        comparar_prestamos()
    elif opcion == "4":
        evaluar_capacidad_pago()
    elif opcion == "5":
        mostrar_historial(historial)
    elif opcion == "6":
        buscar = input("Ingresa el nombre del usuario a buscar: ").strip()
        buscar_por_usuario(historial, buscar)
    elif opcion == "7":
        nombre = input("Ingresa el nombre del nuevo usuario: ").strip().title()
        print("Usuario cambiado a:", nombre)
    elif opcion == "8":
        confirmar = input("¿Estás seguro de borrar todo el historial? (si/no): ").strip().lower()
        if confirmar == "si":
            historial = borrar_historial()
    elif opcion == "9":
        print()
        print("Gracias", nombre, "por utilizar la calculadora.")
        print("Hasta pronto!!")
    else:
        print("Opción no válida. Por favor elige un número del 1 al 9.")