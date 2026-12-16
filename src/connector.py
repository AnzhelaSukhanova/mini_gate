import socket

class Connector:
    def __init__(self, ip="127.0.0.1", port=9999, timeout=2.0):
        self.target_ip = ip
        self.target_port = port
        self.timeout = timeout
        self.client = None

    def connect(self):
        self.client = socket.create_connection((self.target_ip, self.target_port),
                                             timeout=self.timeout)

    def send_order(self, message: str) -> str:
        self.client.sendall(message.encode())
        return self.client.recv(1024).decode()

    def close(self):
        if self.client:
            self.client.close()
            self.client = None


