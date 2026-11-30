from flask import Blueprint, render_template, request, flash
from math import isfinite

bp = Blueprint('calculos', __name__)

# Tabela mensal ilustrativa de 2025, sem deduções adicionais.
def calcular_irpf(salario):
    if salario <= 2428.80:
        return 0
    elif salario <= 2826.65:
        return salario * 0.075 - 182.16
    elif salario <= 3751.05:
        return salario * 0.15 - 394.16
    elif salario <= 4664.68:
        return salario * 0.225 - 675.49
    return salario * 0.275 - 908.73

def calcular_rescisao(salario, meses):
    return salario / 12 * meses

@bp.route('/painel', methods=['GET', 'POST'])
def painel():
    irpf = rescisao = None
    if request.method == 'POST':
        try:
            salario = float(request.form['salario'])
            if not isfinite(salario) or salario < 0:
                raise ValueError()
            if request.form['tipo'] == 'irpf':
                irpf = calcular_irpf(salario)
            else:
                meses = int(request.form['meses'])
                if not 0 <= meses <= 12:
                    raise ValueError()
                rescisao = calcular_rescisao(salario, meses)
        except (ValueError, OverflowError):
            flash('Informe valores válidos.')
    return render_template('calculos/index.html', irpf=irpf, rescisao=rescisao)
