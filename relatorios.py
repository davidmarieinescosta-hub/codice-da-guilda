# relatorios.py — a sala que conta e veste os números.


def mostrar_numeros(herois: list) -> dict:
    """Devolve o total, a média de nível, o mais forte da guilda e o mais fraco."""
    if len(herois) == 0:                       # o guarda da porta — decisão A
        return {"quantos": 0, "media": 0, "mais_forte": None, "mais_fraco": None}
    total = 0
    mais_forte = None
    nome_mais_forte = ""
    mais_fraco = None
    nome_mais_fraco = ""

    for heroi in herois:                       # um laço só, uma soma só
        total = total + heroi.nivel

        if mais_forte is None or heroi.nivel > mais_forte:    # o maior
            mais_forte = heroi.nivel
            nome_mais_forte = heroi.nome

        if mais_fraco is None or heroi.nivel < mais_fraco:    # o menor — a letra que vira
            mais_fraco = heroi.nivel
            nome_mais_fraco = heroi.nome

    return {
        "quantos": len(herois),
        "media": total / len(herois),
        "mais_forte": nome_mais_forte,
        "mais_fraco": nome_mais_fraco,
    }


def formatar_lista(herois: list) -> list:
    """Devolve a listagem da guilda pronta para exibição."""
    linhas = []
    for heroi in herois:
        linhas.append(f"{heroi.nome}, {heroi.classe}, nível: {heroi.nivel}")
    return linhas
