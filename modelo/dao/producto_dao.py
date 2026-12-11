from modelo.conexion.conexionbd import ConexionBD

class ProductoDAO:
    def __init__(self):
        self.bd = ConexionBD()

    def _limpiar_fila(self, fila):
        if not fila:
            return None
        # Quita los espacios extra que PostgreSQL agrega en columnas char(n)
        fila["clave"] = fila["clave"].strip() if fila.get("clave") else ""
        fila["unidad"] = fila["unidad"].strip() if fila.get("unidad") else ""
        return fila

    def consultar(self):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM inventarios.fn_consultar_productos();")
                filas = cur.fetchall()
                return [self._limpiar_fila(f) for f in filas]
        finally:
            self.bd.desconectar()

    def buscar(self, clave):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute("SELECT * FROM inventarios.fn_buscar_producto(%s);", (clave,))
                fila = cur.fetchone()
                return self._limpiar_fila(fila)
        finally:
            self.bd.desconectar()

    def insertar(self, clave, descripcion, unidad, precio, existencia):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "CALL inventarios.sp_insertar_producto(%s, %s, %s, %s::numeric::money, %s);",
                    (clave, descripcion, unidad, precio, existencia)
                )
            self.bd.confirmar()
            return self.bd.obtener_ultimo_aviso()
        except Exception as e:
            self.bd.deshacer()
            raise e
        finally:
            self.bd.desconectar()

    def modificar(self, clave, descripcion, unidad, precio, existencia):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute(
                    "CALL inventarios.sp_modificar_producto(%s, %s, %s, %s::numeric::money, %s);",
                    (clave, descripcion, unidad, precio, existencia)
                )
            self.bd.confirmar()
            return self.bd.obtener_ultimo_aviso()
        except Exception as e:
            self.bd.deshacer()
            raise e
        finally:
            self.bd.desconectar()

    def eliminar(self, clave):
        conn = self.bd.conectar()
        try:
            with conn.cursor() as cur:
                cur.execute("CALL inventarios.sp_eliminar_producto(%s);", (clave,))
            self.bd.confirmar()
            return self.bd.obtener_ultimo_aviso()
        except Exception as e:
            self.bd.deshacer()
            raise e
        finally:
            self.bd.desconectar()