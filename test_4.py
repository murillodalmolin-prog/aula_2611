from aula_2611.calc4 import calcular_media

def test_media_abaixo6():
    assert calcular_media(2,1)==1.5

def test_media_igual6():
    assert calcular_media(5,7)==6

def test_media_acima6():
    assert calcular_media(10,9)==9.5

def test_media_limites():
    assert calcular_media(10,0)==5

def test_media_invalida():
    assert calcular_media(-1,5)=="Nota 1 Invalida"

