from flask import Flask, render_template
import json

app = Flask(__name__)

try:
    with open('arquivos/biblioteca.json', encoding='utf-8') as f:
        livros = json.load(f)
except FileNotFoundError:
    livros = [
        {"isbn": "978-8535914849", "titulo": "A Nuvem", "autor": "Autor Teste", "ano_publicacao": 2020}
    ]

@app.route('/')
def index():
    return render_template('index.html', livros=livros)

if __name__ == '__main__':
    app.run(debug=True)
