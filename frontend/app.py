from flask import Flask, render_template
import os
import requests 

app = Flask(__name__)
PORT = os.environ.get('PORT',9000)
BAEND_URL = os.environ.get('BAEND_URL','http://localhost:8000')
@app.route('/')
def index():
    response = requests.get("http://localhost:8000/api/get")
    print(response.status_code)
    print(response.text)

    env = dict(os.environ)

    return render_template("index.html", env=env)


if __name__ == '__main__':
    app.run(debug=True, host="0.0.0.0", port=PORT)
