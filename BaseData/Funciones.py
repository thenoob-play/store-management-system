
import sqlite3 as sql

nime = "Tienda.db"

def InsrtProducto (tabla , columnas , valores):
    conn = sql.connect(nime)
    cursor = conn.cursor()
    
    interogaAuto = ", ".join(["?"] * len(valores))
    columnasStr = ", ".join(columnas)
    
    instrucion = f"INSERT INTO {tabla} ({columnasStr} ) VALUES ({interogaAuto})"
    cursor.execute(instrucion , valores)
    
    conn.commit()
    conn.close()
    
    
def BuscarProducto(tabla ,id):
    conn = sql.connect(nime)
    cursor = conn.cursor()
    

    instruccion = f"SELECT * FROM {tabla} WHERE id = ?"
    cursor.execute(instruccion , (id,))
    
    resultado = cursor.fetchone()
    conn.close()
    
    return resultado
    
    
    
def ModificarProducto(tabla , id , **datos):
    conn = sql.connect(nime)
    cursor = conn.cursor()
    
    if not datos :
        return False
    
    columna = []
    valores = []
    
    for col , val in datos.items():
        columna.append(f"{col} = ?")
        valores.append(val)
    
    instruccion = f"UPDATE {tabla} SET {', '.join(columna)} WHERE id = ? "
    valores.append(id)                     
    
    cursor.execute(instruccion, valores)
    conn.commit()

    Modificado = cursor.rowcount > 0 
    conn.close()
    
    return Modificado
    

def EliminarProducto (tabla , id):
    conn = sql.connect(nime)
    cursor = conn.cursor()
    
    instruccion = f"DELETE FROM {tabla} WHERE id = ?"
    cursor.execute(instruccion , (id,))
    
    eliminado = cursor.rowcount
    
    if not eliminado:
        print("id no encontrada")
    
    conn.commit()
    conn.close()
    
def ContarElementos(tabla):
    conn = sql.connect(nime)
    cursor = conn.cursor()

    cursor.execute(f"SELECT COUNT(*) FROM {tabla}")
    cantidad = cursor.fetchone()[0]

    conn.close()
    return cantidad

def BuscarCuentasActivas(tabla,estado):
    conn = sql.connect(nime)
    cursor = conn.cursor()
    
    instruccion = (f"SELECT * FROM {tabla} WHERE estado = ?")
    cursor.execute(instruccion , (estado,))
    
    resultado = cursor.fetchone()
    conn.close()
    
    return resultado
 
 
def jBuscarCliente(identificacion):
    conn = sql.connect(nime)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM Clientes WHERE identificacion = ?",
        (identificacion,)
    )

    cliente = cursor.fetchone()  # Devuelve UNA fila o None

    conn.close()
    return cliente