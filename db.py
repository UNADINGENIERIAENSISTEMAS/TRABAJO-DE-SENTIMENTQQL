import sqlite3
from datetime import datetime

class databaseManager:
    """CLASE ECARGADA DE LA PERSISTENCIA DE DATOS"""

    def __init__ ( self, db_name="sentiment_IQ.db"):
        self.db_name = db_name
        self.init_db()

    def init_db (self):
        """CREA LA TABLA"""
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS REVIEWS(
                Id INTEGER PRIMARY KEY AUTOINCREMENT,
                       PRODUCTO TEXT NOT NULL,
                       COMENTARIO TEXT NOT NULL,
                       SENTIMIENTO_IA TEXT,
                       FECHA TEXT
            )
        
        """)
        conn.commit ()
        conn.close ()
        print ("BASE DE DATOS INICIALIZADA CORRECTAMENTE.")
    
    def registrar_reviews(self, producto, comentario, sentimiento="pendiente"):
        """INSERTAR UNA NUEVA RESEÑA EN LA BASE DE DATOS"""

        # Formato correcto de fecha
        fecha_actual = datetime.now().strftime("%d/%m/%Y, %H:%M:%S")

        try:
            conn = sqlite3.connect(self.db_name)
            cursor = conn.cursor()

            cursor.execute("""
                INSERT INTO REVIEWS (PRODUCTO, COMENTARIO, SENTIMIENTO_IA, FECHA)
                VALUES (?, ?, ?, ?)
            """, (producto, comentario, sentimiento, fecha_actual))

            conn.commit()
            print(f"EXITO: RESEÑA DE {producto} guardada")

        except Exception as e:
            print(f"ERROR AL GUARDAR: {e}")

        finally:
            conn.close()
            
            
            
# PRUEBA DE LA SESION 1 
if __name__ == "__main__":
        # 1. INSTANCIAR EL GESTOR  (POO)
        admin_db = databaseManager()

        # 2. SIMULAR ENTRADA DE USUARIO
        print ( "----REGISTRO DE FEEDBACK SENTIMENT IQ----")
        prod = input("NOMBRE DEL PRODUCTO: ")
        REV = input (" ESCRIBA TU RESEÑA: ")

        admin_db.registrar_reviews (prod, REV)


        
              