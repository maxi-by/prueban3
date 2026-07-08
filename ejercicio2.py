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
def agregar_insumo(codigo, descripcion, categoria, tipo_uso, marca, es_esteril, proveedor, precio, stock, inventario, productos):
    if buscar_codigo(codigo, inventario):
        return False
    else:
        if es_esteril == "s":
            es_esteril_bool = True
        else:
            es_esteril_bool = False
        productos[codigo.upper()] = [descripcion,categoria,tipo_uso,marca,es_esteril_bool,proveedor]
        inventario[codigo.upper()] = [precio,stock]
        return True
def eliminar_insumo(codigo,inventario, productos):
    if buscar_codigo(codigo, inventario):
        productos.pop(codigo)
        inventario.pop(codigo)
        return True
    return False
def main():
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
    while True:
        mostrar_menu()
        opc = leer_opcion()
        match opc:
            case 1:
                tipo_uso = input("Ingrese el tipo de uso: ")
                stock_uso(tipo_uso,inventario,productos)
            case 2:
                try:
                    p_min = int(input("Ingrese el precio minimo: "))
                    p_max = int(input("Ingrese el precio maximo: "))
                    busqueda_precio(p_min, p_max, inventario, productos)
                except ValueError:
                    print("Debe ingresar valores enteros")
            case 3:
                while True:
                    codigo = input("Ingrese el codigo de insumo: ")
                    try:
                        precio = int(input("Ingrese nuevo precio: "))
                        if actualizar_precio(codigo, precio, inventario):
                            print("Precio actualizado")
                        else:
                            print("El código no existe")
                    except ValueError:
                        print("Error: El valor ingresado debe ser un numero entero")
                    continuar = input("¿Desea actualizar otro precio (s/n)?:")
                    if continuar != "s":
                        break
            case 4:
                codigo = input("Ingrese el codigo del insumo: ")
                if not validar_codigo(codigo) or buscar_codigo(codigo, inventario):
                    print("Error: Debe ingresar un codigo o este mismo ya existe")
                    continue
                descripcion = input("Ingrese descripcion: ")
                if not validar_descripcion(descripcion):
                    print("Error: Debe ingresar una descripcion")
                    continue
                categoria = input("Ingrese categoria: ")
                if not validar_categoria(categoria):
                    print("Error: Debe ingresar una categoria")
                    continue
                tipo_uso = input("Ingrese tipo de uso: ")
                if not validar_tipo_uso(tipo_uso):
                    print("Error: Debe ingredar el tipo de uso del insumo")
                    continue
                marca = input("Ingrese marca: ")
                if not validar_marca(marca):
                    print("Error: Debe ingresar la marca del insumo")
                    continue
                es_esteril = input("¿Es esteril? (s/n): ")
                if not validar_es_esteril(es_esteril):
                    print("Error: Debe indicar si el insumo es o no esteril")
                    continue
                proveedor = input("Ingrese proveedor: ")
                if not validar_proveedor(proveedor):
                    print("Error: Debe ingredar el proveedor del insumo")
                    continue
                try:
                    precio = int(input("Ingrese precio: "))
                    stock = int(input("Ingrese unidades: "))
                    if validar_precio(precio) and validar_stock(stock):
                        agregar_insumo(codigo, descripcion, categoria, tipo_uso, marca, es_esteril, proveedor, precio, stock, inventario, productos)
                        print("Insumo agregado")
                    else:
                        print("El código ya existe")
                except ValueError:
                    print("Error: El precio debe debe ser mayor a 0 y el stock debe ser mayor o igual a 0")
            case 5:
                codigo = input("Ingrese el codigo del insumo: ")
                if eliminar_insumo(codigo, inventario, productos):
                    print("Insumo eliminado")
                else:
                    print("El código no existe")
            case 6:
                print("Programa finalizado.")
                break
main()