from Conexion import * #LLAMO TODO LO DEL ARCHIVO CONEXION

class CClientes:
    def mostrarClientes():
        try:
            cone = CConexion.ConexionBaseDeDatos()
            cursor = cone.cursor()
            cursor.execute("select * from productos;") # 
            miResultado = cursor.fetchall()
            cone.commit()
            cone.close()
            return miResultado
        except mysql.connector.Error as error:
            print('Error de visualización de datos {}'.format(error))
    def ingresarClientes(nombres, precio, cantidad, categoria, codigo, estado, fecha):
        try:
            cone = CConexion.ConexionBaseDeDatos()
            cursor = cone.cursor()
            sql = "insert into productos values(null,%s,%s,%s,%s,%s,%s,%s);"
            valores = (nombres, precio, cantidad, categoria, codigo, estado, fecha)
            cursor.execute(sql,valores) # 
            cone.commit()
            print(cursor.rowcount,"Registro ingresado")
            cone.close()
        except mysql.connector.Error as error:
            print('Error de ingreso de datos {}'.format(error))
    def modificarClientes(idProducto, nombres, precio, cantidad, categoria, codigo, estado, fecha):
        try:
            cone = CConexion.ConexionBaseDeDatos()
            cursor = cone.cursor()
            sql = "UPDATE productos SET productos.nombre = %s, productos.precio = %s, productos.cantidad = %s, productos.categoria = %s, productos.codigo = %s, productos.estado = %s, productos.fecha = %s WHERE productos.id = %s;"
            valores = (nombres, precio, cantidad, categoria, codigo, estado, fecha, idProducto )
            cursor.execute(sql,valores) # 
            cone.commit()
            print(cursor.rowcount,"Registro Actualizado")
            cone.close()
        except mysql.connector.Error as error:
            print('Error de actualización de datos {}'.format(error))
    def EliminarClientes(idProducto):
        try:
            cone = CConexion.ConexionBaseDeDatos()
            cursor = cone.cursor()
            sql = "DELETE from productos WHERE productos.id = %s;"
            valores = (idProducto,)
            cursor.execute(sql,valores) # 
            cone.commit()
            print(cursor.rowcount,"Registro Eliminado")
            cone.close()
        except mysql.connector.Error as error:
            print('Error de eliminación de datos {}'.format(error))