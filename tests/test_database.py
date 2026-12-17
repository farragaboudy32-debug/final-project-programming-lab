from src.Services.database import database


def test_save_and_load_a_person(tmp_path):
    db = database(str(tmp_path / "test.db"))      # a temporary test database

    new_id = db.run(
        "INSERT INTO people (role, name, email, password) VALUES (?, ?, ?, ?)",
        ("doctor", "May May", "may@h.de", "123"))

    row = db.fetch_one("SELECT * FROM people WHERE id = ?", (new_id,))
    assert row["name"] == "May May"
    assert row["role"] == "doctor"


def test_ids_count_up(tmp_path):
    db = database(str(tmp_path / "test.db"))
    first = db.run("INSERT INTO people (name, email) VALUES (?, ?)", ("A", "a@h.de"))
    second = db.run("INSERT INTO people (name, email) VALUES (?, ?)", ("B", "b@h.de"))
    assert second == first + 1


def test_data_survives_reopening(tmp_path):
    path = str(tmp_path / "test.db")
    db = database(path)
    db.run("INSERT INTO people (name, email) VALUES (?, ?)", ("Bob", "bob@mail.de"))

    db2 = database(path)                          # like restarting the program
    rows = db2.fetch_all("SELECT * FROM people")
    assert len(rows) == 1
    assert rows[0]["name"] == "Bob"