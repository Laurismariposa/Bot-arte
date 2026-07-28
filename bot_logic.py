import random
import pyttsx3


def sintetizador(texto):
    engine = pyttsx3.init()
    engine.setProperty("rate", 170)
    engine.setProperty("volume", 1)
    voices = engine.getProperty("voices")
    engine.setProperty("voice", voices[0].id)
    engine.say(texto)
    engine.runAndWait()


def time():
    tiempos = [
        "10min", "15min", "20min", "25min",
        "30min", "35min", "40min",
        "45min", "50min", "55min", "60min",
    ]
    tiempo = random.choice(tiempos)

    return tiempo


def topic():
    temas = [
        "Bosque", "Ojos", "Manos",
        "Rostro", "Animales",
        "Lugares", "Flores", "Mar", "Lago",
        "Cielo", "Personas", "Fantasía", "Terror",
        "Ciencia ficción", "Una canción", "Una situación", "Una emoción",
        "Un sentimiento", "Un objeto", "El espacio", "Arquitectura",
    ]
    tema = random.choice(temas)

    return tema


def shades():
    gamas = [
        "amarillos", "verdes", "azules", "rojos",
        "morados", "naranjas", "blancos", "negros",
        "grises", "rosados", "pasteles", "neón",
    ]
    tonos = random.choice(gamas)

    return tonos


def tool():
    herramientas = [
        "Tradicional", "Digital"
    ]
    herramienta = random.choice(herramientas)

    return herramienta


def style():
    opciones = [
        "Caricatura", "Realista", "Impresionista", "Gótico",
        "Expresionista", "Romántico", "Renacentista",
        "Surrealista", "Cubista", "postimpresionista",
        "Abstracto", "Pop art"
    ]
    estilo = random.choice(opciones)

    return estilo


def artistas(estilo):
    maestros = {"Caricatura": "Honoré Daumier", "Realista": "Gustave Courbet",
                "Impresionista": "Claude Monet",
                "Gótico": "Rogier Van der Weyden",
                "Expresionista": "Edvard Munch",
                "Romántico": "Caspar David Friedrich",
                "Renacentista": "Leonardo Da Vinci",
                "Surrealista": "Salvador Dalí",
                "Cubista": "Pablo Picasso",
                "postimpresionista": "Vincent van Gogh",
                "Abstracto": "Vasili Kandiski",
                "Pop art": "Andy Warhol"}

    return maestros[estilo]
