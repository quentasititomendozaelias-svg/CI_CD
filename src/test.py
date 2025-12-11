from app import Calculadora
def test_sums_2_numeros():
    assert Calculadora().sum(2,2) == 4
#pip install pytest    
#pytest .\src\test.py