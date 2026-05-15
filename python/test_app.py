"""
Tests unitarios para el webservice de paquetes.
Ejecutar: python -m pytest test_app.py -v
"""

import pytest
from app import app, procesamiento_paquetes, generar_codificacion, generar_resumen


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


# ---------------------------------------------------------------------------
# Tests de lógica pura
# ---------------------------------------------------------------------------

class TestGenerarCodificacion:

    def test_ejemplo_del_enunciado(self):
        assert generar_codificacion("aaacyyyyyyyybbuccaayy") == "a3c1y8b2u1c2a2y2"

    def test_una_sola_letra(self):
        assert generar_codificacion("a") == "a1"

    def test_letras_sin_repeticion(self):
        assert generar_codificacion("abc") == "a1b1c1"

    def test_todas_iguales(self):
        assert generar_codificacion("aaaa") == "a4"

    def test_alternadas(self):
        assert generar_codificacion("ababab") == "a1b1a1b1a1b1"


class TestGenerarResumen:

    def test_ejemplo_del_enunciado(self):
        resultado = generar_resumen("aaacyyyyyyyybbuccaayy")
        assert resultado == [["a", 5], ["b", 2], ["c", 3], ["u", 1], ["y", 10]]

    def test_ordenado_alfabeticamente(self):
        resultado = generar_resumen("zyxabc")
        letras = [par[0] for par in resultado]
        assert letras == sorted(letras)

    def test_una_letra(self):
        assert generar_resumen("aaa") == [["a", 3]]


class TestProcesamientoPaquetes:

    def test_ejemplo_del_enunciado(self):
        resultado = procesamiento_paquetes("aaacyyyyyyyybbuccaayy")
        assert resultado["sinFinCodificacion"] == "a3c1y8b2u1c2a2y2"
        assert resultado["sinFinResumen"] == [["a", 5], ["b", 2], ["c", 3], ["u", 1], ["y", 10]]


# ---------------------------------------------------------------------------
# Tests del endpoint REST
# ---------------------------------------------------------------------------

class TestEndpoint:

    def test_caso_exitoso(self, client):
        resp = client.post("/api/paquetes/procesar",
                           json={"sinFinPaquetes": "aaacyyyyyyyybbuccaayy"})
        assert resp.status_code == 200
        data = resp.get_json()
        assert data["sinFinCodificacion"] == "a3c1y8b2u1c2a2y2"
        assert data["sinFinResumen"] == [["a", 5], ["b", 2], ["c", 3], ["u", 1], ["y", 10]]

    def test_secuencia_vacia(self, client):
        resp = client.post("/api/paquetes/procesar",
                           json={"sinFinPaquetes": ""})
        assert resp.status_code == 400

    def test_campo_faltante(self, client):
        resp = client.post("/api/paquetes/procesar", json={})
        assert resp.status_code == 400

    def test_mayusculas_rechazadas(self, client):
        resp = client.post("/api/paquetes/procesar",
                           json={"sinFinPaquetes": "AAAbbb"})
        assert resp.status_code == 400

    def test_con_enie_rechazada(self, client):
        resp = client.post("/api/paquetes/procesar",
                           json={"sinFinPaquetes": "añoabc"})
        assert resp.status_code == 400

    def test_supera_45_letras(self, client):
        resp = client.post("/api/paquetes/procesar",
                           json={"sinFinPaquetes": "a" * 46})
        assert resp.status_code == 400

    def test_exactamente_45_letras(self, client):
        resp = client.post("/api/paquetes/procesar",
                           json={"sinFinPaquetes": "a" * 45})
        assert resp.status_code == 200
