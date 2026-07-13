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

def validar(cat):

    if cat.strip() == "":
        return False
    return True

def validar_unisex(uni):
    if uni == "s":
        return True
    else:
        return False

def validar_precio(precio):
    if precio <= 0:
        return False
    return True

def validar_unidades(unidades):
    if unidades <= 0:
        return False
    return True

def agregar(codigo, nombre, categoria, talla, color, material, unisex, unidades, precio):
    
    return 11


def validar_agregar_prenda(cat, uni, precio, agregar_prenda):

    codigo = str(input("Ingrese el codigo: "))
    if not validar(cat):
        return 1
    for elementos in agregar_prenda.keys():
        if cat == elementos:
            return 2
    nombre = str(input("Ingrese el nombre de la prenda: "))
    if not validar(cat):
        return 3
    categoria = str(input("Ingrese la categoria: "))
    if not validar(cat):
        return 4
    talla = str(input("Ingrese la talla: "))
    if not validar(cat):
        return 5
    color = str(input("Ingrese el color: "))
    if not validar(cat):
        return 6
    material = str(input("Ingrese el material: "))
    if not validar(cat):
        return 7
    unisex = input("Es unisex(s/n): ")
    if not validar_unisex(uni):
        return 8
    if unisex == "s":
        unisex = True
    else:
        unisex = False
    unidades = str(input("Ingrese las unidades: "))
    if not validar_unidades(unidades):
        return 9
    precio = int(input("Ingrese el precio: "))
    if not validar_precio(precio):
        return 10
    agregar(codigo, nombre, categoria, talla, color, material, unisex, unidades, precio)
    return 11
    
def buscar_prenda(prenda, lista_prendas, ropa):
    prenda = prenda.lower().strip()
    if prenda == "":
        return
    total = 0
    for codigo in lista_prendas.keys():
        lista = ropa[codigo]
        if lista[1] == prenda:
            lista_2 = ropa[]
            total += int(lista2[1])
        if total == 0:
            return "error"
        return total

def buscar_precio(p_min, p_max, prenda, lista_prendas, ropa):
    lista = []
    try:
        p_min = int(p_min)
        p_max = int (p_max)
    except ValueError:
        return 1
    if p_min < p_max:
        return 2
    for codigo in lista_prendas.keys():
        lista = lista_prendas[codigo]
        if p_min <= int(lista[0]):
    if lista = 








def main():
    dic1 = {}
    dic2 = {}

    while op != 6:
        menu()
        
        op = opcion()

        match op:

            case 1:
                categoria = str(input("Ingrese la categoria a buscar: "))
                resultado = buscar_prenda(prenda, lista_prendas, ropa):
                match resultado:
                    case 1:
                        continue
                    
                    case "error":
                        print("No se encontro la categoria.")

                    case _:
                        for elemento in resultado:
                            print(elemento)

            case 2:
                continue



            case 3:
                agregar = validar_agregar_prenda()
                match agregar:
                    case 1:
                        print("El codigo no puede estar vacio")

                    case 2:
                        print("Error. el codigo ya existe")

                    case 3:
                        print("El nombre no puede estar vacio")

                    case 4:
                        print("La categoria no puede estar vacia")

                    case 5:
                        print("La talla no puede estar vacia")

                    case 6:
                        print("El color no puede estar vacio")

                    case 7:
                        print("El material no puede estar vacio")

                    case 8:
                        print("Ingrese una opcion valida")

                    case 9:
                        print("Tiene que ser un numero entero o mayor que cero")
                        
                    case 10:
                        print("Tiene que ser un numero entero o mayor que cero")

                    case 11:
                        
                        print("Prenda agregada")


            case 4:
                continue


            case 5:
                continue


            case 6:
                print("Saliendo. . .")
                break

            case _:
                print("Ingrese una opcion valida")
main()