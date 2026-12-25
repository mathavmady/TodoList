from flask import Flask,redirect,url_for,render_template,request
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy


app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///TodoList.db'

db = SQLAlchemy(app)
migrate = Migrate(app, db)
@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add')
def add():
    return render_template('add.html')
if __name__ == '__main__':
    app.run(debug=True)