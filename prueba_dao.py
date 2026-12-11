from modelo.dao.producto_dao import ProductoDAO

dao = ProductoDAO()

print("--- 1. CONSULTA INICIAL ---")
print(dao.consultar())

print("\n--- 2. INSERTAR PRODUCTO DE PRUEBA ---")
print("Mensaje BD:", dao.insertar("PRU001", "Teclado Mecánico RGB", "PZA", 850.50, 15))

print("\n--- 3. INTENTAR INSERTAR VACÍO (DEBE RECHAZARLO) ---")
print("Mensaje BD:", dao.insertar("PRU002", "", "PZA", 100, 5))

print("\n--- 4. BUSCAR PRODUCTO ---")
print(dao.buscar("PRU001"))

print("\n--- 5. MODIFICAR PRODUCTO ---")
print("Mensaje BD:", dao.modificar("PRU001", "Teclado Inalámbrico", "PZA", 990.00, 10))

print("\n--- 6. ELIMINAR PRODUCTO DE PRUEBA ---")
print("Mensaje BD:", dao.eliminar("PRU001"))