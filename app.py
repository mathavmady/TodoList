from flask import Flask,redirect,url_for,render_template,request
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy


app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///TodoList.db'

db = SQLAlchemy(app)
migrate = Migrate(app, db)
class List(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    list=db.Column(db.String(100),nullable=True)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add',methods=["GET","POST"])
def add():
    if request.method=="POST":
        item=request.form['list']

        db.session.add(List(list=item))
        db.session.commit()
        return redirect(url_for('details'))
    return render_template('add.html',item='None')
@app.route('/details')
def details():
    detail=db.session.execute(db.select(List)).scalars().all()
    return render_template('details.html',detail=detail)

@app.route('/delete/<int:id>')
def delete(id):
    item=db.session.get(List,id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for('details'))

@app.route('/edit/<int:id>', methods=["GET", "POST"])
def edit(id):
    item = db.session.get(List, id)
    if request.method == "POST":
        item.list = request.form.get('list')
        db.session.commit()
        return redirect(url_for('details'))
    return render_template('add.html', item=item)

if __name__ == '__main__':
    app.run(debug=True)