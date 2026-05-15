"""
Webservice REST - Desafío técnico Assertiva
Procesamiento de paquetes en cinta sinfín (Run-Length Encoding)

Ejecutar:
    pip install flask
    python app.py

Probar:
    curl -X POST http://localhost:8080/api/paquetes/procesar \
         -H "Content-Type: application/json" \
         -d '{"sinFinPaquetes": "aaacyyyyyyyybbuccaayy"}'
"""

import re
from collections import Counter
from flask import Flask, request, jsonify

app = Flask(__name__)

# ---------------------------------------------------------------------------
# Lógica de negocio
# ---------------------------------------------------------------------------

def generar_codificacion(secuencia: str) -> str:
    """
    Run-Length Encoding: convierte repeticiones consecutivas en letra+cantidad.
    Ejemplo: "aaac" -> "a3c1"
    """
    if not secuencia:
        return ""

    resultado = []
    i = 0

    while i < len(secuencia):
        letra_actual = secuencia[i]
        contador = 1

        while i + contador < len(secuencia) and secuencia[i + contador] == letra_actual:
            contador += 1

        resultado.append(f"{letra_actual}{contador}")
        i += contador

    return "".join(resultado)


def generar_resumen(secuencia: str) -> list:
    """
    Calcula la frecuencia total de cada letra y devuelve una lista de
    [letra, cantidad] ordenada alfabéticamente.
    Ejemplo: "aaacyyyyyyyybbuccaayy" -> [["a",5],["b",2],["c",3],["u",1],["y",10]]
    """
    frecuencias = Counter(secuencia)
    return [[letra, frecuencias[letra]] for letra in sorted(frecuencias)]


def procesamiento_paquetes(sin_fin_paquetes: str) -> dict:
    """
    Función principal que integra codificación y resumen.
    """
    codificacion = generar_codificacion(sin_fin_paquetes)
    resumen = generar_resumen(sin_fin_paquetes)
    return {
        "sinFinCodificacion": codificacion,
        "sinFinResumen": resumen
    }


# ---------------------------------------------------------------------------
# Validaciones
# ---------------------------------------------------------------------------

PATRON_VALIDO = re.compile(r'^[a-z]+$')  # Solo letras minúsculas a-z, sin ñ ni acentos
MAX_LONGITUD = 45


def validar_entrada(sin_fin: str) -> str | None:
    """
    Devuelve un mensaje de error si la entrada es inválida, None si es válida.
    """
    if not sin_fin:
        return "La secuencia no puede estar vacía"
    if len(sin_fin) > MAX_LONGITUD:
        return f"La secuencia no puede superar las {MAX_LONGITUD} letras"
    if not PATRON_VALIDO.match(sin_fin):
        return "Solo se permiten letras minúsculas (a-z), sin ñ ni acentos"
    return None


# ---------------------------------------------------------------------------
# Endpoint REST
# ---------------------------------------------------------------------------

@app.route("/api/paquetes/procesar", methods=["POST"])
def procesar():
    """
    POST /api/paquetes/procesar

    Body:    { "sinFinPaquetes": "aaacyyyyyyyybbuccaayy" }

    Response 200:
    {
        "sinFinCodificacion": "a3c1y8b2u1c2a2y2",
        "sinFinResumen": [["a",5],["b",2],["c",3],["u",1],["y",10]]
    }

    Response 400: { "error": "<mensaje>" }
    """
    body = request.get_json(silent=True)

    if not body or "sinFinPaquetes" not in body:
        return jsonify({"error": "El campo 'sinFinPaquetes' es requerido"}), 400

    sin_fin = body["sinFinPaquetes"]

    error = validar_entrada(sin_fin)
    if error:
        return jsonify({"error": error}), 400

    resultado = procesamiento_paquetes(sin_fin)
    return jsonify(resultado), 200


# ---------------------------------------------------------------------------
# Ejecución
# ---------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
