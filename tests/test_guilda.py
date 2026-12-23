from guilda import Guilda
from heroi import Heroi
from repositorio_memoria import RepositorioMemoria



def test_cadastrar_acrescenta_o_heroi_a_lista():
    guilda = Guilda(RepositorioMemoria())        # arrange — monta o cenário
    heroi = Heroi("Aldric", "Mago", 42)          # arrange

    guilda.cadastrar(heroi)                      # act — chama o que está sendo testado

    assert heroi in guilda.listar()              # assert — confere o resultado


def test_buscar_encontra_pelo_nome():
    guilda = Guilda(RepositorioMemoria())
    heroi = Heroi("Aldric", "Mago", 42)
    guilda.cadastrar(heroi)

    resultado = guilda.buscar("Aldric")

    assert resultado is not None
    assert resultado.nome == "Aldric"


def test_buscar_devolve_none_quando_nao_existe():
    guilda = Guilda(RepositorioMemoria())
    guilda.cadastrar(Heroi("Aldric", "Mago", 42))

    assert guilda.buscar("Ninguem") is None


def test_filtrar_devolve_so_os_da_classe():
    guilda = Guilda(RepositorioMemoria())
    guilda.cadastrar(Heroi("Aldric", "Mago", 42))
    guilda.cadastrar(Heroi("Bryn", "Ladino", 17))

    assert [h.nome for h in guilda.filtrar("Mago")] == ["Aldric"]


def test_filtrar_devolve_lista_vazia_quando_ninguem_e_da_classe():
    guilda = Guilda(RepositorioMemoria())
    guilda.cadastrar(Heroi("Aldric", "Mago", 42))

    assert guilda.filtrar("Ladino") == []


def test_buscar_por_id_encontra_o_heroi():
    guilda = Guilda(RepositorioMemoria())
    heroi = Heroi("Aldric", "Mago", 42)
    guilda.cadastrar(heroi)

    assert guilda.buscar_por_id(heroi.id) is heroi


def test_buscar_por_id_devolve_none_quando_nao_existe():
    guilda = Guilda(RepositorioMemoria())
    guilda.cadastrar(Heroi("Aldric", "Mago", 42))

    assert guilda.buscar_por_id(999) is None


def test_remover_tira_o_heroi_da_guilda():
    guilda = Guilda(RepositorioMemoria())
    heroi = Heroi("Aldric", "Mago", 42)
    guilda.cadastrar(heroi)

    assert guilda.remover(heroi.id) is True
    assert guilda.listar() == []


def test_remover_devolve_false_quando_o_id_nao_existe():
    guilda = Guilda(RepositorioMemoria())

    assert guilda.remover(999) is False


def test_atualizar_troca_os_dados_do_heroi():
    guilda = Guilda(RepositorioMemoria())
    heroi = Heroi("Aldric", "Mago", 42)
    guilda.cadastrar(heroi)

    atualizado = guilda.atualizar(heroi.id, "Aldric", "Mago", 50)

    assert atualizado is heroi
    assert heroi.nivel == 50


def test_atualizar_devolve_none_quando_o_id_nao_existe():
    guilda = Guilda(RepositorioMemoria())

    assert guilda.atualizar(999, "X", "Y", 1) is None