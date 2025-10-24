import os
from flask import Flask, render_template, request, redirect, url_for, flash
from db import get_connection

app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET", "lab5-secret")  # para mensajes flash

# Inicializa DB al arrancar: crea tabla si no existe
def init_db():
    with get_connection() as conn:
        with conn.cursor() as cur:
            with open(os.path.join(os.path.dirname(__file__), "schema.sql"), "r", encoding="utf-8") as f:
                cur.execute(f.read())

@app.before_first_request
def before_first_request():
    init_db()

# ---------------------------
# RUTAS CRUD DE PROFESOR
# ---------------------------

@app.route("/")
def home():
    return redirect(url_for("listar_profesores"))

@app.route("/profesores")
def listar_profesores():
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM profesor ORDER BY profesor_id DESC")
            profesores = cur.fetchall()
    return render_template("profesores/index.html", profesores=profesores)

@app.route("/profesores/nuevo", methods=["GET", "POST"])
def nuevo_profesor():
    if request.method == "POST":
        data = (
            request.form["nombre"].strip(),
            request.form["apellido"].strip(),
            request.form["dni"].strip(),
            request.form["email"].strip(),
            request.form.get("telefono", "").strip(),
            request.form.get("especialidad", "").strip(),
            request.form.get("titulo_academico", "").strip(),
        )
        sql = """INSERT INTO profesor (nombre, apellido, dni, email, telefono, especialidad, titulo_academico)
                 VALUES (%s,%s,%s,%s,%s,%s,%s)"""
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(sql, data)
            flash("Profesor creado correctamente.", "success")
            return redirect(url_for("listar_profesores"))
        except Exception as e:
            flash(f"Error al crear: {e}", "danger")
    return render_template("profesores/nuevo.html")

@app.route("/profesores/<int:profesor_id>/editar", methods=["GET", "POST"])
def editar_profesor(profesor_id):
    if request.method == "POST":
        data = (
            request.form["nombre"].strip(),
            request.form["apellido"].strip(),
            request.form["dni"].strip(),
            request.form["email"].strip(),
            request.form.get("telefono", "").strip(),
            request.form.get("especialidad", "").strip(),
            request.form.get("titulo_academico", "").strip(),
            profesor_id,
        )
        sql = """UPDATE profesor
                 SET nombre=%s, apellido=%s, dni=%s, email=%s, telefono=%s,
                     especialidad=%s, titulo_academico=%s
                 WHERE profesor_id=%s"""
        try:
            with get_connection() as conn:
                with conn.cursor() as cur:
                    cur.execute(sql, data)
            flash("Profesor actualizado.", "success")
            return redirect(url_for("listar_profesores"))
        except Exception as e:
            flash(f"Error al actualizar: {e}", "danger")

    # GET: cargar datos
    with get_connection() as conn:
        with conn.cursor() as cur:
            cur.execute("SELECT * FROM profesor WHERE profesor_id=%s", (profesor_id,))
            prof = cur.fetchone()
    if not prof:
        flash("Profesor no encontrado.", "warning")
        return redirect(url_for("listar_profesores"))
    return render_template("profesores/editar.html", prof=prof)

@app.route("/profesores/<int:profesor_id>/eliminar", methods=["POST"])
def eliminar_profesor(profesor_id):
    try:
        with get_connection() as conn:
            with conn.cursor() as cur:
                cur.execute("DELETE FROM profesor WHERE profesor_id=%s", (profesor_id,))
        flash("Profesor eliminado.", "info")
    except Exception as e:
        flash(f"Error al eliminar: {e}", "danger")
    return redirect(url_for("listar_profesores"))
