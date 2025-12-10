import pyodbc

conexion = pyodbc.connect(
    "Driver={ODBC Driver 17 for SQL Server};"
    "Server=(localdb)\\mafis;"
    "Database=ReservasHotel;"   # <-- Cambia aquí si ya tienes una BD llamada 'hotel'
    "Trusted_Connection=yes;"
)

print("✅ Conexión exitosa")

conexion.close()
