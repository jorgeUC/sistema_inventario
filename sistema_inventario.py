# sistema_inventario.py
# Sistema básico de inventario con Programación Orientada a Objetos (POO)

class Producto:
    def __init__(self, nombre: str, precio: float, cantidad: int):
        if not nombre.strip():
            raise ValueError("El nombre del producto no puede estar vacío.")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        if cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        
        self.nombre = nombre
        self.precio = precio
        self.cantidad = cantidad

    def actualizar_precio(self, nuevo_precio: float):
        if nuevo_precio < 0:
            raise ValueError("El precio no puede ser negativo.")
        self.precio = nuevo_precio

    def actualizar_cantidad(self, nueva_cantidad: int):
        if nueva_cantidad < 0:
            raise ValueError("La cantidad no puede ser negativa.")
        self.cantidad = nueva_cantidad

    def calcular_valor_total(self):
        return self.precio * self.cantidad

    def __str__(self):
        return f"Producto: {self.nombre} | Precio: ${self.precio:.2f} | Cantidad: {self.cantidad} | Valor total: ${self.calcular_valor_total():.2f}"


class Inventario:
    def __init__(self):
        self.productos = []

    def agregar_producto(self, producto: Producto):
        # Si el producto ya existe, actualiza la cantidad
        existente = self.buscar_producto(producto.nombre)
        if existente:
            existente.actualizar_cantidad(existente.cantidad + producto.cantidad)
            print(f"\n✅ Producto existente actualizado: {existente.nombre}")
        else:
            self.productos.append(producto)
            print(f"\n✅ Producto agregado: {producto.nombre}")

    def buscar_producto(self, nombre: str):
        for p in self.productos:
            if p.nombre.lower() == nombre.lower():
                return p
        return None

    def calcular_valor_inventario(self):
        return sum(p.calcular_valor_total() for p in self.productos)

    def listar_productos(self):
        if not self.productos:
            print("\n📦 No hay productos en el inventario.")
        else:
            print("\n📋 Lista de productos:")
            for p in self.productos:
                print("  -", p)


def menu_principal(inventario: Inventario):
    while True:
        print("\n=== SISTEMA DE INVENTARIO ===")
        print("1. Agregar producto")
        print("2. Buscar producto")
        print("3. Listar productos")
        print("4. Calcular valor total del inventario")
        print("5. Salir")

        opcion = input("\nSeleccione una opción: ")

        try:
            if opcion == "1":
                nombre = input("Nombre del producto: ").strip()
                precio = float(input("Precio: "))
                cantidad = int(input("Cantidad: "))

                producto = Producto(nombre, precio, cantidad)
                inventario.agregar_producto(producto)

            elif opcion == "2":
                nombre = input("Ingrese el nombre del producto a buscar: ").strip()
                producto = inventario.buscar_producto(nombre)
                if producto:
                    print("\n🔎 Producto encontrado:")
                    print(producto)
                else:
                    print("\n⚠️ Producto no encontrado.")

            elif opcion == "3":
                inventario.listar_productos()

            elif opcion == "4":
                total = inventario.calcular_valor_inventario()
                print(f"\n💰 Valor total del inventario: ${total:.2f}")

            elif opcion == "5":
                print("\n👋 Saliendo del sistema. ¡Hasta luego!")
                break

            else:
                print("\n⚠️ Opción no válida. Intente nuevamente.")

        except ValueError as e:
            print(f"\n❌ Error: {e}")
        except Exception as e:
            print(f"\n❌ Error inesperado: {e}")


if __name__ == "__main__":
    inventario = Inventario()
    menu_principal(inventario)
