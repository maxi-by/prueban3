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