from flask import Flask, render_template
from config import Config
from models import db, User, Ticket
from flask_login import LoginManager, login_user, logout_user, login_required, current_user

app = Flask(__name__)
app.config.from_object(Config)

# Настройка Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'  # куда перенаправлять, если не авторизован
login_manager.login_message = 'Пожалуйста, войдите для доступа к этой странице.'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

db.init_app(app)

with app.app_context():
    db.create_all()
    print("✅ База данных и таблицы созданы!")

    from models import User, Ticket

    if User.query.first() is None:
        user1 = User(username='admin', email='admin@example.com', role='support')
        user1.set_password('123')

        user2 = User(username='ivan', email='ivan@example.com', role='user')
        user2.set_password('123')

        db.session.add(user1)
        db.session.add(user2)
        db.session.commit()
        print("✅ Тестовые пользователи созданы!")

        ticket = Ticket(
            title='Не работает принтер',
            description='При отправке на печать ничего не происходит. Помогите!',
            priority='Высокий',
            user_id=user2.id,
            assigned_to=user1.id
        )
        db.session.add(ticket)
        db.session.commit()
        print("✅ Тестовая заявка создана!")


@app.route('/')
def index():
    return render_template('index.html')


if __name__ == '__main__':
    app.run(debug=True)