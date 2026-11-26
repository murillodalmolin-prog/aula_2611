from aula_2611.calc3 import  validar_idade
def test_17():
    assert  validar_idade(17)==False

def test_18():
    assert  validar_idade(18)==True

def test_19():
    assert  validar_idade(19)==True

def test_zero():
    assert  validar_idade(0)==False

def test_negativo():
    assert  validar_idade(-1)=="Idade Invalida"