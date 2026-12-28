from flask import Flask,redirect,url_for,render_template,request,session
from flask_migrate import Migrate
from flask_sqlalchemy import SQLAlchemy


app=Flask(__name__)
app.secret_key = "your-secret-key"
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///TodoList.db'

db = SQLAlchemy(app)
migrate = Migrate(app, db)
class List(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    list=db.Column(db.String(100),nullable=True)
    completed=db.Column(db.Boolean,default=False)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add',methods=["GET","POST"])
def add():
    if request.method=="POST":
        item=request.form['list']
        if item.strip()=='':
            session['error']=True
            return redirect(url_for('add'))
        db.session.add(List(list=item))
        db.session.commit()
        return redirect(url_for('add'))
    page=request.args.get('page',1,type=int)
    detail=db.paginate(
        db.select(List),
        page=page,
        per_page=5,
        error_out=False
    )
    error = session.pop('error', False)
    return render_template('add.html',item=None,detail=detail,error=error)

@app.route('/delete/<int:id>')
def delete(id):
    item=db.session.get(List,id)
    db.session.delete(item)
    db.session.commit()
    return redirect(url_for('add'))

@app.route('/edit/<int:id>', methods=["GET", "POST"])
def edit(id):
    item = db.session.get(List, id)
    if request.method == "POST":
        val = request.form.get('list')
        if(val.strip()==''):
            session['error']=True
            return redirect(url_for('edit',id=id))
        item.list = val
        db.session.commit()
        return redirect(url_for('add'))
    page=request.args.get('page',1,type=int)
    detail=db.paginate(
            db.select(List),
            page=page,
            per_page=5,
            error_out=False
    )
    error=session.pop('error',False)
    return render_template('add.html', item=item,detail=detail,error=error)

@app.route("/toggle/<int:id>", methods=["POST"])
def complete(id):
    item=db.session.get(List,id)
    if item:
        item.completed=not item.completed
        db.session.commit()
    page=request.form.get('page',1,type=int)
    return redirect(url_for('add',page=page))
if __name__ == '__main__':
    app.run(debug=True)