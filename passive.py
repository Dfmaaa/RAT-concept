import socket

def write_ip(ip):

    f = open("zlist","a")
    f.write(ip)
    f.write("\n")
    f.close()


passive_p = 4535


# Create a socket (IPv4 + TCP)
server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind the socket to an IP address and port
server_socket.bind(('0.0.0.0', passive_p))  # 0.0.0.0 = listen on all network interfaces

# Start listening for connections
server_socket.listen(1)
print(f"Server is listening on port {passive_p}...")
while True:

    client_socket, client_address = server_socket.accept()
    print(f"discovered {client_address}")

    write_ip(client_address[0])



    client_socket.close()

server_socket.close()
