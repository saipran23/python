from doctest import debug

from flask import Flask, render_template

'''
This is a simple Flask application.
it create an instance of the app

which will be your WSGI application.(web server gateway interface)
'''

app = Flask(__name__)


@app.route('/')
def home():
    return render_template('home.html')

@app.route('/index')
def index():
    return "Welcome to the Index page"

if __name__ == '__main__':
    app.run(debug = True)


