from flask import Flask, render_template,jsonify
from connection import coll
import os


app = Flask(__name__)
PORT = int(os.environ.get('port',8000))
@app.route('/')
def index():
    return jsonify({'message':'Backend is running!!'})
@app.route('/api/get')
def api():
    names = coll.find()
    result = []
    for name in names:
        result.append(name['value'])
    result = {
        'data' : result
    }
    return jsonify(result)
@app.route('/api/add/<name>')
def add(name):
    coll.insert_one({'value': name})
    return jsonify({'message': 'added'})


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=PORT)
