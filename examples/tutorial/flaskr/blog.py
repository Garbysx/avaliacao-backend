from flask import Blueprint, render_template, request, redirect, url_for, flash, g, abort
from .models import db, Post
from .auth import login_required
from .uploads import salvar_imagem

bp = Blueprint('blog', __name__)

@bp.route('/')
def index():
    posts = Post.query.order_by(Post.created.desc()).all()
    return render_template('blog/index.html', posts=posts)

def buscar_post(id):
    post = db.get_or_404(Post, id)
    if post.author_id != g.user.id:
        abort(403)
    return post

@bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    if request.method == 'POST':
        title = request.form['title'].strip()
        if not title:
            flash('Informe o título.')
        else:
            try:
                imagem = salvar_imagem(request.files.get('imagem_post'))
                db.session.add(Post(title=title, body=request.form['body'], author_id=g.user.id, imagem_post=imagem))
                db.session.commit()
                return redirect(url_for('blog.index'))
            except ValueError as erro:
                flash(str(erro))
    return render_template('blog/form.html', post=None)

@bp.route('/<int:id>/update', methods=['GET', 'POST'])
@login_required
def update(id):
    post = buscar_post(id)
    if request.method == 'POST':
        title = request.form['title'].strip()
        if not title:
            flash('Informe o título.')
        else:
            try:
                imagem = salvar_imagem(request.files.get('imagem_post'))
                post.title = title
                post.body = request.form['body']
                if imagem:
                    post.imagem_post = imagem
                db.session.commit()
                return redirect(url_for('blog.index'))
            except ValueError as erro:
                flash(str(erro))
    return render_template('blog/form.html', post=post)

@bp.route('/<int:id>/delete', methods=['POST'])
@login_required
def delete(id):
    db.session.delete(buscar_post(id))
    db.session.commit()
    return redirect(url_for('blog.index'))
