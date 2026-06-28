from modelos.producto import Producto
from modelos.cliente import Cliente 
from servicios.restaurante import Restaurante


def main():
    print("=== SISTEMA DE GESTIÓN DE RESTAURANTE ===")

    # Crear instancia del restaurante
    mi_restaurante = Restaurante(nombre="Sabor Casero")

    # Crear productos con todos los datos completos
    producto1 = Producto(codigo=101, nombre="Arroz con Pollo", precio=8.50, disponible=True)
    producto2 = Producto(codigo=102, nombre="Seco de Chivo", precio=10.75, disponible=True)
    producto3 = Producto(codigo=201, nombre="Jugo de Naranja", precio=2.25, disponible=False)

    # Crear clientes con todos los datos completos
    cliente1 = Cliente(id_cliente=1, nombre="María López", telefono="0987654321", es_frecuente=True)
    cliente2 = Cliente(id_cliente=2, nombre="José Martínez", telefono="0991234567", es_frecuente=False)

    # Agregar a las listas
    mi_restaurante.agregar_producto(producto1)
    mi_restaurante.agregar_producto(producto2)
    mi_restaurante.agregar_producto(producto3)

    mi_restaurante.agregar_cliente(cliente1)
    mi_restaurante.agregar_cliente(cliente2)

    # Mostrar información en consola
    print(f"Restaurante: {mi_restaurante.nombre}")
    mi_restaurante.mostrar_productos()
    mi_restaurante.mostrar_clientes()


# Ejecutar el programa
if __name__ == "__main__":
    main()