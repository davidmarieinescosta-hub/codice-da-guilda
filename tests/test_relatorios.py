import relatorios
from heroi import Heroi

def test_guilda_vazia_devolve_zeros_e_none():
    numeros = relatorios.mostrar_numeros([])
    assert numeros == {"quantos": 0, "media": 0, "mais_forte": None, "mais_fraco": None}


def test_dois_herois_devolvem_quantos_media_forte_e_fraco():
    herois = [Heroi("Aldric", "Mago", 42), Heroi("Bryn", "Ladino", 17)]
    numeros = relatorios.mostrar_numeros(herois)
    assert numeros["quantos"] == 2
    assert numeros["media"] == 29.5
    assert numeros["mais_forte"] == "Aldric"
    assert numeros["mais_fraco"] == "Bryn"


def test_todos_negativos_ainda_tem_um_mais_forte():
    herois = [Heroi("Grimm", "Bárbaro", -3), Heroi("Ivy", "Clérigo", 0)]
    numeros = relatorios.mostrar_numeros(herois)
    assert numeros["mais_forte"] == "Ivy"
    assert numeros["mais_fraco"] == "Grimm"


def test_um_heroi_e_ao_mesmo_tempo_o_mais_forte_e_o_mais_fraco():
    numeros = relatorios.mostrar_numeros([Heroi("Aldric", "Mago", 42)])
    assert numeros["mais_forte"] == "Aldric"
    assert numeros["mais_fraco"] == "Aldric"