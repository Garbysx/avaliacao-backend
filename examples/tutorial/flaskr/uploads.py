from flask import current_app
from werkzeug.utils import secure_filename
from PIL import Image
from pathlib import Path
from uuid import uuid4

def salvar_imagem(arquivo):
    if not arquivo or not arquivo.filename:
        return None
    nome = secure_filename(arquivo.filename)
    extensao = Path(nome).suffix.lower()
    if extensao not in ('.jpg', '.jpeg', '.png', '.webp'):
        raise ValueError('Escolha uma imagem JPG, PNG ou WEBP.')
    try:
        with Image.open(arquivo.stream) as imagem:
            imagem.verify()
        arquivo.stream.seek(0)
    except (OSError, ValueError, Image.DecompressionBombError):
        raise ValueError('Imagem inválida.')
    nome = uuid4().hex + '_' + nome[:100] + extensao
    arquivo.save(Path(current_app.static_folder, 'uploads', nome))
    return nome
