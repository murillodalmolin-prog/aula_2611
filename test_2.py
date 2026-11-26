from aula_2611.calc2 import calcular_preco

def test_calc():
    assert calcular_preco(100, 5) == 95

def test_calc_semdesc():
    assert calcular_preco(100, 0) == 100

def test_calc_valor0_desc100():
    assert calcular_preco(0, 100) == 0
