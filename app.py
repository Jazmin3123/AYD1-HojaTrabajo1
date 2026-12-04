
from flask import Flask, jsonify

app = Flask(__name__)

@app.get("/favorito")
def mostrar_favorito():
    return jsonify({
        "nombre": "Jazmin Lopez",
        "cancion": "Without You"
    })

if __name__ == "__main__":
    app.run(debug=True)

    

    