import socket


HOST = "127.0.0.1"
PORT = 65432


def start_server():
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as server_socket:
        server_socket.bind((HOST, PORT))
        server_socket.listen()
        print(f"Listening on {HOST}:{PORT}")

        connection, address = server_socket.accept()
        with connection:
            print(f"Connected by {address}")
            data = connection.recv(1024)
            print(f"Received: {data.decode('utf-8', errors='replace')}")
            connection.sendall(b"Message received")


if __name__ == "__main__":
    start_server()