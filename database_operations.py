import mysql.connector

def conectar_db():
    try:
        conexion = mysql.connector.connect(
            host = "localhost",
            user = "root",
            password = "olakase1",
            database = "constancias",
            port = 3306
        )
        return conexion
    except mysql.connector.Error as err:
        print(f"Error al conectar a la base de datos: {err}")
        return None
    
def agregar_persona(nombre, correo):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO personal (nombre, correo) VALUES (%s, %s)",
            (nombre, correo)
        )
        conexion.commit()
        cursor.close()
        conexion.close()
        return True, "Usuario registrado con éxito"
    except mysql.connector.Error as err:
        return False,f"Error al registrar"
    
def cambiar_persona(nombre, correo, id_persona):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:

        cursor = conexion.cursor()

        cursor.execute("SELECT id_persona FROM personal WHERE id_persona = %s", (id_persona,))
        resultado = cursor.fetchone()
        if resultado is None:
            return False, "No se encontró el usuario con el ID especificado"
        cursor.execute(
            "UPDATE personal SET nombre = %s, correo = %s WHERE id_persona = %s",
            (nombre, correo, id_persona)
        )

        if cursor.rowcount == 0:
            return False, "No se pudo actualizar el usuario"

        conexion.commit()
        return True, "Usuario actualizado con éxito"
    except mysql.connector.Error as err:
        return False, f"Error al actualizar: {err}"
    finally:
        if cursor:
            cursor.close()
        if conexion:
            conexion.close()
    
def agregar_evento(nombre_evento, fecha_evento, organizador):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO evento (nombre_evento, fecha_evento,organizador) VALUES (%s, %s, %s)",
            (nombre_evento, fecha_evento,organizador)
        )
        conexion.commit()
        cursor.close()
        conexion.close()
        return True, "Evento registrado con éxito"
    except mysql.connector.Error as err:
        return False,f"Error al registrar"

def cambiar_evento(nombre_evento, fecha_evento, organizador, id):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id FROM evento WHERE id = %s", (id,))
        if cursor.fetchone() is None:
            cursor.close()
            conexion.close()
            return False, "No se encontró el evento con el ID especificado"
        cursor.execute(
            "UPDATE evento SET nombre_evento = %s, fecha_evento = %s,organizador= %s WHERE id = %s",
            (nombre_evento, fecha_evento,organizador, id)
        )
        if cursor.rowcount == 0:
            cursor.close()
            conexion.close()
            return False, "No se encontró el evento con ese ID"
        conexion.commit()
        cursor.close()
        conexion.close()
        return True, "Evento registrado con éxito"
    except mysql.connector.Error as err:
        return False,f"Error al registrar"
    
def registrar_participacion(id_persona, id_evento, rol):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO participaciones (id_persona, id_evento ,rol) VALUES (%s, %s, %s)",
            (id_persona, id_evento,rol)
        )
        conexion.commit()
        cursor.close()
        conexion.close()
        return True, " Registrado con éxito"
    except mysql.connector.Error as err:
        return False,f"Error al registrar"
    
def cambiar_participacion(id_persona, id_evento, rol, id):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor()
        cursor.execute("SELECT id FROM participaciones WHERE id = %s", (id,))
        if cursor.fetchone() is None:
            cursor.close()
            conexion.close()
            return False, "No se encontró la participación con el ID especificado"
        cursor.execute(
            "UPDATE participaciones SET id_persona= %s, id_evento= %s,rol = %s WHERE id = %s",
            (id_persona, id_evento,rol, id)
        )
        if cursor.rowcount == 0:
            cursor.close()
            conexion.close()
            return False, "No se encontró el evento con ese ID"
        conexion.commit()
        cursor.close()
        conexion.close()
        return True, " Registrado con éxito"
    except mysql.connector.Error as err:
        return False,f"Error al registrar"
    
def emitir_certificado(id_participacion,formato, plantilla):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor()
        cursor.execute(
            "INSERT INTO certificados(id_participacion,formato,plantilla) VALUES (%s, %s, %s)",
            (id_participacion,formato,plantilla)
        )
        conexion.commit()
        cursor.close()
        conexion.close()
        return True, "Certificado registrado con éxito"
    except mysql.connector.Error as err:
        return False,f"Error al registrar certificado"
    
    

def buscar_persona(id_persona):
    conexion = conectar_db()
    if not conexion:
        return None, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM personal WHERE id_persona = %s", (id_persona,))
        persona = cursor.fetchone()
        cursor.close()
        conexion.close()
        if persona:
            return persona, "Persona encontrada"
        else:
            return None, "No se encontró la persona"
    except mysql.connector.Error as err:
        return None, f"Error al buscar persona: {err}"


def buscar_evento(id_evento):
    conexion = conectar_db()
    if not conexion:
        return None, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor(dictionary=True)
        cursor.execute("SELECT * FROM evento WHERE id_evento = %s", (id_evento,))
        evento = cursor.fetchone()
        cursor.close()
        conexion.close()
        if evento:
            return evento, "Evento encontrado"
        else:
            return None, "No se encontró el evento"
    except mysql.connector.Error as err:
        return None, f"Error al buscar evento: {err}"


def eliminar_certificado(id_certificado):
    conexion = conectar_db()
    if not conexion:
        return False, "Error al conectar con la base de datos"

    try:
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM certificados WHERE id_certificado = %s", (id_certificado,))
        conexion.commit()
        filas_afectadas = cursor.rowcount
        cursor.close()
        conexion.close()
        if filas_afectadas > 0:
            return True, "Certificado eliminado con éxito"
        else:
            return False, "No se encontró el certificado a eliminar"
    except mysql.connector.Error as err:
        return False, f"Error al eliminar certificado: {err}"



