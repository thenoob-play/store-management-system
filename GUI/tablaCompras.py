import customtkinter as ctk
from LogicaApp.noc import*

def datos_para_tabla (parent, producto, cliente):
    
 
    Mostra_cliente(parent , cliente)
    MostrarTabla_encabezado(parent ,producto , cliente)
    

def Mostra_cliente(parent , cliente):
    
    ctk.CTkLabel(
        parent,
        text= f"sñr@: {cliente[0]}"  
    ).place(x= 500 , y=40)  
 
    
def MostrarTabla_encabezado(parent, producto , cliente):

    # 🔥 LIMPIAR SI YA EXISTE
    for widget in parent.winfo_children():
        if isinstance(widget, ctk.CTkFrame) and widget.winfo_x() == 50:
            widget.destroy()

    FramePrincipal = ctk.CTkFrame(
        parent,
        width=760,
        height=450,
        corner_radius=10,
        fg_color="#101014"
    )
    FramePrincipal.place(x=50, y=80)
    FramePrincipal.pack_propagate(False)

    FrameTitulo = ctk.CTkFrame(
        FramePrincipal,
        fg_color="#1f1f23",
        corner_radius=0,
        height=40
    )
    FrameTitulo.pack(fill="x", pady=11)

    ctk.CTkLabel(FrameTitulo, text="Nombre De Los Productos", width=250).grid(row=0, column=0, padx=10)
    ctk.CTkLabel(FrameTitulo, text="Precio Unitario", width=150).grid(row=0, column=1)
    ctk.CTkLabel(FrameTitulo, text="Cantidad", width=150).grid(row=0, column=2)
    ctk.CTkLabel(FrameTitulo, text="Precio Total", width=150).grid(row=0, column=3)

    MostrarTabla_Producto(FramePrincipal, producto, parent , cliente)



def MostrarTabla_Producto(FramePrincipal, producto, parent , cliente):

    # 🔥 LIMPIAR SOLO CONTENIDO (no encabezado)
    for widget in FramePrincipal.winfo_children():
        if isinstance(widget, ctk.CTkScrollableFrame) or widget.winfo_y() > 60:
            widget.destroy()

    precioTotal = 0
    cantidadProducto = 0

    framProducto = ctk.CTkScrollableFrame(
        FramePrincipal,
        height=320
    )
    framProducto.pack(fill="x", pady=5)

    for item in producto:
        nombre = item["producto"][0]
        precio = item["producto"][2]
        cantidad = item["cantidad"]

        totalProducto = CalcularPrecio(cantidad, precio)
        precioTotal += totalProducto
        cantidadProducto += cantidad

        fila = ctk.CTkFrame(
            framProducto,
            corner_radius=0,
            fg_color="#2a2a2e"
        )
        fila.pack(fill="x", pady=5)

        ctk.CTkLabel(fila, text=nombre, width=250).grid(row=0, column=0, padx=10)
        ctk.CTkLabel(fila, text=precio, width=150).grid(row=0, column=1)
        ctk.CTkLabel(fila, text=cantidad, width=150).grid(row=0, column=2)
        ctk.CTkLabel(fila, text=totalProducto, width=150).grid(row=0, column=3)

    filaresultado = ctk.CTkFrame(
        FramePrincipal,
        fg_color="#1f1f23"
    )
    filaresultado.place(x=400, y=420)

    ctk.CTkLabel(
        filaresultado,
        text=f"CANTIDAD: {cantidadProducto}  TOTAL: {precioTotal}"
    ).pack()

    Label_informativos(parent, precioTotal)
    box_boton(parent, precioTotal, producto , cliente)

    
    
    
##### datos de compra y otras cosas 

