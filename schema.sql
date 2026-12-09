-- schema.sql — cria o banco da guilda do zero.
--
-- Uso:  python -c "import sqlite3; sqlite3.connect('guilda.db').executescript(open('schema.sql', encoding='utf-8').read())"
-- Ou:   sqlite3 guilda.db < schema.sql
--
-- Modelo: um herói participa de várias missões, e uma missão pode ter vários
-- heróis. É uma relação N:N, então existe uma tabela de ligação no meio.

-- O SQLite NÃO aplica chaves estrangeiras por padrão. Esta linha liga a
-- checagem — ela vale só para a conexão que a executar, por isso precisa
-- estar em todo script que abrir o banco.
PRAGMA foreign_keys = ON;

CREATE TABLE heroi (
    id     INTEGER PRIMARY KEY AUTOINCREMENT,   -- identidade que nunca muda
    nome   TEXT    NOT NULL,
    classe TEXT    NOT NULL,
    nivel  INTEGER NOT NULL
);

CREATE TABLE missao (
    id          INTEGER PRIMARY KEY AUTOINCREMENT,
    nome        TEXT    NOT NULL,
    dificuldade INTEGER NOT NULL
);

-- A tabela de ligação: não guarda herói nem missão, guarda PARES.
-- A chave primária é o par inteiro, e isso já impede o mesmo par duas vezes.
CREATE TABLE heroi_missao (
    heroi_id  INTEGER NOT NULL REFERENCES heroi(id)  ON DELETE CASCADE,
    missao_id INTEGER NOT NULL REFERENCES missao(id) ON DELETE CASCADE,
    PRIMARY KEY (heroi_id, missao_id)
);
