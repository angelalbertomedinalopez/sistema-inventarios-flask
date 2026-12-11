import os
from flask import Flask, render_template, request, redirect, url_for, session, flash
from dotenv import load_dotenv
from modelo.dao.usuario_dao import UsuarioDAO
from modelo.dao.producto_dao import ProductoDAO

load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY", "clave_secreta_proyecto_flask_2026")

usuario_dao = UsuarioDAO()
producto_dao = ProductoDAO()

@app.route("/")
def inicio():
    return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    if "usuario" in session:
        return redirect(url_for("productos"))

    if request.method == "POST":
        nickname = request.form.get("nickname", "").strip()
        password = request.form.get("password", "").strip()

        user = usuario_dao.validar_usuario(nickname, password)
        if user:
            session["usuario"] = user.get("nickname") or nickname
            session["nombre"] = user.get("nombre") or nickname
            return redirect(url_for("productos"))
        else:
            flash("Usuario o contraseña incorrectos.", "danger")

    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect(url_for("login"))

@app.route("/productos")
def productos():
    if "usuario" not in session:
        return redirect(url_for("login"))
    lista = producto_dao.consultar()
    return render_template("productos.html", productos=lista)

@app.route("/productos/nuevo", methods=["GET", "POST"])
def nuevo_producto():
    if "usuario" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        clave = request.form.get("clave", "").strip()
        descripcion = request.form.get("descripcion", "").strip()
        unidad = request.form.get("unidad", "").strip()
        precio = float(request.form.get("precio", 0))
        existencia = int(request.form.get("existencia", 0))

        mensaje = producto_dao.insertar(clave, descripcion, unidad, precio, existencia)
        tipo = "danger" if "Error" in mensaje else "success"
        flash(mensaje, tipo)
        if tipo == "success":
            return redirect(url_for("productos"))

    return render_template("producto_form.html", producto=None)

@app.route("/productos/editar/<clave>", methods=["GET", "POST"])
def editar_producto(clave):
    if "usuario" not in session:
        return redirect(url_for("login"))

    if request.method == "POST":
        descripcion = request.form.get("descripcion", "").strip()
        unidad = request.form.get("unidad", "").strip()
        precio = float(request.form.get("precio", 0))
        existencia = int(request.form.get("existencia", 0))

        mensaje = producto_dao.modificar(clave, descripcion, unidad, precio, existencia)
        tipo = "danger" if "Error" in mensaje else "success"
        flash(mensaje, tipo)
        if tipo == "success":
            return redirect(url_for("productos"))

    producto = producto_dao.buscar(clave)
    if not producto:
        flash("Producto no encontrado.", "warning")
        return redirect(url_for("productos"))

    return render_template("producto_form.html", producto=producto)

@app.route("/productos/eliminar/<clave>", methods=["POST"])
def eliminar_producto(clave):
    if "usuario" not in session:
        return redirect(url_for("login"))
    mensaje = producto_dao.eliminar(clave)
    tipo = "danger" if "Error" in mensaje else "success"
    flash(mensaje, tipo)
    return redirect(url_for("productos"))

if __name__ == "__main__":
    app.run(debug=True)