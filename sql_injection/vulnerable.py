# Intentionally vulnerable. For teaching only.
def find_user(conn, name):
    return conn.execute(f"SELECT id FROM users WHERE name = '{name}'").fetchall()
