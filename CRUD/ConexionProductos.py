import psycopg2

def obtenerConexion():
        try:
                return psycopg2.connect(user = 'gestor', password = '', host = 'localhost', database = 'gestor_de_productos', port = )
        except Exception as e:
                return None

