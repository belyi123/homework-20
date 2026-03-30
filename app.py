from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')

    if not file:
        return "Файл не передано"

    if file.filename == '':
        return "Файл не вибрано"

    try:
        content = file.read().decode('utf-8')
    except:
        content = file.read().decode('cp1251', errors='ignore')

    return render_template('result.html', content=content)

if __name__ == '__main__':
    app.run(debug=True)