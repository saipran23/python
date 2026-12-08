

from flask import Flask, render_template, request

'''
This is a simple Flask application.
it create an instance of the app

which will be your WSGI application.(web server gateway interface)
'''

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/index', methods=['GET'])
def index():
    return "Welcome to the Index page"


@app.route('/form', methods = ['GET', 'POST'])
def form():
    if request.method == 'POST':
        userName = request.form['username']
        return f"Hello, {userName}! Your form has been submitted successfully."
    
    return render_template('form.html')


@app.route('/submit', methods = ['GET', 'POST'])
def submit():
    if request.method == 'POST':
        userName = request.form['username']
        return f"Hello, {userName}! Your form has been submitted successfully."
    
    return render_template('form.html')

if __name__ == '__main__':
    app.run(debug = True)


