import socket
import threading

class ChatClient:
    def __init__(self, host, port):
        self.server_address = (host, port)
        self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.username = input("Enter your username: ")

    def connect_to_server(self):
        self.client_socket.connect(self.server_address)
        print(f"Connected to chat server at {self.server_address}")

        # Start a thread to listen for incoming messages
        threading.Thread(target=self.listen_for_messages, daemon=True).start()

        # Start sending messages
        self.send_messages()

    def listen_for_messages(self):
        while True:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if message:
                    print(message)
                else:
                    break
            except Exception as e:
                print(f"Error receiving message: {e}")
                break

    def send_messages(self):
        while True:
            message = input()
            if message.lower() == 'exit':
                self.client_socket.close()
                break
            full_message = f"{self.username}: {message}"
            self.client_socket.sendall(full_message.encode('utf-8'))

if __name__ == "__main__":
    host = 'localhost'  # Server address
    port = 12345        # Server port
    client = ChatClient(host, port)
    client.connect_to_server()