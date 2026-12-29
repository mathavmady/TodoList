from flask import Flask,redirect,url_for,render_template,request,session
from flask_migrate import Migrate
from extension import db
import os 
from Model import List
from dotenv import load_dotenv

load_dotenv()
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///TodoList.db'
app.config['SECRET_KEY']=os.getenv('SECRET_KEY')

db.init_app(app)
migrate = Migrate(app, db)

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
    search=request.args.get('search','')
    stmt = db.select(List)
    if search:
     stmt = stmt.where(List.list.ilike(f"%{search}%"))
    detail=db.paginate(
        stmt,
        page=page,
        per_page=5,
        error_out=False
    )
    error = session.pop('error', False)
    return render_template('add.html',item=None,detail=detail,error=error,search=search)

@app.route('/delete/<int:id>')
def delete(id):
    item=db.session.get(List,id)
    if item:
     db.session.delete(item)
     db.session.commit()
    page = request.args.get('page', 1, type=int)
    search = request.args.get('search', '')
    return redirect(url_for('add', page=page, search=search))

@app.route('/edit/<int:id>', methods=["GET", "POST"])
def edit(id):
    item = db.session.get(List, id)
    if not item:
        return redirect(url_for('add'))
    if request.method == "POST":
        val = request.form.get('list')
        if(val.strip()==''):
            session['error']=True
            return redirect(url_for('edit',id=id))
        item.list = val
        db.session.commit()
        return redirect(url_for('add'))
   
    error=session.pop('error',False)
    return render_template('edit.html', item=item,error=error)

@app.route("/toggle/<int:id>", methods=["POST"])
def complete(id):
    item=db.session.get(List,id)
    if item:
        item.completed=not item.completed
        db.session.commit()
    page=request.form.get('page',1,type=int)
    search = request.form.get('search', '')
    return redirect(url_for('add',page=page, search=search))
if __name__ == '__main__':
    app.run(debug=True)