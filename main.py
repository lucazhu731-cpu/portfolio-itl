# Import
from flask import Flask, render_template, request

app = Flask(__name__)

# L'email di contatto
CONTACT_EMAIL = 'lucazhu731@gmail.com'

# I progetti collegati a ogni competenza (italiano, cinese, inglese)
projects = {
    'button_python': {
        'title': 'Calcolatore di efficienza energetica',
        'title_zh': '家庭能耗计算器',
        'title_en': 'Energy efficiency calculator',
        'text': 'Un sito in Python e Flask che calcola quanta energia consuma una casa in base a metri quadri, luci e apparecchi elettronici.',
        'text_zh': '用 Python 和 Flask 做的网站，根据房屋面积、灯和电器计算一个家庭用多少电。',
        'text_en': 'A Python and Flask website that calculates how much energy a home uses, based on its size, lights and devices.',
        'img': 'python-project.png',
        'link': 'https://github.com/lucazhu731-cpu/ecocasa',
    },
    'button_discord': {
        'title': 'Bot di Discord',
        'title_zh': 'Discord 机器人',
        'title_en': 'Discord bot',
        'text': 'Un bot per Discord scritto in Python con la libreria discord.py: risponde ai comandi e invia immagini nel server.',
        'text_zh': '用 Python 和 discord.py 库写的 Discord 机器人：能回复指令，并在服务器里发送图片。',
        'text_en': 'A Discord bot written in Python with discord.py: it answers commands and sends images in the server.',
        'img': 'discord-bot.svg',
        'link': 'https://github.com/lucazhu731-cpu/discord-bot',
    },
    'button_html': {
        'title': 'Il mio portfolio',
        'title_zh': '我的作品集',
        'title_en': 'My portfolio',
        'text': 'Questo sito web: HTML e CSS con una palette di colori personalizzata, in tre lingue, gestito da Flask.',
        'text_zh': '就是这个网站：HTML 和 CSS，自定义配色，三种语言，由 Flask 运行。',
        'text_en': 'This website: HTML and CSS with a custom colour palette, in three languages, powered by Flask.',
        'img': 'html.png',
        'link': 'https://github.com/lucazhu731-cpu/portfolio-itl',
    },
    'button_db': {
        'title': 'Il diario del programmatore',
        'title_zh': '程序员日记',
        'title_en': "The programmer's diary",
        'text': 'Con SQLAlchemy e SQLite ho creato le tabelle Card e User: ogni utente si registra, fa il login e vede solo le sue schede.',
        'text_zh': '用 SQLAlchemy 和 SQLite 建了 Card 和 User 两个表：每个用户注册、登录后只能看到自己的日记。',
        'text_en': 'With SQLAlchemy and SQLite I created the Card and User tables: every user signs up, logs in and sees only their own cards.',
        'img': 'db.webp',
        'link': 'https://github.com/lucazhu731-cpu/diary-itl',
    },
}


# Esecuzione della pagina dei contenuti
@app.route('/')
def index():
    return render_template('index.html', contact_email=CONTACT_EMAIL)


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
                           contact_email=CONTACT_EMAIL,
                           button_python=button_python,
                           button_discord=button_discord,
                           button_html=button_html,
                           button_db=button_db,
                           project=projects.get(selected))


# Modulo di feedback: i dati vengono memorizzati in variabili
@app.route('/feedback', methods=['POST'])
def feedback():
    email = request.form['email']
    text = request.form['text']

    # Salviamo il messaggio anche in un documento di testo
    with open('feedback.txt', 'a', encoding='utf-8') as f:
        f.write(f'{email}: {text}\n')

    return render_template('index.html', contact_email=CONTACT_EMAIL,
                           message=True, email=email, text=text)


if __name__ == "__main__":
    app.run(debug=True)
