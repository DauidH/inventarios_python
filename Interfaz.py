# Importo tkinter para crear la interfaz gráfica de la modificacion
import tkinter as tk
from tkinter import *
from tkinter import ttk
from tkinter import messagebox

#! Después de haber creado los módulos Conexion y Clientes, me devuelvo a interfaz y llamo
# Clientes para ponerlo en la interfaz
from Clientes import *
from Conexion import *
#MÓDULO DE LA INTERFÁZ DE USUARIO

# Clase que coordina toda la creación declientes (formulario), 
# datos de los clientes, para modificar
class FormularioClientes:

    #! Necesito definir variables globales para que no queden solo adentro de una función
    # se globaliza para poder reutilizarlo y que no se quede dentro solo de la función.
    global base
    base = None

    global textBoxId
    textBoxId = None

    global textBoxNombres
    textBoxNombres = None

    global textBoxPrecio
    textBoxPrecio = None

    global textBoxCantidad
    textBoxCantidad = None

    global textBoxCategoria
    textBoxCantidad = None

    global textBoxCodigo
    textBoxCodigo = None

    global textBoxEstado
    textBoxEstado = None

    global textBoxFecha
    textBoxFecha = None

    global groupBox
    groupBox = None

    global tree
    tree = None

def Formulario():

        global textBoxId
        global textBoxNombres
        global textBoxPrecio
        global textBoxCantidad
        global textBoxCategoria
        global textBoxCodigo
        global textBoxEstado
        global textBoxFecha
        global base
        global groupBox
        global tree

        try: #El try except ejecuta la interfaz, pero si hay un error se va al except
            base = Tk() #Objeto Tk que llama a tkinter, es decir objeto interfáz (crea la ventana emergente)
            base.geometry('1200x300') # Tamaño de la interfáz - ventana 
            base.title('Formulario Python') # Título de la interfáz

            groupBox = LabelFrame(base,text='Datos del Personal', padx=5,pady=5) #Creo una caja de datos dentro de la interfáz
            groupBox.grid(row=0,column=0,padx=10,pady=10) #Asigno donde se ubican los datos
            
            #Id
            labelId = Label(groupBox,text='Id',width=13,font=('Helvetica',12)).grid(row=0,column=0)
            textBoxId = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxId.grid(row=0,column=1)

            #Nombres clientes
            labelNombres = Label(groupBox,text='Nombres',width=13,font=('Helvetica',12)).grid(row=1,column=0)
            textBoxNombres = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxNombres.grid(row=1,column=1)

            # precio
            labelPrecio = Label(groupBox,text='Precio',width=13,font=('Helvetica',12)).grid(row=2,column=0)
            textBoxPrecio = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxPrecio.grid(row=2,column=1)

            #Cantidad
            labelCantidad = Label(groupBox,text='Cantidad',width=13,font=('Helvetica',12)).grid(row=3,column=0)
            textBoxCantidad = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxCantidad.grid(row=3,column=1)

            #Categoria
            labelCategoria = Label(groupBox,text='Categoria',width=13,font=('Helvetica',12)).grid(row=4,column=0)
            textBoxCategoria = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxCategoria.grid(row=4,column=1)

            # Código
            labelCodigo = Label(groupBox,text='Codigo',width=13,font=('Helvetica',12)).grid(row=5,column=0)
            textBoxCodigo = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxCodigo.grid(row=5,column=1)

            #Estado
            labelEstado = Label(groupBox,text='Estado',width=13,font=('Helvetica',12)).grid(row=6,column=0)
            textBoxEstado = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxEstado.grid(row=6,column=1)

            #Fecha
            labelFecha = Label(groupBox,text='Fecha',width=13,font=('Helvetica',12)).grid(row=7,column=0)
            textBoxFecha = Entry(groupBox) #Crea sección donde se meten los datos
            textBoxFecha.grid(row=7,column=1)

            #Botónes
            Button(groupBox,text = 'Guardar',width=10, command=guardarRegistros).grid(row=8,column=0) #Asocio al botón la función guardar registro
            Button(groupBox,text = 'Modificar',width=10, command=modificarRegistros).grid(row=8,column=1)
            Button(groupBox,text = 'Eliminar',width=10, command=EliminarRegistros).grid(row=8,column=2)

            # Se crea otor groupBox, es decir otra sección para la ventana
            groupBox = LabelFrame(base,text='Lista del Personal',padx=5,pady=5)
            groupBox.grid(row=0,column=1,padx=5,pady=5)

            #Creo un TreeView que es una función de tkinter para mostrar los datos en tablas
            #Es decir creo una tabla para los clientes )Es como un excel básicamente)

            #Creo las columnas con cada uno de los datos que escribí-seleccioné
            tree= ttk.Treeview(groupBox,columns=('Id','Nombre','Precio','Cantidad','Categoria','Codigo','Estado','Fecha de registro'),show='headings',height=8) #show muestra las cabeceras
            # Le doy nombre a cada encabezado de las columnas
            tree.column('#1', anchor=CENTER, width=50, stretch=False)
            tree.heading('#1', text='Id')

            tree.column('#2', anchor=CENTER, width=150, stretch=True)
            tree.heading('#2', text='Nombre')

            tree.column('#3', anchor=CENTER, width=80, stretch=False)
            tree.heading('#3', text='Precio')

            tree.column('#4', anchor=CENTER, width=80, stretch=False)
            tree.heading('#4', text='Cantidad')

            tree.column('#5', anchor=CENTER, width=120, stretch=True)
            tree.heading('#5', text='Categoria')

            tree.column('#6', anchor=CENTER, width=100, stretch=False)
            tree.heading('#6', text='Codigo')

            tree.column('#7', anchor=CENTER, width=90, stretch=False)
            tree.heading('#7', text='Estado')

            tree.column('#8', anchor=CENTER, width=150, stretch=True)
            tree.heading('#8', text='Fecha de registro')
            
            #Agregar datos ingresados a la tabla para que se puedan ver
            for row in CClientes.mostrarClientes():
                tree.insert("","end",values=row)
            
            tree.bind('<<TreeviewSelect>>',seleccionarRegistro)

            tree.pack() #Es como el mainLoop, mantiene la tabla abierta hasta que yo la quiera cerrar
            
            base.mainloop() # Esto hace que la ventana se mantenga abierta a la espera de una acción (hace que no se cierre hasta que yo no la cierre)
        except ValueError as error: 
            print('Error en la interfaz, error: {}'.format(error))
    #Función asociada al proceso de guardado de los datos - botón guardar

