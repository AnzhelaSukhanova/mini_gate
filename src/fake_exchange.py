import socket
import threading


class FakeExchange:
    def __init__(self, ip = "0.0.0.0", port = 9999):
        self.server = None
        self.ip = ip
        self.port = port

    def deploy(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((self.ip, self.port))
        self.server.listen()
        print(f"[+] Listening on port {self.ip} : {self.port}")
        threading.Thread(target=self._serve, daemon=True).start()


    def _serve(self):
        while True:
            try:
                client, addr = self.server.accept()
            except OSError:
                break
            print(f"[+] Client connected: {addr}")
            threading.Thread(target=self._handle, args=(client,), daemon=True).start()


    def _handle(self, client):
        with client:
            while True:
                data = client.recv(1024)
                if not data:
                    break
                client.sendall(b"ACK|" + data)


    def stop(self):
        if self.server:
            try:
                self.server.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            self.server.close()
            self.server = None