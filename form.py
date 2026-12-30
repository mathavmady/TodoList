from flask_wtf import FlaskForm
from extension import db
from Model import Register
from wtforms import StringField,PasswordField,EmailField,SubmitField
from wtforms.validators import Length,Email,EqualTo,DataRequired,ValidationError

class RegisterForm(FlaskForm):
    name=StringField("User name",render_kw={"class":"form-control","placeholder":"Enter your name"}, validators=[DataRequired(),Length(min=2)])
    email=EmailField("Email",render_kw={"class":"form-control","placeholder":"Enter your email"}, validators=[DataRequired(),Email()])
    password=PasswordField('Password',render_kw={"class":"form-control","placeholder":"Enter your password"},validators=[DataRequired(),Length(max=6)])
    confirm_password=PasswordField('Confirm Password',render_kw={"class":"form-control","placeholder":"Confirm your password"},validators=[DataRequired(),EqualTo('password')] )
    submit=SubmitField('submit', render_kw={'class':'btn btn-primary'})

    def validate_email(self,email):
        email_db=db.session.execute(db.select(Register).where(Register.email==email.data)).scalar_one_or_none()
        if email_db:
            raise ValidationError("Email Already Exist!")

class Login(FlaskForm):
   email=EmailField("Email",validators=[DataRequired(), Email()] , render_kw={"class":"form-control","placeholder":"Enter your email id"})
   password=PasswordField("password",
                                  render_kw={"class":"form-control","placeholder":"Enter a password"},
                                  validators=[DataRequired(),Length(max=6)])
   submit=SubmitField("Submit",render_kw={"class": "btn btn-primary"})