def guardarRegistros():
        global textBoxId, textBoxNombres, textBoxPrecio, textBoxCantidad, textBoxCategoria, textBoxCodigo, textBoxEstado, textBoxFecha, groupBox

        try:
            if textBoxId is None or textBoxNombres is None or textBoxPrecio is None or textBoxCantidad is None or textBoxCategoria is None or textBoxCodigo is None or textBoxEstado is None or textBoxFecha is None:
                print('No están inicializados los espacios de registro')
                return
            nombres = textBoxNombres.get()
            precio = textBoxPrecio.get()
            cantidad = textBoxCantidad.get()
            categoria = textBoxCategoria.get()
            codigo = textBoxCodigo.get()
            estado = textBoxEstado.get()
            fecha = textBoxFecha.get()
            
            CClientes.ingresarClientes(nombres, precio, cantidad, categoria, codigo, estado, fecha)
            messagebox.showinfo('Información', 'Los datos fueron guardados corrrectamente')
            actualizarTreeView()
            #después de ingresar se limpian los campos para poder ingresar nuevos datos
            textBoxNombres.delete(0,END)
            textBoxPrecio.delete(0,END)
        except ValueError as error:
            print('Error al ingresar los datos {}'.format(error))

#Función que actualiza la visualización de la tabla
#Para que cuando meta un nuevo dato aparezca en el lado derecho - tabla
def actualizarTreeView():
    global tree
    #La tabla se va a reiniciar
    try:
        #Borra los elementos actuales del treeView,es decir cuando meta algo nuevo
        tree.delete(*tree.get_children())
        #Obtener nuevos datos para mostrar
        datos = CClientes.mostrarClientes()
        #Insertar los nuevos datos en el TreeView
        for row in CClientes.mostrarClientes():
            tree.insert("","end",values=row)
    except ValueError as error:
        print('Error al actualizar tabla {}'.format(error))

