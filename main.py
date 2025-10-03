import mysql.connector  # puedes cambiar a psycopg2 o pyodbc según la BD
import math

# -----------------------------
# FUNCIONES PRINCIPALES
# -----------------------------

def conectar_bd(host, user, password, database):
    """Conectar a la base de datos y devolver la conexión."""
    try:
        conn = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        print("✅ Conexión exitosa a la base de datos.")
        return conn
    except mysql.connector.Error as err:
        print(f"❌ Error al conectar: {err}")
        return None

def leer_datos(conexion, tabla, columna):
    """Leer una columna numérica de una tabla y devolverla como lista de floats."""
    datos = []
    try:
        cursor = conexion.cursor()
        cursor.execute(f"SELECT {columna} FROM {tabla}")
        resultados = cursor.fetchall()

        for fila in resultados:
            try:
                valor = float(fila[0])
                datos.append(valor)
            except (ValueError, TypeError):
                # Ignorar valores nulos o no numéricos
                continue
        return datos

    except Exception as e:
        print(f"❌ Error al leer datos: {e}")
        return []


def calcular_media(lista):
    """Calcular la media aritmética."""
    if len(lista) == 0:
        return 0
    return sum(lista) / len(lista)


def calcular_desviacion(lista, media):
    """Calcular la desviación estándar (poblacional)."""
    if len(lista) <= 1:
        return 0
    suma = sum((x - media) ** 2 for x in lista)
    return math.sqrt(suma / len(lista))


def mostrar_resultados(lista, media, desviacion):
    """Mostrar estadísticas de la lista."""
    if not lista:
        print("⚠️ No hay datos para mostrar resultados.")
        return

    minimo = min(lista)
    maximo = max(lista)
    rango = maximo - minimo

    print("\n📊 Resultados del cálculo:")
    print(f"- Cantidad de datos: {len(lista)}")
    print(f"- Media: {media:.6f}")
    print(f"- Desviación estándar: {desviacion:.6f}")
    print(f"- Mínimo: {minimo}")
    print(f"- Máximo: {maximo}")
    print(f"- Rango: {rango}")


# -----------------------------
# PROGRAMA PRINCIPAL
# -----------------------------

def main():
    # Datos de conexión (puedes cambiarlos según tu BD)
    host = "localhost"
    user = "root"
    password = ""
    database = "estadistica"

    # Conexión
    conexion = conectar_bd(host, user, password, database)
    if not conexion:
        return
    
    tabla = "valores"
    columna = "numero"
    # Leer datos
    datos = leer_datos(conexion, tabla, columna)
    
    if not datos:
        print("⚠️ No se obtuvieron datos válidos.")
        return

    # Cálculos
    media = calcular_media(datos)
    desviacion = calcular_desviacion(datos, media)

    # Mostrar resultados
    mostrar_resultados(datos, media, desviacion)


if __name__ == "__main__":
    main()
