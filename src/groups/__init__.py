import threading

class GroupManager:
    def __init__(self):
        self.groups = {}  # {group_name: [client_socket, ...]}
        self.lock = threading.Lock()

    def add_client_to_group(self, group_name, client_socket):
        with self.lock:
            if group_name not in self.groups:
                self.groups[group_name] = []
            self.groups[group_name].append(client_socket)
            # Optionally send chat history here

    def broadcast_message(self, group_name, message, sender_socket):
        with self.lock:
            clients = self.groups.get(group_name, [])
            for client in clients:
                if client != sender_socket:
                    try:
                        client.sendall(message.encode('utf-8'))
                    except Exception:
                        pass  # Handle disconnects if needed