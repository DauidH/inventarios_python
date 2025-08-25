import mysql.connector
#MÓDULO DE CONEXIÓN CON LA BASE DE DATOS DE MYSQL

#Creo clase que coordina todo el proceso de conexión entre Python y MySQL
class CConexion:
    def ConexionBaseDeDatos():
        try:
            conexion = mysql.connector.connect(user='root',password='root',
                                                host='127.0.0.1',
                                                database='productosdb',
                                                port='3306')
            print('Conexion Correcta')
            return conexion
        except mysql.connector.Error as error:
            print('Error al conectarse a la base de datos {}'.format(error))
            return conexion
    ConexionBaseDeDatos()


# conexion = mysql.connector.connect(user='root',password='root',
#                                   host='localhost',
#                                   database='sys',
#                                   port='3306')
# print(conexion)   