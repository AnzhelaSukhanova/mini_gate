from src.connector import Connector
from src.fake_exchange import FakeExchange


def test_connection() -> str:
    exchange = FakeExchange()
    exchange.deploy()
    connector = Connector()
    connector.connect()
    res = connector.send_order("Hi")
    assert res == "ACK|Hi"