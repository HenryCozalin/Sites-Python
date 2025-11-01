from flask import Flask, jsonify

app = Flask(__name__)

#lista de frutas
lista_de_frutas = [
    "Maça",
    "Banana",
    "Laranja",
    "Uva",
    "Manga"
]

@app.route('/') 
def home():
    return "Bem-vindo à API de Frutas! Acesse: /frutas"

@app.route('/frutas')
def listar_frutas():
    return jsonify(lista_de_frutas)

if __name__ == '__main__':
    app.run(debug=True)