# client.py - A simple chat client using sockets and threading.

import socket
import threading

def receive_messages(client):
    while True:
        msg = client.recv(1024).decode()
        if not msg:
            break
        print(f"\nServer: {msg}")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect(("localhost", 12345))

threading.Thread(target=receive_messages, args=(client,), daemon=True).start()

while True:
    message = input("You: ")
    client.send(message.encode())
