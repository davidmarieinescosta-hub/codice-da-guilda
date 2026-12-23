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