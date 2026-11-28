from flask import Flask

app = Flask(__name__)

@app.route('/')
def home():
    return 'Welcome to College!!!'

@app.route("/Student")
def student():
    return 'Welcome to the Seminar Hall Student!!!'

if __name__ == '__main__':
    app.run()