# Avaliação Backend - Flaskr

Projeto baseado na estrutura do tutorial Flaskr, com MVC, SQLAlchemy, Bootstrap e cálculos financeiros.

## Executar no Windows

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m flask --app flaskr run --debug
```

Acesse http://127.0.0.1:5000. O banco é criado automaticamente.

## Organização
- models.py: classes User e Post e relacionamento.
- auth.py: cadastro e login.
- blog.py: criação, edição e exclusão de posts.
- uploads.py: validação e salvamento de imagens.
- calculos.py: IRPF estimado (tabela de maio de 2025, exemplo didático) e 13º proporcional, sem persistência.
- templates: páginas com Bootstrap.

## Testes manuais
Cadastrar usuário com avatar, entrar, criar post com imagem, editar imagem, excluir post e testar o painel. Exemplo: salário 3000 e 6 meses resulta em 1500 de 13º. IRPF ilustrativo para 3000 resulta em 55,84.

Projeto local para estudo; a chave de sessão é de desenvolvimento. Não usar em produção sem ajustes de segurança.
