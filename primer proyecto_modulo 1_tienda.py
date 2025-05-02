import sys

WAREHAUSE = [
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

SHPING_CAR =[]

def mostrar_menu():
    print("""
          
    1. Ver catálogo
    2. Agregar producto al carrito
    3. Eliminar producto del carrito
    4. Vaciar carrito
    5. Mostrar carrito
    6. Finalizar compra
    7. Salir

    """)


def mostrar_catalago():
    for producto in WAREHAUSE:
        print(f"codigo: {producto["code"]} / producto: {producto["name"]} / precio S/.{producto["price"]} ")


def add_product_to_shoping_car(codigo_producto):
    for producto in WAREHAUSE:
        if codigo_producto  == producto["code"]:
            cantidad_de_producto = int(input("ingresar cantidad del producto: ")) 
            producto["cantidad"] = cantidad_de_producto 
            SHPING_CAR.append(producto) 
            print(f"el producto {producto["code"]} fue agregado")
                   
        
def eliminar_producto_de_carrito():

    if not SHPING_CAR:
        print("carrito esta vacio")

    
    for producto in SHPING_CAR:
        eliminar_producto = input("ingrese el codigo del producto que desea elimiar: ")
        if eliminar_producto == producto["code"]:
            SHPING_CAR.remove(producto)
            print(f"el producto {producto["code"]} fue eliminado del carrito")

            
def vaciar_completamente_el_carrito():
    if not SHPING_CAR:
        print("carrito esta vacio")
    else:
        SHPING_CAR.clear()
        print("se ha eliminado todos los productos del carrito")
        return SHPING_CAR

def mostrar_carrito():
    if not SHPING_CAR:
        print("carrito esta vacio")
        return
    total = 0.0
    print("\n--- Tu Carrito ---")
    for producto in SHPING_CAR:
        sub_total = producto["cantidad"] * producto["price"]
        print(f"producto: {producto["name"]}  / precio S/.{producto["price"]} x {producto["cantidad"]}")
        print("sub_total", sub_total)
        
        total += sub_total
    print("total de precio",total)
    return total


mostrar_menu() 


while True:
    
    cliente_respuesta = input("eliga un numero: ")
    
    
    if cliente_respuesta == "1":
        mostrar_catalago()
    elif cliente_respuesta == "2":
        agregar_producto_codigo = add_product_to_shoping_car(input("ingresa el codigo del producto que deseas agregar al carrito: "))
        
        continuar = True
        while continuar:
            pregunta = input("deseas agregar otro producto? ")
            if pregunta == "no" or pregunta == "NO":
                continuar = False
            else:
                agregar_producto_codigo = add_product_to_shoping_car(input("ingresa el codigo del producto que deseas agregar al carrito: "))
                
    elif cliente_respuesta == "3":
        #producto_eliminado = eliminar_producto_de_carrito(input("ingrese el codigo del porducto que desea eliminar del carrito: "))
        eliminar_producto_de_carrito()
    elif cliente_respuesta == "4":
        vaciar_completamente_el_carrito()
    elif cliente_respuesta == "5":
        mostrar_carrito()
    elif cliente_respuesta == "6":
        print(SHPING_CAR)
    elif cliente_respuesta == "7":
        sys.exit("gracias por su visita vuelva pronto")
    else:
        print("eleccion fuera de rango o no existe")
    