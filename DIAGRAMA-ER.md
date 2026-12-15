# Diagrama Entidade-Relacionamento

O modelo do banco da guilda: **três tabelas** e uma relação **N:N** entre heróis e
missões. O `schema.sql` é a versão em SQL deste desenho.

```mermaid
erDiagram
    HEROI {
        INTEGER id PK "identidade que nunca muda"
        TEXT nome "obrigatório"
        TEXT classe "obrigatório"
        INTEGER nivel "obrigatório"
    }

    MISSAO {
        INTEGER id PK
        TEXT nome "obrigatório"
        INTEGER dificuldade "obrigatório"
    }

    HEROI_MISSAO {
        INTEGER heroi_id PK, FK "aponta para heroi.id"
        INTEGER missao_id PK, FK "aponta para missao.id"
    }

    HEROI ||--o{ HEROI_MISSAO : "participa de"
    MISSAO ||--o{ HEROI_MISSAO : "tem como participante"
```

## As três tabelas

| tabela | guarda | chave primária |
|---|---|---|
| `heroi` | um herói por linha | `id` |
| `missao` | uma missão por linha | `id` |
| `heroi_missao` | **os pares** herói × missão | `(heroi_id, missao_id)` |

## Por que N:N

Um herói tem várias missões, e **uma missão pode ter vários heróis** — é uma jornada
de guilda, não uma propriedade de um só. Por isso a tabela de ligação no meio: ela não
guarda herói nem missão, guarda **quem participou do quê**.

Se o Aldric e o Bryn caçaram o mesmo dragão:

| heroi_id | missao_id |
|---|---|
| 1 | 7 |
| 2 | 7 |

A missão existe **uma vez**; os participantes são dois.

## As chaves

- **`id` e não `nome`** — dois heróis podem se chamar igual, e o nome pode ser
  corrigido depois. A chave precisa ser única e não mudar.
- **Chave primária composta** em `heroi_missao` — o par inteiro identifica a linha e,
  de graça, impede o mesmo par duas vezes.
- **Chave estrangeira** em `heroi_id` e `missao_id` — o banco só aceita um valor que
  exista na tabela apontada (`ON DELETE CASCADE` apaga os vínculos junto com o herói).

> [!note] O `PRAGMA foreign_keys = ON` do `schema.sql`
> O SQLite **não cobra** as chaves estrangeiras por padrão, e a checagem vale por
> conexão. Sem essa linha, um vínculo com herói inexistente entra sem aviso.

## De onde o modelo veio

Antes do Ato IV, as missões moravam **dentro** de cada herói no `herois.json`. O
arquivo não sabia representar "a mesma missão para dois heróis" sem duplicar o
registro. O banco relacional separou as duas coisas: missão é uma linha, participação
é um par.
