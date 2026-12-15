"""Testes do RepositorioJson — os sete pergaminhos defeituosos do T2.

O programa agora usa o banco, então esses casos saíram da `baseline.txt`.
Mas o `RepositorioJson` continua sendo o leitor do `herois.json` antigo — o
`migrar.py` depende dele — e o contrato dele continua valendo.

Cada caso escreve um `herois.json` estragado e confere que o `carregar`
recusa o pergaminho inteiro, com aviso e sem estourar.

Uso:  python testes_do_pergaminho.py
"""

from pathlib import Path

from repositorio import RepositorioJson

PERGAMINHOS_DEFEITUOSOS = [
    ("zero bytes", ""),
    ("null", "null"),
    ("chaves vazias", "{}"),
    ("dicionário com conteúdo", '{"Aldric": 42}'),
    (
        "herói sem nível",
        '[{"nome": "Aldric", "classe": "Mago", "nivel": 42},'
        ' {"nome": "Bryn", "classe": "Ladino"}]',
    ),
    ("nível como texto", '[{"nome": "Aldric", "classe": "Mago", "nivel": "10"}]'),
    (
        "missão incompleta",
        '[{"nome": "Aldric", "classe": "Mago", "nivel": 42,'
        ' "missoes": [{"nome": "Caçar o dragão"}]}]',
    ),
]

ARQUIVO = Path("herois.json")


def main() -> int:
    """Roda os sete casos e devolve quantos falharam."""
    original = ARQUIVO.read_bytes() if ARQUIVO.exists() else None
    falhas = 0

    try:
        for nome, conteudo in PERGAMINHOS_DEFEITUOSOS:
            ARQUIVO.write_text(conteudo, encoding="utf-8")
            herois, aviso = RepositorioJson().carregar()
            recusou = herois == [] and aviso is not None
            marca = "ok   " if recusou else "FALHA"
            print(f"{marca} {nome}: {aviso}")
            if not recusou:
                falhas += 1
    finally:
        if original is None:
            ARQUIVO.unlink(missing_ok=True)
        else:
            ARQUIVO.write_bytes(original)

    print()
    if falhas == 0:
        print("todos os sete pergaminhos foram recusados.")
    else:
        print(f"{falhas} caso(s) NÃO foram recusados.")
    return falhas


if __name__ == "__main__":
    raise SystemExit(main())
