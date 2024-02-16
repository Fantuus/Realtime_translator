from flask import Flask

app = Flask(__name__)

@app.route('/')
def index():
    app.logger.info('Получен запрос на главную страницу, inf')
    app.logger.error('Получен запрос на главную страницу, err')
    app.logger.warning('Получен запрос на главную страницу, war')
    return 'Привет, мир!'

if __name__ == '__main__':
    app.run(debug=True)
