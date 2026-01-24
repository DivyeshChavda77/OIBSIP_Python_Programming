# server.py - A simple chat server using sockets and threading.

import socket
import threading

def receive_messages(conn):
    while True:
        msg = conn.recv(1024).decode()
        if not msg:
            break
        print(f"\nClient: {msg}")

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("localhost", 12345))
server.listen(1)

print("Server started. Waiting for client...")
conn, addr = server.accept()
print("Client connected:", addr)

threading.Thread(target=receive_messages, args=(conn,), daemon=True).start()

while True:
    message = input("You: ")
    conn.send(message.encode())




