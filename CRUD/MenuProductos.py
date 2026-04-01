from ConexionProductos import obtenerConexion

if obtenerConexion:
	conexion = obtenerConexion()
	cursor = conexion.cursor()

	def agregarProducto():
		try:
			nombre = input("Nombre del Producto: ")
			precio = float(input("Precio del Producto: "))
			print("ESTADO DEL PRODUCTO")
			print("1 = ACTIVO | 0 = INACTIVO")
			status = int(input("Estado del Producto: "))
			cursor.execute("insert into empresa.productos(nombre, precio, status) values (%s, %s, %s)", (nombre, precio, status))
			conexion.commit()
			print("Producto Agregado")
		except Exception as e:
			print("Error, al agregar el producto")

	def consultarProductos():
		try:
			cursor.execute("select * from empresa.productos")
			registros = cursor.fetchall()
			for productos in registros:
				print(" | ".join(map(str, productos)))
		except Exception as e:
			print("Error al consultar los productos")

	def actualizarProducto():
		try:
			id = int(input("ID del Producto para Actualizar: "))
			nombrenuevo = input("Nuevo Nombre del Producto: ")
			precionuevo = float(input("Nuevo Precio del Producto: "))
			print("ESTADO DEL PRODUCTO")
			print("1 = ACTIVO | 0 = INACTIVO")
			statusnuevo = int(input("Estado Nuevo del Producto: "))
			cursor.execute("update empresa.productos set nombre = %s, precio = %s, status = %s where  id = %s", (nombrenuevo, precionuevo, statusnuevo, id))
			conexion.commit()
			print("Producto Actualizado")
		except Exception as e:
			print("Error al actualizar el producto")

	def eliminarProducto():
		try:
			id = int(input("ID del Producto para Inhabilitar: "))
			status = int(input("Inhabita el Producto con el numero 0: "))
			cursor.execute("update empresa.productos set status = %s where id = %s", (status, id))
			conexion.commit()
			print("Produto Inhabilitado")
		except Exception as e:
			print("Error al inhabilitar el producto")

x = 1
while x != 0:
	try:
		print("Menu  CRUD de Productos")
		print("1. Agregar Producto")
		print("2. Consultar Productos")
		print("3. Actualizar Producto")
		print("4. Eliminar Producto")
		print("0. Cerra")
		x = int(input("Selecciona una opcion: "))
		print("="*50)

		if x == 1:
			agregarProducto()
			print("="*50)
		elif x == 2:
			consultarProductos()
			print("="*50)
		elif x == 3:
			actualizarProducto()
			print("="*50)
		elif x == 4:
			eliminarProducto()
			print("="*50)
		elif x == 0:
			print("Saliendo...")
		else:
			print("Opcion Invalida")
			print("="*50)
	except Exception as e:
		print("Ingresa numeros, No letras")
