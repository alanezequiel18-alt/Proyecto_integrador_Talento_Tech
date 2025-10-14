#Productos almacenados
productos=[]



#Funciones

def agregar_producto() : 
    nombre=input("Ingrese el nombre del producto que desea agregar:\n").strip().lower()
    categoria=input("Ingrese la categoría del producto:\n").strip().lower()
    
    while True:
        try:
            precio = int(input("Ingrese el precio del producto: $"))
            break
        except ValueError:
            print("Por favor ingrese un número válido para el precio.")

    producto = {
    "nombre": nombre,
    "categoria": categoria,
    "precio": precio
    }

    productos.append(producto)
    print(f"El producto {producto} ha sido agregado exitosamente.\n")
    menu_principal()
    

    
def mostrar_producto() :
    if not productos:
        print("\n No hay productos en el listado.\n")
        return
    for p in productos:
        print(f"\n {p['nombre']} - Categoría: {p['categoria']} - Precio: ${p['precio']:.2f}\n") 
    menu_principal()

    
def buscar_producto_listado() :
    nombre=input("Ingrese el nombre del producto que desea buscar\n").strip().lower()
    encontrados=[]
    for p in productos: 
        if nombre in p["nombre"]:
            encontrados.append(p)
    
    if encontrados:
        for p in encontrados:
            print(f"\n {p['nombre']} - Categoría: {p['categoria']} - Precio: ${p['precio']:.2f}\n")
    else:
        print(f"\n No se encontró el producto '{nombre}'.\n")
    menu_principal()
    
def eliminar_producto_listado():
    producto=input("Ingrese el nombre  del producto que desea eliminar ").strip().lower()
    
    for p in productos:
        if p["nombre"]==producto:
            while True:
                confirmacion = input(f"¿Está seguro que desea eliminar '{producto}'? (si/no): ").strip().lower()
                if confirmacion == "no":
                    print("\nEl producto no ha sido eliminado.\n")
                    return 
                elif confirmacion == "si":
                    productos.remove(p)
                    print(f"\n El producto '{producto}' ha sido eliminado.\n")
                    return
                else:
                    print("No entendí tu respuesta. Por favor ingresá 'si' o 'no'.")
                    
            
    
    else:
       
        print(f"\nNo se encontró el producto '{producto}'.\n")
        menu_principal()

        
def menu_principal():
    while True:
        print("Sistema de Gestión Básica De Productos \nElegi una opcion:" )

        print("1. Agregar producto")
        print("2. Mostrar productos")
        print("3. Buscar producto")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("")

        if not opcion.isdigit():
            print("Opción inválida. Intenta de nuevo.\n")
            continue
        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_producto()
        elif opcion == "3":
            buscar_producto_listado()
        elif opcion == "4":
            eliminar_producto_listado()
        elif opcion == "5":
            print("Usted salio del programa. ¡Hasta luego!")
            break
        else: 
            print("Debes ingresar un número del 1 al 5.\n")

menu_principal()