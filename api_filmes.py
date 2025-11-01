from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)


livros_para_ler = []


@app.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        
        titulo = request.form.get('titulo_livro')

        
        if titulo:
            livros_para_ler.append(titulo.strip())

        
        return redirect(url_for('index'))

    
    return render_template('index.html', livros=livros_para_ler)


@app.route('/deletar/<int:index>')
def deletar(index):
    
    if 0 <= index < len(livros_para_ler):
        livros_para_ler.pop(index)

    
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)
