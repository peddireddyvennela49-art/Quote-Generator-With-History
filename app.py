from flask import Flask, render_template, redirect
import sqlite3
import requests

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('quotes.db')
    cur = conn.cursor()

    cur.execute('''
    CREATE TABLE IF NOT EXISTS quotes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT
    )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def home():

    conn = sqlite3.connect('quotes.db')
    cur = conn.cursor()

    cur.execute("SELECT * FROM quotes ORDER BY id DESC")
    history = cur.fetchall()

    conn.close()

    return render_template(
        'index.html',
        history=history
    )

@app.route('/quote')
def get_quote():

    response = requests.get(
        "https://dummyjson.com/quotes/random"
    )

    data = response.json()

    quote = data['quote']

    conn = sqlite3.connect('quotes.db')
    cur = conn.cursor()

    cur.execute(
        "INSERT INTO quotes(quote) VALUES(?)",
        (quote,)
    )

    conn.commit()
    conn.close()

    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)