from flask import Blueprint, render_template, request, redirect, url_for
from .forms import LoginForm
from .models import User

main = Blueprint('main', __name__)

@main.route('/', methods=['GET', 'POST'])
def login():
   form = LoginForm()
   if form.validate_on_submit():
      username = form.username.data
      password = form.password.data
      user = User.query.filter_by(username=username).first()
      if user and user.check_password(password):
         return redirect(url_for('main.dashboard', user=username))
      else:
         flash('Invalid credentials')
   return render_template('login.html', form=form)


@main.route('/dashboard')
def dashboard():
   user = request.args.get('user', 'Guest')
   return render_template('dashboard.html', user=user)