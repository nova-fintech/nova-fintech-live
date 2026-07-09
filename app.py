import os
from flask import Flask, jsonify, render_template, request, redirect, url_for
from supabase import create_client, Client

app = Flask(__name__)

# Connect to your Supabase Database
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

@app.route('/', methods=['GET', 'POST'])
def home():
    # When a user clicks 'Sign In', this sends them straight to the dashboard
    if request.method == 'POST':
        return redirect(url_for('dashboard'))
    # Otherwise, show them the login screen
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    # This line tells Python to load your dashboard design
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(debug=True, port=5000)
