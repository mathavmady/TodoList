from extension import db
from flask_login import UserMixin
class List(db.Model,UserMixin):
    id=db.Column(db.Integer,primary_key=True)
    list=db.Column(db.String(100),nullable=True)
    completed=db.Column(db.Boolean,default=False)


class Register(db.Model,UserMixin):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=True)
    email=db.Column(db.String(100),unique=True)
    password=db.Column(db.String(100),nullable=True)