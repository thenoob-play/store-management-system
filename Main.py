from BaseData.Creacion import CrearTabla
from BaseData.Funciones import BuscarCuentasActivas
from GUI.Login import  inicio
from GUI.VentanaPrincipal import  *

 

def main():
    
    app = inicio()
    app.mainloop()
    
def app_principal():
    app = App()
    app.mainloop()    


if __name__ == "__main__":
    CrearTabla()
    estado = "activo"
    trabajador = BuscarCuentasActivas("Trabajadores" , estado)
    print(trabajador)
    if trabajador == None:
        main()
    else:
        app_principal()
        
 
        
