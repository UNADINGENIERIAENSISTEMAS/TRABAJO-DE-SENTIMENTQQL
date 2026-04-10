import sqlite3
from db import databaseManager
from SENTIMENT_MODEL import sentimentModel

class sentimentIQ_App:
    """clase Maestra: integra DB, procesamiento e IA"""

    def __init__(self):
        # Inicializamos los modulos anteriores 
        self.admin_db = databaseManager()
        self.ia = sentimentModel()
        self.ia.entrenar_modelo()

    def ejecutar_pipeline(self):
        """Procesa las reseñas pendientes en la base de datos"""
        print("\n" + "="*40)
        print("INICIANDO ANALISIS AUTOMATIZADO".center(40, "-"))

        try:
            conn = sqlite3.connect("sentiment_IQ.db")
            cursor = conn.cursor()

            cursor.execute("SELECT id, comentario FROM reviews WHERE sentimiento_ia = 'pendiente'")
            pendientes = cursor.fetchall()

            if not pendientes:
                print(">>>> NO HAY RESEÑAS PENDIENTES POR ANALIZAR.")
                return
            
            print(f">>>> SE ENCONTRARON {len(pendientes)} Reseñas nuevas.")

            for item in pendientes:
                id_db, comentario = item

                # La IA realiza la prediccion
                prediccion = self.ia.predecir(comentario)

                # Actualizacion del registro de la base de datos (UPDATE)
                cursor.execute(
                    "UPDATE reviews SET sentimiento_ia = ? WHERE id = ?",
                    (prediccion, id_db)
                )

                print(f"ID {id_db}: {comentario[:30]}... --> clasificado como: {prediccion}")

            conn.commit()
            print("\n >>> base de datos actualizada")

        except Exception as e:
            print(f"Error en el pipeline: {e}")

        finally:
            conn.close()


if __name__ == "__main__":
    app = sentimentIQ_App()

    # procesar todo lo que esta en el DB
    app.ejecutar_pipeline()
        