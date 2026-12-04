from flask import Flask, request, render_template,jsonify
from datetime import datetime
from pymongo import MongoClient
from dotenv import load_dotenv
import os

app = Flask(__name__)


load_dotenv()

@app.route('/view')
def view():
    users = list(collection.find())
    for user in users:
        user['_id'] = str(user['_id'])

    return jsonify(users)

@app.route('/submit-form',methods=['POST'])
def submit_form():
    # name = request.args.get('name')
    name = dict(request.form)
    return name

@app.route('/')
def home():

    day_of_week = datetime.today().strftime('%A')
    current_time = datetime.today().strftime('%H:%M:%S')
    return render_template('index.html', day_of_week=day_of_week,current_time=current_time)

@app.route('/sec')
def home1():
    return 'hello world one sec....'


@app.route('/api/<name>')
def getName(name):
    return 'hello '+name+' Good morning!'

@app.route('/api/len/<name>')
def getLen(name):
    length=len(name)

    if length <5:
        return 'short'
    else:
        return 'long'

@app.route('/api/<a>/<b>')
def sum(a,b):
    ans = int(a)+int(b)
    result = {
        'ans':ans
    }
    return result

@app.route('/api/details')
def getDetails():

    name=request.values.get('name')
    age=request.values.get('age')

    result = {
        'name':name,
        'age':age
    }
    return result




if __name__ == '__main__':
    #To reflect changes dynamically
    #app.run(debug=True)
    # to run in with out changes reflecting
    app.run()

