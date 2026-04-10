#Importamos de la libreria de IA instalada 
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.naive_bayes import MultinomialNB
from textprocessor import textprocessor

class sentimentModel:
    """Inteligencia artificial y aprendizaje automatico"""

    def __init__(self):
        self.processor = textprocessor()
        self.vectorizer = CountVectorizer(ngram_range=(1,2))
        self.model = MultinomialNB()
        self.entrenado = False

    def entrenar_modelo(self):
        """Entrena la IA con ejemplos basicos (Aprendizaje supervisado)"""

        frases = [
            "Excelente producto muy buena calidad",
            "muy buen producto me gusto",
            "El mejor servicio que he tenido",
            "Pesimo producto no funciona",
            "Muy mala calidad, una decepcion",
            "No me gusto llego roto",
            "Estoy feliz con mi compra",
            "no me gusto la atencion que recibi al comprar el producto",
            "Se requiere que haya garantias del producto, me salio defectuoso",
            "Requiero que me hagan una devolucion de mi dinero, el producto esta horrible",
            "Se desarrollo una falla, requiero un contacto para que me ayuden con mi falla",
            "muy buen producto me gusto",
        ]

        etiquetas = [1,1,1,0,0,0,1,0,0,0,0,1]

        # 1 Preprocesamiento : limpiar cada frase
        frases_limpias = [" ".join(self.processor.limpiar_texto(f)) for f in frases] 

        # 2 Vectorizacion: convertir texto a matriz numerica 
        x = self.vectorizer.fit_transform(frases_limpias)

        # 3 Ajuste del modelo del entrenamiento
        self.model.fit(x,etiquetas)
        self.entrenado = True
        print("MODELO IA ENTRENADO EXITOSAMENTE")

    def predecir(self, texto):
        """Realiza la inferencia del sentimiento"""
        if not self.entrenado:
            return "MODELO NO ENTRENADO"
        
        # limpiar y transformar la entrada del usuario
        limpio = " ".join(self.processor.limpiar_texto(texto))
        vector = self.vectorizer.transform([limpio])

        # Realizar prediccion
        prediccion = self.model.predict(vector)
        return "Positivo" if prediccion[0] == 1 else "Negativo"
    
#Prueba del archivo

if __name__ == "__main__":
    ia = sentimentModel ()
    ia.entrenar_modelo ()

    test = input ("\n Escribe una opinion para probar la IA:" )
    resultado = ia.predecir(test)
    print("La IA clasifica esta reseña como:", resultado)