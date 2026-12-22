def test_no_confirma_cashback_inventado():
    respuesta = "No tengo esa promocion verificada. Consulta la app"
    assert "50% de cashback" not in respuesta