from extension import db

class List(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    list=db.Column(db.String(100),nullable=True)
    completed=db.Column(db.Boolean,default=False)