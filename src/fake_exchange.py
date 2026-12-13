import socket
import threading


class FakeExchange:
    def __init__(self, ip = "0.0.0.0", port = 9999):
        self.server = None
        self.bind_ip = ip
        self.bind_port = port

    def deploy(self):
        self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server.bind((self.bind_ip, self.bind_port))
        self.server.listen()
        print(f"[+] Listening on port {self.bind_ip} : {self.bind_port}")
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
        self.server.close()