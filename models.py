from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin
from datetime import datetime

# Создаём объект для работы с БД
db = SQLAlchemy()


# --- Таблица "Пользователи" (Справочник) ---
class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(128))
    role = db.Column(db.String(20), default='user')  # 'user' или 'support'
    tickets = db.relationship('Ticket', backref='author', lazy='dynamic')

    def __repr__(self):
        return f'<User {self.username}>'


# --- Таблица "Заявки" (Документ) ---
class Ticket(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text, nullable=False)
    status = db.Column(db.String(20), default='Новая')  # Новая, В работе, Решена, Закрыта
    priority = db.Column(db.String(10), default='Средний')  # Низкий, Средний, Высокий
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Связь с таблицей пользователей (кто создал)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))

    # Связь с исполнителем (кто назначен)
    assigned_to = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=True)

    def __repr__(self):
        return f'<Ticket {self.id}: {self.title}>'