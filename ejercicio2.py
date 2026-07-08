def mostrar_menu():
    print("""========== MENÚ PRINCIPAL ==========
1. Stock por tipo de uso
2. Búsqueda de insumos por rango de precio
3. Actualizar precio de insumo
4. Agregar insumo
5. Eliminar insumo
6. Salir
====================================""")
def leer_opcion():
    while True:
        try:
            opc = int(input("Ingrese una opcion: "))
        except ValueError:
            print("Error: El valor ingresado debe ser un numero entero")
        else:
            if opc >= 1 and opc <= 6:
                return opc
            else:
                print("Error: Debe ingresar una opcion entre 1-6")
productos = {
    'D001': ['Resina compuesta', 'restauracion', 'obturacion', '3M', True, 'DentalCorp'],
    'D002': ['Guantes de nitrilo', 'proteccion', 'examen', 'SafeMed', False, 'BioInsumos'],
    'D003': ['Anestesia lidocaina', 'anestesia', 'cirugia', 'Septodont', True, 'Farmacentro'],
}
inventario = {
    'D001': [15000, 20],
    'D002': [8500, 50],
    'D003': [25000, 15],
}
def stock_uso(tipo_uso, inventario, productos):
    total = 0
    for clave in productos:
        if productos[clave][2].lower() == tipo_uso.lower():
            total += inventario[clave][1]
    print(f"El total de unidades disponibles es: {total}")
def busqueda_precio(p_min, p_max, inventario, productos):
    resultados = []
    for clave in inventario:
        precio = inventario[clave][0]
        stock = inventario[clave][1]
        if (precio >= p_min and precio <= p_max and stock > 0 ):
            producto = productos[clave][0] + "--" + clave
            resultados.append(producto)
    if len(resultados) == 0:
        print("No hay productos en ese rango de precios.")
    else:
        print("-- Productos encontrados --")
        resultados.sort()
        for producto in resultados:
            print(f"- {producto}")
def buscar_codigo(codigo, inventario):
    for clave in inventario:
        if clave.upper() == codigo.upper():
            return True
    return False
def actualizar_precio(codigo, nuevo_precio, inventario):
    codigo = codigo.upper()
    if buscar_codigo(codigo, inventario):
        inventario[codigo][0] = nuevo_precio
        return True
    return False
