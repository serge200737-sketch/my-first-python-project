import os


class Config:
    # Секретный ключ для безопасности сессий (нужен Flask-Login)
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'мой-супер-секретный-ключ-12345'

    # Путь к файлу базы данных SQLite в папке проекта
    basedir = os.path.abspath(os.path.dirname(__file__))
    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'helpdesk.db')

    # Отключаем сигнал, который жрёт память (стандартная практика)
    SQLALCHEMY_TRACK_MODIFICATIONS = False