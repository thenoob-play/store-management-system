import customtkinter as ctk
from tkinter import filedialog
from PIL import Image
import os
import shutil

from BaseData.Funciones import BuscarProducto , ContarElementos , ModificarProducto , InsrtProducto,jBuscarCliente
from LogicaApp.noc import *

from GUI.VentanaCompra import abrir_ventana_compra

# ---------------- CONFIG ----------------
IMAGES_DIR = "images"

os.makedirs(IMAGES_DIR, exist_ok=True)
NombreTienda = "tienda"

class App(ctk.CTk):
    
    
    def __init__(self):
        super().__init__()
        
        self.ProductoMos = 24
        self.InicioProducto = 0
        
        
        self.lista_visible = False
        self.listaPro = None
        
        self.estadoBtnSalir = False
        
        self.NombrePRoductos = []
        self.texto_lista = ctk.StringVar(value="")
        
        self.CantidadProducto = []
        self.TextVCantidad = ctk.StringVar(value="")
        self.contadorProductos = ctk.IntVar(value=0)

        
        self._imagenes_productos = []
        
     
        self.ListaProductos = []
        
        self.producto = []
        

        ancho = 1400
        alto = 700

        # Obtener tamaño de pantalla
        pantalla_ancho = self.winfo_screenwidth()
        pantalla_alto = self.winfo_screenheight()
        
        # Calcular posición centrada
        x = (pantalla_ancho // 2) - (ancho // 2)
        y = (pantalla_alto // 2) - (alto // 2)

        # Aplicar geometría centrada
        self.geometry(f"{ancho}x{alto}+{x}+{y}")
        
        ctk.set_appearance_mode("system")
        ctk.set_default_color_theme("blue")

        self.base()


    def Buscar(self):
            VentanaEmergente = ctk.CTkToplevel(self)
            VentanaEmergente.title("")
    
            VentanaEmergente.resizable(False,False)
                
            VentanaEmergente.overrideredirect(True) 
                
            VentanaEmergente.update_idletasks()
            w = 200
            h = 200
            x = (VentanaEmergente.winfo_screenwidth() // 2) - (w // 2)
            y = (VentanaEmergente.winfo_screenheight() // 2) - (h // 2)
            VentanaEmergente.geometry(f"{w}x{h}+{x}+{y}")
        

            def salir ():
                    VentanaEmergente.destroy()
                
            btonSalir = ctk.CTkButton(
                    VentanaEmergente,
                    text="✕",
                    width=10,
                    fg_color="transparent",
                    text_color="white",
                    border_color="#CDCDD1",
                    border_width=1,
                    command=salir
                )
            btonSalir.place(x=170, y=4)   
        
            productoBuscar = self.cajaBusqueda.get()
            producto = LbuscarProducto(productoBuscar)
            if producto == None:
                text1 = ctk.CTkLabel(VentanaEmergente, text=f"""no encontramos el producto {productoBuscar} """)
                text1.place(x=0,y=50)
            else:    
                print(producto)
                infoPro = f"""
    NOMBRE : {producto[0]}
    ID : {producto[1]}
    PRECIO : {producto[2]}
    CANTIDAD : {producto[3]}
                """
                
                
                
                
                
                
                
                def prueba(num_boton, producto, entry_cantidad):
                    cantidad = entry_cantidad.get().strip()

                    if not cantidad.isdigit() or int(cantidad) <= 0:
                        return
                    
                    NUM_Negativo = ControlNumNegativos(cantidad , num_boton)
                    if NUM_Negativo:
                        self.mostrar_error(f"NO hay suficiente cantidad de {producto[0]} ")
                    else:    

                        self.resul = 2#LogicaDeCompra(num_boton,producto,cantidad)
                        
                        self.producto.append({
                            "producto": producto,
                            "cantidad": int(cantidad),
                            "idProducto": num_boton
                        })
                        

                        self.NombrePRoductos.append(producto[0])
                        self.texto_lista.set("\n".join(self.NombrePRoductos))

                        self.CantidadProducto.append(cantidad)
                        self.TextVCantidad.set("\n".join(self.CantidadProducto))
                        self.contadorProductos.set(len(self.NombrePRoductos))
                    
                    

                if producto == None:
                    text1 = ctk.CTkLabel(VentanaEmergente, text=f"""no encontramos ningun producto con el id {productoBuscar} """)
                    text1.pack(side="top")
                else:
                    # --- CONTENIDO ---
                    label = ctk.CTkLabel(VentanaEmergente, text=f"Producto {productoBuscar}",fg_color="#4E5C6E",corner_radius=4)
                    label.pack(side="top", fill="x")
                    
                    InfoProducto= ctk.CTkLabel(VentanaEmergente,text=infoPro)
                    InfoProducto.pack(padx=20)
                    
                    cantidad = ctk.CTkEntry(
                            VentanaEmergente,
                            width=100,
                            height= 10,
                            border_color="#303235",
                            corner_radius=10 
                        )
                    cantidad.pack(side="top")
                        
                    bton = ctk.CTkButton(
                        VentanaEmergente,
                        text="Agregar al carrito",
                        height=35,
                        command=lambda n=productoBuscar, t=cantidad: prueba(
                            n,
                            BuscarProducto("Producto", n),
                            t
                        )
                    )
                    bton.pack(side="bottom",fill="x")
                    
                def salir ():
                    VentanaEmergente.destroy()
                
                btonSalir = ctk.CTkButton(
                    VentanaEmergente,
                    text="✕",
                    width=10,
                    fg_color="transparent",
                    text_color="white",
                    border_color="#CDCDD1",
                    border_width=1,
                    command=salir
                )
                btonSalir.place(x=170, y=4)             
                    

                    
                
                VentanaEmergente.grab_set()


    def base(self):
        
        self.compraEcha = True
        
        
        # --- PANEL SUPERIOR ---
        self.cuadrado11 = ctk.CTkFrame(
            self,
            height=90,
            
            fg_color="#101014",
            corner_radius=0
        )
        self.cuadrado11.pack(side="top", fill="x")
        self.cuadrado11.pack_propagate(False)

        # --- PANEL IZQUIERDO ---
        self.cuadrado1 = ctk.CTkFrame(
            self,
            width=190,
            fg_color="#101014",
            corner_radius=0
        )
        self.cuadrado1.pack(side="left", fill="y")

        # --- CONTENEDOR SUPERIOR ---
        barra = ctk.CTkFrame(self.cuadrado11, fg_color="transparent")
        barra.pack(fill="x")

        # Configurar columnas
        barra.grid_columnconfigure(0, weight=0)   
        barra.grid_columnconfigure(1, weight=1)   
        barra.grid_columnconfigure(2, weight=0)  
        barra.grid_columnconfigure(3, weight=0)  

        # --- ICONO IZQUIERDA ---
        icono = ctk.CTkLabel(barra, text="📷   "+NombreTienda)
        icono.grid(row=0, column=0, padx=20)

        # --- TEXTBOX CENTRADO ---
        self.cajaBusqueda = ctk.CTkEntry(
            barra,
            width=450,
            height=45,
            border_color="#202024",
            border_width=1,
            corner_radius=15
        )
        self.cajaBusqueda.grid(row=0, column=1, padx=130, pady=30, sticky="w")
        self.resul = ""
        
               
        
        # --- BOTÓN BUSCAR (justo a la derecha) ---
        BotonBuscar = ctk.CTkButton(barra, text="🔍", width=50, command=self.Buscar)
        BotonBuscar.grid(row=0, column=1, padx=20)

        # --- BOTÓN CUENTA (extrema derecha) ---
        BotonCuenta = ctk.CTkButton(barra, text="≡", width=50, command=self.AjustesYCuenta)
        BotonCuenta.grid(row=0, column=3, padx=20)

        # --- abrir cosas ---
        
        self.BtonLaterales()
        self.Carrito()


    def BtonLaterales(self):
        self.btonPrecion = False  # estado inicial
        self.btonprecionado = False
        
        def aparecer():
            # INTERRUPTOR
            self.btonPrecion = not self.btonPrecion
            if self.btonPrecion:
                self.scrol()
                self.Productos()
                self.BontonLista()
                
                self.FrameAggrProductos.destroy() 
                  
                self.btonprecionado = False
                print("ENCENDIDO")
            else:
                
                self.canvas.destroy()
                self.scrollbar.destroy()
                

        btonInicio = ctk.CTkButton(
            self.cuadrado1,
            width=200,
            height=42,
            text="Inicio",
            text_color="#F1F1F1",
            fg_color="#101014",
            command=aparecer
        )
        btonInicio.place(x=0, y=30)
        
        def AggraProducto():
            
            self.btonprecionado = not self.btonprecionado
            
            if self.btonprecionado :
                
                self.canvas.destroy()
                self.scrollbar.destroy()
                  
                self.Aggra_Productos()
                self.btonPrecion = False
                print("hola como vas ") 
            else:
                self.FrameAggrProductos.destroy()    
                   
        BtonAggraProducto = ctk.CTkButton(
            self.cuadrado1,
            width=200,
            height=42,
            text="Agregar Productos",
            text_color="#D8D8E0",
            fg_color="#101014" ,
            command=AggraProducto
        )
        BtonAggraProducto.place(x=0, y=92)        
        
        
    

    def AjustesYCuenta(self):
        self.ventanaNEW = ctk.CTkToplevel(self)
        self.ventanaNEW.overrideredirect(True)
        self.ventanaNEW.resizable(False, False)

        w = 200
        h = 600
        margen = 0

        # MUY IMPORTANTE
        self.update_idletasks()

        x = self.winfo_x() + self.winfo_width() - w - margen
        y = self.winfo_y() + (self.winfo_height() // 2) - (h // 2)

        self.ventanaNEW.geometry(f"{w}x{h}+{x-100}+{y-100}")
        estado = "activo"
        self.Trabajador = BuscarCuentasActivas("Trabajadores",estado )
        print(self.Trabajador)
        nombre_corto = " ".join(self.Trabajador[0].split()[:2])
        
        info_cuenta = (
                f"NOMBRE: {nombre_corto}\n\n"
                f"Id: {self.Trabajador[1]}\n\n"
                f"C.C.: {self.Trabajador[2]}"
            )
        infoCuentaActiva = ctk.CTkButton(
            self.ventanaNEW,
            text=info_cuenta
        )
        infoCuentaActiva.pack(side="top")
        
        

        BotonCambiarCuenta = ctk.CTkButton(
            self.ventanaNEW, 
            text="Cuenta",
            fg_color="transparent",
            width=200, 
            height=43,
            command=self.Cambiar_cuenta
        )
        BotonCambiarCuenta.pack(pady=60)
        
        
        
        BtonSalirCuenta = ctk.CTkButton(
            self.ventanaNEW,
            text="Salir",
            text_color="#693A3A",
            fg_color="transparent",
            width=200,
            height=43,
            command=self.AccionSalirCuenta
        )
        BtonSalirCuenta.place(x=0 , y=200)





        def salir():
            self.ventanaNEW.destroy()
        btonSalir = ctk.CTkButton(
            self.ventanaNEW,
            text="✕",
            width=10,
            fg_color="transparent",
            text_color="white",
            border_color="#CDCDD1",
            border_width=1,
            command=salir
        )
        btonSalir.place(x=w - 30, y=5)

        self.ventanaNEW.grab_set()


    def EscribirContraseña(self , id):
        self.ventanaCambiarCuenta.destroy()
        self.ventanaContraseña = ctk.CTkFrame(
            self,
            fg_color="#BEE013",
            width=1000,
            height=500,
            corner_radius=20
        )
        self.ventanaContraseña.pack(side="top", expand=True)
        self.ventanaContraseña.pack_propagate(False)
        
        ctk.CTkLabel(self.ventanaContraseña, 
            text=f"Escribe Tu Contraseña",
            text_color="#FFFFFF",
            font=("arial",19)
            
        ).place(x=50 , y = 150)
        
        contraseña = ctk.CTkEntry(
            self.ventanaContraseña,
            width=400,
        )
        contraseña.place(x=100 , y=200)
        
        def accionbtonIngresar():
            verificarCuenta = LAccionIniciar(id , contraseña.get())
            if verificarCuenta:
                
                actualEstado = "inactivo"
                ControlEstadoTrabajador(actualEstado , self.Trabajador[1])
                nuevo = "activo"
                ControlEstadoTrabajador(nuevo , id)
                self.ventanaContraseña.destroy()
                self.reset_app()

            else:
                self.mostrar_error("🔴 La Contraseña Es Incorrecta")
        
        
        BtonIngresar = ctk.CTkButton(
            self.ventanaContraseña,
            width=200, 
            text="Ingresar",
            command=accionbtonIngresar
        )
        BtonIngresar.place(x=100 , y=300)
        
        
                
    def Cambiar_cuenta(self):
        
        if self.btonprecionado:
            self.FrameAggrProductos.destroy()
        else:  
            self.canvas.destroy()
        
            self.scrollbar.destroy()
            
        self.ventanaNEW.destroy()    
        self.cuadrado11.destroy()  
        self.cuadrado1.destroy()
        
        self.ventanaCambiarCuenta = ctk.CTkFrame(
            self,
            fg_color="#FF0000",
            width=1000,
            height=500,
            corner_radius=20
        )
        self.ventanaCambiarCuenta.pack(side="top", expand=True)
        self.ventanaCambiarCuenta.pack_propagate(False)
        
        ctk.CTkLabel(
            self.ventanaCambiarCuenta,
            text="Elige Una Cuenta",
            text_color="#FFFFFF",
            font=("arial",19)
            
        ).place(x=50 , y = 150)
        
        trabajadores = BuscarTrabajadores()
        numTrabajadores = ContarElementos("Trabajadores")
        for i in range(0 , min(6, numTrabajadores)):
            infoPro = (
                f"NOMBRE: {trabajadores[i][0]}\n\n"
                f"ID: {trabajadores[i][1]}"
                
            )
            num = ctk.CTkButton(
                self.ventanaCambiarCuenta,
                text= infoPro,
                width=400 , 
                command=lambda id = trabajadores[i][1] : self.EscribirContraseña(id)
            ).pack(side ="top")  
                
                
            
            
        
    def AccionSalirCuenta(self):
        actualEstado = "inactivo"
        ControlEstadoTrabajador(actualEstado , self.Trabajador[1])
        self.destroy()
        from GUI.Login import inicio
        app = inicio()
        app.mainloop()

             
        


    def scrol(self):
        # --- CANVAS ---
        self.canvas = ctk.CTkCanvas(
            self,
            bg="#101014",
            highlightthickness=0
        )
        self.canvas.pack(side="left", fill="both", expand=True)

        # --- SCROLLBAR ---
        self.scrollbar = ctk.CTkScrollbar(
            self,
            orientation="vertical",
            command=self.canvas.yview
        )
        self.scrollbar.pack(side="right", fill="y")

        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        # --- FRAME INTERNO ---
        self.productFrame = ctk.CTkFrame(
            self.canvas,
            fg_color="transparent"
        )

        self.window_id = self.canvas.create_window(
            (0, 0),
            window=self.productFrame,
            anchor="nw"
        )

        # --- AJUSTE AUTOMÁTICO DE SCROLL ---
        self.productFrame.bind(
            "<Configure>",
            self._update_scrollregion
        )

        self.canvas.bind(
            "<Configure>",
            self._resize_canvas
        )

        # --- MOUSE WHEEL (LIMPIO) ---
        self._bind_mousewheel()

        

    def Aggra_Productos (self):
        self.FrameAggrProductos = ctk.CTkFrame(
            self,
            width=190,
            fg_color="#101014",
            corner_radius=0
        )
        self.FrameAggrProductos.pack(side="left", fill="both", expand=True)
        
        
        
        textNombre = ctk.CTkLabel(
            self.FrameAggrProductos,
            text="Ingrese El Nombre Del Producto",
            text_color="#CCCCCC",
            
        )
        textNombre.place(x=200, y = 100)
        
        InputNombre = ctk.CTkEntry(
            self.FrameAggrProductos,
            width=280,
            height=30,
            corner_radius=10
        )
        InputNombre.place(x=200, y = 130)
        
        
        textPrecio = ctk.CTkLabel(
            self.FrameAggrProductos,
            text="Ingrese El Precio Del Producto",
            text_color="#CCCCCC",
            
        )
        textPrecio.place(x=600, y = 100)
        
        InputPrecio = ctk.CTkEntry(
            self.FrameAggrProductos,
            width=280,
            height=30,
            corner_radius=10
        )
        InputPrecio.place(x=600, y = 130)
        
        
        textCantidad = ctk.CTkLabel(
            self.FrameAggrProductos,
            text="Ingrese La Cantidad Del Producto",
            text_color="#CCCCCC",
            
        )
        textCantidad.place(x=200, y = 350)
    
        InputCantidad = ctk.CTkEntry(
            self.FrameAggrProductos,
            width=280,
            height=30,
            corner_radius=10
        )
        InputCantidad.place(x=200, y = 380)
        
    
        textImagen = ctk.CTkLabel(
            self.FrameAggrProductos,
            text="Agrega Una Imagen",
            text_color="#CCCCCC",
            
        )
        textImagen.place(x=600, y = 350)
        
        def Imagen():
            global RutaImagen
            RutaImagen = self.agregar_imagen()
        BtonImagen = ctk.CTkButton(
            self.FrameAggrProductos,
            text="Agregar Imagen",
            text_color="#CCCCCF",
            width=130,
            height=43,
            command=Imagen
        )
        BtonImagen.place(x=600, y = 380)
        
        
        
        def AccionAgregarProducto ():
            def MensajeInfo (textEbi):
                TextError = ctk.CTkLabel(
                    self.FrameAggrProductos,
                    text=textEbi,
                    text_color="#BBBBBB"
                )
                TextError.place(x= 280 , y= 420)
                self.after(3000, TextError.destroy)
            try:
                CajaInputNombre = InputNombre.get()
                cajaInputPrecio = float(InputPrecio.get())
                CajaInputCantidad = int(InputCantidad.get())
                
                

                
                InsrtProducto(
                    "Producto",
                    ["nombre"  ,"precio", "cantidad", "ruta"],
                    (CajaInputNombre, cajaInputPrecio, CajaInputCantidad , RutaImagen)
                )
                
            except ValueError :
                MensajeInfo(textEbi=f"🔴 Error " )
            
        BtonAgregarProduto = ctk.CTkButton(
            self.FrameAggrProductos,
            width=100,
            height=42,
            text="Agregar Producto",
            text_color="#C1C1C1",
            command=AccionAgregarProducto
        )
        BtonAgregarProduto.place(x=500, y = 500 )
        

    
    def mostrar_error(self,mensaje, duracion=3000):
        error_win = ctk.CTkToplevel()
        error_win.title("Error")
        error_win.geometry("350x120")
        error_win.resizable(False, False)
        error_win.attributes("-topmost", True)  # siempre arriba

        # Bloquea interacción con la ventana principal
        error_win.grab_set()

        frame = ctk.CTkFrame(error_win, fg_color="#1a1a1a")
        frame.pack(expand=True, fill="both", padx=10, pady=10)

        label = ctk.CTkLabel(
            frame,
            text=mensaje,
            text_color="#ff4d4d",
            font=("Arial", 14)
        )
        label.pack(expand=True)

        # 🔥 Se cierra sola en 3 segundos
        error_win.after(duracion, error_win.destroy)            
   
       
    def Productos(self):
        
        
        
        # ---------------- FUNCIÓN BOTÓN ----------------
        def prueba(num_boton, producto, entry_cantidad):
            cantidad = entry_cantidad.get().strip()

            if not cantidad.isdigit() or int(cantidad) <= 0:
                return
            
            NUM_Negativo = ControlNumNegativos(cantidad , num_boton)
            if NUM_Negativo:
                self.mostrar_error(f"NO hay suficiente cantidad de {producto[0]} ")
            else:    

                self.resul = 2#LogicaDeCompra(num_boton,producto,cantidad)
                
                self.producto.append({
                    "producto": producto,
                    "cantidad": int(cantidad),
                    "idProducto": num_boton
                })
                

                self.NombrePRoductos.append(producto[0])
                self.texto_lista.set("\n".join(self.NombrePRoductos))

                self.CantidadProducto.append(cantidad)
                self.TextVCantidad.set("\n".join(self.CantidadProducto))
                self.contadorProductos.set(len(self.NombrePRoductos))

                
             

        # ---------------- DATOS ----------------
        NumProductos = ContarElementos("Producto")

        columnas = 4
        fila = 0
        columna = 0
        
        # ---------------- UI ----------------
        for i in range(self.InicioProducto, min(self.ProductoMos,NumProductos)):
            prod = BuscarProducto("producto", i + 1)

            infoPro = (
                f"NOMBRE: {prod[0]}\n\n"
                f"PRECIO: {prod[2]}\n\n"
                f"Cantidad: {prod[3]}"
            )

            # --- CONTENEDOR ---
            contenedor = ctk.CTkFrame(
                self.productFrame,
                fg_color="transparent",
                width=248
            )
            contenedor.grid(row=fila, column=columna, padx=22, pady=20)
            contenedor.grid_propagate(False)

            # --- CUADRADO ---
            cuadrado = ctk.CTkFrame(
                contenedor,
                width=250,
                height=350,
                fg_color="#101014",
                corner_radius=10
            )
            cuadrado.pack()
            cuadrado.pack_propagate(False)

            # --- IMAGEN (SIN CAMBIOS) ---
            ImagenRuta = Image.open(prod[4])

            ImprimirImagen = ctk.CTkImage(
                light_image=ImagenRuta,
                dark_image=ImagenRuta,
                size=(250, 250)
            )

            self._imagenes_productos.append(ImprimirImagen)

            label_img = ctk.CTkLabel(
                cuadrado,
                image=ImprimirImagen,
                text=""
            )
            label_img.place(x=0, y=0)

            # --- TÍTULO ---
            label = ctk.CTkLabel(
                cuadrado,
                text=f"Producto {i + 1}",
                fg_color="#4E5C6E",
                corner_radius=4
            )
            label.pack(side="top", fill="x")

            # --- ENTRY ---
            entry_cantidad = ctk.CTkEntry(
                cuadrado,
                width=250,
                height=15,
                border_color="#303235",
                corner_radius=10
            )
            entry_cantidad.place(x=0, y=195)

            # --- BOTÓN ---
            bton = ctk.CTkButton(
                cuadrado,
                text="Agregar al carrito",
                width=250,
                height=40,
                corner_radius=10,
                command=lambda p=prod, e=entry_cantidad, n=i+1: prueba(n, p, e)
            )
            bton.place(x=0, y=217)

            # --- INFO ---
            InfoProducto = ctk.CTkLabel(cuadrado, text=infoPro,justify="left",
                                        anchor="w" )
            InfoProducto.pack(side="bottom", fill="x")

            # --- GRID AVANCE ---
            columna += 1
            if columna >= columnas:
                columna = 0
                fila += 1

        # ---------------- ACTUALIZAR SCROLL ----------------
        self.productFrame.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))

        self.compraEcha = False

        self.botonMostrarMas(fila , columna)
        self.MostarProductosAnterior(fila , columna)
            

    def botonMostrarMas(self, fila , columna):
        def olaa():
            NumProductos = ContarElementos("Producto")

            if self.InicioProducto > (NumProductos-24):
                pass
            else:
                
                self.InicioProducto = self.ProductoMos
                self.ProductoMos +=24
                self.ActualizarListaProductos()
                
            
            
        btonMasProducto = ctk.CTkButton(
            self.productFrame,
            text="mas",
            command=olaa
        )
        btonMasProducto.grid(row=fila, column=columna, padx=22, pady=20)
    
    def MostarProductosAnterior(self, fila , columna):
        
        def olaa():
                        
            self.InicioProducto -=24    
            self.ProductoMos -=24
            
            if self.InicioProducto <0:
                self.InicioProducto =0
                self.ProductoMos = 24
                
                self.ActualizarListaProductos()
            else:
                self.ActualizarListaProductos()    
        
        
        btonAtras = ctk.CTkButton(
            self.productFrame,
            text="Atras",
            command=olaa
        )
        btonAtras.grid(row=fila, column=columna+1, padx=22, pady=20)
    
    
    def Carrito(self):
        
        
       
        self.ListaProductos = []
        
        
                  
        
        bton = ctk.CTkButton(
            self.cuadrado1, 
            text="Comprar",
            width=200, 
            height=43,
            command=self.ProcesoDeCompra
        )
        bton.pack(side="bottom" , pady = 20)
        
     
    def ProcesoDeCompra(self):
        abrir_ventana_compra(self, self.producto )
        
        
    def ActualizarUI (self):
                
                     
            
                # 🔹 limpiar carrito
                self.ListaProductos.clear()

                # 🔹 limpiar interfaz 
                self.LimpiarProductos()

                # 🔹 permitir volver a cargar
                self.compraEcha = True

                
                
                # eliminar los productos del carrito de compras 
                self.NombrePRoductos.clear()
                self.texto_lista.set("") 
                
                
                self.CantidadProducto.clear()
                self.TextVCantidad.set("")
                self.toggle_lista()
                self.ocultar_lista()  
                
                self.contadorProductos.set(0) 
                
                for widget in self.productFrame.winfo_children():
                    widget.destroy()

                self._imagenes_productos.clear()
                self.NombrePRoductos.clear()
                self.CantidadProducto.clear()
                self.ListaProductos.clear()
                self.producto.clear()  
                
                # 🔹 recargar productos actualizados
                self.Productos()    

    
    def ActualizarListaProductos (self):
     
                # 🔹 limpiar interfaz 
                self.LimpiarProductos()

                # 🔹 recargar productos actualizados
                self.Productos()
                
                
                
                
                     
            
            
            
        
    
    def BontonLista (self):
        boton = ctk.CTkButton(
            self.canvas,  
            width=50,
            height=50,
            text="🛒",
            corner_radius=25,
            fg_color="#03233E",
            hover_color="#04335A",
            command=self.toggle_lista
        )
        boton.place(
            relx=1.0,
            rely=1.0,
            anchor="se",
            x=-25,
            y=-40
        )     
        
        self.labelContador = ctk.CTkLabel(
            self.canvas,
            textvariable=self.contadorProductos,
            fg_color="#3E0803",
            corner_radius=8,
            font=("Arial", 23)
        )
        self.labelContador.place(
            relx=1.0,
            rely=1.0,
            anchor="se",
            x=-20,
            y=-70
        )         
  
            
    def mostrar_lista(self):
        self.listaPro = ctk.CTkFrame(
            self.canvas,
            width=220,
            height=250,
            corner_radius=10,
            fg_color="#101014"
        )
        self.listaPro.place(
            relx=1.0,
            rely=1.0,
            anchor="se",
            x=-25,
            y=-90
        )       
        
        self.titulo = ctk.CTkFrame(
            self.listaPro,
            fg_color="#1f1f23"
        )
        self.titulo.pack(fill="x")
        
        ctk.CTkLabel(self.titulo, text="Producto", width=200).grid(row=0, column=0, padx=10)
        ctk.CTkLabel(self.titulo, text="Cantidad", width=100).grid(row=0, column=1)
        ctk.CTkLabel(self.titulo, text="", width=50).grid(row=0, column=2)

        filaProductos = ctk.CTkFrame(
            self.listaPro,
            fg_color="#2a2a2e"
        )
        filaProductos.pack(fill="x", pady=4)
        
        self.label_lista = ctk.CTkLabel(
            
            filaProductos,
            textvariable=self.texto_lista,
            width=200, 
            justify="center"
        )
        self.label_lista.grid(row=0, column=0, padx=10)
        
        self.labelCantidad= ctk.CTkLabel(
            filaProductos, 
            textvariable=self.TextVCantidad,
            width=80, 
            justify="center"
        )
        self.labelCantidad.grid(row=0, column=1)
        
        
        
        btn_eliminar = ctk.CTkButton(
            filaProductos,
            text="❌",
            width=40,
            fg_color="#c0392b",
            hover_color="#e74c3c",
            command= self.ActualizarUI
        )
        btn_eliminar.grid(row=0, column=2, padx=10)
        
        
    
    
    def EliminarProductos(self):
        self.FramePRicipal = ctk.CTkFrame(
            self,
            width=190,
            fg_color="#FF0000"
        )
        
        self.FramePRicipal.pack(side="left", fill="both", expand=True)
        
        
        
       

###-------------------------- retorno de dirreccion de imagen y funciones de chat gtp   ----------------------------     

    def toggle_lista(self):

        if not self.lista_visible:
            # 🔓 MOSTRAR
            self.mostrar_lista()
        else:
            # 🔒 OCULTAR
            self.ocultar_lista()

        # cambiar estado
        self.lista_visible = not self.lista_visible



    def ocultar_lista(self):
        if self.listaPro:
            self.listaPro.destroy()
            self.listaPro = None



    def LimpiarProductos(self):
        for widget in self.productFrame.winfo_children():
            widget.destroy()


    def agregar_imagen(self):
        ruta_original = filedialog.askopenfilename(
            filetypes=[("Imágenes", "*.png *.jpg *.jpeg *.webp")]
        )

        if not ruta_original:
            return

        nombre = os.path.basename(ruta_original)
        destino = os.path.join(IMAGES_DIR, nombre)

        # Evitar sobrescribir
        contador = 1
        base, ext = os.path.splitext(nombre)
        while os.path.exists(destino):
            destino = os.path.join(IMAGES_DIR, f"{base}_{contador}{ext}")
            contador += 1

        shutil.copy(ruta_original, destino)
        
        return destino

    
    def reset_app(self):
        for widget in self.winfo_children():
            widget.destroy()

        # Resetear estados importantes
        self.lista_visible = False
        self.listaPro = None
        self.NombrePRoductos.clear()
        self.CantidadProducto.clear()
        self.texto_lista.set("")
        self.TextVCantidad.set("")
        self.contadorProductos.set(0)
        self.resul = ""

        # Volver a crear toda la interfaz
        self.base()    
        
        
###------------------------- funciones para un buen scroll echo por chat gpt-----------------------------------###         
    def _update_scrollregion(self, event=None):
        self.canvas.update_idletasks()
        self.canvas.configure(scrollregion=self.canvas.bbox("all"))
    
    def _resize_canvas(self, event):
        self.canvas.itemconfig(self.window_id, width=event.width)
    
    def _bind_mousewheel(self):
        self.unbind_all("<MouseWheel>")
        self.unbind_all("<Button-4>")
        self.unbind_all("<Button-5>")

        self.bind_all("<MouseWheel>", self._on_mousewheel)
        self.bind_all("<Button-4>", self._on_mousewheel)
        self.bind_all("<Button-5>", self._on_mousewheel)

    def _on_mousewheel(self, event):
        if event.num == 4:      # Linux
            self.canvas.yview_scroll(-2, "units")
        elif event.num == 5:    # Linux
            self.canvas.yview_scroll(2, "units")
        else:                   # Windows / Mac
            self.canvas.yview_scroll(int(-event.delta / 120), "units")
            
        