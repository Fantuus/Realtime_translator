from flask import Flask
from translator_website.BluePrint_Flask.views import index_blueprint
from translator_website.BluePrint_Flask.Training.preparation import preparation_for_training_blueprint
from translator_website.BluePrint_Flask.Training.training import training_blueprint


app = Flask(__name__)

app.register_blueprint(index_blueprint)
app.register_blueprint(preparation_for_training_blueprint)
app.register_blueprint(training_blueprint)


if __name__ == '__main__':
    app.run(debug=True)




