from pymongo import MongoClient
import os

MONGO_URI = os.environ.get("MONGO_URI", "mongodb:mongodb://atlas-sql-691f95b17993fb12681768d7-vo8my.a.query.mongodb.net/libreria_evangeline?ssl=true&authSource=admin")
client = MongoClient(MONGO_URI)
db = client.get_default_database()

# Limpiar la colección existente
db.libros.delete_many({})

libros = [
    {
        "titulo": "Noches Blancas",
        "autor": "Fiodor Dostoievski",
        "precio": 345.09,
        "categoria": "literatura",
        "sinopsis": "Una conmovedora historia de amor y soledad en San Petersburgo que explora la naturaleza de los sueños y la realidad.",
        "paginas": 150,
        "idioma": "Español",
        "isbn": "9788491053255",
        "imagen": "noches_blancas.jpg",
        "stock": 15,
        "vendidos": 42
    },
    {
        "titulo": "Biblioteca de la Medianoche",
        "autor": "Matt Haig",
        "precio": 538.99,
        "categoria": "fantasia",
        "sinopsis": "Una biblioteca mágica entre la vida y la muerte donde cada libro representa una vida que pudo ser.",
        "paginas": 320,
        "idioma": "Español",
        "isbn": "9788427212541",
        "imagen": "biblioteca_medianoche.jpg",
        "stock": 8,
        "vendidos": 35
    },
    {
        "titulo": "Wings of Starlight",
        "autor": "Evangeline",
        "precio": 398.00,
        "categoria": "fantasia",
        "sinopsis": "Antes de ser la reina de la Hondonada de las Hadas, fue una joven hada que tuvo que escoger entre el deber y el corazón.",
        "paginas": 96,
        "idioma": "Español",
        "isbn": "266352683737",
        "imagen": "wings_starlight.jpg",
        "stock": 20,
        "vendidos": 28
    },
    {
        "titulo": "Tan Poca Vida",
        "autor": "Hanya Yanagihara",
        "precio": 460.00,
        "categoria": "literatura",
        "sinopsis": "Una épica novela sobre la amistad, el trauma y la capacidad de resistencia del espíritu humano.",
        "paginas": 280,
        "idioma": "Español",
        "isbn": "9788432231672",
        "imagen": "tan_poca_vida.jpg",
        "stock": 12,
        "vendidos": 25
    },
    {
        "titulo": "La Canción de Aquiles",
        "autor": "Madeline Miller",
        "precio": 460.00,
        "categoria": "fantasia",
        "sinopsis": "Una reinvención mágica de la leyenda de Aquiles a través de los ojos de su amigo Patroclo.",
        "paginas": 320,
        "idioma": "Español",
        "isbn": "9788499087993",
        "imagen": "cancion_aquiles.jpg",
        "stock": 10,
        "vendidos": 30
    },
    {
        "titulo": "Cien Años de Soledad",
        "autor": "Gabriel García Márquez",
        "precio": 389.00,
        "categoria": "literatura",
        "sinopsis": "La saga de la familia Buendía en el mítico pueblo de Macondo, obra cumbre del realismo mágico.",
        "paginas": 471,
        "idioma": "Español",
        "isbn": "9788437604947",
        "imagen": "cien_anos_soledad.jpg",
        "stock": 18,
        "vendidos": 55
    },
    {
        "titulo": "El Nombre del Viento",
        "autor": "Patrick Rothfuss",
        "precio": 520.00,
        "categoria": "fantasia",
        "sinopsis": "La historia de Kvothe, un personaje legendario que relata su propia y extraordinaria vida.",
        "paginas": 880,
        "idioma": "Español",
        "isbn": "9788401337208",
        "imagen": "nombre_viento.jpg",
        "stock": 7,
        "vendidos": 40
    },
    {
        "titulo": "Orgullo y Prejuicio",
        "autor": "Jane Austen",
        "precio": 295.00,
        "categoria": "literatura",
        "sinopsis": "La historia de Elizabeth Bennet y el señor Darcy en la Inglaterra rural del siglo XIX.",
        "paginas": 432,
        "idioma": "Español",
        "isbn": "9788491053256",
        "imagen": "orgullo_prejuicio.jpg",
        "stock": 22,
        "vendidos": 38
    }
]

db.libros.insert_many(libros)
print("Seed completado. Libros insertados:", db.libros.count_documents({}))