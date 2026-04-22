from flask import Flask,render_template,redirect,request
import sqlite3

app = Flask(__name__)

def init_database():
    conn = sqlite3.connect("citas.db")
    conn.execute(
    """
    CREATE TABLE IF NOT EXISTS pacientes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    mascota TEXT NOT NULL,
    propietario TEXT NOT NULL,
    especie TEXT,
    fecha TEXT NOT NULL
    )
    """
    )
    conn.commit()
    conn.close()

init_database()

@app.route("/")
def agenda():
    conn = sqlite3.connect("citas.db")
    conn.row_factory=sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pacientes")
    pacientes = cursor.fetchall()
    return render_template("index.html",pacientes=pacientes)

@app.route("/crear")
def crear():
    return render_template("agendar.html")

@app.route("/agendar",methods=['POST'])
def agendar():
    mascota = request.form['mascota']
    propietario = request.form['propietario']
    especie = request.form['especie']
    fecha = request.form['fecha']
    conn = sqlite3.connect("citas.db")
    conn.execute("INSERT INTO pacientes (mascota,propietario,especie,fecha) VALUES (?,?,?,?)",(mascota,propietario,especie,fecha))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/editar/<int:id>")
def editar(id):
    conn = sqlite3.connect("citas.db")
    conn.row_factory=sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM pacientes WHERE id=?",(id,))
    paciente = cursor.fetchone()
    return render_template("modificar.html",paciente=paciente)

@app.route("/modificar/<int:id>",methods=['POST'])
def modificar(id):
    mascota = request.form['mascota']
    propietario = request.form['propietario']
    especie = request.form['especie']
    fecha = request.form['fecha']
    conn = sqlite3.connect("citas.db")
    conn.execute("UPDATE pacientes SET mascota=?,propietario=?,especie=?,fecha=? WHERE id=?",(mascota,propietario,especie,fecha,id))
    conn.commit()
    conn.close()
    return redirect("/")

@app.route("/eliminar/<int:id>")
def cancelar(id):
    conn = sqlite3.connect("citas.db")
    conn.execute("DELETE FROM pacientes WHERE id=?",(id,))
    conn.commit()
    conn.close()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)