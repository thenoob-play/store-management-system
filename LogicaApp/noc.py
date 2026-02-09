from BaseData.Funciones import *

from datetime import date

from PIL import Image
from tkinter import filedialog
import os
import shutil

ListaProductos = []
precios = []
SalarioMin = 100
def AgraTrabajador(nombre , identificación , contacto , salario, numCuenta ):
    if len(nombre) < 3:
        return False
    elif len(str(identificación))< 3:
        return False
    elif len(str(contacto))< 3:
        return False
    elif salario< SalarioMin :
        return False
    elif len(str(numCuenta))< 3:
        return False
     
    
    return True

def IniciarSesion():
    pass

def LbuscarProducto(CajaBusqueda):
    
    ProductoBuscado = CajaBusqueda  
    tabla ="Producto"
    Producto = BuscarProducto(tabla, ProductoBuscado)
    return Producto

def ListadoDeProductos (NumeroDeBoton, Producto, Cantidad):
    
    ListaProductos = []
    
    for i in range(len(ListaProductos)):
        cantidadCompra = int(ListaProductos[i][2])
        idProductoCompra = ListaProductos[i][1][1]

        producto = BuscarProducto("Producto", idProductoCompra)
        CantidadActual = producto[3] - cantidadCompra

        ModificarProducto(
        "Producto",
        idProductoCompra,
        cantidad=CantidadActual
        )

def LogicaDeCompra(NumeroDeBoton, Producto, Cantidad):
    ListaProductos.append([NumeroDeBoton, Producto, Cantidad])
    for i in range(len(ListaProductos)):
        cantidadCompra = int(ListaProductos[i][2])
        idProductoCompra = ListaProductos[i][1][1]

        producto = BuscarProducto("Producto", idProductoCompra)
        CantidadActual = producto[3] - cantidadCompra

        ModificarProducto(
            "Producto",
            idProductoCompra,
            cantidad=CantidadActual
        )
        ListaProductos.clear()
    return True    


def CalcularPrecio(cantidad , precio):
    
    producto = cantidad *precio
    return producto
    
    

def ControlNumNegativos(cantidadUsu, id):
    prod = BuscarProducto("Producto",id)

    if int(cantidadUsu) > prod[3]:
        return True
    else:
        return False

def BuscarTrabajadores ():
    numTrabajadores = ContarElementos("Trabajadores")
    
    listsDeTrabajadores  = []
    for i in range(0 , numTrabajadores):
        TrabajadorActual = BuscarProducto("Trabajadores", i+1)
        listsDeTrabajadores.append(TrabajadorActual)
    
    return listsDeTrabajadores    
###Login
def LAccionIniciar(Id , Contraseña):
  
    trabajador = BuscarProducto("Trabajadores", Id)
        
    if not trabajador:
        return False

    elif Contraseña != trabajador[7]:
        return False

    
    return True
            
def agregar_imagen():
    IMAGES_DIR = "images"

    os.makedirs(IMAGES_DIR, exist_ok=True)
    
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
    
    
def ControlEstadoTrabajador(actual_estado, id):
    ModificarProducto(
        "Trabajadores",
        id , 
        estado=actual_estado
    )
        

def AggrCliente(NombreInput, MetodoPagoBox, IdentificacionInput,
                EdadInput, ContactoInput, SexoInput, DireccionInput):

    try:
        nombre = NombreInput.get().strip()
        metodo_pago = MetodoPagoBox.get()
        identificacion_txt = IdentificacionInput.get().strip()
        edad_txt = EdadInput.get().strip()
        contacto_txt = ContactoInput.get().strip()
        sexo = SexoInput.get()
        direccion = DireccionInput.get().strip()

        
        if not all([nombre, metodo_pago, identificacion_txt, edad_txt, contacto_txt, sexo, direccion]):
            return "Debes llenar todos los campos"

        
        if not identificacion_txt.isdigit() or not edad_txt.isdigit() or not contacto_txt.isdigit():
            return "Identificación, edad y contacto deben ser números"

        identificacion = int(identificacion_txt)
        edad = int(edad_txt)
        contacto = int(contacto_txt)

        
        if len(identificacion_txt) < 8:
            return "La identificación es muy corta"

        if edad <= 0 or edad > 120:
            return "Edad inválida"

        if len(contacto_txt) < 9:
            return "Número de contacto inválido"

        ultimacompra=""
        hoy = date.today()
        columnas = [
                    "nombre",
                    "identificacion",
                    "contacto",
                    "direccion",
                    "metodo_pago",
                    "ultima_compra",
                    "edad",
                    "sexo",
                    "fecha_registro"
                ]
        valores = (
                    nombre,
                    identificacion,
                    contacto,
                    direccion,
                    metodo_pago,
                    ultimacompra,
                    edad,
                    sexo,
                    hoy
                )
        InsrtProducto("Clientes", columnas, valores)

        print(nombre, metodo_pago, identificacion, edad, contacto, sexo, direccion)
        return True

    except Exception as e:
        return f"Error inesperado: {e}"

    
    
    
def Darcambio(dinero_cliente, deuda):
    if dinero_cliente < deuda:
        return False
    return dinero_cliente - deuda
        
        
    
    
    
def ContadorDeCompras (cliente , deuda):
    hoy = date.today()
    
    ModificarProducto(
        "Clientes",
        cliente[1],
        CantiCompras = (cliente[5] + 1),
        ultima_compra = hoy , 
        dinero_pagado = deuda
    )
    
    
    
def ComprasTrabajador(trabajador ,dinero):
    print(trabajador)
    ModificarProducto(
        "Trabajadores",
        trabajador[1],
        num_ventas =  (trabajador[10] + 1),
        dinero_generado = (trabajador[11] + dinero)
    )    
    
    
def CrearCuentaTrabajador(nombre, contraseña, identificacion, contacto, salario, numCuenta, rutaImagen):
    try:
        nombret = nombre.get().strip()
        contra = contraseña.get().strip()
        identi = int(identificacion.get())
        telefono = int(contacto.get())
        sueldo = float(salario.get())
        numeroCuenta = int(numCuenta.get())
    except ValueError:
        return False, "Datos numéricos inválidos"

    if not nombret or not contra or not rutaImagen:
        return False, "Campos obligatorios vacíos"

    # Verificar si ya existe el trabajador
    
    hoy = str(date.today())
    estado = "inactivo"

    InsrtProducto(
        "Trabajadores",
        ["nombre", "identificacion", "contacto", "salario", "NumCuenta",
         "fechaContratacion", "contraseña", "ruta", "estado"],
        (nombret, identi, telefono, sueldo, numeroCuenta,
         hoy, contra, rutaImagen, estado)
    )

    return True
   
        

    
    
    
    
    
    
    