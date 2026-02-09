import customtkinter as ctk

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class Carrito(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Carrito de Compras")
        self.geometry("500x400")

        self.productos = []  # modelo de datos

        # ---------- CONTENEDOR PRINCIPAL ----------
        self.container = ctk.CTkFrame(self)
        self.container.pack(fill="both", expand=True, padx=20, pady=20)

        # ---------- HEADER ----------
        header = ctk.CTkFrame(self.container, fg_color="#1f1f23")
        header.pack(fill="x")

        ctk.CTkLabel(header, text="Producto", width=200).grid(row=0, column=0, padx=10)
        ctk.CTkLabel(header, text="Cantidad", width=100).grid(row=0, column=1)
        ctk.CTkLabel(header, text="", width=50).grid(row=0, column=2)

        # ---------- LISTA ----------
        self.lista_frame = ctk.CTkFrame(self.container)
        self.lista_frame.pack(fill="both", expand=True, pady=10)

        # ---------- BOTÓN DE PRUEBA ----------
        ctk.CTkButton(
            self,
            text="Agregar producto",
            command=lambda: self.agregar_producto("Producto X", 1)
        ).pack(pady=10)

    # ---------- AGREGAR ----------
    def agregar_producto(self, nombre, cantidad):
        fila = ctk.CTkFrame(self.lista_frame, fg_color="#2a2a2e")
        fila.pack(fill="x", pady=4)

        lbl_nombre = ctk.CTkLabel(fila, text=nombre, width=200, anchor="w")
        lbl_nombre.grid(row=0, column=0, padx=10)

        entry_cantidad = ctk.CTkEntry(fila, width=80, justify="center")
        entry_cantidad.insert(0, str(cantidad))
        entry_cantidad.grid(row=0, column=1)

        btn_eliminar = ctk.CTkButton(
            fila,
            text="❌",
            width=40,
            fg_color="#c0392b",
            hover_color="#e74c3c",
            command=lambda: self.eliminar_producto(fila)
        )
        btn_eliminar.grid(row=0, column=2, padx=10)

        self.productos.append((nombre, entry_cantidad))

    # ---------- ELIMINAR ----------
    def eliminar_producto(self, fila):
        fila.destroy()


if __name__ == "__main__":
    app = Carrito()
    app.mainloop()
      