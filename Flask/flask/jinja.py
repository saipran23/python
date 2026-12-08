

import re
from unittest import result

from flask import Flask, render_template, request, redirect, url_for

'''
This is a simple Flask application.
it create an instance of the app

which will be your WSGI application.(web server gateway interface)
'''

'''
jinja2 is a template engine for Python. 
It is used to generate HTML, XML or other markup formats that are returned to the user via an HTTP response. 
Jinja2 allows you to use variables, control structures, and filters in your templates, making it easy to create dynamic web pages.

{{ }} - is used to output the value of a variable or expression in the template.
{% %} - is used to denote control structures, such as loops and conditionals.
{# #} - is used to denote comments in the template, which are ignored by the template engine.
 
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


# @app.route('/submit', methods = ['GET', 'POST'])
# def submit():
#     if request.method == 'POST':
#         userName = request.form['username']
#         return f"Hello, {userName}! Your form has been submitted successfully."
    
#     return render_template('form.html')


# Variable Rule
#  score it default string value


# @app.route('/success/<score>')
# def success(score):
#     return f"Your score is {score}."

#  want the score is int
# @app.route('/success/<int:score>')
# def success(score):
#     return f"Your int score is {str(score)}.."


@app.route('/success/<int:score>')
def success(score):
    res = ""
    if(score >= 50):
        res = "Pass"
    else:
        res = "Fail"
    
    return render_template('result.html', result = res, marks = score)




@app.route('/successresult/<int:score>')
def successresult(score):
    res = ""
    if(score >= 50):
        res = "Pass"
    else:
        res = "Fail"
        
    exp = {'score': score, 'res': res}
    
    return render_template('result1.html', result = exp)


@app.route('/fail/<int:score>')
def fail(score):

    
    return render_template('result.html', result = res, marks = score)


@app.route('/submit', methods = ['POST', 'GET'])
def submit():
    total_score = 0
    if request.method == 'POST':
        science = float(request.form['science'])
        maths = float(request.form['maths'])
        c = float(request.form['c'])
        datascience = float(request.form['datascience'])

        total_score = (science + maths + c + datascience)/4

        return redirect(url_for("successresult", score = total_score))

    return render_template('getresult.html')
if __name__ == '__main__':
    app.run(debug = True)


