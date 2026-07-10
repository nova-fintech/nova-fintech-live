import os
from flask import Flask, render_template, request, redirect, url_value_preprocessor, url_for, flash, session
from supabase import create_client, Client

app = Flask(__name__)
# This secret key protects your browser sessions from being tampered with
app.secret_key = os.environ.get("FLASK_SECRET_KEY", "super-secret-nova-key")

# Connect to your Supabase database
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

@app.route('/')
def home():
    # If already logged in, skip login page and go straight to dashboard
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    email = request.form.get('email')
    password = request.form.get('password')
    
    try:
        # Check credentials against your secure Supabase account list
        response = supabase.auth.sign_in_with_password({"email": email, "password": password})
        
        # If successful, save user session and send to dashboard
        session['user_id'] = response.user.id
        return redirect(url_for('dashboard'))
        
    except Exception as e:
        # If password or email is wrong, reload page with an error
        flash("Invalid email or password. Access denied.")
        return redirect(url_for('home'))

@app.route('/dashboard')
def dashboard():
    # Crucial security check: Block anyone trying to type /dashboard manually
    if 'user_id' not in session:
        return redirect(url_for('home'))
    return render_template('dashboard.html')

@app.route('/logout')
def logout():
    session.pop('user_id', None)
    return redirect(url_for('home'))
