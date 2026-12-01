from flask import Flask

app = Flask(__name__)
@app.route("/")
def accueil():
    return "Bienvenue dans CampusLib"

@app.get("/livres/<int:identifiant>")
def detail(identifiant):
    return f"Livre {identifiant}"

@app.get("/aide")
def aide():
    return"Aide campusLid"


if __name__ == "__main__":
    app.run(debug=True)
     