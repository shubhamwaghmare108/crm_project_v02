from flask import Blueprint, render_template, request, redirect, session, flash
from werkzeug.security import check_password_hash
from db import get_db

auth_bp = Blueprint("auth", __name__)


@auth_bp.route("/")
def home():
    if session.get("user_id"):
        return redirect('/dashboard')
    return redirect('/login')


@auth_bp.route('/login', methods=['GET', 'POST'])
def login():
    if session.get("user_id"):
        return redirect('/dashboard')

    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        db = get_db()
        cursor = db.cursor()
        cursor.execute("SELECT * FROM users WHERE username=%s", (username,))
        user = cursor.fetchone()
        db.close()

        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['role'] = user['role']
            flash("Login Successful", "success")
            return redirect('/dashboard')

        flash("Invalid Login", "danger")

    return render_template("login.html")


@auth_bp.route('/logout')
def logout():
    session.clear()
    flash("Logged out", "info")
    return redirect('/login')
