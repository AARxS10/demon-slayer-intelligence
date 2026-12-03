
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS universes (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE IF NOT EXISTS characters (
    id                  INTEGER PRIMARY KEY,
    universe_id         INTEGER NOT NULL REFERENCES universes(id),
    name                TEXT NOT NULL,
    category            TEXT NOT NULL
        CHECK (category IN ('demon_slayer','hashira','demon','supporting')),
    first_appearance_ep INTEGER NOT NULL,
    UNIQUE (universe_id, name)
);

CREATE TABLE IF NOT EXISTS character_facts (
    id           INTEGER PRIMARY KEY,
    character_id INTEGER NOT NULL REFERENCES characters(id),
    kind         TEXT NOT NULL
        CHECK (kind IN ('description','ability','event','affiliation')),
    text         TEXT NOT NULL,
    revealed_ep  INTEGER NOT NULL,
    UNIQUE (character_id, kind, text, revealed_ep)
);

CREATE TABLE IF NOT EXISTS relationships (
    id           INTEGER PRIMARY KEY,
    source_id    INTEGER NOT NULL REFERENCES characters(id),
    target_id    INTEGER NOT NULL REFERENCES characters(id),
    type         TEXT NOT NULL,
    revealed_ep  INTEGER NOT NULL,
    UNIQUE (source_id, target_id, type, revealed_ep)
);
