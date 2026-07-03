from flask import Flask, render_template
from config import Config
from models import db, User, Ticket

app = Flask(__name__)
app.config.from_object(Config)

# Инициализация базы данных
db.init_app(app)

# Создание таблиц при первом запуске
with app.app_context():
    db.create_all()
    print("✅ База данных и таблицы созданы!")

# Тестовая страница, чтобы проверить, что всё работает
@app.route('/')
def index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)