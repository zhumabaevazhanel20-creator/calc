from flask import Flask, request

app = Flask(__name__)


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        s = float(request.form['s'])
        l = float(request.form['l'])
        p = float(request.form['p'])

        m = l * 12
        mp = p / 100 / 12

        if mp == 0:
            pay = s / m
        else:
            pay = s * (mp * (1 + mp) ** m) / ((1 + mp) ** m - 1)

        total = pay * m
        over = total - s

        return f'''
        <h2>Результат</h2>
        <p>Платеж: {round(pay, 2)} ₽</p>
        <p>Всего: {round(total, 2)} ₽</p>
        <p>Переплата: {round(over, 2)} ₽</p>
        <a href="/">Назад</a>
        '''

    return '''
    <form method="POST">
        <input name="s" placeholder="Сумма" required><br>
        <input name="l" placeholder="Срок (лет)" required><br>
        <input name="p" placeholder="Процент" required><br>
        <button>Рассчитать</button>
    </form>
    '''


app.run()