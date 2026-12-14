import sqlite3

import pytest
from path_traversal import solution as path_fixed, vulnerable as path_bad
from sql_injection import solution as sql_fixed, vulnerable as sql_bad

PAYLOAD = "x' OR '1'='1"


@pytest.fixture
def conn():
    db = sqlite3.connect(":memory:")
    db.execute("CREATE TABLE users (id INTEGER, name TEXT)")
    db.executemany("INSERT INTO users VALUES (?, ?)", [(1, "amina"), (2, "otieno")])
    return db


def test_sql_injection(conn):
    assert len(sql_bad.find_user(conn, PAYLOAD)) == 2
    assert sql_fixed.find_user(conn, PAYLOAD) == []
    assert sql_fixed.find_user(conn, "amina") == [(1,)]


def test_path_traversal(tmp_path):
    assert ".." in str(path_bad.resolve(tmp_path, "../secret"))
    with pytest.raises(ValueError):
        path_fixed.resolve(tmp_path, "../secret")
    assert path_fixed.resolve(tmp_path, "a.txt") == tmp_path.resolve() / "a.txt"
