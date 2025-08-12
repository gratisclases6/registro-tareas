from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(200), nullable=False)
    fecha = db.Column(db.Date, nullable=False)
    hora_inicio = db.Column(db.String(10))
    hora_fin = db.Column(db.String(10))
    prioridad = db.Column(db.String(20))
    estado = db.Column(db.String(20))
    categoria = db.Column(db.String(100))
    subtareas = db.Column(db.Text)
    tiempo_estimado = db.Column(db.String(20))
    tiempo_real = db.Column(db.String(20))
    notas = db.Column(db.Text)
    adjuntos = db.Column(db.String(300))
    dependencias = db.Column(db.String(200))
