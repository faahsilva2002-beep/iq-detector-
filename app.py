
from flask import Flask, jsonify, render_template_string
from iq_detector import BacBoDetector

app = Flask(__name__)

detector = BacBoDetector()

HTML = """
<!DOCTYPE html>
<html lang="pt-br">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Bac Bo Detector</title>
<style>
body {
    background: #101827;
    color: white;
    font-family: Arial;
    text-align: center;
    padding: 20px;
}
h1 { color: #38bdf8; }
.card {
    background: #1e293b;
    padding: 20px;
    border-radius: 12px;
    margin: 15px auto;
    max-width: 450px;
}
</style>
</head>
<body>
<h1>BAC BO DETECTOR</h1>
<div class="card">
<h2>Monitoramento ao vivo</h2>
<p id="status">Conectando...</p>
<p id="total">Resultados: 0</p>
<p id="alerta">Nenhum padrão identificado</p>
</div>
<script>
async function atualizar() {
    try {
        const r = await fetch('/api/results');
        const d = await r.json();
        document.getElementById('status').innerText = d.status;
        document.getElementById('total').innerText =
            'Resultados: ' + d.total;
        document.getElementById('alerta').innerText = d.alerta;
    } catch(e) {
        document.getElementById('status').innerText =
            'Aguardando conexão';
    }
}
atualizar();
setInterval(atualizar, 3000);
</script>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/api/results")
def results():
    return jsonify(detector.snapshot())

@app.route("/health")
def health():
    return jsonify({"status": "online"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)
