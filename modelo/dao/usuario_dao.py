from modelo.conexion.conexionbd import ConexionBD

class UsuarioDAO:
    def __init__(self):
        self.bd = ConexionBD()

    def validar_usuario(self, nickname, password):
        conexion = self.bd.obtener_conexion()
        try:
            with conexion.cursor() as cur:
                cur.execute(
                    "SELECT * FROM mantenimiento.fn_validar_usuario(%s, %s);",
                    (nickname, password)
                )
                return cur.fetchone()
        finally:
            self.bd.desconectar()