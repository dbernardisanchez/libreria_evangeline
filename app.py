from flask import Flask, render_template, request, redirect, url_for, flash, session
from pymongo import MongoClient
from bson.objectid import ObjectId
import os
import hashlib

app = Flask(__name__)
app.secret_key = os.environ.get("FLASK_SECRET", "dev-secret-evangeline")

MONGO_URI = os.environ.get("MONGO_URI", "mongodb://localhost:27017/libreria_evangeline")
client = MongoClient(MONGO_URI)
db = client.get_default_database()

def to_str_id(doc):
    if not doc:
        return None
    doc['id'] = str(doc['_id'])
    return doc

def to_str_list(cursor):
    return [to_str_id(d) for d in cursor]

# Rutas de autenticación
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        correo = request.form.get("correo", "").strip()
        contraseña = request.form.get("contraseña", "").strip()
        
        # Aquí iría la lógica de autenticación real
        if correo and contraseña:
            session['usuario'] = correo
            flash("Inicio de sesión exitoso", "success")
            return redirect(url_for("index"))
        else:
            flash("Credenciales incorrectas", "danger")
    
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.pop('usuario', None)
    flash("Sesión cerrada", "info")
    return redirect(url_for("index"))

@app.route("/registro", methods=["GET", "POST"])
def registro():
    if request.method == "POST":
        nombre = request.form.get("nombre", "").strip()
        correo = request.form.get("correo", "").strip()
        telefono = request.form.get("telefono", "").strip()
        contraseña = request.form.get("contraseña", "").strip()
        
        # Aquí iría el registro en la base de datos
        if nombre and correo and contraseña:
            session['usuario'] = correo
            flash("Registro exitoso. ¡Bienvenido a Evangeline!", "success")
            return redirect(url_for("index"))
    
    return render_template("registro.html")

# Rutas principales (mantienen la misma funcionalidad que antes)
@app.route("/")
def index():
    libros = to_str_list(db.libros.find().limit(8))
    mas_vendidos = to_str_list(db.libros.find().sort("vendidos", -1).limit(4))
    return render_template("index.html", libros=libros, mas_vendidos=mas_vendidos)

@app.route("/libros")
def listar_libros():
    categoria = request.args.get('categoria', '')
    query = {"categoria": categoria} if categoria else {}
    libros = to_str_list(db.libros.find(query))
    return render_template("libros.html", libros=libros, categoria=categoria)

# ... (el resto de las rutas se mantienen igual que en la versión anterior)
@app.route("/libro/<id>")
def ver_libro(id):
    try:
        libro = db.libros.find_one({"_id": ObjectId(id)})
    except:
        libro = None
    if not libro:
        flash("Libro no encontrado.", "danger")
        return redirect(url_for("index"))
    libro = to_str_id(libro)
    return render_template("ver_libro.html", libro=libro)

@app.route("/agregar_carrito/<libro_id>", methods=["POST"])
def agregar_carrito(libro_id):
    if 'carrito' not in session:
        session['carrito'] = []
    
    try:
        libro = db.libros.find_one({"_id": ObjectId(libro_id)})
    except:
        libro = None
    
    if not libro:
        flash("Libro no encontrado.", "danger")
        return redirect(url_for("index"))
    
    carrito = session['carrito']
    encontrado = False
    for item in carrito:
        if item['libro_id'] == libro_id:
            item['cantidad'] += 1
            encontrado = True
            break
    
    if not encontrado:
        carrito.append({
            'libro_id': libro_id,
            'titulo': libro['titulo'],
            'precio': libro['precio'],
            'cantidad': 1,
            'imagen': libro.get('imagen', '')
        })
    
    session['carrito'] = carrito
    session.modified = True
    flash(f"'{libro['titulo']}' agregado al carrito", "success")
    return redirect(request.referrer or url_for("index"))

@app.route("/eliminar_carrito/<int:index>", methods=["POST"])
def eliminar_carrito(index):
    if 'carrito' in session and 0 <= index < len(session['carrito']):
        libro_eliminado = session['carrito'].pop(index)
        session.modified = True
        flash(f"'{libro_eliminado['titulo']}' eliminado del carrito", "info")
    return redirect(url_for("ver_carrito"))

@app.route("/carrito")
def ver_carrito():
    carrito = session.get('carrito', [])
    total = sum(item['precio'] * item['cantidad'] for item in carrito)
    return render_template("carrito.html", carrito=carrito, total=total)

@app.route("/checkout")
def checkout():
    carrito = session.get('carrito', [])
    if not carrito:
        flash("El carrito está vacío", "warning")
        return redirect(url_for("index"))
    
    total = sum(item['precio'] * item['cantidad'] for item in carrito)
    return render_template("checkout.html", carrito=carrito, total=total)

# CRUD administrativo
@app.route("/admin/libros")
def admin_libros():
    libros = to_str_list(db.libros.find())
    return render_template("admin_libros.html", libros=libros)

@app.route("/admin/libros/new", methods=["GET", "POST"])
def crear_libro():
    if request.method == "POST":
        libro = {
            "titulo": request.form.get("titulo", "").strip(),
            "autor": request.form.get("autor", "").strip(),
            "precio": float(request.form.get("precio", 0)),
            "categoria": request.form.get("categoria", "").strip(),
            "sinopsis": request.form.get("sinopsis", "").strip(),
            "paginas": int(request.form.get("paginas", 0)),
            "idioma": request.form.get("idioma", "").strip(),
            "isbn": request.form.get("isbn", "").strip(),
            "imagen": request.form.get("imagen", "").strip(),
            "stock": int(request.form.get("stock", 0)),
            "vendidos": 0
        }
        db.libros.insert_one(libro)
        flash("Libro creado correctamente.", "success")
        return redirect(url_for("admin_libros"))
    return render_template("admin_crear_libro.html")

@app.route("/admin/libros/delete/<id>", methods=["POST"])
def eliminar_libro(id):
    try:
        db.libros.delete_one({"_id": ObjectId(id)})
        flash("Libro eliminado.", "info")
    except Exception as e:
        flash("Error al eliminar: " + str(e), "danger")
    return redirect(url_for("admin_libros"))

if __name__ == "__main__":
    app.run(debug=True)

    