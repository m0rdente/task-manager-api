CREATE TABLE IF NOT EXISTS tasks (
    id            SERIAL PRIMARY KEY,
    titulo        VARCHAR(255) NOT NULL,
    descricao     TEXT,
    status        VARCHAR(20) NOT NULL DEFAULT 'pendente'
                  CHECK (status IN ('pendente', 'em_andamento', 'concluida')),
    criada_em     TIMESTAMP NOT NULL DEFAULT NOW(),
    atualizada_em TIMESTAMP NOT NULL DEFAULT NOW()
);