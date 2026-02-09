import customtkinter as ctk
from PIL import Image, ImageTk, ImageSequence
from datetime import date



from BaseData.Funciones import BuscarProducto , InsrtProducto , ContarElementos
from LogicaApp.noc import*
from GUI.VentanaPrincipal import*
from GUI.CambiComtraseña import abrir_ventana_Contraseña

import sys
import os

def resource_path(ruta):
    try:
        base = sys._MEIPASS
    except:
        base = os.path.abspath(".")
    return os.path.join(base, ruta)

class inicio(ctk.CTk):
    def __init__(self):
        super().__init__()
        
        self.gifCargando = Image.open(resource_path("gif/cargadando.gif"))

        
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
        
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")
        
        self.panelPrincipal()


    def panelPrincipal(self):
        
        self.cuadro1 = ctk.CTkFrame(
            self,
            width=400,
            height=400,          
            corner_radius=20
        )
        self.cuadro1.pack(side="top",expand=True)
        
        self.textos()
        self.inputId()
        self.boton()
        
    
    def inputId (self):
        self.numId = ctk.CTkEntry(
            self.cuadro1,
            width=300,
            height=20
           
        )
        self.numId.grid(pady=0, padx = 10)
        
        
        textContraseña= ctk.CTkLabel(
            self.cuadro1,
            text="Escribe tu Contraseña"
        )
        textContraseña.grid(padx=15,pady=0,sticky="w")
        
        
        self.contraseña = ctk.CTkEntry(
            self.cuadro1,
            width=300,
            height=20
        )
        self.contraseña.grid(padx=10, pady=10)

        
    def textos(self):
        textId = ctk.CTkLabel(
            self.cuadro1,
            text="Iniciar Seccion",
            font=("Helvetica", 20, "bold")
            
        )
        textId.grid(padx=15,pady=0,sticky="N")
        
        textId = ctk.CTkLabel(
            self.cuadro1,
            text="Escribe tu ID"
        )
        textId.grid(padx=15,pady=10,sticky="w")
        
        
    def boton(self):
        
        botonIniciar = ctk.CTkButton(
            self.cuadro1,
            text="Iniciar",
            width=200,
            height=30,
            corner_radius=100,
            font=("Helvetica", 18, "bold"),
            command=self.AccionIniciar
        )
        botonIniciar.grid(row=5, column=0, columnspan=2, pady=15)

        CrearCuenta = ctk.CTkButton(
            self.cuadro1,
            text="Crear Cuenta",
            fg_color="transparent",
            hover= False,
            command=self.crearCuenta
        )
        CrearCuenta.grid(row=6, column=0, sticky="w", padx=15)

        CambiarContraseña = ctk.CTkButton(
            self.cuadro1,
            text="Cambiar Contraseña",
            fg_color="transparent",
            hover=False,
            text_color="#1f6aa5"  ,
            command=self.CambiarContraseña
        )
        CambiarContraseña.grid(row=6, column=0, sticky="e", padx=15)

    
    def accionRutaImagen(self):
            
        self.rutaImagen = agregar_imagen()
    def crearCuenta(self):
        self.rutaImagen = None  
 
        ventanaCrearCuenta = ctk.CTkToplevel(self)
        ventanaCrearCuenta.title("")
        
        ventanaCrearCuenta.resizable(False,False)
        ventanaCrearCuenta.overrideredirect(True) 
        ventanaCrearCuenta.configure(fg_color="#2B2B2B")
        
        
        
        #ventanaCrearCuenta.update_idletasks(True)

        w = 800
        h = 500
        x = (ventanaCrearCuenta.winfo_screenwidth() // 2) - (w // 2)
        y = (ventanaCrearCuenta.winfo_screenheight() // 2) - (h // 2)
        ventanaCrearCuenta.geometry(f"{w}x{h}+{x}+{y}") 
        
        
        
        def salir ():
            ventanaCrearCuenta.destroy()
        
        btonSalir = ctk.CTkButton(
            ventanaCrearCuenta,
            text="✕",
            width=10,
            fg_color="transparent",
            text_color="white",
            border_color="#CDCDD1",
            border_width=1,
            command=salir
        )
        btonSalir.place(x=770, y=4)
        
        
        text = ctk.CTkLabel(
            ventanaCrearCuenta,
            text="Crear Cuenta",
            text_color="#B3B3B3",
             
        )
        text.pack(side="top",pady=40)
        
        
        
        textNombre = ctk.CTkLabel(
            ventanaCrearCuenta,
            text="Escribe Tu Nombre",
            text_color="#B3B3B3",
        )
        textNombre.place(x=100, y=100)
        # input (nombre , id , identificación , contacto , salario, numCuenta ,fechaContratado , contraseña  
        nombre =ctk.CTkEntry(
            ventanaCrearCuenta,
            corner_radius=10,
            width=250,
            height=10,
            
        )
        nombre.place(x=100,y=130)
        ventanaCrearCuenta.grab_set()     
  
  
        textIDentificacion = ctk.CTkLabel(
            ventanaCrearCuenta,
            text="Escribe Tu Cedula",
            text_color="#B3B3B3",
        )
        textIDentificacion.place(x=480, y=100)
        # input (nombre , id , identificación , contacto , salario, numCuenta ,fechaContratado , contraseña  
        IDentificacion =ctk.CTkEntry(
            ventanaCrearCuenta,
            corner_radius=10,
            width=250,
            height=10,
            
        )
        IDentificacion.place(x=480,y=130)
        
        
        textContacto = ctk.CTkLabel(
            ventanaCrearCuenta,
            text="Escribe Tu Numero De Celular",
            text_color="#B3B3B3",
        )
        textContacto.place(x=100, y=200)
        # input (nombre , id , identificación , contacto , salario, numCuenta ,fechaContratado , contraseña  
        Contacto =ctk.CTkEntry(
            ventanaCrearCuenta,
            corner_radius=10,
            width=250,
            height=10,
            
        )
        Contacto.place(x=100,y=230)
              
  
  
        textSalario= ctk.CTkLabel(
            ventanaCrearCuenta,
            text="Escribe Tu Salario",
            text_color="#B3B3B3",
        )
        textSalario.place(x=480, y=200)
        # input (nombre , id , identificación , contacto , salario, numCuenta ,fechaContratado , contraseña  
        Salario =ctk.CTkEntry(
            ventanaCrearCuenta,
            corner_radius=10,
            width=250,
            height=10,
            
        )
        Salario.place(x=480,y=230)
        
        
        
        textCuenta = ctk.CTkLabel(
            ventanaCrearCuenta,
            text="Escribe Tu Numero De Cuenta",
            text_color="#B3B3B3",
        )
        textCuenta.place(x=100, y=300)
        # input (nombre , id , identificación , contacto , salario, numCuenta ,fechaContratado , contraseña  
        numCuenta =ctk.CTkEntry(
            ventanaCrearCuenta,
            corner_radius=10,
            width=250,
            height=10,
            
        )
        numCuenta.place(x=100,y=330)
              
  
  
        textContraseña= ctk.CTkLabel(
            ventanaCrearCuenta,
            text="Escribe Una Contraseña",
            text_color="#B3B3B3",
        )
        textContraseña.place(x=480, y=300)
        # input (nombre , id , identificación , contacto , salario, numCuenta ,fechaContratado , contraseña  
        Contraseña =ctk.CTkEntry(
            ventanaCrearCuenta,
            corner_radius=10,
            width=250,
            height=10,
             
            
        )
        Contraseña.place(x=480,y=330)
        
        
            
        AñadirImagen = ctk.CTkButton(
            ventanaCrearCuenta,
            text="Añadir Imagen",
            width=100,
            command=self.accionRutaImagen
        )
        AñadirImagen.place(x=100, y=400)
        
        
        TextError = ctk.CTkLabel(
            ventanaCrearCuenta,
            text="",
            text_color="#B14A4A"
        )
        TextError.place(x=100, y=450)
        
        
        
        def entregaDatos():
            ventanaDatos = ctk.CTkToplevel(self)
            ventanaDatos.title("")
            
            ventanaDatos.resizable(False, False)
            ventanaDatos.overrideredirect(True)
            ventanaDatos.configure(fg_color="#FFFFFF")
            
            
            w = 500
            h = 400
            x = (ventanaDatos.winfo_screenwidth() // 2) - (w // 2)
            y = (ventanaDatos.winfo_screenheight() // 2) - (h // 2)
            ventanaDatos.geometry(f"{w}x{h}+{x}+{y}") 
            
            
            idTrabajador = int(ContarElementos("Trabajadores"))
            trabajador = BuscarProducto("Trabajadores",idTrabajador)
                       
             
            textInfo = f"""TU ID PARA INICIAR SECCION ES :
                {trabajador[1]}
                Y TU CONTRASEÑA ES :
                {trabajador[7]}"""
            
            text1 =ctk.CTkLabel(
                ventanaDatos,
                text=textInfo,
                text_color="#1D1DAC"
            )
            text1.pack(side="top")
            ###imagen
            ImagenRuta = Image.open(trabajador[8])

            ImprimirImagen = ctk.CTkImage(
                light_image=ImagenRuta,
                dark_image=ImagenRuta,
                size=(250, 250)
            )

            

            label_img = ctk.CTkLabel(
                ventanaDatos,
                image=ImprimirImagen,
                text=""
            )
            label_img.pack(side ="bottom")
            
            def salir2 ():
                ventanaDatos.destroy()
        
            BotonSalir = ctk.CTkButton(
                ventanaDatos,
                text="✕",
                width=10,
                fg_color="transparent",
                text_color="white",
                border_color="#CDCDD1",
                border_width=1,
                command=salir2
            )
            BotonSalir.place(x=350 , y = 10)
            
            ventanaDatos.grab_set ()
            
            
                    
        def CrearTrabajador ():
            
            resul = CrearCuentaTrabajador(nombre , Contraseña , IDentificacion , 
                                        Contacto , Salario , numCuenta , self.rutaImagen)
            if self.rutaImagen is None:
                TextError.configure(text="Debes añadir una imagen")
                return
            if resul == True :
                
                salir()
                entregaDatos()
            else:
                TextError.configure(text= resul)
                text.after(1200, lambda: TextError.configure(text="")) 
            
            
             
                
                
        Bton_guardarTrabajador =ctk.CTkButton(
            ventanaCrearCuenta, 
            text="Crear Cuenta",
            command=CrearTrabajador
            
        )         
        Bton_guardarTrabajador.pack(side="bottom", pady = 30)
        
        
        
        
        ventanaCrearCuenta.grab_set()    
  
  
    def AccionIniciar(self):
        
        num = int(self.numId.get()) 
        contraseña = self.contraseña.get()
        LAccionIniciar(num ,contraseña)          
        
        try:
        
            trabajador = BuscarProducto("Trabajadores", num)
            
            if contraseña == trabajador[7]:
                ControlEstadoTrabajador("activo",num)
                frames = []
                for frame in ImageSequence.Iterator(self.gifCargando):
                    frame = frame.resize((100, 100))
                    frames.append(ImageTk.PhotoImage(frame))

                label = ctk.CTkLabel(self, text="")
                label.pack(expand=True)

                # Animar el GIF
                def animar(indice=0):
                    label.configure(image=frames[indice])
                    self.after(100, animar, (indice + 1) % len(frames))

                animar()              
                                
                self.after(1000, self.abrir_app)
                
            else:
                aviso = ctk.CTkLabel(
                    self.cuadro1,
                    text="🔴 Contraseña Incorrecta "
                )
                aviso.grid(padx=15,pady=10,sticky="E")
                aviso.after(1200, aviso.destroy)
            
        except :
            aviso = ctk.CTkLabel(
                    self.cuadro1,
                    text="🔴 Id Incorrecto"
            )
            aviso.grid(padx=15,pady=10,sticky="E")
            aviso.after(2000, aviso.destroy)
        
    
    def abrir_app(self):
        self.destroy()
        app = App()
        app.mainloop()


  
    def CambiarContraseña(self):
        abrir_ventana_Contraseña(self)


