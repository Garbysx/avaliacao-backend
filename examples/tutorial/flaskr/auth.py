from flask import Blueprint, render_template, request, redirect, url_for, flash, session, g
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from .models import db, User
from .uploads import salvar_imagem

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.before_app_request
def carregar_usuario():
    g.user = db.session.get(User, session['user_id']) if 'user_id' in session else None

def login_required(view):
    @wraps(view)
    def wrapped_view(**kwargs):
        if g.user is None:
            return redirect(url_for('auth.login'))
        return view(**kwargs)
    return wrapped_view

@bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username'].strip()
        password = request.form['password']
        if not username or not password:
            flash('Preencha todos os campos.')
        elif User.query.filter_by(username=username).first():
            flash('Usuário já cadastrado.')
        else:
            try:
                avatar = salvar_imagem(request.files.get('avatar'))
                db.session.add(User(username=username, password=generate_password_hash(password), avatar=avatar))
                db.session.commit()
                return redirect(url_for('auth.login'))
            except ValueError as erro:
                flash(str(erro))
    return render_template('auth/register.html')

@bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        user = User.query.filter_by(username=request.form['username'].strip()).first()
        if user and check_password_hash(user.password, request.form['password']):
            session.clear()
            session['user_id'] = user.id
            return redirect(url_for('blog.index'))
        flash('Usuário ou senha incorretos.')
    return render_template('auth/login.html')

@bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('blog.index'))
