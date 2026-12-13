import time

from src.fake_exchange import FakeExchange


def main():
    exchange = FakeExchange()
    exchange.deploy()
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        exchange.stop()

if __name__ == '__main__':
    main()
