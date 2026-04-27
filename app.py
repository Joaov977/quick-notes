from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

notas = []


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/notas", methods=["POST"])
def criar_nota():
    data = request.json

    nota = {
        "texto": data["texto"]
    }

    notas.append(nota)

    return jsonify(nota), 201


@app.route("/notas", methods=["GET"])
def listar_notas():
    return jsonify(notas)


if __name__ == "__main__":
    app.run(debug=True)