def Label_informativos (parent , precio):
    ctk.CTkLabel(
       parent,
       text="Metodo De Pago" 
    ).place(x=850 ,y=120)
        
    ctk.CTkLabel(
       parent,
       text="valor a pagar" 
    ).place(x=850 ,y=220)  
    
    precio_formateado = f"{precio:,.0f}".replace(",", ".")

    ctk.CTkLabel(
        parent,
        text=f"${precio_formateado} COP",
        font=("Arial", 30)
    ).place(x=850, y=250)
    
    
    ctk.CTkLabel(
       parent,
       text="""""SI, Es En Efectivo Escriba 
       La Cantidad """ 
    ).place(x=850 ,y=320)    
    

def box_boton(parent , precio , producto , cliente):
    opcPago = ["Efectivo", "Tarjeta", "Transferencia" , "Fiar"]    
    
    MetodoPagoBox = ctk.CTkComboBox(
        parent,
        values=opcPago,
        width=200
    )
    MetodoPagoBox.place(x=850, y=150)
    
    CantidadCliente = ctk.CTkEntry(
        parent,
        width=200,
    ) 
    CantidadCliente.place(x=850 , y=370)
    
    btonFinalizarPago = ctk.CTkButton(
        parent,
        width=200 , 
        height=50,
        text="Finalizar Pago",
        command=lambda: VerificacionDePago(parent,MetodoPagoBox , precio , CantidadCliente , producto , cliente)
    )
    btonFinalizarPago.place(x=850 , y=450)


def VerificacionDePago(parent , metodoPago , precio , pagoCliente , producto , cliente):
    ventanaVerificacion = ctk.CTkToplevel(parent) 
    ventanaVerificacion.title("")
    ventanaVerificacion.resizable(False, False)
    ventanaVerificacion.overrideredirect(True)
    ventanaVerificacion.configure(fg_color="#3D3D42")

    w, h = 500, 400
    x = (ventanaVerificacion.winfo_screenwidth() // 2) - (w // 2)
    y = (ventanaVerificacion.winfo_screenheight() // 2) - (h // 2)
    ventanaVerificacion.geometry(f"{w}x{h}+{x+110}+{y+100}")

    # 🔘 BOTÓN CERRAR (OBLIGATORIO)
    def salir():
        ventanaVerificacion.destroy()

    ctk.CTkButton(
        ventanaVerificacion,
        text="✕",
        width=10,
        fg_color="transparent",
        text_color="white",
        border_color="#CDCDD1",
        border_width=1,
        command=salir
    ).place(x=450, y=4)
    metodo = metodoPago.get()
    if metodo == "Efectivo":
        
        MedotoEfectico (ventanaVerificacion ,precio , pagoCliente , producto , cliente)
    elif metodo == "Tarjeta":
        pass
    elif metodo == "Transferencia":
        pass
    
    elif metodo == "Fiar":
        pass
    
    else:
        pass
    
    ventanaVerificacion.grab_set()
    
def MedotoEfectico (parent ,deuda , pagoCliente , producto , cliente):
    ctk.CTkLabel(
        parent , 
        text="El Cambio Del Cliente es : "
    ).pack(side="top")    
    
    resultado = Darcambio(float(pagoCliente.get()) , float(deuda))
    if resultado is False:
        ctk.CTkLabel(
            parent,
            text=f"falta dinero COP",
            font=("Arial", 40)
        ).pack(side="top" , pady = 50)
    
    else:      
        
        precio_formateado = f"{resultado:,.0f}".replace(",", ".")

        ctk.CTkLabel(
            parent,
            text=f"${precio_formateado} COP",
            font=("Arial", 40)
        ).pack(side="top" , pady = 50)
        
        
        for item in producto:
            productocom = item["producto"]
            cantidad = item["cantidad"]
            id_producto = item["idProducto"]
            
        
            LogicaDeCompra(id_producto,productocom,cantidad)
            
        Trabajador =BuscarCuentasActivas("Trabajadores" , "activo")  
        ComprasTrabajador(Trabajador , deuda)  
        ContadorDeCompras(cliente , deuda)
        
        
        


    