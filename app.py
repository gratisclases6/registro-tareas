from flask import Flask, render_template, request, redirect, url_for
from models import db, Task
from datetime import datetime

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tareas.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db.init_app(app)

@app.before_first_request
def create_tables():
    db.create_all()

@app.route('/')
def index():
    tareas = Task.query.all()
    return render_template('index.html', tareas=tareas)

@app.route('/add', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        nueva_tarea = Task(
            titulo=request.form['titulo'],
            fecha=datetime.strptime(request.form['fecha'], '%Y-%m-%d'),
            hora_inicio=request.form.get('hora_inicio'),
            hora_fin=request.form.get('hora_fin'),
            prioridad=request.form['prioridad'],
            estado=request.form['estado'],
            categoria=request.form['categoria'],
            subtareas=request.form.get('subtareas'),
            tiempo_estimado=request.form.get('tiempo_estimado'),
            tiempo_real=request.form.get('tiempo_real'),
            notas=request.form.get('notas'),
            adjuntos=request.form.get('adjuntos'),
            dependencias=request.form.get('dependencias')
        )
        db.session.add(nueva_tarea)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_task.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_task(id):
    tarea = Task.query.get(id)
    if request.method == 'POST':
        tarea.titulo = request.form['titulo']
        tarea.fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%d')
        tarea.hora_inicio = request.form.get('hora_inicio')
        tarea.hora_fin = request.form.get('hora_fin')
        tarea.prioridad = request.form['prioridad']
        tarea.estado = request.form['estado']
        tarea.categoria = request.form['categoria']
        tarea.subtareas = request.form.get('subtareas')
        tarea.tiempo_estimado = request.form.get('tiempo_estimado')
        tarea.tiempo_real = request.form.get('tiempo_real')
        tarea.notas = request.form.get('notas')
        tarea.adjuntos = request.form.get('adjuntos')
        tarea.dependencias = request.form.get('dependencias')
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('edit_task.html', tarea=tarea)

@app.route('/delete/<int:id>')
def delete_task(id):
    tarea = Task.query.get(id)
    db.session.delete(tarea)
    db.session.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
