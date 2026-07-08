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
def validar_codigo(codigo):
    if codigo.strip() != "":
        return True
    else:
        return False
def validar_descripcion(descripcion):
    if descripcion.strip() != "":
        return True
    else:
        return False
def validar_categoria(categoria):
    if categoria.strip() != "":
        return True
    else:
        return False
def validar_tipo_uso(tipo_uso):
    if tipo_uso.strip() != "":
        return True
    else:
        return False
def validar_marca(marca):
    if marca.strip() != "":
        return True
    else:
        return False
def validar_es_esteril(es_esteril):
    if es_esteril == "s" or es_esteril == "n":
        return True
    else:
        return False
def validar_proveedor(proveedor):
    if proveedor.strip() != "":
        return True
    else:
        return False
def validar_precio(precio):
    if precio > 0:
        return True
    else:
        return False
def validar_stock(stock):
    if stock >= 0:
        return True
    else:
        return False
def agregar_insumo(codigo, descripcion, categoria, tipo_uso, marca, es_esteril, proveedor, precio, unidades, inventario, productos):
    if buscar_codigo(codigo, inventario):
        return False
    else:
        if es_esteril == "s":
            es_esteril_bool = True
        else:
            es_esteril_bool = False
        productos[codigo.upper()] = [descripcion,categoria,tipo_uso,marca,es_esteril_bool,proveedor]
        inventario[codigo.upper()] = [precio,unidades]
        return True
def eliminar_insumo(codigo,inventario, productos):
    if buscar_codigo(codigo, inventario):
        productos.pop(codigo)
        inventario.pop(codigo)
        return True
    return False