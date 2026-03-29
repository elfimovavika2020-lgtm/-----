from flask import Flask, request, render_template_string

app = Flask(__name__)

# HTML-шаблон для страницы входа (простая форма)
LOGIN_PAGE = '''
<!DOCTYPE html>
<html>
<head>
    <title>Вход</title>
</head>
<body>
    <h2>Страница входа</h2>
    <form method="post">
        <label for="login">Логин:</label>
        <input type="text" id="login" name="login" required><br><br>
        <label for="pass">Пароль:</label>
        <input type="password" id="pass" name="pass" required><br><br>
        <button type="submit">Войти</button>
    </form>
    {% if message %}
        <p><strong>{{ message }}</strong></p>
    {% endif %}
</body>
</html>
'''

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ''
    if request.method == 'POST':
        # Получаем данные из формы
        login = request.form.get('login')
        password = request.form.get('pass')

        # Простейшая проверка (логин: admin, пароль: secret)
        if login == 'admin' and password == 'admin':
            message = 'Добро пожаловать!'
        else:
            message = 'Неверный логин или пароль.'

    # Отображаем страницу с формой и, возможно, сообщением
    return render_template_string(LOGIN_PAGE, message=message)

if __name__ == '__main__':
    app.run(debug=True)