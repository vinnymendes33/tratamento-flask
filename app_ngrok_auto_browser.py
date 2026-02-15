from flask import Flask, render_template, request
from pyngrok import ngrok
import threading
import webbrowser

app = Flask(__name__)
public_url = None  # URL pública do ngrok

# ----------------------------
# Funções de cálculo
# ----------------------------
def converter_numero(valor):
    """Converte número em string para float, tratando vírgulas e pontos."""
    return float(valor.replace(".", "").replace(",", "."))

def formatar_br(valor):
    """Formata número para padrão brasileiro."""
    return f"{valor:,.1f}".replace(",", "X").replace(".", ",").replace("X", ".")

# ----------------------------
# Rotas Flask
# ----------------------------
@app.route("/", methods=["GET", "POST"])
def index():
    resultado = None
    if request.method == "POST":
        tratamento = request.form.get("tratamento")
        quantidade = converter_numero(request.form.get("quantidade"))

        if tratamento == "vip":
            vazao = converter_numero(request.form.get("vazao"))
            resultado = {
                "Padrão (0,900 fixo)": formatar_br(0.900 * quantidade),
                "Fortenza": formatar_br(vazao * quantidade)
            }

        elif tratamento == "turbo":
            calda = converter_numero(request.form.get("calda"))
            fortenza = converter_numero(request.form.get("fortenza"))
            cruiser = converter_numero(request.form.get("cruiser"))
            epivio = converter_numero(request.form.get("epivio"))
            resultado = {
                "Calda Adicional": formatar_br(calda * quantidade),
                "Fortenza": formatar_br(fortenza * quantidade),
                "Cruiser": formatar_br(cruiser * quantidade),
                "Epivio": formatar_br(epivio * quantidade)
            }

    return render_template("index.html", resultado=resultado, public_url=public_url.public_url if public_url else None)

# ----------------------------
# Funções ngrok
# ----------------------------
def start_ngrok():
    global public_url
    public_url = ngrok.connect(5000)
    print(f"🚀 URL pública: {public_url.public_url}")
    webbrowser.open(public_url.public_url)

# ----------------------------
# Função principal
# ----------------------------
def run_flask():
    app.run(host="0.0.0.0", port=5000, debug=False)

if __name__ == "__main__":
    # Inicia ngrok em thread separada
    threading.Thread(target=start_ngrok).start()
    run_flask()
