import customtkinter as ctk
def abrir_ventana_Contraseña(parent):
    ventanaCompra = ctk.CTkToplevel(parent)
    ventanaCompra.title("")
    ventanaCompra.resizable(False, False)
    ventanaCompra.overrideredirect(True)
    ventanaCompra.configure(fg_color="#202024")

    w, h = 1070, 565
    x = (ventanaCompra.winfo_screenwidth() // 2) - (w // 2)
    y = (ventanaCompra.winfo_screenheight() // 2) - (h // 2)
    ventanaCompra.geometry(f"{w}x{h}+{x+110}+{y+100}")

    def salir():
        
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

    

    
    ventanaCompra.grab_set()
    