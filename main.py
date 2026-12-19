# Import
from flask import Flask, render_template, request

app = Flask(__name__)

# I progetti collegati a ogni competenza
projects = {
    'button_python': {
        'title': 'Il diario del programmatore',
        'text': "Un'applicazione web in Python e Flask: ogni utente si registra, fa il login e scrive le proprie voci del diario.",
        'img': 'python-project.png',
        'link': 'https://github.com/lucazhu731-cpu/diary-itl',
    },
    'button_discord': {
        'title': 'Bot di Discord',
        'text': 'Un bot per Discord scritto in Python con la libreria discord.py: risponde ai comandi e invia immagini nel server.',
        'img': 'discord.png',
        'link': 'https://github.com/lucazhu731-cpu',
    },
    'button_html': {
        'title': 'Il mio portfolio',
        'text': 'Questo sito web: HTML e CSS con una palette di colori personalizzata, gestito da Flask.',
        'img': 'html.png',
        'link': 'https://github.com/lucazhu731-cpu/portfolio-itl',
    },
    'button_db': {
        'title': 'Database del diario',
        'text': 'Con SQLAlchemy e SQLite ho creato le tabelle Card e User: ogni utente vede solo le sue schede.',
        'img': 'db.webp',
        'link': 'https://github.com/lucazhu731-cpu/diary-itl',
    },
}


# Esecuzione della pagina dei contenuti
@app.route('/')
def index():
    return render_template('index.html')


# Competenze dinamiche
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    button_discord = request.form.get('button_discord')
    button_html = request.form.get('button_html')
    button_db = request.form.get('button_db')

    selected = None
    if button_python:
        selected = 'button_python'
    elif button_discord:
        selected = 'button_discord'
    elif button_html:
        selected = 'button_html'
    elif button_db:
        selected = 'button_db'

    return render_template('index.html',
                           button_python=button_python,
                           button_discord=button_discord,
                           button_html=button_html,
                           button_db=button_db,
                           selected=selected,
                           project=projects.get(selected))


# Modulo di feedback: i dati vengono memorizzati in variabili
@app.route('/feedback', methods=['POST'])
def feedback():
    email = request.form['email']
    text = request.form['text']

    # Salviamo il messaggio anche in un documento di testo
    with open('feedback.txt', 'a', encoding='utf-8') as f:
        f.write(f'{email}: {text}\n')

    message = f'Grazie! Ho ricevuto il tuo messaggio. Ti risponderò a {email}.'
    return render_template('index.html', message=message, email=email, text=text)


if __name__ == "__main__":
    app.run(debug=True)
# Import
from flask import Flask, render_template,request, redirect



app = Flask(__name__)

# Esecuzione della pagina dei contenuti
@app.route('/')
def index():
    return render_template('index.html')


# Competenze dinamiche
@app.route('/', methods=['POST'])
def process_form():
    button_python = request.form.get('button_python')
    return render_template('index.html', button_python=button_python)


if __name__ == "__main__":
    app.run(debug=True)
