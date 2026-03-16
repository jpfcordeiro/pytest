import pytest
from SimpleMath import SimpleMaths

@pytest.fixture
def matematica():
    return SimpleMaths()

def test_soma(matematica):
    assert matematica.soma(2, 3) == 5
    assert matematica.soma(-1, -2) == -3
    assert matematica.soma(2.5, 3.5) == 6.0

def test_subtracao(matematica):
    assert matematica.subtracao(5, 2) == 3
    assert matematica.subtracao(-5, -2) == -3
    assert matematica.subtracao(5.5, 2.2) == 3.3

def test_multiplicacao(matematica):
    assert matematica.multiplicacao(3, 4) == 12
    assert matematica.multiplicacao(-3, 4) == -12
    assert matematica.multiplicacao(2.5, 2) == 5.0

def test_divisao(matematica):
    assert matematica.divisao(10, 2) == 5
    assert matematica.divisao(-10, 2) == -5
    assert matematica.divisao(7.5, 2.5) == 3.0
    assert matematica.divisao(10, 0) == 0

def test_media(matematica):
    assert matematica.media(4, 6) == 5
    assert matematica.media(-4, -6) == -5
    assert matematica.media(2.5, 3.5) == 3.0
    assert matematica.media(0, 0) == 0

def test_raiz_quadrada(matematica):
    assert matematica.raiz_quadrada(9) == 3
    assert matematica.raiz_quadrada(2.25) == 1.5
    assert matematica.raiz_quadrada(0) == 0
