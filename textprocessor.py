import re
from db import databaseManager
import sqlite3

class textprocessor: 
    """Clase encargada de los algoritmos de limpieza de datos"""

    def __init__(self):
        #Lista simplificada de palabras que no aportan sentimiento
        self.stopwords = {"el","la","los","las","un","y","o","que"}

    def limpiar_texto(self, texto):
        """algoritmo de normalizacion y tokenizacion"""
        #Convertir en minusculas
        texto = texto.lower()

        #Eliminar caracteres especiales, usando expresiones regulares
        texto = re.sub(r"[^\w\s]", "", texto )

        # Tokenizacion: convertir string en lista de palabras 
        tokens=texto.split()

        #filtrado: Eliminar stopword usando logica de conjuntos
        tokens_limpios = [palabra for palabra in tokens if palabra not in self.stopwords]

        return tokens_limpios 
    
    def contar_frecuencias (self, tokens):
        """Uso de diccionarios para contar palabras"""
        frecuencias = {}
        for palabra in tokens:
            frecuencias [palabra] = frecuencias.get(palabra,0) + 1
        return frecuencias
    
if __name__== "__main__":
    #importamos o usamos las clases de las sesiones 1 y 2 
    admin_db = databaseManager()
    procesador = textprocessor ()

    print("-----PROCESAMIENTO ESTRATEGICO DE DATOS")

    #Recuperar datos de la DB
    conn = sqlite3.connect("sentiment_IQ.db")
    cursor = conn.cursor()
    cursor.execute("SELECT comentario FROM reviews")
    resenas = cursor.fetchall()

    # procesar cada reseña
    for r in resenas:
        texto_original = r[0]
        tokens = procesador.limpiar_texto(texto_original)
        frecuencia = procesador.contar_frecuencias(tokens)

        print(f"\nOriginal: {texto_original}")
        print(f"\nTockens Limpios: {tokens}")
        print(f"\nFrecuencias: {frecuencia}")
