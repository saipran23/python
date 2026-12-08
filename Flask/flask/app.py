
from flask import Flask

'''
This is a simple Flask application.
it create an instance of the app

which will be your WSGI application.(web server gateway interface)
'''

app = Flask(__name__)


@app.route('/')
def home():
    return "Hello, World! to Flask application"

if __name__ == '__main__':
    app.run(debug = True)


