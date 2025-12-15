from flask import Flask, render_template, request, redirect, url_for, session, make_response
import database
import os

app = Flask(__name__)
app.secret_key = 'super_secret_key_12345'

database.init_db()

@app.route('/')
def index():
    if 'username' in session:
        return render_template('index.html', username=session['username'])
    return redirect(url_for('login'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        if database.register_user(username, password):
            return redirect(url_for('login'))
        else:
            return "Ошибка регистрации"
    
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        
        user = database.get_user(username, password)
        
        if user:
            session['username'] = username
            
            resp = make_response(redirect(url_for('index')))
            resp.set_cookie('username', username)
            resp.set_cookie('user_id', str(user[0]))
            return resp
        else:
            return "Неверные данные"
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('username', None)
    resp = make_response(redirect(url_for('login')))
    resp.set_cookie('username', '', expires=0)
    resp.set_cookie('user_id', '', expires=0)
    return resp

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)