#Función que toma los datos de la tabla y los pone en las casillas de registro cuando
#le doy un click a la fila con todos los datos de un dato ya registrado
def seleccionarRegistro(event):
    try:
        #Obtener el ID de la selección
        itemSeleccionado = tree.focus()

        if itemSeleccionado:
            #Obtener los valores de cada columna asociada 
            values = tree.item(itemSeleccionado)['values']
            #Ponerlo en las casillas de registro
            textBoxId.delete(0, END)
            textBoxId.insert(0, values[0])

            textBoxNombres.delete(0, END)
            textBoxNombres.insert(0, values[1])

            textBoxPrecio.delete(0, END)
            textBoxPrecio.insert(0, values[2])

            textBoxCantidad.delete(0, END)
            textBoxCantidad.insert(0, values[3])

            textBoxCategoria.delete(0, END)
            textBoxCategoria.insert(0, values[4])

            textBoxCodigo.delete(0, END)
            textBoxCodigo.insert(0, values[5])

            textBoxEstado.delete(0, END)
            textBoxEstado.insert(0, values[6])

            textBoxFecha.delete(0, END)
            textBoxFecha.insert(0, values[7])
    except ValueError as error:
        print('Error al seleecionar registro {}'.format(error))    

#Función que modifica el registro de los datos en la base de datos de MySQL
def modificarRegistros():
        global textBoxId, textBoxNombres, textBoxPrecio, textBoxCantidad, textBoxCategoria, textBoxCodigo, textBoxEstado, textBoxFecha,groupBox

        try:
            if textBoxId is None or textBoxNombres is None or textBoxPrecio is None or textBoxCantidad is None or textBoxCategoria is None or textBoxCodigo is None or textBoxEstado is None or textBoxFecha is None:
                print('No están inicializados los espacios de registro')
                return
            idProducto = textBoxId.get()
            nombres = textBoxNombres.get()
            precio = textBoxPrecio.get()
            cantidad = textBoxCantidad.get()
            categoria = textBoxCategoria.get()
            codigo = textBoxCodigo.get()
            estado = textBoxEstado.get()
            fecha = textBoxFecha.get()

            CClientes.modificarClientes(idProducto, nombres, precio, cantidad, categoria, codigo, estado, fecha)
            messagebox.showinfo('Información', 'Los datos fueron actualizados corrrectamente')
            actualizarTreeView()
            #después de ingresar se limpian los campos para poder ingresar nuevos datos
            textBoxId.delete(0,END)
            textBoxNombres.delete(0,END)
            textBoxPrecio.delete(0,END)
        except ValueError as error:
            print('Error al modificar los datos {}'.format(error))

#Función que elimina el registro de los datos en la base de datos de MySQL
def EliminarRegistros():
        global textBoxId, textBoxNombres, textBoxPrecio, textBoxCantidad, textBoxCategoria, textBoxCodigo, textBoxEstado, textBoxFecha,groupBox

        try:
            if textBoxId is None :
                print('No están inicializados los espacios de registro')
                return
            idProducto = textBoxId.get()

            CClientes.EliminarClientes(idProducto)
            messagebox.showinfo('Información', 'Los datos fueron actualizados corrrectamente')
            actualizarTreeView()
            #después de ingresar se limpian los campos para poder ingresar nuevos datos
            textBoxId.delete(0,END)
            textBoxNombres.delete(0,END)
            textBoxPrecio.delete(0,END)
        except ValueError as error:
            print('Error al eliminar los datos {}'.format(error))

Formulario()
