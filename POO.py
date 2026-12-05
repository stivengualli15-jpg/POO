class Producto:
    def __init__(self, codigo: str, nombre: str, precio: float, stock: int):
        # Atributos de instancia (mínimo 3 requeridos)
        self.codigo = codigo
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def mostrar_informacion(self) -> None:
        print(f"Código: {self.codigo} | Producto: {self.nombre}")
        print(f"Precio unitario: ${self.precio:.2f} | Stock disponible: {self.stock} unidades")
        print("-" * 55)
    def registrar_venta(self, cantidad: int) -> None:
        if cantidad <= 0:
            print(f"[Error] La cantidad a vender de '{self.nombre}' debe ser mayor a cero.")
        elif cantidad <= self.stock:
            self.stock -= cantidad
            total = cantidad * self.precio
            print(f"[Venta] Se vendieron {cantidad} unidad(es) de '{self.nombre}'. Total: ${total:.2f}")
        else:
            print(f"[Aviso] Stock insuficiente para '{self.nombre}'. Disponible: {self.stock} unidades.")
    def reabastecer(self, cantidad: int) -> None:
        if cantidad > 0:
            self.stock += cantidad
            print(f"[Ingreso] Se agregaron {cantidad} unidad(es) a '{self.nombre}'. Nuevo stock: {self.stock}")
        else:
            print("[Error] La cantidad de reabastecimiento debe ser positiva.")
if __name__ == "__main__":
    # Creación de al menos dos objetos diferentes a partir de la clase Producto
    producto_1 = Producto("PRD-001", "Laptop Lenovo ThinkPad", 850.00, 10)
    producto_2 = Producto("PRD-002", "Mouse Inalámbrico Logitech", 25.50, 30)
    print("=== ESTADO INICIAL DEL INVENTARIO ===")
    producto_1.mostrar_informacion()
    producto_2.mostrar_informacion()
    print("\n=== OPERACIONES REALIZADAS ===")
    producto_1.registrar_venta(3)
    producto_2.registrar_venta(5)
    producto_2.reabastecer(10)
    print("\n=== ESTADO FINAL DEL INVENTARIO ===")
    producto_1.mostrar_informacion()
    producto_2.mostrar_informacion()