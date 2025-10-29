from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/tmb", methods=["GET", "POST"])
def tmb():
    tmb = None
    get = None

    if request.method == "POST":
        try:
            peso = float(request.form["peso"])
            altura = float(request.form["altura"])
            edad = int(request.form["edad"])
            genero = request.form["genero"]
            actividad = request.form["actividad"]

            # Calcular TMB según el género
            if genero == "hombre":
                tmb = (10 * peso) + (6.25 * altura) - (5 * edad) + 5
            elif genero == "mujer":
                tmb = (10 * peso) + (6.25 * altura) - (5 * edad) - 161

            # Factores de actividad
            factores = {
                "sedentario": 1.2,
                "ligera": 1.375,
                "moderada": 1.55,
                "alta": 1.725
            }

            get = tmb * factores.get(actividad, 1)

        except (ValueError, KeyError):
            tmb = get = None

    return render_template("tmb.html", tmb=tmb, get=get)

if __name__ == "__main__":
    app.run(debug=True)
