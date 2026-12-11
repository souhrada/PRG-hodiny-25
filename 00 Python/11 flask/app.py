from flask import Flask, render_template, url_for
import random

app = Flask(__name__)

# @ je dekorátor, který upravuje funkci
# v tomto případě řeší routování - připojování na specifickou cestu/stránku
@app.route("/")
def index():
    return render_template("index.html") # render_template vykreslí webovou stránku ze složky templates

@app.route("/pozdrav")
def pozdrav():
    return render_template("pozdrav.html") # render_template vykreslí webovou stránku ze složky templates

@app.route("/vymluvy")
def vymluvy():
    kdo = ["vlak", "zubař", "budík"]
    co = ["nefungoval", "je rozbitý", "nejezdí", "měl zpoždění"]
    # return f"Přišel jsem pozdě protože {random.choice(kdo)} {random.choice(co)}"
    return render_template("vymluvy.html", kdo=random.choice(kdo), co=random.choice(co))

@app.route("/formular")
def formular():
    return render_template("formular.html")

if __name__ == "__main__":
    app.run(debug=True)