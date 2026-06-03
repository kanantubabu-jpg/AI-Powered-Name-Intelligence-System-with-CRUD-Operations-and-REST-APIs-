from functools import wraps
from flask import Blueprint, render_template, request, redirect, url_for, session, flash
from config import Config

auth_bp = Blueprint('auth', __name__)


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if not session.get('is_authenticated'):
            return redirect(url_for('auth.login'))
        return view(*args, **kwargs)
    return wrapped_view


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')

        if username == Config.ADMIN_USERNAME and password == Config.ADMIN_PASSWORD:
            session['is_authenticated'] = True
            session['username'] = username
            flash('Welcome back, admin.', 'success')
            return redirect(url_for('dashboard.dashboard_view'))

        flash('Invalid credentials. Please try again.', 'danger')

    return render_template('login.html')


@auth_bp.route('/logout')
def logout():
    session.clear()
    flash('You have been logged out.', 'success')
    return redirect(url_for('auth.login'))


@auth_bp.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        flash('Registration is handled by admin policy. Please contact support.', 'info')
        return redirect(url_for('auth.login'))
    return render_template('register.html')
