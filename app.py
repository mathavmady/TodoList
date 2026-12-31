from flask import Flask,redirect,url_for,render_template,request,session,flash
from flask_migrate import Migrate
from extension import db
import os 
from Model import List,Register
import logging
from dotenv import load_dotenv
from form import RegisterForm,Login
from flask_bcrypt import Bcrypt
from flask_login import LoginManager,current_user,login_user,login_required,logout_user
from logging.handlers import RotatingFileHandler

load_dotenv()
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///TodoList.db'
app.config['SECRET_KEY']=os.getenv('SECRET_KEY')
db.init_app(app)

login_manager=LoginManager()
login_manager.init_app(app)
login_manager.login_view='login'

@login_manager.user_loader
def load_user(user_id):
    return db.session.get(Register, int(user_id))

bcrypt=Bcrypt(app)
migrate = Migrate(app, db)

logger=app.logger
logger.setLevel(logging.INFO)
handler=RotatingFileHandler("app.log",mode='a', maxBytes=1024*1024, backupCount=3)
formatter=logging.Formatter(
    "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
)
handler.setFormatter(formatter)
logger.addHandler(handler)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/add',methods=["GET","POST"])
@login_required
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
    sort=request.args.get('sort','')
    stmt = db.select(List)
    if search:
     stmt = stmt.where(List.list.ilike(f"%{search}%"))
    if sort=='asc':
        stmt=stmt.order_by(List.list.asc())
    elif sort=='desc':
        stmt=stmt.order_by(List.list.desc())
    detail=db.paginate(
        stmt,
        page=page,
        per_page=5,
        error_out=False
    )
    error = session.pop('error', False)
    return render_template('add.html',item=None,detail=detail,error=error,search=search,sort=sort)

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
    return render_template('edit.html', item=item,error=error,show_nav=False)

@app.route("/complete/<int:id>", methods=["POST"])
def complete(id):
    item=db.session.get(List,id)
    if item:
        item.completed=not item.completed
        db.session.commit()
    page=request.form.get('page',1,type=int)
    search = request.form.get('search', '')
    return redirect(url_for('add',page=page, search=search))

@app.route('/register', methods=['GET','POST'])
def register():
    form=RegisterForm()
    if form.validate_on_submit():
        password_hash=bcrypt.generate_password_hash(form.password.data)
        detail=Register(
            name=form.name.data,
            email=form.email.data,
            password=password_hash
        )
        db.session.add(detail)
        db.session.commit()
        logger.info("Registeration Successful, User Id: %s : %s",detail.id,detail.name)
        flash("Registeration Successfull!","success")
        return redirect(url_for('home'))
    if request.method=='POST':
            logger.warning("Registration Failed due to form validation errors")
    return render_template('register.html',form=form,show_nav=False)

@app.route('/login',methods=['GET','POST'])
def login():
    form=Login()
    if form.validate_on_submit():
        session['login']=True
        user=db.session.execute(db.select(Register).
                                where(Register.email==form.email.data)).scalar_one_or_none()
        if user and bcrypt.check_password_hash(user.password,form.password.data):
            login_user(user)
            logger.info("User logged in successfully")
            flash("Login Successfull!", "success")
            return redirect(url_for('home'))
        logger.warning("Login failed!")
        flash("Invalid email or password!", "danger")
    return render_template('login.html',form=form,show_nav=False)

@app.route('/logout')
def logout():
    session.pop('login',False)
    logger.info("Logout Succesfully by User ID: %s , Name: %s",current_user.id,current_user.name)
    logout_user()
    return redirect(url_for('home'))


if __name__ == '__main__':
    app.run(debug=True)