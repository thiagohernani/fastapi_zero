from http import HTTPStatus

from fastapi.testclient import TestClient

from fastapi_zero.app import app


def test_root_deve_retornar_ola_mundo():
    """
    Esse teste tem 3 etapas (AAA)
    - A: Arrange - Arranjo
    - A: Act     - Executa a coisa (o SUT - System Under Test)
    - A: Assert  - Garanta que A é A
    """

    # Arrange - cria um cliente de teste que simula requisições à API
    client = TestClient(app)

    # Act - executa a ação que queremos testar (o SUT - System Under Test)
    response = client.get('/')

    # Assert - garante que a resposta é a esperada
    assert response.status_code == HTTPStatus.OK
    # JSON tem estrutura previsível, então comparamos o dict inteiro
    assert response.json() == {'message': 'Hello World'}


def test_html_deve_retornar_pagina_html():
    """
    Esse teste tem 3 etapas (AAA)
    - A: Arrange - Arranjo
    - A: Act     - Executa a coisa (o SUT - System Under Test)
    - A: Assert  - Garanta que A é A
    """

    # Arrange - cria um cliente de teste que simula requisições à API
    client = TestClient(app)

    # Act - executa a ação que queremos testar (o SUT - System Under Test)
    response = client.get('/html')

    # Assert - garante que a resposta é a esperada
    assert response.status_code == HTTPStatus.OK
    assert response.headers['content-type'].startswith('text/html')
    # HTML pode ter espaços/indentação variáveis, por isso usamos "in"
    # em vez de comparar a string inteira (== seria um teste frágil)
    assert '<h1>API Zero</h1>' in response.text
