import json
from pathlib import Path
from backend.database.db import init_db

SEED_FILE = Path("data/seed/characters.json")


def seed_database():
    conn = init_db()

    try:
        with SEED_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

        # Insert universe
        conn.execute(
            "INSERT OR IGNORE INTO universes (name) VALUES (?)",
            (data["universe"],)
        )

        universe_id = conn.execute(
            "SELECT id FROM universes WHERE name = ?",
            (data["universe"],)
        ).fetchone()["id"]

        # Insert all characters
        for character in data["characters"]:
            conn.execute(
                """
                INSERT OR IGNORE INTO characters
                (universe_id, name, category, first_appearance_ep)
                VALUES (?, ?, ?, ?)
                """,
                (
                    universe_id,
                    character["name"],
                    character["category"],
                    character["first_appearance_ep"]
                )
            )

        # Create a dictionary mapping character names to IDs
        rows = conn.execute(
            "SELECT id, name FROM characters WHERE universe_id = ?",
            (universe_id,)
        ).fetchall()

        character_ids = {
            row["name"]: row["id"] for row in rows
        }

        # Insert facts and relationships
        for character in data["characters"]:
            character_id = character_ids[character["name"]]

            for fact in character["facts"]:
                conn.execute(
                    """
                    INSERT OR IGNORE INTO character_facts
                    (character_id, kind, text, revealed_ep)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        character_id,
                        fact["kind"],
                        fact["text"],
                        fact["revealed_ep"]
                    )
                )

            for relationship in character["relationships"]:
                target_id = character_ids[relationship["target"]]

                conn.execute(
                    """
                    INSERT OR IGNORE INTO relationships
                    (source_id, target_id, type, revealed_ep)
                    VALUES (?, ?, ?, ?)
                    """,
                    (
                        character_id,
                        target_id,
                        relationship["type"],
                        relationship["revealed_ep"]
                    )
                )

        conn.commit()
        print("Database seeded successfully!")

    except Exception:
        conn.rollback()
        raise

    finally:
        conn.close()


if __name__ == "__main__":
    seed_database()
