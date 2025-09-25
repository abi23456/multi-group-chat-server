import socket
import threading
import time
from groups import GroupManager


def recv_line(sock):
    buffer = b""
    while True:
        data = sock.recv(1)
        if not data:
            return None
        if data == b'\n':
            break
        buffer += data
    return buffer.decode().strip()

class ChatServer:
    def __init__(self, host='127.0.0.1', port=12345):
        self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.server_socket.bind((host, port))
        self.server_socket.listen()
        self.group_manager = GroupManager()
        print(f'Server started on {host}:{port}')

    def handle_client(self, client_socket, address):
        print(f'Connection from {address} has been established.')
        client_socket.sendall(b"Welcome! Enter your group name:\n")
        group_name = recv_line(client_socket)
        if not group_name:
            client_socket.close()
            return
        self.group_manager.add_client_to_group(group_name, client_socket)
        client_socket.sendall(f"Joined group '{group_name}'. Type your message and press Enter:\n".encode())
        while True:
            try:
                message = recv_line(client_socket)
                if not message:
                    break
                # Echo the message back to the sender for confirmation
                client_socket.sendall(f"You said: {message}\n".encode())
                self.group_manager.broadcast_message(group_name, f"{address}: {message}", client_socket)
            except ConnectionResetError:
                break
        client_socket.close()
        print(f'Connection from {address} has been closed.')

    def process_message(self, message, client_socket):
        parts = message.split('|')
        command = parts[0]
        
        if command == 'JOIN':
            group_name = parts[1]
            self.group_manager.add_client_to_group(group_name, client_socket)
        elif command == 'MESSAGE':
            group_name = parts[1]
            msg = parts[2]
            self.group_manager.broadcast_message(group_name, msg, client_socket)

    def start(self):
        while True:
            client_socket, address = self.server_socket.accept()
            client_thread = threading.Thread(target=self.handle_client, args=(client_socket, address))
            client_thread.start()

if __name__ == '__main__':
    chat_server = ChatServer()
    chat_server.start()