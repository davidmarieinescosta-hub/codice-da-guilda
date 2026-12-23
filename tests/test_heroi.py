"""Testes do Heroi — as regras que ele carrega.

Todo teste segue três passos: **arrange, act, assert**.

1. **arrange** — monta o cenário (cria o herói, a guilda…)
2. **act** — chama o que está sendo testado
3. **assert** — compara com o resultado esperado

O nome do teste diz o que ele garante: se ele falhar, a mensagem já conta o que
quebrou.
"""

from heroi import Heroi


def test_atende_por_encontra_o_nome_exato():
    # arrange
    heroi = Heroi("Aldric", "Mago", 42)
    # act + assert
    assert heroi.atende_por("Aldric")


def test_atende_por_recusa_outro_nome():
    heroi = Heroi("Aldric", "Mago", 42)
    assert not heroi.atende_por("Bryn")


def test_atende_por_nao_encontra_nome_com_espaco_a_mais():
    # A comparação é exata, de propósito (T5): "David " não é "David".
    heroi = Heroi("David ", "Mago", 10)
    assert not heroi.atende_por("David")


def test_e_da_classe_compara_a_classe():
    heroi = Heroi("Aldric", "Mago", 42)
    assert heroi.e_da_classe("Mago")
    assert not heroi.e_da_classe("Ladino")


def test_missoes_nasce_vazia_quando_nao_recebe():
    heroi = Heroi("Aldric", "Mago", 42)
    assert heroi.missoes == []


def test_missoes_nao_e_compartilhada_entre_herois():
    # O argumento padrão `missoes=[]` estaria errado: a lista nasceria uma vez só
    # e todos os heróis apontariam para ela. Por isso o Heroi cria a sua.
    primeiro = Heroi("Aldric", "Mago", 42)
    segundo = Heroi("Bryn", "Ladino", 17)
    assert primeiro.missoes is not segundo.missoes
