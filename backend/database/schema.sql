
PRAGMA foreign_keys = ON;

CREATE TABLE universes (
    id   INTEGER PRIMARY KEY,
    name TEXT NOT NULL UNIQUE
);

CREATE TABLE characters (
    id                  INTEGER PRIMARY KEY,
    universe_id         INTEGER NOT NULL REFERENCES universes(id),
    name                TEXT NOT NULL,
    category            TEXT NOT NULL
        CHECK (category IN ('demon_slayer','hashira','demon','supporting')),
    first_appearance_ep INTEGER NOT NULL,
    UNIQUE (universe_id, name)
);

CREATE TABLE character_facts (
    id           INTEGER PRIMARY KEY,
    character_id INTEGER NOT NULL REFERENCES characters(id),
    kind         TEXT NOT NULL
        CHECK (kind IN ('description','ability','event','affiliation')),
    text         TEXT NOT NULL,
    revealed_ep  INTEGER NOT NULL
);

CREATE TABLE relationships (
    id           INTEGER PRIMARY KEY,
    source_id    INTEGER NOT NULL REFERENCES characters(id),
    target_id    INTEGER NOT NULL REFERENCES characters(id),
    type         TEXT NOT NULL,
    revealed_ep  INTEGER NOT NULL
);
