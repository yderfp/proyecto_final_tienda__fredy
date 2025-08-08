WAREHOUSE = [
    {
        "code": "A001", 
        "name": "pan", 
        "price": 1.5,
        "cantidad": 5
    },
    
    {
        "code": "A002", 
        "name": "leche", 
        "price": 2.5,
        "cantidad": 10
    },
    {
        "code": "A003", 
        "name": "azucar", 
        "price": 4.0,
        "cantidad": 6       
    }
]

SHOPPING_CART = []

def menu():
    print("""
          
    1. Ver catálogo
    2. Agregar producto al carrito
    3. Eliminar producto del carrito
    4. Vaciar carrito
    5. Mostrar carrito
    6. Finalizar compra
    7. Salir

    """)


#opcion 1
def mostrar_productos_en_stock(productos_en_warehouse):
    for productos in productos_en_warehouse:
        print(f"codigo: {productos['code']} / nombre: {productos['name']} / precio: {productos['price']} / cantidad: {productos['cantidad']}")        
#parte de opcion 2
def seleccionar_producto_de_stock(productos_en_warehouse: list):
    while True:
        codigo_ingresado_del_producto = ingresar_codigo_del_producto()
        for productos in productos_en_warehouse:
            if productos['code'] == codigo_ingresado_del_producto:
                print("haz seleccionado", 40 * "-")
                return productos
        
        print(f"no existe: {codigo_ingresado_del_producto}")

#parte de opcion 2
def agregar_producto_al_carrito(producto_seleccionado, cantidad_de_producto, sub_total_producto):
    copia_producto_seleccionado = producto_seleccionado.copy() #sugerencia; separar def copiar
    copia_producto_seleccionado['cantidad'] = cantidad_de_producto
    copia_producto_seleccionado['price'] = sub_total_producto
    SHOPPING_CART.append(copia_producto_seleccionado)
    
#parte de opcion 2
def sub_total_de_cada_producto(producto_seleccionado, cantidad_de_productos):
    sub_total = producto_seleccionado['price'] * cantidad_de_productos
    return sub_total
        
#parte de opcion 2 (se puede reciclar para eliminar)
def ingresar_codigo_del_producto():
    codigo_ingresado = input("ingresa codigo del producto: ")
    return codigo_ingresado

#parte de opcion 2
def ingresar_cantidad_de_productos_compra():
    while True:
            cantidad = input("ingresar cantidad: ").strip()
            if cantidad.isdigit():
                cantidad_de_productos = int(cantidad)
                if cantidad_de_productos > 0:
                    return int(cantidad_de_productos)
                else:
                    print(f"el numero {cantidad_de_productos} tiene que ser mayor a 0")
            else:
                print(f"la '{cantidad}' no es valida")


#opcion 3
def eliminar_producto_del_carrito(carrito_de_compras, codigo_ingresado):
    if not carrito_de_compras:
        print("carrito de compras esta vacio")
        return
    for producto in carrito_de_compras:
        if producto['code'] == codigo_ingresado:
            carrito_de_compras.remove(producto)
            print(f"se ha eliminado el producto '{producto["name"]}' del carrito")

#opcion 3 parte (se puede quitar y reciclar una parte de 'opcion 2')
def ingresar_codigo_para_eliminar_producto():
    codigo_ingresado = input("ingresa codigo para eliminar producto: ")
    return codigo_ingresado

#opcion 4
def vaciar_carrito_de_compras(carrito_de_compras):
    carrito_de_compras.clear()
    print("el carrito fue vaciado")        
     
#opcion 5 apoya a la opcion 6
def mostrar_los_productos_del_carrito(carrito_de_compras):
    total = 0
    for productos in carrito_de_compras:
        print(f"{productos['name']} '(x{productos['cantidad']})' -> S/{productos['price']:.2f}")
        total += productos['price']
    if total != 0:
        print(f"total: S/{total:.2f}\n")     
        
#opcion 6 
def finalizar_compra_de_los_productos(productos_en_warehouse: list, productos_en_carrito: list):
    if not productos_en_carrito:
        print("carrito de compras esta vacio")
        return
    for productos in productos_en_warehouse:
        for producto_carrito in productos_en_carrito:
            if productos['code'] == producto_carrito['code']:
                cantidad_actual = productos['cantidad']
                cantidad_que_resta = producto_carrito['cantidad']    
                productos['cantidad'] = cantidad_actual - cantidad_que_resta 
    print("RESUMEN DE COMPRA:")
    mostrar_los_productos_del_carrito(SHOPPING_CART)
    print("GRACIAS POR TU COMPRA 🧾")
    print("productos actualizados: ", productos_en_warehouse)        


def elegir_opcion_de_menu():
    menu()
    while True:
        opcion_elegida = input("ingrese la accion ha realizar: ")
        if opcion_elegida == "1":
            mostrar_productos_en_stock(WAREHOUSE)
            
        elif opcion_elegida == "2":   
            producto_seleccionado = seleccionar_producto_de_stock(WAREHOUSE)
            cantidad_de_producto = ingresar_cantidad_de_productos_compra()
            sub_total_producto = sub_total_de_cada_producto(producto_seleccionado, cantidad_de_producto)
            agregar_producto_al_carrito(producto_seleccionado, cantidad_de_producto, sub_total_producto)
            print("se ha registrado el producto")
            
        elif opcion_elegida == "3":
            codigo_ingresado_para_eliminar = ingresar_codigo_para_eliminar_producto()
            eliminar_producto_del_carrito(SHOPPING_CART, codigo_ingresado_para_eliminar)
            
        elif opcion_elegida == "4":
            vaciar_carrito_de_compras(SHOPPING_CART)
        elif opcion_elegida == "5":
            mostrar_los_productos_del_carrito(SHOPPING_CART)
        elif opcion_elegida == "6":
            finalizar_compra_de_los_productos(WAREHOUSE, SHOPPING_CART)
        elif opcion_elegida == "7":
            print("gracias por su visita! :D")
            break
        else:
            print("opcion no valida")
    
        
if __name__ == "__main__":
    elegir_opcion_de_menu()