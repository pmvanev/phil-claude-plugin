from unittest.mock import Mock

from orders import OrderService, PostgresOrderRepo


# SMELL: excessive-mocking — mocks the repository and asserts only that save() was CALLED. A fake of
# the port exists, so the test can assert the persisted order instead. The database adapter sits
# across a boundary this unit test does not cross, so the real adapter is not a candidate.
def test_place_saves_order():
    repo = Mock(spec=PostgresOrderRepo)
    OrderService(repo).place("A1", 100)
    repo.save.assert_called_once()
