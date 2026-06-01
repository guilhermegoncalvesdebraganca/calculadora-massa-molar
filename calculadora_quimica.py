from flask import Flask, render_template, request
from chempy import Substance
from mendeleev import element

app = Flask(__name__)


@app.route("/", methods=["GET", "POST"])
def index():

    formula = ""
    massa_molar = None
    elementos = []
    equacao = ""

    if request.method == "POST":

        formula = request.form["formula"]

        try:

            substancia = Substance.from_formula(formula)

            partes_equacao = []

            for numero_atomico, quantidade in substancia.composition.items():

                # Ignora carga elétrica
                if numero_atomico == 0:
                    continue

                elem = element(numero_atomico)

                simbolo = elem.symbol
                massa_atomica = float(elem.atomic_weight)

                subtotal = quantidade * massa_atomica

                elementos.append({
                    "simbolo": simbolo,
                    "quantidade": quantidade,
                    "massa_atomica": round(massa_atomica, 4),
                    "subtotal": round(subtotal, 4)
                })

                partes_equacao.append(
                    f"({quantidade} × {massa_atomica:.4f})"
                )

            massa_molar = round(substancia.mass, 4)

            equacao = " + ".join(partes_equacao)

        except Exception:

            massa_molar = "Fórmula inválida"

    return render_template(
        "index.html",
        formula=formula,
        massa_molar=massa_molar,
        elementos=elementos,
        equacao=equacao
    )


if __name__ == "__main__":
    app.run(debug=True)