from flask import Flask, request, redirect, url_for, render_template, flash
from flask_sqlalchemy import SQLAlchemy
from flask_login import login_user, login_required, LoginManager, current_user, UserMixin


app=Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI']  = 'sqlite:///database.db'
app.config['SECRET_KEY'] ='Hello World'

db = SQLAlchemy(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

class User(db.Model,UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    name =db.Column(db.String(80), unique=True,nullable=False)
    email = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(80),  nullable=False)

with app.app_context():
    db.create_all()



@login_manager.user_loader
def load_user(user_id):
    return User.query.get(user_id)

@app.route('/')
def home():
    return render_template("test_home.html")


@app.route('/signup', methods=(['GET','POST']))
def signup():
    if request.method =='POST':
        name=request.form.get('name')
        email=request.form.get('email')
        password= request.form.get('password')
        new_user= User(name=name, email=email, password=password)
        email_exists = User.query.filter_by(email=email).first()
        if email_exists:
            flash('This Email is already in use.', category='error')
        else:
            db.session.add(new_user)
            db.session.commit()
    return render_template("testrun.html")


@app.route('/login', methods=(['GET','POST']))
def login():
    if request.method =='POST':
        email=request.form.get('email')
        password= request.form.get('password')
        email_check= db.select(User).where(User.email == email)
        check=db.session.execute(email_check).scalar()
        if check:
            if check.password==password:
                login_user(check)
                db.session.commit()
                return redirect(url_for('home'))
    return render_template("test.html")





if __name__=="__main__":
    app.run(debug=True)