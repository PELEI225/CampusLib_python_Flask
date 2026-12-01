from flask import Flask
from flask import render_template

app = Flask(__name__)

@app.get("/")
def accueil():
    return render_template("accueil.html")

@app.get("/livres/<int:identifiant>")
def detail(identifiant):
    return f"Livre {identifiant}"

@app.get("/aide")
def aide():
    return"Aide campusLid"

@app.get("/catalogue")
def catalogue():
    livres = ["Python" , "sQl"]
    return render_template(
        "catalogue.html", livres=livres
    )


if __name__ == "__main__":
    app.run(debug=True)
     