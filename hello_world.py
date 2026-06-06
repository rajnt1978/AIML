from flask import Flask
import webbrowser

app = Flask(__name__)

@app.route('/')
def hello():
    return '''<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Hello, world!</title>
</head>
<body>
    <h1>Hello, world!</h1>
    <p>This page is served from <code>hello_world.py</code>.</p>
</body>
</html>'''

if __name__ == '__main__':
    url = 'http://127.0.0.1:5000'
    webbrowser.open(url)
    app.run(debug=True, host='127.0.0.1', port=5000, use_reloader=False)
