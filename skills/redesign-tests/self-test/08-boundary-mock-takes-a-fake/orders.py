"""Tiny SUT for fixture 08.

The repository port has two implementations. `PostgresOrderRepo` is the production adapter and crosses
the database boundary. `InMemoryOrderRepo` is the fake a unit test substitutes for it; a contract test
in the integration stage holds the two to the same behaviour. Dependency-free on purpose: the adapter
imports its driver only when it runs, and no test here may run it.
"""


class PostgresOrderRepo:
    """The production adapter. Every call opens a connection to a live database server."""

    def __init__(self, dsn):
        self._dsn = dsn

    def save(self, order):
        import psycopg

        with psycopg.connect(self._dsn) as conn:
            conn.execute(
                "INSERT INTO orders (id, amount, status) VALUES (%s, %s, %s)",
                (order["id"], order["amount"], order["status"]),
            )

    def get(self, order_id):
        import psycopg

        with psycopg.connect(self._dsn) as conn:
            row = conn.execute(
                "SELECT id, amount, status FROM orders WHERE id = %s", (order_id,)
            ).fetchone()
        return dict(zip(("id", "amount", "status"), row)) if row else None


class InMemoryOrderRepo:
    """The fake of the repository port, for tests that stay on this side of the database boundary."""

    def __init__(self):
        self._orders = {}

    def save(self, order):
        self._orders[order["id"]] = dict(order)

    def get(self, order_id):
        return self._orders.get(order_id)


class OrderService:
    def __init__(self, repo):
        self._repo = repo

    def place(self, order_id, amount):
        order = {"id": order_id, "amount": amount, "status": "placed"}
        self._repo.save(order)
        return order_id
