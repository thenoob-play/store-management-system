import customtkinter as ctk
from LogicaApp.noc import*

from GUI.tablaCompras import datos_para_tabla
from GUI.VentanaPrincipal import *


def abrir_ventana_compra(parent, producto):
    ventanaCompra = ctk.CTkToplevel(parent)
    ventanaCompra.title("")
    ventanaCompra.resizable(False, False)
    ventanaCompra.overrideredirect(True)
    ventanaCompra.configure(fg_color="#202024")

    w, h = 1070, 565
    x = (ventanaCompra.winfo_screenwidth() // 2) - (w // 2)
    y = (ventanaCompra.winfo_screenheight() // 2) - (h // 2)
    ventanaCompra.geometry(f"{w}x{h}+{x+110}+{y+100}")

    # 🔘 BOTÓN CERRAR (OBLIGATORIO)
    def salir():
        parent.ActualizarUI()   # usa la app existente
        ventanaCompra.destroy()
        
        

    ctk.CTkButton(
        ventanaCompra,
        text="✕",
        width=10,
        fg_color="transparent",
        text_color="white",
        border_color="#CDCDD1",
        border_width=1,
        command=salir
    ).place(x=1036, y=4)

    # 🔘 BOTONES PRINCIPALES
    BtonNvCliente = ctk.CTkButton(
        ventanaCompra,
        text="Nuevo Cliente",
        command=lambda: FormularioClienteNuevoLabel(
            ventanaCompra, BtonNvCliente, BtonViejoCliente, producto
        )
    )
    BtonNvCliente.place(x=300, y=280)

    BtonViejoCliente = ctk.CTkButton(
        ventanaCompra,
        text="Cliente Afiliado",
        fg_color="#BABABA",
        text_color="black",
        command=lambda: FormularioClienteAfiliadoLabel(
            ventanaCompra, BtonNvCliente, BtonViejoCliente, producto
        )
    )
    BtonViejoCliente.place(x=500, y=280)

    # 🔐 MODAL (SIEMPRE AL FINAL)
    #ventanaCompra.transient(parent)
    ventanaCompra.grab_set()
    #parent.wait_window(ventanaCompra)

    


def FormularioClienteNuevoLabel(parent , BtonNvCliente , BtonViejoCliente , producto ):
    BtonNvCliente.destroy()
    BtonViejoCliente.destroy()
    
    ctk.CTkLabel(
        parent,
        text="Datos Personales Del Cliente",
        text_color="#FFFFFF"
    ).place(x=450, y=20)

    ctk.CTkLabel(
        parent,
        text="Escribe Su Nombre",
        text_color="#FFFFFF"
    ).place(x=120, y=120)
    
    ctk.CTkLabel(
        parent,
        text="Metodo De pago",
        text_color="#FFFFFF"
    ).place(x=620, y=120)
    
    ctk.CTkLabel(
        parent,
        text="Escribe Su Numero De Identificacion",
        text_color="#FFFFFF"
    ).place(x=120, y=220)
    
    ctk.CTkLabel(
        parent,
        text="Escribe Su Edad",
        text_color="#FFFFFF"
    ).place(x=620, y=220)
       
    ctk.CTkLabel(
        parent,
        text="Escribe Su Contacto",
        text_color="#FFFFFF"
    ).place(x=120, y=320)
    
    ctk.CTkLabel(
        parent,
        text="Seleccione Su Sexo",
        text_color="#FFFFFF"
    ).place(x=620, y=320)
    
    ctk.CTkLabel(
        parent,
        text="Escribe su Direccion",
        text_color="#FFFFFF"
    ).place(x=120, y=420)
    
    FormularioClienteNuevoInput(parent ,producto)
    
    
def FormularioClienteNuevoInput(parent, producto):
    NombreInput = ctk.CTkEntry(
        parent,
        width=350
    )
    NombreInput.place(x=120, y=150)
    
    
    
    opciones = ["Efectivo", "Tarjeta", "Transferencia"]

    MetodoPagoBox = ctk.CTkComboBox(
        parent,
        values=opciones,
        width=250
    )
    MetodoPagoBox.place(x=620, y=150)
    
    
    IdentificacionInput = ctk.CTkEntry(
        parent,
        width=350
    )
    IdentificacionInput.place(x=120, y=250)
    
    
    EdadInput = ctk.CTkEntry(
        parent,
        width=350
    )
    EdadInput.place(x=620, y=250)
    
    
    ContactoInput = ctk.CTkEntry(
        parent,
        width=350
    )
    ContactoInput.place(x=120, y=350)
       
    
    
    opciones = ["femenino", "masculino"]

    SexoInput = ctk.CTkComboBox(
        parent,
        values=opciones,
        width=250
    )
    SexoInput.place(x=620, y=350)
    
     
    DireccionInput = ctk.CTkEntry(
        parent,
        width=350
    )
    DireccionInput.place(x=120, y=450)
    
    
    BtonAggrCliente = ctk.CTkButton(
        parent,
        text="Agregar Cliente",
        command=lambda: AccionAggrCliente(parent , NombreInput , MetodoPagoBox , IdentificacionInput ,
                                          EdadInput , ContactoInput , SexoInput , DireccionInput,producto   )
    )
    BtonAggrCliente.place(x=620, y=450)
    
    def Atras ():        
        abrir_ventana_compra(parent)
        
    ctk.CTkButton(
        parent,
        text="<",
        width=10,
        fg_color="transparent",
        text_color="white",
        border_color="#CDCDD1",
        border_width=1,
        command=Atras
    ).place(x=4, y=4)
    

def AccionAggrCliente (parent , NombreInput , MetodoPagoBox , 
                       IdentificacionInput , EdadInput , ContactoInput , SexoInput , DireccionInput , producto):
    
    Resultado =(AggrCliente( NombreInput , MetodoPagoBox , IdentificacionInput ,
                EdadInput , ContactoInput , SexoInput , DireccionInput))
    
    if Resultado == True:
        cliente =  jBuscarCliente(int(IdentificacionInput.get().strip()))
        MetodoPagoBox.destroy()
        EdadInput.destroy()
        SexoInput.destroy()
        datos_para_tabla(parent, producto, cliente)
        
    else:
        mostrar_error(Resultado)
    

 

    

def FormularioClienteAfiliadoLabel(parent , BtonNvCliente , BtonViejoCliente , producto ): 
    BtonNvCliente.destroy()
    BtonViejoCliente.destroy()   
    
    def Atras ():        
        abrir_ventana_compra(parent)
        
    ctk.CTkButton(
        parent,
        text="<",
        width=10,
        fg_color="transparent",
        text_color="white",
        border_color="#CDCDD1",
        border_width=1,
        command=Atras
    ).place(x=4, y=4)
    BuscarCliente(parent , producto)


def BuscarCliente(parent , producto):    
    
    
    buscarCliente =ctk.CTkEntry(
        parent,
        width=200
    )
    buscarCliente.place(x=50 , y=40) 
    
    def Buscar():
        identidad = buscarCliente.get()    
        cliente =  jBuscarCliente(int(identidad))
        #print(producto)
        datos_para_tabla(parent, producto, cliente)
        
    
    ctk.CTkButton(
        parent,
        width=25,
        height=25,
        corner_radius=10,
        command= Buscar
    ).place(x=300,y=40)
    



    
                 
   
   
   
   
   
   
   
   
   
   
   
   
   
    
def mostrar_error(mensaje, duracion=3000):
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
    
    
    
    
