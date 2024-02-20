# other_module.py

def some_function(app):
    with app.app_context():
        app.logger.info('Это логгер Flask из другого модуля!')
