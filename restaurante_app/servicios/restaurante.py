from typing import List
from modelos.producto import Producto
from modelos.bebida import Bebida
from modelos.cliente import cliente

class Restaurante:
    def __init__(self) -> None:
        self.productos: List[Producto] = []
        self.clientes: List[cliente] = []
        
    def registrar_producto(self, producto: Producto) -> bool:
        for item in self.productos:
            if item.codigo == producto.codigo:
                return False  # Producto ya registrado
        self.productos.append(producto)
        return True  # Producto registrado exitosamente
    
    def registrar_cliente(self, cliente: cliente) -> bool:
        for item in self.clientes:
            if item.identificacion == cliente.identificacion:
                return False  # Cliente ya registrado
        self.clientes.append(cliente)
        return True  # Cliente registrado exitosamente
    
    def listar_productos(self) -> List[str]:
        return [producto.mostrar_informacion() for producto in self.productos]

    def listar_clientes(self) -> List[str]:
        return [cliente.mostrar_informacion() for cliente in self.clientes]
    