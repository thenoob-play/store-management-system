import sqlite3 as sql

nime = "Tienda.db"

def CrearTabla():
    conn = sql.connect(nime)
    cursor = conn.cursor()
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Producto(
            nombre TEXT,
            id INTEGER PRIMARY KEY AUTOINCREMENT ,
            precio REAL,
            cantidad INTEGER,
            ruta TEXT NOT NULL
        )""" 
    )
    
    #•	Clientes (nombre ,id, comprasEchas , deuda , identificación , contacto)
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Clientes(
            nombre TEXT NOT NULL,
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            identificacion INTEGER UNIQUE,
            contacto INTEGER,            
            direccion TEXT,            

            CantiCompras INTEGER DEFAULT 0,
            deuda REAL DEFAULT 0,            
            metodo_pago TEXT,
            ultima_compra TEXT,

            edad INTEGER,
            sexo TEXT,

            fecha_registro TEXT ,           
            
            dinero_pagado INTEGER DEFAULT 0
        )"""
    )
    
    #•	Trabajadores (nombre , id , identificación , contacto , salario, numCuenta ,fechaContratado , contraseña
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Trabajadores (
            nombre TEXT,
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            identificacion INTEGER,
            contacto INTEGER,
            salario REAL,
            NumCuenta INTEGER,
            fechaContratacion TEXT,
            contraseña TEXT,
            ruta TEXT NOT NULL,
            estado TEXT, 
            num_ventas INTEGER DEFAULT 0,
            dinero_generado INTEGER DEFAULT 0
        )"""
    )
    
    #•	Proveedores (nombre ,id ,comprasEchas , PagosPendientes )
    cursor.execute(
        """CREATE TABLE IF NOT EXISTS Proveedores (
            nombre TEXT,
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            comprasEchas INTEGER,
            PagosPendientes TEXT
        )"""
    )
    
    
    
    conn.commit()
    conn.close()



     

    

    
    