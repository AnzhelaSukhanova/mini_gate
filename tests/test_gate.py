import errno

import pytest

from src.connector import Connector
from src.fake_exchange import FakeExchange


@pytest.fixture(scope="module")
def exchange():
    ex = FakeExchange()
    ex.deploy()
    yield ex
    ex.stop()


@pytest.fixture
def connector(exchange):
    c = Connector()
    c.connect()
    yield c
    c.close()


def test_connection(connector):
    res = connector.send_order("Hi")
    assert res == "ACK|Hi"


@pytest.mark.parametrize("order", [
    "NEW|id=1|side=BUY|qty=10|px=100",
    "NEW|id=2|side=SELL|qty=5|px=150",
])
def test_order_gets_ack(connector, order):
    assert connector.send_order(order) == "ACK|" + order


def test_address_in_use(exchange):
    second = FakeExchange(port=exchange.port)
    with pytest.raises(OSError) as exc:
        second.deploy()
    assert exc.value.errno == errno.EADDRINUSE


def test_connection_refused(exchange):
    exchange.stop()
    c = Connector()
    with pytest.raises(ConnectionRefusedError):
        c.connect()
