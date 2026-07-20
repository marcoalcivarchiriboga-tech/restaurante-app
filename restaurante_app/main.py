
from servicios.restaurante import Restaurante
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import cliente

def ejecutar_menu() -> None:
    sistema = Restaurante() 
    while True: # type: ignore
        print("\n=====================================================")
        print("\n--- SISTEMA DEL RESTAURANTE ---")
        print("\n=====================================================") 
        print("1. Registrar Producto")
        print("2. Registrar Bebida")
        print("3. Registrar Cliente")
        print("4. Listar Productos")
        print("5. Listar Clientes")
        print("6. Salir")
        print("=====================================================")
    
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            print("\n--- REGISTRAR PRODUCTO ---")
            codigo = input("Ingrese el código del producto: ").strip()
            nombre = input("Ingrese el nombre del producto: ").strip()
            categoria = input("Ingrese la categoría del producto: ").strip()
            try:
                precio = float(input("Ingrese el precio del producto: ").strip())
                nuevo_producto = Producto(codigo, nombre, categoria, precio)
                if sistema.registrar_producto(nuevo_producto):
                    print("Producto registrado exitosamente.")
                else:
                    print("Error: El producto ya está registrado.")
            except ValueError:
                print("Error: El precio debe ser un número válido.")
    
        elif opcion == "2":
            print("\n--- REGISTRAR BEBIDA ---")
            codigo = input("Ingrese el código de la bebida: ").strip()
            nombre = input("Ingrese el nombre de la bebida: ").strip()
            categoria = input("Ingrese la categoría de la bebida: ").strip()
            try:
                precio = float(input("Ingrese el precio de la bebida: ").strip())
                tipo_de_envase = input("Ingrese el tipo de envase de la bebida: ").strip()
                nueva_bebida = Bebida(codigo, nombre, categoria, precio, tipo_de_envase)
                if sistema.registrar_producto(nueva_bebida):
                    print("Bebida registrada exitosamente.")
                else:
                    print("Error: La bebida ya está registrada.")
            except ValueError:
                print("Error: El precio debe ser un número válido.") 
            
        elif opcion == "3":
            print("\n--- REGISTRAR CLIENTE ---")
            identificacion = input("Ingrese la identificación del cliente (Cedula/ID): ").strip()
            nombre = input("Ingrese el nombre del cliente: ").strip()
            apellido = input("Ingrese el apellido del cliente: ").strip()
            correo = input("Ingrese el correo del cliente: ").strip()
        
            nuevo_cliente = Cliente(identificacion, nombre, apellido, correo)
            if sistema.registrar_cliente(nuevo_cliente):
                print("Cliente registrado exitosamente.")
            else:
                print("Error: El cliente ya está registrado.")
            
        elif opcion == "4":
            print("\n--- LISTA DE PRODUCTOS Y BEBIDAS ---")
            lista_prod = sistema.listar_productos()
            if not lista_prod:
                print("No hay productos registrados.")
            else:
                for producto_info in lista_prod:
                    print(producto_info)

        elif opcion == "5":
            print("\n--- LISTA DE CLIENTES ---")
            lista_cli = sistema.listar_clientes()
            if not lista_cli:
                print("No hay clientes registrados.")
            else:
                for cliente_info in lista_cli:
                    print(cliente_info)    
                
        elif opcion == "6":
            print("Saliendo del sistema. ¡Hasta luego!")
            break
        else:
            print("Opción inválida. Por favor, seleccione una opción válida del 1 al 6.")
        
if __name__ == "__main__":
    ejecutar_menu()
