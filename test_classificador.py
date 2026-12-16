from classificador import classificar_distancia

def test_req01_livre():
    assert classificar_distancia(31) == "livre"
    assert classificar_distancia(30.1) == "livre"

def test_req02_aviso():
    assert classificar_distancia(29.9) == "aviso"
    assert classificar_distancia(15.1) == "aviso"

def test_req03_alerta():
    assert classificar_distancia(10) == "alerta"
    assert classificar_distancia(7.1) == "alerta"

def test_req04_frenagem():
    assert classificar_distancia(7) == "frenagem"
    assert classificar_distancia(0) == "frenagem"

def test_req05_erro():
    assert classificar_distancia(-5) == "erro"
    assert classificar_distancia(-1) == 'erro'