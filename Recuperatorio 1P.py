def menu():
    print("==============================")
    print("SUPERMERCADO PYTHON MARKET")
    print("==============================")
    print("1. Cargar producto")
    print("2. Mostrar productos")
    print("3. Buscar producto por codigo")
    print("4. Ordenar productos por precio")
    print("5. Mostrar produto con menor stock")
    print("6. Calcular valor total del inventario")
    print("7. Salir")


    opcion = int(input("Ingrese una opción: "))
    return opcion

def imprimir_producto(i,lista_codigos, lista_nombres, lista_precios, lista_stock):
    print(f"Código: {lista_codigos[i]} | Nombre: {lista_nombres[i]} | Precio: ${lista_precios[i]} | Stock: {lista_stock[i]} unidades.")

def cambiar_posicion(lista, i, j):
    lista[i], lista[j] = lista[j], lista[i]

def cargar_producto(lista_codigos, lista_nombres, lista_precios, lista_stock):
    print("\n--- Ingresar Nuevo Producto ---")

    codigo = int(input("Ingrese el código del producto nuevo: "))
    codigo_repetido = True
    while codigo_repetido:
        codigo_repetido = False
        for i in range(len(lista_codigos)):
            if lista_codigos[i] == codigo:
                codigo_repetido = True
        
        if codigo_repetido:
            print(f"Error: El código ya está registrado.")
            codigo = int(input("Ingrese otro código: "))  

    nombre = input("Ingrese el nombre del producto: ")

    precio = float(input("Ingrese el precio por unidad del producto: $ "))  
    while precio < 0:
        print("El precio debe ser mayor a 0, ingrese otro precio") 
        precio = float(input("Ingrese el precio por unidad del producto: $"))

    stock = int(input("Ingrese el stock del producto: "))  
    while stock < 0:
        print("El stock debe ser mayor a 0, ingrese otra cantidad") 
        stock = int(input("Ingrese el stock del producto: "))
    
    lista_codigos.append(codigo)
    lista_nombres.append(nombre)
    lista_precios.append(precio)
    lista_stock.append(stock)

def mostrar_productos(lista_codigos, lista_nombres, lista_precios, lista_stock):
    if len(lista_codigos) == 0:
        print("No hay productos cargados.")
        return
        
    print("--- Productos Cargados ---")
    for i in range(len(lista_codigos)):
        imprimir_producto(i,lista_codigos, lista_nombres, lista_precios, lista_stock)

def buscar_por_codigo(lista_codigos, lista_nombres, lista_precios, lista_stock):
    if len(lista_codigos) == 0:
        print("No hay productos cargados.")
        return

    buscado = int(input("Ingrese el código del producto que busca: "))
    encontrado = False
    for i in range(len(lista_codigos)):
        if lista_codigos[i] == buscado:
            print("¡Producto Encontrado!")
            imprimir_producto(i,lista_codigos, lista_nombres, lista_precios, lista_stock)
            encontrado = True
            break
            
    if not encontrado:
        print("Producto no encontrado.")

def ordenar_por_precio(lista_codigos, lista_nombres, lista_precios, lista_stock):
    if len(lista_codigos) == 0:
        print("No hay productos cargados.")
        return    

    for i in range(len(lista_precios)-1):
        for j in range(i+1,len(lista_precios)):
            if lista_precios[i] > lista_precios[j]:
                cambiar_posicion(lista_codigos, i, j)
                cambiar_posicion(lista_nombres, i, j)
                cambiar_posicion(lista_precios, i, j)
                cambiar_posicion(lista_stock, i, j)

    print("Productos ordenados por precio, de mayor a menor: ")
    for i in range(len(lista_codigos)):
        imprimir_producto(i,lista_codigos, lista_nombres, lista_precios, lista_stock)

def mostrar_menor_stock(lista_codigos, lista_nombres, lista_precios, lista_stock):
    if len(lista_codigos) == 0:
        print("No hay productos cargados.")
        return

    menor_stock = 0

    for i in range(1,len(lista_stock)):
        if lista_stock[i] < lista_stock[menor_stock]:
            menor_stock = i
    print("El producto con menor stock es: ")
    imprimir_producto(menor_stock,lista_codigos, lista_nombres, lista_precios, lista_stock)

def calcular_inventario(lista_nombres, lista_precios, lista_stock):
    if len(lista_nombres) == 0:
        print("No hay productos cargados.")
        return
    
    suma_total = 0

    for i in range(len(lista_precios)):
        subtotal = lista_precios[i] * lista_stock [i]
        suma_total += subtotal
        print(f"El producto: {lista_nombres[i]}, tiene un stock de {lista_stock[i]}, al precio por unidad de ${lista_precios[i]}, dando un total de ${subtotal}")
    
    print(f"El total del inventario es: ${suma_total}")
    
def main():
    lista_codigos = []
    lista_nombres = []
    lista_precios = []
    lista_stock = []

    while True:

        opcion = int(menu())

        match opcion:
            case 1: cargar_producto(lista_codigos, lista_nombres, lista_precios, lista_stock)
            case 2: mostrar_productos(lista_codigos, lista_nombres, lista_precios, lista_stock)
            case 3: buscar_por_codigo(lista_codigos, lista_nombres, lista_precios, lista_stock)
            case 4: ordenar_por_precio(lista_codigos, lista_nombres, lista_precios, lista_stock)
            case 5: mostrar_menor_stock(lista_codigos, lista_nombres, lista_precios, lista_stock)
            case 6: calcular_inventario(lista_nombres, lista_precios, lista_stock)
            case 7:
                print("Saliendo del programa...")
                break
            case _:
                print("Opción inválida.")

main()