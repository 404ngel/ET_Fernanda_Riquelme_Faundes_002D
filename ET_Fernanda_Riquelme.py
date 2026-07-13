def menu():
    print('''========== MENÚ PRINCIPAL ==========
1. Unidades por categoría
2. Búsqueda de prendas por rango de precio
3. Actualizar precio de prenda
4. Agregar prenda
5. Eliminar prenda
6. Salir
=====================================
''')

def opcion():
    
    try:

        op = int(input("Ingrese opción: "))

    except ValueError:
        return
    if not 1 <= op <= 6:
        return
        
    return op

def main():
    dic1 = {}
    dic2 = {}

    op = opcion 
    while op != 6:
        menu()
        
        op = opcion()

        match op:

            case 1:
                continue
            case 2:
                continue
            case 3:
                continue
            case 4:
                continue
            case 5:
                continue
            case 6:
                print("Saliendo. . .")
                break
            case _:
                print("Ingrese una opcion valida")
