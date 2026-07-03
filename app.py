from flask import Flask, render_template, redirect, url_for, flash, request
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import Config
from models import db, User, Ticket

app = Flask(__name__)
app.config.from_object(Config)

db.init_app(app)

# Настройка Flask-Login
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'
login_manager.login_message = 'Пожалуйста, войдите для доступа к этой странице.'


@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))


# Создание таблиц и тестовых данных
with app.app_context():
    db.create_all()
    print("✅ База данных и таблицы созданы!")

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


# --- Маршруты ---

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/register', methods=['GET', 'POST'])
def register():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    if request.method == 'POST':
        username = request.form.get('username')
        email = request.form.get('email')
        password = request.form.get('password')

        if User.query.filter_by(username=username).first():
            flash('Пользователь с таким именем уже существует', 'danger')
            return redirect(url_for('register'))

        if User.query.filter_by(email=email).first():
            flash('Пользователь с таким email уже существует', 'danger')
            return redirect(url_for('register'))

        user = User(username=username, email=email, role='user')
        user.set_password(password)
        db.session.add(user)
        db.session.commit()

        flash('Регистрация успешна! Теперь вы можете войти.', 'success')
        return redirect(url_for('login'))

    return render_template('register.html')


@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('index'))

    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        user = User.query.filter_by(username=username).first()

        if user is None or not user.check_password(password):
            flash('Неверное имя пользователя или пароль', 'danger')
            return redirect(url_for('login'))

        login_user(user)
        flash(f'Добро пожаловать, {user.username}!', 'success')
        return redirect(url_for('index'))

    return render_template('login.html')


@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('Вы вышли из системы.', 'info')
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)