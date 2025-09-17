import operazioni

def test_somma():
    assert operazioni.somma(2, 3) == 5
    assert operazioni.somma(10, 15) == 25

def test_sottrazione():
    assert operazioni.sottrazione(5, 3) == 2
    assert operazioni.sottrazione(10, 4) == 6

def test_moltiplicazione():
    assert operazioni.moltiplicazione(2, 3) == 6
    assert operazioni.moltiplicazione(4, 5) == 20
    